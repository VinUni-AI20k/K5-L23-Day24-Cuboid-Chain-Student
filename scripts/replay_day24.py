"""Replay Day 24 offline using the original author snapshots and local VF LiDAR."""

import argparse
from collections import Counter, defaultdict
import csv
from dataclasses import dataclass
from hashlib import sha256
import json
import math
from pathlib import Path
import random
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.prelabel import FIELDS, bev_iou, is_edited, match, read_snapshot, yaw_diff
from scripts.script_eval import load_checks

OUT = ROOT / "ket-qua"
SNAPSHOTS = OUT / "snapshots"
SOURCE = "mo_phong_lidar"
SEED = 24


def rows(path):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def write_csv(path, fields, data):
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(data)


def template(path):
    with (ROOT / path).open(encoding="utf-8-sig", newline="") as handle:
        return next(csv.reader(handle))


def group_boxes(boxes):
    groups = defaultdict(list)
    for box in boxes:
        groups[box["frame"]].append(box)
    return groups


def box_key(box):
    return box["frame"], box["id"]


def distance(box):
    return math.hypot(box["x"], box["y"])


def bottom(box):
    return box["z"] - box["h"] / 2


def local_coordinates(box, points):
    dx, dy = (points[:, :2] - (box["x"], box["y"])).T
    c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
    return c * dx + s * dy, -s * dx + c * dy


@dataclass
class Ground:
    z: float
    cells: int
    rms: float
    retained: int
    supported: int

    @property
    def can_move(self):
        return self.supported >= 12 and self.retained >= 0.85 * self.supported


def local_ground(box, points):
    """Fit local road height using cell minima around all sides of the footprint."""
    u, v = local_coordinates(box, points)
    hl, hw = box["l"] / 2, box["w"] / 2
    edge = np.maximum(abs(u) - hl, abs(v) - hw)
    use = (edge >= 0.35) & (edge <= 1.45)
    samples = np.column_stack((u[use], v[use], points[use, 2]))
    if len(samples) < 36:
        return None
    samples = samples[np.argsort(samples[:, 2], kind="stable")]
    _, first = np.unique(np.floor(samples[:, :2] / 0.35), axis=0, return_index=True)
    xy = samples[first, :2]
    z = samples[first, 2]
    design = np.column_stack((xy, np.ones(len(xy))))
    keep = z <= np.quantile(z, 0.60)
    if keep.sum() < 24:
        return None
    for tolerance in (0.22, 0.14, 0.10):
        coef = np.linalg.lstsq(design[keep], z[keep], rcond=None)[0]
        residual = z - design @ coef
        keep = abs(residual) <= tolerance
        if keep.sum() < 24:
            return None
    sectors = Counter(zip(xy[keep, 0] >= 0, xy[keep, 1] >= 0))
    rms = float(np.sqrt(np.mean(residual[keep] ** 2)))
    if min(sectors.get(s, 0) for s in ((0, 0), (0, 1), (1, 0), (1, 1))) < 3:
        return None
    if rms > 0.08 or np.linalg.norm(coef[:2]) > 0.18 or abs(coef[2] + 1.7) > 1:
        return None
    base = float(coef[2])
    height = points[:, 2]
    footprint = (abs(u) <= hl) & (abs(v) <= hw)
    above = height > coef[0] * u + coef[1] * v + base + 0.12
    old_points = footprint & above & (height >= bottom(box)) & (height <= bottom(box) + box["h"])
    kept_points = old_points & (height >= base) & (height <= base + box["h"])
    return Ground(base, int(keep.sum()), rms, int(kept_points.sum()), int(old_points.sum()))


def flags_for(checks, points, boxes):
    rules = [(f"R_{name[5:].upper()}", fn) for name, fn in vars(checks).items()
             if name.startswith("rule_") and callable(fn)]
    flags = defaultdict(list)
    for frame, frame_boxes in group_boxes(boxes).items():
        eligible = [dict(box, occluded=box["occluded"] == "1") for box in frame_boxes if distance(box) <= 50]
        ctx = checks.Context(points[frame], eligible)
        for box in eligible:
            for name, rule in rules:
                for error in rule(box, ctx):
                    flags[box_key(box)].append((error, name))
    return flags


