"""Render a top view (BEV) and a side view for each flagged cuboid, so a reviewer can confirm
or reject a flag without reopening CVAT. Needs matplotlib (pip install matplotlib).

Input flags: the CSV printed by checks.py (frame,box_id,ma_loi,luat) or the --flags-out CSV of
script_eval.py (adds snapshot and khop_audit; pass the matching snapshot with --snapshot).
Images stay in your local result folder; VF data must not leave the class.
"""

import argparse
import csv
import importlib.util
import math
from pathlib import Path
import sys


def load_checks(path):
    spec = importlib.util.spec_from_file_location("checks_for_viz", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def corners(box):
    c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
    pts = [(box["l"] / 2, box["w"] / 2), (box["l"] / 2, -box["w"] / 2),
           (-box["l"] / 2, -box["w"] / 2), (-box["l"] / 2, box["w"] / 2)]
    return [(box["x"] + c * u - s * v, box["y"] + s * u + c * v) for u, v in pts]


def draw(plt, box, points, ctx, title, out):
    fig, (top, side) = plt.subplots(1, 2, figsize=(10, 4.6))
    near = points[(abs(points[:, 0] - box["x"]) < 8) & (abs(points[:, 1] - box["y"]) < 8)]
    top.scatter(near[:, 0], near[:, 1], s=1, c=near[:, 2], cmap="viridis")
    xs, ys = zip(*corners(box), corners(box)[0])
    top.plot(xs, ys, "r-", lw=1.5)
    # Heading arrow: +x of the box (front), so a flipped yaw is visible at a glance.
    top.arrow(box["x"], box["y"], math.cos(box["yaw"]) * box["l"] / 2, math.sin(box["yaw"]) * box["l"] / 2,
              color="r", width=0.05, length_includes_head=True)
    for other in ctx.neighbors(box, 8):
        ox, oy = zip(*corners(other), corners(other)[0])
        top.plot(ox, oy, color="0.5", lw=0.8)
    top.set_aspect("equal")
    top.set_title("BEV (x phải, y lên)")
    # Side view along the box length: u = distance along heading, z = height.
    u, v = ctx.footprint(box)
    sel = (u <= box["l"] / 2 + 3) & (v <= box["w"] / 2 + 0.5)
    signed = (math.cos(box["yaw"]) * (points[:, 0] - box["x"]) + math.sin(box["yaw"]) * (points[:, 1] - box["y"]))
    side.scatter(signed[sel], points[sel, 2], s=1, c="k")
    bottom, top_z = box["z"] - box["h"] / 2, box["z"] + box["h"] / 2
    side.plot([-box["l"] / 2, box["l"] / 2, box["l"] / 2, -box["l"] / 2, -box["l"] / 2],
              [bottom, bottom, top_z, top_z, bottom], "r-")
    ground = ctx.ground_z(box)
    if ground is not None:
        side.axhline(ground, color="b", ls="--", lw=0.8, label=f"mặt đất ≈ {ground:.2f} m")
        side.legend(loc="upper right", fontsize=8)
    side.set_aspect("equal")
    side.set_title(f"Nhìn ngang dọc thân hộp · {len(ctx.points_in_box(box))} điểm trong hộp")
    fig.suptitle(title)
    fig.tight_layout()
    fig.savefig(out, dpi=110)
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("flags", type=Path)
    parser.add_argument("--snapshot", type=Path, required=True)
    parser.add_argument("--data-vf", type=Path, required=True)
    parser.add_argument("--checks", type=Path, default=Path(__file__).with_name("checks_starter.py"))
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--limit", type=int, default=60)
    args = parser.parse_args()
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        parser.exit(2, "Cần matplotlib: pip install matplotlib\n")
    checks = load_checks(args.checks)
    try:
        boxes = checks.load_snapshot(args.snapshot)
        with args.flags.open(newline="", encoding="utf-8-sig") as handle:
            rows = [r for r in csv.DictReader(handle)
                    if r.get("snapshot", args.snapshot.name) == args.snapshot.name]
    except (OSError, ValueError) as exc:
        parser.exit(2, f"{exc}\n")
    args.out.mkdir(parents=True, exist_ok=True)
    grouped = {}
    for r in rows:
        grouped.setdefault((r["frame"], r["box_id"]), []).append(f"{r['ma_loi']}/{r['luat']}"
                                                                 + ("" if r.get("khop_audit", "1") == "1" else " (không có trong audit)"))
    points_cache, done = {}, 0
    for (frame, ident), labels in sorted(grouped.items())[:args.limit]:
        box = next((b for b in boxes.get(frame, []) if b["id"] == ident), None)
        if box is None:
            print(f"Bỏ qua {frame}/{ident}: không có trong snapshot (hoặc ngoài 50 m)")
            continue
        points = points_cache.setdefault(frame, checks.load_points(args.data_vf, frame))
        ctx = checks.Context(points, boxes[frame])
        title = (f"{frame} · id {ident} · {box['cls']} · yaw {math.degrees(box['yaw']):.0f}° · "
                 f"l×w×h {box['l']:.2f}×{box['w']:.2f}×{box['h']:.2f} · {', '.join(labels)}")
        draw(plt, box, points, ctx, title, args.out / f"{frame}_{ident}.png")
        done += 1
    print(f"{done} hình -> {args.out}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    main()
