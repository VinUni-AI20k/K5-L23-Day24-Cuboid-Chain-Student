"""Run and account for QC flags before a real CVAT handoff; never edit labels.

Use only the guideline approved by the group/Coach. A ready gate means flags
have been accounted for, not that annotation correctness or Release is proved.
"""

import argparse
import csv
import hashlib
import importlib.util
import json
import math
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FLAG_FIELDS = ["frame", "box_id", "ma_loi", "luat"]
RESOLUTION_FIELDS = FLAG_FIELDS + ["qc_run_sha256", "trang_thai", "ghi_chu"]


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_rows(path, required):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle, strict=True)
        if not set(required) <= set(reader.fieldnames or []):
            raise ValueError(f"{path}: thiếu cột {required}")
        rows = list(reader)
        if any(None in row or None in row.values() for row in rows):
            raise ValueError(f"{path}: số cột không khớp")
        return rows


def write_rows(path, fields, rows):
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def load_checks(profile):
    old = os.environ.get("QC_PROFILE")
    os.environ["QC_PROFILE"] = profile
    try:
        spec = importlib.util.spec_from_file_location("handoff_checks", ROOT / "ket-qua/checks.py")
        checks = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(checks)
    finally:
        if old is None:
            os.environ.pop("QC_PROFILE", None)
        else:
            os.environ["QC_PROFILE"] = old
    return checks