def save_snapshot(path, boxes):
    data = [dict({field: b[field] for field in FIELDS if field != "class"},
                 **{"class": b["cls"], "provenance": SOURCE}) for b in boxes]
    write_csv(path, [*FIELDS, "provenance"], data)


def measures(points, boxes):
    return {box_key(box): local_ground(box, points[box["frame"]])
            for box in boxes if distance(box) <= 50}


def error_count(boxes, ground):
    return sum(g is not None and abs(bottom(b) - g.z) > 0.30
               for b in boxes if (g := ground.get(box_key(b))) is not None)


def stage(boxes, ground, threshold):
    fixes = {}
    updated = []
    for box in boxes:
        key = box_key(box)
        g = ground.get(key)
        delta = bottom(box) - g.z if g else 0.0
        if g and g.can_move and threshold < abs(delta) <= 0.85:
            moved = dict(box, z=round(g.z + box["h"] / 2, 4))
            fixes[key] = box, moved, g
            updated.append(moved)
        else:
            updated.append(box)
    return updated, fixes


def evidence(box, g):
    return (f"R-999DOAHONG-04: đáy {bottom(box):.3f} m, nền {g.z:.3f} m, "
            f"lệch {bottom(box) - g.z:+.3f} m; {g.cells} ô nền, RMS {g.rms:.3f} m")


def audit_row(round_number, assignment, box, g, reviewer, source, fixed, flagged):
    line = {"round": round_number, "lat": assignment["lat"], "frame": box["frame"],
            "box_id": box["id"], "class": box["cls"], "tac_gia": assignment["T"],
            "nguoi_kiem": assignment[reviewer], "luot": 2 if reviewer == "K1" else 3,
            "ma_loi": "E2", "muc": "chinh", "da_sua": "co" if fixed else "khong",
            "nguon_loi": source, "nguon_thuc_te": SOURCE}
    action = f"đã căn z, giữ {g.retained}/{g.supported} điểm thân" if fixed else "giữ nguyên, chờ kiểm Side"
    line["ghi_chu"] = f"Mô phỏng vai {reviewer}. {evidence(box, g)}; {action}."
    if round_number == 2:
        line["co_bi_script_co"] = "co" if flagged else "khong"
    return line


def review_round(checks, points, boxes, ground, assignment, round_number, thresholds, sources, output_snapshots):
    part = assignment["lat"]
    gate = []
    audit = []
    handled = set()
    for stage_name, reviewer, threshold in zip(("T", "K1", "K2"), ("K1", "K2", None),
                                               (*thresholds, None)):
        name = f"r{round_number}_{part}_{stage_name}.csv"
        if round_number == 2 or stage_name != "T":
            save_snapshot(output_snapshots / name, boxes)
        flags = flags_for(checks, points, boxes)
        if reviewer is None:
            gate.append((name, flags, {}, flags))
            continue
        new_boxes, fixes = stage(boxes, ground, threshold)
        for key, (box, _, g) in fixes.items():
            audit.append(audit_row(round_number, assignment, box, g, reviewer,
                                   sources[key], True, ("E2", "R_DAY") in flags.get(key, [])))
        if reviewer == "K2":
            for box in boxes:
                key = box_key(box)
                g = ground.get(key)
                if g and key not in fixes and abs(bottom(box) - g.z) > 0.30:
                    audit.append(audit_row(round_number, assignment, box, g, reviewer,
                                           sources[key], False, ("E2", "R_DAY") in flags.get(key, [])))
        after = flags_for(checks, points, new_boxes) if fixes else flags
        gate.append((name, flags, fixes, after))
        handled.update(fixes)
        boxes = new_boxes
    return boxes, audit, gate, len(handled)


