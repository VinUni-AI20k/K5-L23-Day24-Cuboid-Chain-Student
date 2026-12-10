"""Reproduce two E3 review examples locally; does not decide FP or edit labels.

The examples deliberately select known review cases. Selection is not used by
the production QC rules. Camera images, point clouds and renders stay local.
"""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
EXAMPLES = (
    ("r1_L1_K1.csv", "s01f15", "4673", "cam09"),
    ("r1_L3_K1.csv", "s03f35", "5056", "cam08"),
)


def project(points, calibration):
    """LiDAR -> camera, Brown distortion, then the supplied intrinsics."""
    transform = np.linalg.inv(np.asarray(calibration["cam_to_velo"]))
    camera = np.column_stack((points, np.ones(len(points)))) @ transform.T
    depth = camera[:, 2]
    valid = np.isfinite(camera).all(axis=1) & (depth > 0.3)
    xy = np.full((len(points), 2), np.nan)
    x, y = (camera[valid, :2] / depth[valid, None]).T
    k1, k2, p1, p2, k3 = calibration["distortion"]
    r2 = x*x + y*y
    radial = 1 + k1*r2 + k2*r2*r2 + k3*r2*r2*r2
    distorted = np.column_stack((
        x*radial + 2*p1*x*y + p2*(r2 + 2*x*x),
        y*radial + p1*(r2 + 2*y*y) + 2*p2*x*y,
        np.ones(len(x)),
    ))
    xy[valid] = (distorted @ np.asarray(calibration["cam_intrinsic"]).T)[:, :2]
    return xy, valid


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-vf", type=Path, required=True)
    parser.add_argument("--snapshots", type=Path, default=ROOT/"ket-qua/snapshots")
    parser.add_argument("--out", type=Path, default=ROOT/"local/fp_examples")
    args = parser.parse_args()
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        import matplotlib.image as mpimg

        # Pin the same profile as the evaluated seven-rule bundle.
        import os
        os.environ["QC_PROFILE"] = "conservative"
        spec = importlib.util.spec_from_file_location("reviewed_checks", ROOT/"ket-qua/checks.py")
        checks = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(checks)
        args.out.mkdir(parents=True, exist_ok=True)
        records = []
        for snapshot, frame, ident, camera_name in EXAMPLES:
            snapshot_path = args.snapshots/snapshot
            boxes = checks.load_snapshot(snapshot_path)
            target = next((b for b in boxes.get(frame, []) if b["id"] == ident), None)
            if target is None:
                raise ValueError(f"Missing exact review target: {snapshot} {frame} #{ident}")
            points = checks.load_points(args.data_vf, frame)
            context = checks.Context(points, boxes[frame])
            cluster = checks._cluster(target, context)
            if not checks.rule_size(target, context):
                raise ValueError(f"E3 is not raised on supplied input: {snapshot} {frame} #{ident}")
            local_xy = checks._local_xy(cluster, target)
            outside = ((abs(local_xy[:, 0]) > target["l"]/2)
                       | (abs(local_xy[:, 1]) > target["w"]/2))
            span = np.diff(np.percentile(local_xy, [2, 98], axis=0), axis=0)[0]
            sequence = args.data_vf/f"sequence_{frame[1:3]}"
            lidar = sorted((sequence/"lidar").glob("*.bin"))[int(frame[4:])]
            calibration_path = sequence/"calib.json"
            calibration = json.loads(calibration_path.read_text(encoding="utf-8"))["calib"][camera_name]
            images = list((sequence/"cameras"/camera_name).glob("*.jpg"))
            if not images:
                raise ValueError(f"No camera images in {sequence}/cameras/{camera_name}")
            camera_path = min(images, key=lambda p: abs(int(p.stem)-int(lidar.stem)))
            sync_error = abs(int(camera_path.stem)-int(lidar.stem))
            if sync_error > 100:
                raise ValueError(f"Camera/LiDAR mismatch: {sync_error} ms")
            image = mpimg.imread(camera_path)
            center, valid_center = project(np.array([[target[k] for k in ("x", "y", "z")]]), calibration)
            if not valid_center[0]:
                raise ValueError("Target is behind the selected camera")
            u, v = center[0]
            fig, axes = plt.subplots(1, 3, figsize=(16, 6))
            for axis in axes[:2]:
                axis.imshow(image)
                axis.set_xlim(max(0, u-140), min(image.shape[1], u+140))
                axis.set_ylim(min(image.shape[0], v+180), max(0, v-180))
                axis.axis("off")
            axes[0].set_title("Synchronized camera")
            pixels, valid = project(cluster, calibration)
            for selected, color, label in ((~outside, "lime", "cluster inside box"),
                                            (outside, "magenta", "cluster outside box")):
                selected = selected & valid
                axes[1].scatter(pixels[selected, 0], pixels[selected, 1], c=color, s=8, label=label)
            axes[1].legend(fontsize=8)
            axes[1].set_title("Projected cluster (not a semantic mask)")
            axes[2].scatter(local_xy[:, 0], local_xy[:, 1], s=7,
                            c=np.where(outside, "magenta", "green"))
            length, width = target["l"]/2, target["w"]/2
            axes[2].plot([-length, length, length, -length, -length],
                         [-width, -width, width, width, -width], c="red")
            axes[2].set_aspect("equal")
            axes[2].set_title("Cluster in box axes; annotation in red")
            fig.suptitle(f"{frame} #{ident}: R_SIZE/E3; annotation L/W={target['l']:.3f}/{target['w']:.3f}; "
                         f"cluster span={span[0]:.3f}/{span[1]:.3f}")
            fig.tight_layout()
            rendered = args.out/f"{frame}_{ident}_E3_cluster_detail.png"
            fig.savefig(rendered, dpi=125)
            plt.close(fig)
            records.append({
                "snapshot": snapshot, "frame": frame, "box_id": ident,
                "snapshot_sha256": digest(snapshot_path),
                "annotation_lwh": [target[k] for k in ("l", "w", "h")],
                "cluster_points": len(cluster), "cluster_points_outside_horizontal_box": int(outside.sum()),
                "cluster_span_2_98": span.tolist(),
                "camera": camera_path.relative_to(args.data_vf).as_posix(),
                "camera_sha256": digest(camera_path), "sync_error_ms": sync_error,
                "lidar": lidar.relative_to(args.data_vf).as_posix(), "lidar_sha256": digest(lidar),
                "calibration_sha256": digest(calibration_path), "render": rendered.name,
                "note": "Diagnostics only. FP is a documented visual review conclusion, not inferred by this script.",
            })
        report = {"profile": "conservative", "checks_runtime_sha256": digest(ROOT/"ket-qua/checks.py"),
                  "examples": records}
        (args.out/"diagnostics.json").write_text(json.dumps(report, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
        print(f"Reproduced {len(records)} review examples -> {args.out}")
    except (OSError, ValueError, KeyError, IndexError, ImportError) as error:
        parser.exit(2, f"{error}\n")


if __name__ == "__main__":
    main()
