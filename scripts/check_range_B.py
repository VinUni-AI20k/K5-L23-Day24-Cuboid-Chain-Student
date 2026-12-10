"""Independent QC range gate for Day 24. Does not modify snapshots."""
import argparse
import csv
import math
from pathlib import Path

FIELDS = ['snapshot', 'frame', 'box_id', 'class', 'distance_m', 'limit_m', 'luat']


def scan(path, limit):
    flags = []
    total = 0
    with path.open(encoding='utf-8-sig', newline='') as f:
        reader = csv.DictReader(f)
        if not {'frame', 'id', 'class', 'x', 'y'} <= set(reader.fieldnames or []):
            raise ValueError(f'{path}: missing required snapshot columns')
        for row in reader:
            total += 1
            x, y = float(row['x']), float(row['y'])
            if not (math.isfinite(x) and math.isfinite(y)):
                raise ValueError(f'{path}:{reader.line_num}: invalid coordinates')
            distance = math.hypot(x, y)
            if distance > limit:
                flags.append([path.name, row['frame'], row['id'], row['class'],
                              f'{distance:.4f}', f'{limit:g}', 'R_RANGE'])
    return total, flags


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('snapshots', type=Path, nargs='+')
    parser.add_argument('--limit', type=float, choices=(30.0, 50.0), default=50.0)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    assert math.hypot(30, 40) == 50
    assert math.hypot(30, 40.1) > 50
    all_flags = []
    try:
        for path in args.snapshots:
            total, flags = scan(path, args.limit)
            print(f'{path.name}: total={total}, R_RANGE={len(flags)}, limit={args.limit:g} m')
            all_flags.extend(flags)
        if args.out.resolve() in {p.resolve() for p in args.snapshots}:
            raise ValueError('Output must not overwrite input snapshot')
        args.out.parent.mkdir(parents=True, exist_ok=True)
        with args.out.open('w', encoding='utf-8-sig', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(FIELDS)
            writer.writerows(all_flags)
    except (OSError, ValueError) as exc:
        parser.exit(2, f'{exc}\n')
    print(f'Total flags: {len(all_flags)}. Output: {args.out}')


if __name__ == '__main__':
    main()