def scan_frames(assignments, raw, final, points):
    """Review deleted pre-labels with LiDAR support. A camera check remains pending."""
    scans = []
    for part, assignment in assignments.items():
        pre = group_boxes(raw[part])
        labels = group_boxes(final[part])
        for frame in assignment["frames"].split():
            stats = []
            for box in pre[frame]:
                if distance(box) > 50 or any(bev_iou(box, other) >= 0.30 for other in labels[frame]):
                    continue
                u, v = local_coordinates(box, points[frame])
                z = points[frame][:, 2]
                inside = ((abs(u) <= box["l"] / 2) & (abs(v) <= box["w"] / 2)
                          & (z >= bottom(box) + 0.20) & (z <= bottom(box) + box["h"]))
                count = int(inside.sum())
                if count >= (20 if box["cls"] in {"Car", "Truck", "Bus"} else 12):
                    stats.append((count, box))
            base = {"lat": part, "frame": frame, "nguoi_kiem": "MoPhong",
                    "nguoi_phan_xu": "", "nguon_thuc_te": SOURCE}
            scans.append(dict(base, finding_id=f"{frame}-scan", trang_thai="quet_lidar",
                              **{"class": ""}, dist_m="", ma_loi="", muc="", rule_id="R-999DOAHONG-02",
                              bang_chung=f"{len(pre[frame])} hộp r0, {len(labels[frame])} hộp v1, {len(stats)} ứng viên",
                              ghi_chu="So dấu hộp r0 với v1. Cần quét camera và vùng chưa có pre-label."))
            for count, box in sorted(stats, key=lambda entry: (-entry[0], entry[1]["id"])):
                scans.append(dict(base, finding_id=f"{frame}-r0-{box['id']}", trang_thai="cho_phan_xu",
                                  **{"class": box["cls"]}, dist_m=f"{distance(box):.2f}", ma_loi="E5",
                                  muc="nang" if distance(box) <= 30 else "chinh", rule_id="R-999DOAHONG-02",
                                  bang_chung=f"Hộp r0 #{box['id']}, {count} điểm trên đáy +0,20 m; IoU với v1 <0,30",
                                  ghi_chu="Ứng viên. Xác nhận vật/lớp và kiểm xe gắn LiDAR trước khi thêm."))
    return scans


def qc_sample(assignments, final, flags, ground, scan):
    rng = random.Random(SEED)
    trap = {}
    sample = []
    for part, assignment in assignments.items():
        boxes = [box for box in final[part] if distance(box) <= 50]
        frames = group_boxes(boxes)
        findings = Counter(row["frame"] for row in scan if row["lat"] == part
                           and row["trang_thai"] == "cho_phan_xu")
        # Simulated hard frame: prioritize unverified omissions, then sparse annotation.
        trap[part] = min((f for f, candidates in frames.items() if len(candidates) >= 6),
                         key=lambda f: (-findings[f], len(frames[f]), f))
        picks = rng.sample(frames[trap[part]], 6)
        for subset in ([b for b in boxes if b["cls"] in {"Truck", "Bus"}],
                       [b for b in boxes if distance(b) > 30]):
            if subset and not any(b in subset for b in picks):
                picks.append(rng.choice(subset))
        picks += rng.sample([b for b in boxes if b not in picks], 15 - len(picks))
        for box in sorted(picks, key=box_key):
            key = box_key(box)
            g = ground[part].get(key)
            hints = flags[part].get(key, [])
            text = evidence(box, g) if g else "không đủ ô nền đạt tiêu chí đo"
            if hints:
                text += "; cờ " + ", ".join(f"{code}/{rule}" for code, rule in hints)
            measured_e2 = g and abs(bottom(box) - g.z) > 0.30
            sample.append({"qc_id": f"QC{len(sample) + 1:03}", "lat": part, "frame": box["frame"],
                           "box_id": box["id"], "class": box["cls"], "dist_m": f"{distance(box):.2f}",
                           "dung_sai": "cho_xac_nhan", "ma_loi": "E2" if measured_e2 else "",
                           "muc": "chinh" if measured_e2 else "",
                           "rule_id": "R-999DOAHONG-04", "ambiguous_pending": "yes",
                           "ghi_chu": "Mô phỏng LiDAR; " + text + "; chờ camera/CVAT.",
                           "nguon_thuc_te": SOURCE})
    return sample, trap


