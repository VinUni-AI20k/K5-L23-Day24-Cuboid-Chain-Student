"""Select local Data-VF frames and create Day 24 handoff schedules.

Each member receives six consecutive LiDAR frames from a distinct sequence.
The seeded selection is reproducible and writes the same schedule format as
scripts/session.py, including a round-2 schedule with K1 and K2 swapped.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import random
import re
import sys
from pathlib import Path


def discover_sequences(data_root: Path) -> list[tuple[int, str, list[Path]]]:
    """Return sequences with sorted LiDAR bins, indexed like Day 13 frame IDs."""
    found = []
    for sequence_dir in sorted(data_root.glob("sequence_*")):
        match = re.fullmatch(r"sequence_(\d+)", sequence_dir.name)
        lidar_dir = sequence_dir / "lidar"
        if not match or not lidar_dir.is_dir():
            continue
        bins = sorted(lidar_dir.glob("*.bin"), key=lambda path: path.name)
        if bins:
            found.append((int(match.group(1)), sequence_dir.name, bins))
    return found


def make_schedule(members: list[str], assignments: list[list[str]], round_number: int) -> list[list[str]]:
    rows = [["lat", "frames", "T", "K1", "K2"]]
    k1_step, k2_step = (1, 2) if round_number == 1 else (2, 1)
    for index, (author, frames) in enumerate(zip(members, assignments, strict=True)):
        rows.append([
            f"L{index + 1}",
            " ".join(frames),
            author,
            members[(index + k1_step) % len(members)],
            members[(index + k2_step) % len(members)],
        ])
    return rows


def write_csv(path: Path, rows: list[list[str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as stream:
        csv.writer(stream, lineterminator="\n").writerows(rows)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data_vf", nargs="?", type=Path, default=Path("Data-VF"),
                        help="Thư mục Data-VF (mặc định: ./Data-VF)")
    parser.add_argument("--members", nargs="+", default=["T1", "T2", "T3", "T4"],
                        help="3–5 bí danh theo thứ tự luân phiên (mặc định: T1 T2 T3 T4)")
    parser.add_argument("--seed", type=int, default=24, help="Seed chọn sequence và đoạn 6 frame (mặc định: 24)")
    parser.add_argument("--frames-out", type=Path, default=Path("local/frames.txt"),
                        help="Đường dẫn danh sách frame (mặc định: local/frames.txt)")
    parser.add_argument("--manifest-out", type=Path, default=Path("local/frame_manifest.csv"),
                        help="Bảng đối chiếu frame với file BIN (mặc định: local/frame_manifest.csv)")
    parser.add_argument("--out-dir", type=Path, default=Path("ket-qua"),
                        help="Thư mục xuất schedule và session (mặc định: ket-qua)")
    parser.add_argument("--force", action="store_true", help="Cho phép ghi đè các tệp đầu ra đã tồn tại")
    args = parser.parse_args()

    members = [member.strip() for member in args.members]
    if not 3 <= len(members) <= 5 or any(not member for member in members):
        parser.error("Cần 3–5 bí danh thành viên không rỗng")
    if len(set(members)) != len(members):
        parser.error("Bí danh thành viên phải khác nhau")

    data_root = args.data_vf.resolve()
    if not data_root.is_dir():
        parser.error(f"Không tìm thấy thư mục Data-VF: {data_root}")

    sequences = discover_sequences(data_root)
    if len(sequences) < len(members):
        parser.error(f"Cần ít nhất {len(members)} sequence có BIN; tìm thấy {len(sequences)}")

    output_paths = [
        args.frames_out,
        args.manifest_out,
        args.out_dir / "schedule.csv",
        args.out_dir / "schedule_r2.csv",
        args.out_dir / "session.md",
    ]
    existing = [path for path in output_paths if path.exists()]
    if existing and not args.force:
        parser.error("Tệp đầu ra đã tồn tại: " + ", ".join(map(str, existing)) + ". Dùng --force nếu muốn ghi đè.")

    eligible = [sequence for sequence in sequences if len(sequence[2]) >= 6]
    if len(eligible) < len(members):
        parser.error(f"Cần ít nhất {len(members)} sequence có từ 6 BIN; tìm thấy {len(eligible)}")

    rng = random.Random(args.seed)
    chosen = rng.sample(eligible, len(members))
    assignments: list[list[str]] = []
    manifest_rows = [["frame", "sequence", "sequence_index", "lidar_file"]]
    selected_ranges = []
    all_frames = []

    for task_index, (sequence_number, sequence_name, bins) in enumerate(chosen):
        start = rng.randrange(len(bins) - 5)
        window = bins[start:start + 6]
        # Day 24 maps sXXf00 to the first filename in sorted lidar/*.bin (zero-based).
        frame_ids = [f"s{sequence_number:02d}f{index:02d}" for index in range(start, start + 6)]
        assignments.append(frame_ids)
        all_frames.extend(frame_ids)
        selected_ranges.append((f"L{task_index + 1}", sequence_name, frame_ids[0], frame_ids[-1]))
        for frame_id, sequence_index, lidar_file in zip(frame_ids, range(start, start + 6), window, strict=True):
            manifest_rows.append([frame_id, sequence_name, str(sequence_index), lidar_file.relative_to(data_root).as_posix()])

    frame_text = "\n".join(all_frames) + "\n"
    digest = hashlib.sha256(frame_text.encode("utf-8")).hexdigest()
    manifest_path = args.manifest_out
    write_csv(manifest_path, manifest_rows)
    write_csv(args.out_dir / "schedule.csv", make_schedule(members, assignments, 1))
    write_csv(args.out_dir / "schedule_r2.csv", make_schedule(members, assignments, 2))
    args.frames_out.parent.mkdir(parents=True, exist_ok=True)
    args.frames_out.write_text(frame_text, encoding="utf-8", newline="")

    range_lines = "\n".join(f"- {lat}: {sequence}, {first}–{last}" for lat, sequence, first, last in selected_ranges)
    member_lines = ", ".join(members)
    session = (
        "# Phiên làm việc · Day 24\n\n"
        f"- Thành viên theo thứ tự luân phiên: {member_lines}\n"
        f"- Seed chọn frame: `{args.seed}`\n"
        f"- Nguồn: `{data_root.name}` (BIN đã sắp xếp theo tên trong từng sequence)\n"
        f"- SHA256 danh sách frame: `{digest}`\n\n"
        "## Các đoạn đã chọn\n\n"
        f"{range_lines}\n\n"
        "Đối chiếu `local/frame_manifest.csv` với task CVAT và xác nhận phân công trước khi bắt đầu gán nhãn.\n"
    )
    session_path = args.out_dir / "session.md"
    session_path.parent.mkdir(parents=True, exist_ok=True)
    session_path.write_text(session, encoding="utf-8", newline="")

    print(f"Selected {len(all_frames)} frames from {len(members)} sequences; seed={args.seed}.")
    print(f"SHA256 frame list: {digest}", file=sys.stderr)
    print(f"Frame list: {args.frames_out}")
    print(f"BIN manifest: {manifest_path}")
    print(f"Round 1 schedule: {args.out_dir / 'schedule.csv'}")
    print(f"Round 2 schedule: {args.out_dir / 'schedule_r2.csv'}")
    print(f"Session record: {session_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
