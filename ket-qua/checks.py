"""Flag cuboids for review using a local VF point cloud and a snapshot CSV.

Nhóm T12 · K5-L2 · Day 24 Cuboid Chain
Đầu mối script: quangts2531 (cùng cả nhóm T12 xây dựng và đối chiếu).

Tổng cộng 8 luật (3 luật starter + 5 luật mở rộng của nhóm T12):
  1. R_DAY           (E2) Đáy hộp hở/chìm quá 0,30 m so với mặt đường.
  2. R_SIZE          (E3) Kích thước l/w/h ngoài khoảng Bảng 4.3 ± dung sai.
  3. R_PTS           (E6) Số điểm LiDAR trong hộp < 5 điểm.
  4. R_OVERLAP       (E6) Hai cuboid chồng nhau BEV-IoU > 0,30 (hộp trùng).
  5. R_GROUND_GHOST  (E6) Hộp ma chỉ chứa điểm mặt đất/lề đường (< 3 điểm trên nền +0,25 m).
  6. R_YAW_PCA       (E1) Hướng hộp lệch > 30° so với trục chính cụm điểm LiDAR (PCA 2D).
  7. R_CENTER_SHIFT  (E7) Tâm hộp lệch khỏi thân vật: một phía trống và điểm vật tràn ra mép đối diện.
  8. R_OPPOSING_FLOW (E1) Xe ngược đầu (> 150°) so với ≥ 2 xe cùng làn gần kề đồng hướng.
"""

import argparse
import csv
import json
import math
from pathlib import Path
import re
import sys

import numpy as np

FIELDS = "frame,id,class,x,y,z,l,w,h,yaw,occluded".split(",")
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}
MAX_RANGE_M = 50.0
VEHICLE_CLASSES = {"Car", "Truck", "Bus"}
ELONGATED_CLASSES = {"Car", "Truck", "Bus", "Cyclist"}


def _corners_2d(box):
    c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
    hl, hw = box["l"] / 2.0, box["w"] / 2.0
    return [
        (box["x"] + c * u - s * v, box["y"] + s * u + c * v)
        for u, v in ((hl, hw), (-hl, hw), (-hl, -hw), (hl, -hw))
    ]


def _poly_area(poly):
    return abs(sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]))) / 2.0


def _line_cross(p, q, a, b):
    dx, dy = q[0] - p[0], q[1] - p[1]
    ex, ey = b[0] - a[0], b[1] - a[1]
    denom = dx * ey - dy * ex
    if abs(denom) < 1e-12:
        return p
    t = ((a[0] - p[0]) * ey - (a[1] - p[1]) * ex) / denom
    return p[0] + t * dx, p[1] + t * dy


def _clip_polygon(subject, clipper):
    out = subject
    for (ax, ay), (bx, by) in zip(clipper, clipper[1:] + clipper[:1]):
        def inside(pt):
            return (bx - ax) * (pt[1] - ay) - (by - ay) * (pt[0] - ax) >= 0.0

        src, out = out, []
        for p, q in zip(src, src[1:] + src[:1]):
            if inside(q):
                if not inside(p):
                    out.append(_line_cross(p, q, (ax, ay), (bx, by)))
                out.append(q)
            elif inside(p):
                out.append(_line_cross(p, q, (ax, ay), (bx, by)))
        if not out:
            return []
    return out


def bev_iou(a, b):
    """Exact 2D Bird's-Eye-View IoU between two oriented cuboids."""
    ra = math.hypot(a["l"], a["w"]) / 2.0
    rb = math.hypot(b["l"], b["w"]) / 2.0
    if math.hypot(a["x"] - b["x"], a["y"] - b["y"]) > ra + rb:
        return 0.0
    inter_poly = _clip_polygon(_corners_2d(a), _corners_2d(b))
    inter = _poly_area(inter_poly) if len(inter_poly) >= 3 else 0.0
    union = a["l"] * a["w"] + b["l"] * b["w"] - inter
    return inter / union if union > 0.0 else 0.0


def angle_diff_rad(a, b):
    """Smallest undirected angular difference in [0, pi]."""
    d = abs(a - b) % math.tau
    return min(d, math.tau - d)