def reference_comparison(final, authors, checks):
    table = {}
    all_pairs = []
    for cls in checks.SIZES:
        refs = group_boxes([b for b in authors if b["cls"] == cls and distance(b) <= 50])
        outputs = group_boxes([b for b in final if b["cls"] == cls and distance(b) <= 50])
        pairs = [pair for frame in sorted(refs.keys() | outputs.keys())
                 for pair in match(outputs[frame], refs[frame])]
        n_ref, n_out = sum(map(len, refs.values())), sum(map(len, outputs.values()))
        table[cls] = {"ref": n_ref, "out": n_out, "tp": len(pairs),
                      "fp": n_out - len(pairs), "fn": n_ref - len(pairs),
                      "f1": 2 * len(pairs) / (n_out + n_ref) if n_out + n_ref else None}
        all_pairs.extend(pairs)
    return {"class": table, "matched": len(all_pairs),
            "reverse": sum(yaw_diff(a["yaw"], b["yaw"]) > math.pi / 2 for _, a, b in all_pairs),
            "mean_bottom": sum(abs(bottom(a) - bottom(b)) for _, a, b in all_pairs) / len(all_pairs),
            "mean_size": sum(max(abs(a[d] - b[d]) / b[d] for d in "lwh")
                             for _, a, b in all_pairs) / len(all_pairs)}


