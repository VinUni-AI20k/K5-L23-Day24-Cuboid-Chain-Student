"""Flag cuboids for review using a local VF point cloud and a snapshot CSV."""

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


class Context:
    def __init__(self, points, boxes):
        self.points = points
        self.boxes = boxes

    def footprint(self, box):
        dx = self.points[:, 0] - box["x"]
        dy = self.points[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return abs(c * dx + s * dy), abs(-s * dx + c * dy)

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






def rule_pts(box, ctx):
    # Few points are a reason to inspect E6, including when a real object is occluded.
    return ["E6"] if len(ctx.points_in_box(box)) < 5 else []


# Duplicate IoU threshold retained from the baseline.
DUP_IOU = 0.30  # lab Day 24 duplicate screening example, now full 3D


def _local_xy(points, box):
    delta = points[:, :2] - np.array([box['x'], box['y']])
    c, s = math.cos(box['yaw']), math.sin(box['yaw'])
    return delta @ np.array([[c, -s], [s, c]])








def _corners(box):
    local = np.array([[-1., -1.], [1., -1.], [1., 1.], [-1., 1.]]) * np.array([box['l'], box['w']]) / 2
    c, s = math.cos(box['yaw']), math.sin(box['yaw'])
    return local @ np.array([[c, s], [-s, c]]) + np.array([box['x'], box['y']])


def _cross(a, b):
    return a[0] * b[1] - a[1] * b[0]


def oriented_iou_3d(a, b):
    """Exact convex BEV clipping times vertical intersection (yaw cuboids)."""
    height = max(0., min(a['z'] + a['h']/2, b['z'] + b['h']/2) - max(a['z'] - a['h']/2, b['z'] - b['h']/2))
    if height == 0:
        return 0.
    polygon = list(_corners(a))
    clip = _corners(b)
    for i in range(4):
        edge_start, edge_end = clip[i], clip[(i + 1) % 4]
        edge = edge_end - edge_start
        source, polygon = polygon, []
        if not source:
            return 0.
        previous = source[-1]
        prev_d = _cross(edge, previous - edge_start)
        for current in source:
            cur_d = _cross(edge, current - edge_start)
            if (cur_d >= 0) != (prev_d >= 0):
                polygon.append(previous + (current - previous) * (prev_d / (prev_d - cur_d)))
            if cur_d >= 0:
                polygon.append(current)
            previous, prev_d = current, cur_d
    if len(polygon) < 3:
        return 0.
    p = np.asarray(polygon)
    area = abs(np.dot(p[:, 0], np.roll(p[:, 1], -1)) - np.dot(p[:, 1], np.roll(p[:, 0], -1))) / 2
    intersection = area * height
    union = a['l'] * a['w'] * a['h'] + b['l'] * b['w'] * b['h'] - intersection
    return float(np.clip(intersection / union, 0, 1)) if union > 0 else 0.


def rule_dup(box, ctx):
    # Flag both members: geometry alone cannot decide which annotation to delete.
    for other in ctx.boxes:
        if other['id'] == box['id']:
            continue
        if math.hypot(other['x'] - box['x'], other['y'] - box['y']) > (math.hypot(box['l'], box['w']) + math.hypot(other['l'], other['w'])) / 2:
            continue
        if oriented_iou_3d(box, other) > DUP_IOU:
            return ['E6']
    return []



# Fixed, geometry-based experimental profiles. Audit is never read by rules.
import os
PROFILE = os.environ.get('QC_PROFILE', 'conservative')
PROFILES = {
    'conservative': dict(plane_tol=.10, min_cells=20, min_points=40, size_fraction=.20, center_fraction=.20, yaw_ratio=5., yaw_stability=8., occ_fraction=.35),
    'balanced': dict(plane_tol=.12, min_cells=16, min_points=30, size_fraction=.15, center_fraction=.15, yaw_ratio=4., yaw_stability=10., occ_fraction=.25),
    'sensitive': dict(plane_tol=.15, min_cells=12, min_points=20, size_fraction=.15, center_fraction=.10, yaw_ratio=3., yaw_stability=15., occ_fraction=.15),
    'wide_road': dict(plane_tol=.12, min_cells=16, min_points=40, size_fraction=.20, center_fraction=.20, yaw_ratio=5., yaw_stability=8., occ_fraction=.35, road_min_radius=10.),
}
if PROFILE not in PROFILES:
    raise ValueError('Unknown QC_PROFILE: ' + PROFILE)
CFG = PROFILES[PROFILE]


def _cached(ctx, namespace, box, compute):
    if not hasattr(ctx, '_qc_cache'):
        ctx._qc_cache = {}
    key = (namespace, box['id'])
    if key not in ctx._qc_cache:
        ctx._qc_cache[key] = compute()
    return ctx._qc_cache[key]


def _road(box, ctx):
    """Local robust plane from spatially balanced low-return cells off boxes."""
    def compute():
        def reject(reason):
            ctx._qc_cache[('road_rejection',box['id'])]=reason
            return None
        p = ctx.points[:, :3]
        radius = max(CFG.get('road_min_radius', 6.), min(10., math.hypot(box['l'], box['w']) / 2 + 4.))
        p = p[np.all(np.isfinite(p), axis=1) & (np.sum((p[:, :2] - [box['x'], box['y']])**2, axis=1) <= radius**2)]
        # Exclude labelled objects, including the target, before road fitting.
        keep = np.ones(len(p), dtype=bool)
        for other in ctx.boxes:
            if math.hypot(other['x']-box['x'], other['y']-box['y']) > radius + math.hypot(other['l'], other['w'])/2:
                continue
            uv = _local_xy(p, other)
            keep &= ~((abs(uv[:, 0]) <= other['l']/2 + .15) & (abs(uv[:, 1]) <= other['w']/2 + .15))
        p = p[keep]
        if len(p) < 60:
            return reject('fewer_than_60_off_box_returns')
        xy = p[:, :2] - [box['x'], box['y']]
        cells = np.floor(xy / .75).astype(int)
        _, groups = np.unique(cells, axis=0, return_inverse=True)
        reps = []
        for index in range(groups.max()+1):
            q = p[groups == index]
            if len(q) >= 3:
                reps.append([*(np.median(q[:, :2], axis=0) - [box['x'], box['y']]), np.percentile(q[:, 2], 20)])
        reps = np.asarray(reps)
        if len(reps) < CFG['min_cells']:
            return reject('insufficient_occupied_road_cells')
        design = np.column_stack((reps[:, :2], np.ones(len(reps))))
        # Fixed seed gives repeatable trials and is independent of frame/ID/audit.
        rng = np.random.default_rng(2401)
        best = None
        for _ in range(96):
            ids = rng.choice(len(reps), 3, replace=False)
            if abs(np.linalg.det(design[ids])) < .2:
                continue
            coef = np.linalg.solve(design[ids], reps[ids, 2])
            if np.linalg.norm(coef[:2]) > .25:
                continue
            residual = abs(design @ coef - reps[:, 2])
            inliers = residual < CFG['plane_tol']
            score = (int(inliers.sum()), -float(np.median(residual[inliers])) if inliers.any() else -1.)
            if best is None or score > best[0]:
                best = score, inliers
        if best is None or best[1].sum() < CFG['min_cells'] or best[1].mean() < .45:
            return reject('weak_plane_consensus')
        good = best[1]
        for _ in range(3):
            coef = np.linalg.lstsq(design[good], reps[good, 2], rcond=None)[0]
            good = abs(design @ coef - reps[:, 2]) < CFG['plane_tol']
            if good.sum() < CFG['min_cells']:
                return reject('insufficient_refined_plane_inliers')
        if np.linalg.norm(coef[:2]) > .25 or np.any(np.ptp(reps[good, :2], axis=0) < 3.):
            return reject('steep_or_narrow_road_support')
        # Reject extrapolation and poorly conditioned one-sided support.
        q = reps[good, :2]
        if np.any(q.min(axis=0) > -.5) or np.any(q.max(axis=0) < .5):
            return reject('one_sided_road_support_extrapolation')
        sigma = float(np.sqrt(np.mean((design[good] @ coef - reps[good, 2])**2)))
        if sigma > CFG['plane_tol']:
            return reject('excessive_plane_residual')
        return dict(z=float(coef[2]), coef=coef, sigma=sigma, cells=int(good.sum()), fraction=float(good.mean()))
    return _cached(ctx, 'road', box, compute)


def _support(box, ctx, radial=False):
    road = _road(box, ctx)
    if road is None:
        return np.empty((0, 3))
    p = ctx.points[:, :3]
    xy = _local_xy(p, box)
    if radial:
        mask = np.sum(xy**2, axis=1) <= (math.hypot(box['l'], box['w'])/2 + .4)**2
    else:
        mask = (abs(xy[:, 0]) <= box['l']/2 + .6) & (abs(xy[:, 1]) <= box['w']/2 + .6)
    g = (p[:, :2] - [box['x'], box['y']]) @ road['coef'][:2] + road['z']
    mask &= np.all(np.isfinite(p), axis=1) & (p[:, 2] > g + .18) & (p[:, 2] < box['z'] + box['h']/2 + .35)
    return p[mask]


def _cluster(box, ctx, radial=False):
    """Select a connected XY component; suppress isolated ground/background."""
    def compute():
        p = _support(box, ctx, radial)
        if len(p) < CFG['min_points']:
            return np.empty((0, 3))
        cells = np.floor(p[:, :2] / .35).astype(int)
        unique, groups = np.unique(cells, axis=0, return_inverse=True)
        lookup = {tuple(cell): i for i, cell in enumerate(unique)}
        remaining = set(lookup.values()); components = []
        while remaining:
            seed = min(remaining); remaining.remove(seed); stack=[seed]; members=[]
            while stack:
                i=stack.pop();members.append(i);x,y=unique[i]
                for dx in (-1,0,1):
                    for dy in (-1,0,1):
                        j=lookup.get((x+dx,y+dy))
                        if j in remaining:
                            remaining.remove(j);stack.append(j)
            q=p[np.isin(groups, members)]
            if len(q) >= CFG['min_points']:
                uv=_local_xy(q,box)
                inside=(abs(uv[:,0]) <= box['l']/2) & (abs(uv[:,1]) <= box['w']/2)
                components.append((int(inside.sum()),len(q),q))
        return max(components,key=lambda item:item[:2])[2] if components else np.empty((0,3))
    return _cached(ctx, 'cluster_radial' if radial else 'cluster', box, compute)


def _axis_fit(points):
    xy=points[:,:2]
    lo,hi=np.percentile(xy,[3,97],axis=0)
    xy=xy[np.all((xy>=lo)&(xy<=hi),axis=1)]
    if len(xy)<12:
        return None
    values,vectors=np.linalg.eigh(np.cov(xy,rowvar=False))
    if values[0] <= 1e-8:
        return None
    return vectors[:,1],float(values[1]/values[0])


def _axis_angle(a,b):
    return math.degrees(math.acos(float(np.clip(abs(a@b),0,1))))


def _ray_entry(box, angle):
    c,s=math.cos(box['yaw']),math.sin(box['yaw'])
    origin=np.array([-box['x']*c-box['y']*s,box['x']*s-box['y']*c])
    direction=np.array([math.cos(angle)*c+math.sin(angle)*s,-math.cos(angle)*s+math.sin(angle)*c])
    near,far=0.,float('inf')
    for j,half in enumerate([box['l']/2,box['w']/2]):
        if abs(direction[j])<1e-10:
            if abs(origin[j])>half:
                return None
        else:
            t=sorted([(-half-origin[j])/direction[j],(half-origin[j])/direction[j]])
            near=max(near,t[0]);far=min(far,t[1])
    return near if far>=near else None


def _occlusion(box, ctx):
    """Occlusion from nearer boxes intersecting target angular/height rays.

    A box alone is not an occluder: require actual above-ground target-height
    returns inside its volume. No inference of occluded=1 -> 0 from absence.
    """
    def compute():
        corners=_corners(box)
        center_angle=math.atan2(box['y'],box['x'])
        angles=center_angle + np.angle(np.exp(1j*(np.arctan2(corners[:,1],corners[:,0])-center_angle)))
        bearings=np.linspace(angles.min(),angles.max(),25)
        levels=box['z'] + box['h']*np.array([-.25,0,.25])
        blocked=np.zeros((len(bearings),len(levels)),dtype=bool)
        target_entries=[_ray_entry(box,angle) for angle in bearings]
        target_range=math.hypot(box['x'],box['y'])
        for other in ctx.boxes:
            if other['id']==box['id'] or math.hypot(other['x'],other['y']) >= target_range - .5:
                continue
            pts=ctx.points_in_box(other)
            if len(pts)<10:
                continue
            if np.percentile(pts[:,2],95)<levels.min():
                continue
            for i,angle in enumerate(bearings):
                target_entry=target_entries[i]
                near=_ray_entry(other,angle)
                if target_entry is None or near is None or target_entry<.5 or near>=target_entry-.5:
                    continue
                # Ray to target at this height scales z by its nearer range.
                ray_z=levels*near/target_entry
                low=other['z']-other['h']/2;high=other['z']+other['h']/2
                blocked[i] |= (ray_z>=low)&(ray_z<=high)&(np.percentile(pts[:,2],95)>=ray_z-.15)
        return float(blocked.mean())
    return _cached(ctx,'occlusion',box,compute)


def rule_day(box, ctx):
    road=_road(box,ctx)
    if road is None:
        return []
    gap=abs(box['z']-box['h']/2-road['z'])
    return ['E2'] if gap > .30 + 2*road['sigma'] else []


def rule_size(box, ctx):
    pts=_cluster(box,ctx)
    if len(pts)<CFG['min_points']:
        return []
    uv=_local_xy(pts,box)
    span=np.diff(np.percentile(uv,[2,98],axis=0),axis=0)[0]
    dims=np.array([box['l'],box['w']])
    # Return support is a lower bound: span can prove undersizing, not
    # oversizing along an unobserved horizontal surface.
    if np.any(span-dims > np.maximum(.15,CFG['size_fraction']*dims)):
        return ['E3']
    road=_road(box,ctx)
    top=float(np.percentile(pts[:,2],98))
    roof=pts[pts[:,2]>top-.12]
    # Height needs a broad horizontal roof-like patch, not one high outlier.
    if len(roof)>=10:
        roof_span=np.ptp(_local_xy(roof,box),axis=0)
        roof_reliable=np.all(roof_span>=.3*dims)
        observed_height=top-road['z']
        uncertainty=.12+2*road['sigma']
        if roof_reliable and abs(box['h']-observed_height)>CFG['size_fraction']*max(observed_height,.3)+uncertainty:
            return ['E3']
    return []


def rule_center(box, ctx):
    if box['occluded'] or _occlusion(box,ctx)>=CFG['occ_fraction']:
        return []
    pts=_cluster(box,ctx)
    if len(pts)<CFG['min_points'] or np.ptp(pts[:,2])<.4:
        return []
    uv=_local_xy(pts,box);lo,hi=np.percentile(uv,[5,95],axis=0)
    dims=np.array([box['l'],box['w']]);span=hi-lo
    # Never use centroid. Require opposite boundary support, not merely
    # points on both sides of the (possibly wrong) annotation center.
    if np.any(span<.65*dims) or np.any(span>1.35*dims):
        return []
    for axis in (0,1):
        if np.count_nonzero(uv[:,axis]<lo[axis]+.12)<5 or np.count_nonzero(uv[:,axis]>hi[axis]-.12)<5:
            return []
    shift=(lo+hi)/2
    # Demand consistency between upper and lower object slices.
    middle=np.median(pts[:,2]);midpoints=[]
    for select in (pts[:,2]<=middle,pts[:,2]>middle):
        if select.sum()<12:
            return []
        qlo,qhi=np.percentile(uv[select],[5,95],axis=0)
        midpoints.append((qlo+qhi)/2)
    if np.any(abs(midpoints[0]-midpoints[1])>.20):
        return []
    return ['E7'] if np.any(abs(shift)>np.maximum(.30,CFG['center_fraction']*dims)) else []


def rule_yaw(box, ctx):
    if box['occluded'] or box['cls']=='Pedestrian' or box['l']/box['w']<1.5 or _occlusion(box,ctx)>=CFG['occ_fraction']:
        return []
    pts=_cluster(box,ctx,radial=True)
    if len(pts)<2*CFG['min_points']:
        return []
    fit=_axis_fit(pts)
    if fit is None or fit[1]<CFG['yaw_ratio']:
        return []
    axis=fit[0];minor=np.array([-axis[1],axis[0]])
    spans=[np.diff(np.percentile(pts[:,:2]@v,[5,95]))[0] for v in (axis,minor)]
    if spans[0]<.65*box['l'] or spans[1]<.25*box['w']:
        return []
    # Stability across independent samples and height layers, rather than
    # a high eigenvalue ratio alone. Ordering-independent fixed split.
    order=np.lexsort((pts[:,1],pts[:,0])); halves=[pts[order[::2]],pts[order[1::2]]]
    median=np.median(pts[:,2]);halves += [pts[pts[:,2]<=median],pts[pts[:,2]>median]]
    for q in halves:
        if len(q)<20:
            return []
        sub=_axis_fit(q)
        if sub is None or sub[1]<2 or _axis_angle(axis,sub[0])>CFG['yaw_stability']:
            return []
    heading=np.array([math.cos(box['yaw']),math.sin(box['yaw'])])
    return ['E1'] if _axis_angle(axis,heading)>30. else []


def rule_occluded(box,ctx):
    return ['E8'] if not box['occluded'] and _occlusion(box,ctx)>=CFG['occ_fraction'] else []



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
            if math.hypot(box["x"], box["y"]) <= 50:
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