class Context:
    def __init__(self, points, boxes):
        self.points = points
        self.boxes = boxes

    def signed_footprint(self, box):
        dx = self.points[:, 0] - box["x"]
        dy = self.points[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return c * dx + s * dy, -s * dx + c * dy

    def footprint(self, box):
        u, v = self.signed_footprint(box)
        return abs(u), abs(v)

    def points_in_box(self, box):
        u, v = self.footprint(box)
        z = self.points[:, 2]
        return self.points[(u <= box["l"] / 2) & (v <= box["w"] / 2)
                           & (abs(z - box["z"]) <= box["h"] / 2)]

    def ground_z(self, box):
        u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = self.points[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def size_range(self, cls):
        return tuple((low * 0.85, high * 1.15) for low, high in SIZES[cls])

    def neighbors(self, box, radius):
        return [other for other in self.boxes if other["id"] != box["id"]
                and math.hypot(other["x"] - box["x"], other["y"] - box["y"]) <= radius]


def rule_day(box, ctx):
    ground = ctx.ground_z(box)
    bottom = box["z"] - box["h"] / 2
    return ["E2"] if ground is not None and abs(bottom - ground) > 0.3 else []


def rule_size(box, ctx):
    bounds = ctx.size_range(box["cls"])
    return ["E3"] if any(not low <= box[axis] <= high
                          for axis, (low, high) in zip(("l", "w", "h"), bounds)) else []


def rule_pts(box, ctx):
    # Few points are a reason to inspect E6, including when a real object is occluded.
    return ["E6"] if len(ctx.points_in_box(box)) < 5 else []


def rule_overlap(box, ctx):
    """Flag E6 when two cuboids overlap strongly in BEV (IoU > 0.30) and vertically."""
    z_min, z_max = box["z"] - box["h"] / 2.0, box["z"] + box["h"] / 2.0
    radius = box["l"] + 10.0
    for other in ctx.neighbors(box, radius):
        oz_min, oz_max = other["z"] - other["h"] / 2.0, other["z"] + other["h"] / 2.0
        if min(z_max, oz_max) <= max(z_min, oz_min):
            continue
        if bev_iou(box, other) > 0.30:
            return ["E6"]
    return []


def rule_ground_ghost(box, ctx):
    """Flag E6 when a box has >= 5 points but almost all points lie on the ground plane."""
    pts = ctx.points_in_box(box)
    if len(pts) < 5:
        return []  # already covered by rule_pts
    ground = ctx.ground_z(box)
    if ground is None:
        return []
    above = np.count_nonzero(pts[:, 2] > ground + 0.25)
    near_ground = np.count_nonzero(pts[:, 2] <= ground + 0.20)
    if above < 3 or (near_ground / len(pts)) > 0.85:
        return ["E6"]
    return []


def rule_yaw_pca(box, ctx):
    """Flag E1 when an elongated object's yaw deviates > 30 deg from its 2D PCA major axis.

    Uses a rotationally symmetric disk ROI (excluding neighbor cuboids) so a misrotated box
    does not clip the object's true orientation into a square.
    """
    if box["cls"] not in ELONGATED_CLASSES or box["l"] / box["w"] < 1.5:
        return []
    dx = ctx.points[:, 0] - box["x"]
    dy = ctx.points[:, 1] - box["y"]
    z = ctx.points[:, 2]
    ground = ctx.ground_z(box)
    z_low = (ground + 0.25) if ground is not None else (box["z"] - box["h"] * 0.35)
    z_high = box["z"] + box["h"] / 2.0 + 0.20
    radius = box["l"] * 0.55
    mask = (dx * dx + dy * dy <= radius * radius) & (z >= z_low) & (z <= z_high)
    for other in ctx.neighbors(box, radius + 8.0):
        ou, ov = ctx.footprint(other)
        oz = np.abs(z - other["z"])
        mask &= ~((ou <= other["l"] / 2.0 + 0.1) & (ov <= other["w"] / 2.0 + 0.1)
                  & (oz <= other["h"] / 2.0 + 0.1))
    pts = ctx.points[mask]
    if len(pts) < 15:
        return []
    xy = pts[:, :2] - np.mean(pts[:, :2], axis=0)
    cov = np.cov(xy.T)
    if not np.all(np.isfinite(cov)):
        return []
    eigvals, eigvecs = np.linalg.eigh(cov)
    if eigvals[0] <= 1e-6 or (eigvals[1] / eigvals[0]) < 3.5:
        return []
    major = eigvecs[:, 1]
    pca_yaw = math.atan2(float(major[1]), float(major[0]))
    axial_diff = angle_diff_rad(box["yaw"], pca_yaw)
    axial_diff = min(axial_diff, math.pi - axial_diff)
    return ["E1"] if axial_diff > math.radians(30.0) else []


def rule_center_shift(box, ctx):
    """Flag E7 when interior points leave one end empty while object points spill past the opposite wall."""
    if box["cls"] == "Pedestrian":
        return []
    u_all, v_all = ctx.signed_footprint(box)
    z_all = ctx.points[:, 2]
    ground = ctx.ground_z(box)
    z_low = (ground + 0.25) if ground is not None else (box["z"] - box["h"] * 0.35)
    z_high = box["z"] + box["h"] / 2.0 + 0.20

    hl, hw = box["l"] / 2.0, box["w"] / 2.0
    in_mask = (np.abs(u_all) <= hl) & (np.abs(v_all) <= hw) & (z_all >= z_low) & (z_all <= z_high)
    in_count = int(np.count_nonzero(in_mask))
    if in_count < 15:
        return []

    u_in, v_in = u_all[in_mask], v_all[in_mask]
    u_p5, u_p95 = float(np.percentile(u_in, 5)), float(np.percentile(u_in, 95))
    v_p5, v_p95 = float(np.percentile(v_in, 5)), float(np.percentile(v_in, 95))

    # Exclude points belonging to neighboring cuboids before checking exterior spill.
    near_mask = (np.abs(u_all) <= hl + 0.70) & (np.abs(v_all) <= hw + 0.70) & (z_all >= z_low) & (z_all <= z_high)
    valid_ext = near_mask & (~in_mask)
    for other in ctx.neighbors(box, math.hypot(box["l"], box["w"]) + 4.0):
        ou, ov = ctx.footprint(other)
        oz = np.abs(z_all - other["z"])
        valid_ext &= ~((ou <= other["l"] / 2.0 + 0.05) & (ov <= other["w"] / 2.0 + 0.05)
                       & (oz <= other["h"] / 2.0 + 0.05))

    min_spill = max(12, int(0.15 * in_count))
    # Longitudinal shift: empty gap >= 0.40 m on one end AND object points spilling past opposite end.
    gap_l = max(0.35, 0.12 * box["l"])
    spill_pos_u = int(np.count_nonzero(valid_ext & (u_all > hl + 0.05) & (u_all <= hl + 0.65) & (np.abs(v_all) <= hw)))
    spill_neg_u = int(np.count_nonzero(valid_ext & (u_all < -hl - 0.05) & (u_all >= -hl - 0.65) & (np.abs(v_all) <= hw)))
    if (u_p5 > -hl + gap_l and spill_pos_u >= min_spill) or (u_p95 < hl - gap_l and spill_neg_u >= min_spill):
        return ["E7"]

    # Lateral shift: empty gap >= 0.30 m on one side AND object points spilling past opposite side.
    gap_w = max(0.30, 0.18 * box["w"])
    spill_pos_v = int(np.count_nonzero(valid_ext & (v_all > hw + 0.05) & (v_all <= hw + 0.60) & (np.abs(u_all) <= hl)))
    spill_neg_v = int(np.count_nonzero(valid_ext & (v_all < -hw - 0.05) & (v_all >= -hw - 0.60) & (np.abs(u_all) <= hl)))
    if (v_p5 > -hw + gap_w and spill_pos_v >= min_spill) or (v_p95 < hw - gap_w and spill_neg_v >= min_spill):
        return ["E7"]

    return []


def rule_opposing_flow(box, ctx):
    """Flag E1 when a vehicle faces opposite (> 150 deg) to >= 2 agreeing same-lane neighbors."""
    if box["cls"] not in VEHICLE_CLASSES:
        return []
    c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
    same_lane = []
    for other in ctx.neighbors(box, 18.0):
        if other["cls"] not in VEHICLE_CLASSES:
            continue
        dx, dy = other["x"] - box["x"], other["y"] - box["y"]
        u = abs(c * dx + s * dy)
        v = abs(-s * dx + c * dy)
        if v <= 2.2 and u >= (box["l"] + other["l"]) / 2.0 * 0.6:
            same_lane.append(other)
    if len(same_lane) < 2:
        return []
    # Check whether >= 2 same-lane neighbors agree within 25 deg and all oppose this box by > 150 deg.
    opposing = [o for o in same_lane if angle_diff_rad(box["yaw"], o["yaw"]) > math.radians(150.0)]
    if len(opposing) < 2:
        return []
    for i, a in enumerate(opposing):
        cluster = [b for b in opposing[i:] if angle_diff_rad(a["yaw"], b["yaw"]) <= math.radians(25.0)]
        if len(cluster) >= 2:
            return ["E1"]
    return []


def load_snapshot(path):
    boxes = {}
    seen = set()
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if not set(FIELDS) <= set(reader.fieldnames or ()):
            raise ValueError(f"{path}: thiếu cột snapshot")
        for row in reader:
            f, ident = row["frame"], row["id"]
            key = f, ident
            box = {k: float(row[k]) for k in ("x", "y", "z", "l", "w", "h", "yaw")}
            if (key in seen or not ident or row["class"] not in SIZES
                    or not all(map(math.isfinite, box.values()))
                    or min(box["l"], box["w"], box["h"]) <= 0
                    or row["occluded"] not in {"0", "1"}):
                raise ValueError(f"{path}:{reader.line_num}: hộp không hợp lệ hoặc trùng ID")
            seen.add(key)
            if math.hypot(box["x"], box["y"]) <= MAX_RANGE_M:
                boxes.setdefault(f, []).append(dict(box, frame=f, id=ident, cls=row["class"],
                                                    occluded=row["occluded"] == "1"))
    return boxes


def load_points(data_dir, frame):
    match = re.fullmatch(r"s(\d{2})f(\d{2})", frame)
    if match is None:
        raise ValueError(f"Frame không hợp lệ: {frame}")
    seq, idx = match.groups()
    files = sorted((data_dir / f"sequence_{seq}" / "lidar").glob("*.bin"))
    if int(idx) >= len(files):
        raise ValueError(f"Không tìm thấy BIN VF cho {frame}")
    path = files[int(idx)]
    if not path.stat().st_size or path.stat().st_size % 16:
        raise ValueError(f"{path}: kích thước BIN không hợp lệ")
    return np.fromfile(path, dtype="<f4").reshape(-1, 4)


def compare_flags(flags, boxes, audit):
    """Quick check on one snapshot. Only meaningful when the audit errors still exist in it;
    on a K2 snapshot they were already fixed, so recall would be near zero by construction."""
    comparable = {(box["frame"], box["id"]) for frame in boxes.values() for box in frame}
    with audit.open(newline="", encoding="utf-8-sig") as handle:
        rows = csv.DictReader(handle)
        if not {"frame", "box_id", "ma_loi"} <= set(rows.fieldnames or ()):
            raise ValueError("Nhật ký thiếu frame, box_id hoặc ma_loi")
        keys = {(r["frame"], r["box_id"], r["ma_loi"]) for r in rows if r["ma_loi"]}
    observed = {key for key in keys if key[:2] in comparable}
    raised = {(f, ident, code) for f, ident, code, _ in flags}
    hits = len(observed & raised)
    return {"khop": hits, "audit_so_duoc": len(observed), "audit_ngoai_mau": len(keys - observed),
            "co_duy_nhat": len(raised), "recall": hits / len(observed) if observed else None,
            "precision": hits / len(raised) if raised else None}


def write_flags(handle, flags):
    writer = csv.writer(handle, lineterminator="\n")
    writer.writerow(("frame", "box_id", "ma_loi", "luat"))
    writer.writerows(flags)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("--data-vf", type=Path, required=True)
    parser.add_argument("--audit", type=Path,
                        help="Chỉ để thử nhanh trên MỘT snapshot chưa sửa. Recall/precision cho báo cáo: "
                             "dùng scripts/script_eval.py (chạy trên snapshot T và K1, không phải K2)")
    parser.add_argument("--out", type=Path, help="Ghi cờ CSV UTF-8 trực tiếp vào tệp")
    args = parser.parse_args()
    rules = [(f"R_{name[5:].upper()}", rule) for name, rule in globals().items()
             if name.startswith("rule_") and callable(rule)]
    try:
        boxes = load_snapshot(args.snapshot)
        flags = []
        for frame, rows in boxes.items():
            ctx = Context(load_points(args.data_vf, frame), rows)
            for box in rows:
                for label, rule in rules:
                    flags.extend((frame, box["id"], code, label) for code in rule(box, ctx))
        summary = {"cuboid": sum(map(len, boxes.values())), "co": len(flags)}
        if args.audit:
            summary.update(compare_flags(flags, boxes, args.audit))
    except (OSError, ValueError) as exc:
        parser.exit(2, f"{exc}\n")
    if args.out:
        with args.out.open("w", encoding="utf-8", newline="") as handle:
            write_flags(handle, flags)
    else:
        write_flags(sys.stdout, flags)
    print(json.dumps(summary, ensure_ascii=False), file=sys.stderr)


if __name__ == "__main__":
    main()