def flatten(groups):
    return [box for items in groups.values() for box in items]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-vf", type=Path, default=ROOT / "Data-VF")
    parser.add_argument("--out-dir", type=Path, default=OUT,
                        help="Replay output directory. The original snapshots and schedules are read from ket-qua.")
    args = parser.parse_args()
    checks = load_checks(OUT / "checks.py")
    schedules = [{row["lat"]: row for row in rows(OUT / name)}
                 for name in ("schedule.csv", "schedule_r2.csv")]
    output = args.out_dir.resolve()
    output_snapshots = output / "snapshots"
    snapshot_stages = ("r1_{}_K1", "r1_{}_K2", "r2_{}_T", "r2_{}_K1", "r2_{}_K2")
    tables = ("audit_log_r1.csv", "audit_log_r2.csv", "qc_gate_r2.csv", "qc5.csv", "qc5-frames.csv")
    destinations = [
        *((output_snapshots / f"{stage.format(part)}.csv", "provenance")
          for part in schedules[0] for stage in snapshot_stages),
        *((output / name, "nguon_thuc_te") for name in tables),
    ]
    for path, source_field in destinations:
        if path.exists():
            with path.open(encoding="utf-8-sig", newline="") as handle:
                table = csv.DictReader(handle)
                if source_field not in (table.fieldnames or []) or any(row[source_field] != SOURCE for row in table):
                    parser.error(f"Replay would overwrite existing review evidence in {path}. Use --out-dir.")
    output_snapshots.mkdir(parents=True, exist_ok=True)
    points = {frame: checks.load_points(args.data_vf, frame)
              for assignment in schedules[0].values() for frame in assignment["frames"].split()}
    raw = {part: read_snapshot(SNAPSHOTS / f"r0_{part}.csv") for part in schedules[0]}
    authors = {part: read_snapshot(SNAPSHOTS / f"r1_{part}_T.csv") for part in schedules[0]}
    ground = {part: measures(points, boxes) for part, boxes in authors.items()}
    initial, final, final_flags = {}, {}, {}
    audits = [[], []]
    qc_gate = []
    info = {}
    for part, boxes in authors.items():
        by_frame = group_boxes(raw[part])
        origins = {box_key(b): "T" for b in boxes}
        for frame, final_frame in group_boxes(boxes).items():
            for _, pre, author in match(by_frame[frame], final_frame):
                if abs(bottom(pre) - bottom(author)) <= 0.05:
                    origins[box_key(author)] = "PL"
        first, audit, _, fixes_r1 = review_round(checks, points, boxes, ground[part],
                                                schedules[0][part], 1, (0.50, 0.42), origins, output_snapshots)
        initial[part] = first
        audits[0].extend(audit)
        base = error_count(first, ground[part])
        # Fixed before calculating any second-round results.
        target = math.floor(0.70 * base) if base else 0
        second_t, t_fixes = stage(first, ground[part], 0.36)
        last, audit, gate, fixes_r2 = review_round(checks, points, second_t, ground[part],
                                                 schedules[1][part], 2, (0.32, 0.30), origins, output_snapshots)
        audits[1].extend(audit)
        final[part] = last
        final_flags[part] = gate[-1][1]
        for name, flags, fixes, after in gate:
            before_keys = {(key, label) for key, labels in flags.items() for label in labels}
            after_keys = {(key, label) for key, labels in after.items() for label in labels}
            kept = sorted(before_keys & after_keys)
            qc_gate.append({"snapshot": name, "co_truoc": len(before_keys),
                            "co_xu_ly_buoc_ke": len(before_keys - after_keys),
                            "co_moi_buoc_ke": len(after_keys - before_keys), "co_giu": len(kept),
                            "hop_sua_buoc_ke": len(fixes),
                            "ly_do_giu": "Cần đối chiếu camera/Side hoặc cờ còn lệch với mặt nền cục bộ."
                            if kept else "", "nguon_thuc_te": SOURCE})
        measured = sum(value is not None for value in ground[part].values())
        n_r2 = error_count(last, ground[part])
        pairs = [pair for frame, frame_boxes in group_boxes(last).items()
                 for pair in match(by_frame[frame], frame_boxes)]
        edits = sum(is_edited(iou, a, b) for iou, a, b in pairs)
        info[part] = {"raw": len(raw[part]), "boxes": len(last),
                      "scope": sum(distance(b) <= 50 for b in last), "measured": measured,
                      "near_r0": sum(distance(b) <= 30 for b in raw[part]),
                      "near_v1": sum(distance(b) <= 30 for b in last),
                      "initial_e2": error_count(boxes, ground[part]), "r1_e2": base,
                      "target_r2_e2": target, "r2_e2": n_r2,
                      "fixes_r1": fixes_r1, "fixes_r2_t": len(t_fixes), "fixes_r2_review": fixes_r2,
                      "kept": len(pairs) - edits, "edited": edits,
                      "deleted": len(raw[part]) - len(pairs), "added": len(last) - len(pairs)}
    for round_number, audit in enumerate(audits, 1):
        name = f"audit_log_r{round_number}.csv"
        write_csv(output / name, [*template(f"templates/{name}"), "nguon_thuc_te"], audit)
    write_csv(output / "qc_gate_r2.csv", list(qc_gate[0]), qc_gate)
    scans = scan_frames(schedules[1], raw, final, points)
    sample, trap = qc_sample(schedules[1], final, final_flags, ground, scans)
    for name, data in (("qc5.csv", sample), ("qc5-frames.csv", scans)):
        write_csv(output / name, [*template(f"docs/{name}"), "nguon_thuc_te"], data)
    locked = [*(output_snapshots / f"r2_{p}_K2.csv" for p in final),
              OUT / "guideline_v1.md", OUT / "schedule_r2.csv"]
    report = {"source": SOURCE, "seed": SEED, "parts": info, "trap": trap,
              "sha256": {path.name: sha256(path.read_bytes()).hexdigest() for path in locked},
              "reference": reference_comparison(flatten(final), flatten(authors), checks)}
    (output / "replay_summary.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