def run(args):
    if not math.isfinite(args.max_distance) or not 0 < args.max_distance <= 50:
        raise ValueError("--max-distance phải lớn hơn 0 và không quá 50 m")
    if args.round == 2 and args.guideline is None:
        raise ValueError("Vòng 2 cần --guideline trỏ đến bản quy tắc nhóm đã chốt sử dụng; có thể giữ nguyên v0")
    guideline = args.guideline or ROOT / "ket-qua/guideline_v0.md"
    if not guideline.is_file() or not guideline.read_text(encoding="utf-8-sig").strip():
        raise ValueError(f"Chưa có guideline dùng cho lượt này: {guideline}")
    schedule = args.schedule or ROOT / ("ket-qua/schedule.csv" if args.round == 1
                                       else "ket-qua/schedule_r2.csv")
    rows = read_rows(schedule, ["lat", "frames", "T", "K1", "K2"])
    assigned = [row for row in rows if row["lat"] == args.part]
    if len(assigned) != 1:
        raise ValueError("Lịch cần đúng một dòng của phần việc đang kiểm")
    assigned = assigned[0]
    if assigned[args.stage] != args.member:
        raise ValueError(f"Lượt {args.stage} {args.part} thuộc {assigned[args.stage]}, không phải {args.member}")
    expected = f"r{args.round}_{args.part}_{args.stage}"
    if args.snapshot.name != expected + ".csv":
        raise ValueError(f"Snapshot phải có tên {expected}.csv")
    raw_rows = read_rows(args.snapshot, ["frame", "id", "class", "x", "y", "z", "l", "w", "h", "yaw", "occluded"])
    if any(row["frame"] not in assigned["frames"].split() for row in raw_rows):
        raise ValueError("Snapshot có frame ngoài lịch của phần việc")
    checks = load_checks(args.profile)
    boxes = checks.load_snapshot(args.snapshot)
    rules = [("R_" + name[5:].upper(), value) for name, value in vars(checks).items()
             if name.startswith("rule_") and callable(value)]
    raised = set()
    count = 0
    point_hashes = {}
    for frame, frame_boxes in boxes.items():
        # The selected range is recorded explicitly; this does not change guideline thresholds.
        frame_boxes = [b for b in frame_boxes if math.hypot(b["x"], b["y"]) <= args.max_distance]
        if not frame_boxes:
            continue
        points = checks.load_points(args.data_vf, frame)
        point_hashes[frame] = hashlib.sha256(points.tobytes()).hexdigest()
        ctx = checks.Context(points, frame_boxes)
        count += len(frame_boxes)
        for box in frame_boxes:
            for label, rule in rules:
                raised.update((frame, box["id"], code, label) for code in rule(box, ctx))
    identity = {"snapshot_sha256": digest(args.snapshot), "guideline_sha256": digest(guideline),
                "schedule_sha256": digest(schedule), "checks_sha256": digest(ROOT / "ket-qua/checks.py"),
                "points_sha256": point_hashes, "profile": args.profile,
                "max_distance_m": args.max_distance, "round": args.round,
                "lat": args.part, "stage": args.stage, "member": args.member}
    run_hash = hashlib.sha256(json.dumps(identity, sort_keys=True).encode("utf-8")).hexdigest()
    args.out_dir.mkdir(parents=True, exist_ok=True)
    flags_path = args.out_dir / (expected + "_flags.csv")
    resolutions_path = args.resolutions or args.out_dir / (expected + "_resolutions.csv")
    decisions = {}
    if resolutions_path.exists():
        for row in read_rows(resolutions_path, RESOLUTION_FIELDS):
            key = tuple(row[k] for k in FLAG_FIELDS)
            if key in decisions:
                raise ValueError("Bảng xử lý cờ có khóa trùng")
            if row["trang_thai"] not in {"cho_kiem", "giu", "da_sua"}:
                raise ValueError("trang_thai xử lý cờ phải là cho_kiem, giu hoặc da_sua")
            decisions[key] = row
    unresolved = []
    for key in sorted(raised):
        if key not in decisions:
            decisions[key] = dict(zip(FLAG_FIELDS, key), qc_run_sha256=run_hash,
                                  trang_thai="cho_kiem", ghi_chu="")
        row = decisions[key]
        # A flag that is still raised cannot be cleared just by marking it fixed.
        if (row["qc_run_sha256"] != run_hash or row["trang_thai"] != "giu"
                or not row["ghi_chu"].strip()):
            unresolved.append(dict(zip(FLAG_FIELDS, key)))
    flag_rows = [dict(zip(FLAG_FIELDS, key)) for key in sorted(raised)]
    write_rows(flags_path, FLAG_FIELDS, flag_rows)
    write_rows(resolutions_path, RESOLUTION_FIELDS, [decisions[key] for key in sorted(decisions)])
    result = {
        "round": args.round, "lat": args.part, "stage": args.stage, "member": args.member,
        "qc_run_sha256": run_hash, "points_sha256": point_hashes,
        "snapshot": args.snapshot.name, "snapshot_sha256": digest(args.snapshot),
        "guideline_sha256": digest(guideline), "schedule_sha256": digest(schedule),
        "checks_sha256": digest(ROOT / "ket-qua/checks.py"),
        "profile": args.profile, "max_distance_m": args.max_distance,
        "cuboid_da_chay": count, "co_theo_luat": len(raised),
        "co_duy_nhat": len({key[:3] for key in raised}),
        "co_giu_co_ly_do": len(raised) - len(unresolved), "co_chua_xu_ly": len(unresolved),
        "co_xu_ly_khac_phien_ban": sum(decisions[key]["qc_run_sha256"] != run_hash for key in raised),
        "trang_thai": "pending_review" if unresolved else "ready_to_handoff",
        "unresolved": unresolved,
        "ghi_chu": "Chỉ chạy QC và ghi cách xử lý cờ. Không sửa nhãn, tạo audit lỗi, xác nhận Gold hoặc quyết định Release.",
    }
    report_path = args.out_dir / (expected + "_gate.json")
    report_path.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False))
    return 3 if unresolved else 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("--round", type=int, choices=(1, 2), default=2)
    parser.add_argument("--part", choices=[f"L{i}" for i in range(1, 6)], required=True)
    parser.add_argument("--stage", choices=("T", "K1", "K2"), required=True)
    parser.add_argument("--member", default="Trai")
    parser.add_argument("--schedule", type=Path)
    parser.add_argument("--guideline", type=Path)
    parser.add_argument("--data-vf", type=Path, required=True)
    parser.add_argument("--profile", choices=("conservative", "balanced", "sensitive", "wide_road"), default="conservative")
    parser.add_argument("--max-distance", type=float, default=50)
    parser.add_argument("--out-dir", type=Path, default=ROOT / "local/qc_handoff")
    parser.add_argument("--resolutions", type=Path)
    args = parser.parse_args()
    try:
        return run(args)
    except (OSError, ValueError, KeyError, csv.Error) as exc:
        parser.exit(2, f"{exc}\n")


if __name__ == "__main__":
    raise SystemExit(main())
