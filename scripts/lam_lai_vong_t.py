#!/usr/bin/env python3
"""Tạo task sửa lại từ snapshot cuối và xuất snapshot T Day 24."""
import argparse
import csv
import getpass
import math
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime

ROOT = Path(__file__).resolve().parents[1]
FIELDS = 'frame,id,class,x,y,z,l,w,h,yaw,occluded'.split(',')
CLASSES = {'Car', 'Truck', 'Bus', 'Cyclist', 'Pedestrian'}


def assigned(part):
    with (ROOT / 'ket-qua/schedule.csv').open(encoding='utf-8-sig', newline='') as f:
        matches = [r for r in csv.DictReader(f) if r['lat'] == part]
    if len(matches) != 1:
        raise ValueError(f'Lịch phải có đúng một dòng {part}')
    frames = matches[0]['frames'].split()
    if len(frames) != 6 or len(set(frames)) != 6 or any(not re.fullmatch(r's\d{2}f\d{2}', x) for x in frames):
        raise ValueError(f'{part}: cần đúng 6 mã frame khác nhau')
    return frames


def read_boxes(path, frames):
    with path.open(encoding='utf-8-sig', newline='') as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames or not set(FIELDS).issubset(reader.fieldnames):
            raise ValueError(f'{path}: thiếu cột snapshot')
        rows = list(reader)
    seen = set()
    for row in rows:
        key = (row['frame'], row['id'])
        nums = [float(row[k]) for k in ('x', 'y', 'z', 'l', 'w', 'h', 'yaw')]
        if (row['frame'] not in frames or row['class'] not in CLASSES or not row['id']
                or key in seen or row['occluded'] not in ('0', '1')
                or not all(map(math.isfinite, nums)) or min(nums[3:6]) <= 0):
            raise ValueError(f'{path}: dòng cuboid không hợp lệ: {key}')
        seen.add(key)
    return rows


def password():
    return os.environ.get('CVAT_PASSWORD') or getpass.getpass('Mật khẩu CVAT: ')


def create(args):
    from cvat_sdk import make_client, models
    from cvat_sdk.core.proxies.tasks import ResourceType

    frames = assigned(args.part)
    source = args.source or ROOT / 'ket-qua/snapshots' / f'r2_{args.part}_K2.csv'
    rows = read_boxes(source, frames)
    day14 = args.day14.resolve()
    if not (day14 / 'scripts/vf_cvat.py').is_file() or not (day14 / 'scripts/vf_d14.py').is_file():
        raise ValueError('--day14 phải trỏ đến repo Day 14 có scripts/vf_cvat.py và vf_d14.py')
    sys.path.insert(0, str(day14))
    from scripts.vf_cvat import build_bundle
    from scripts.vf_d14 import frame_rows
    from scripts.vf_common import LABEL_COLORS

    frame_data = frame_rows(args.data.resolve(), frames)
    missing = [r['name'] for r in frame_data if not r['cameras']]
    if missing:
        raise ValueError('Thiếu ảnh camera cho frame: ' + ', '.join(missing))
    task_name = f'DAY24-T12-{args.part}-LAM-LAI-T'
    with make_client(args.host, credentials=(args.user, password())) as client:
        existing = [t for t in client.tasks.list() if t.name == task_name]
        if existing:
            ids = ', '.join(str(t.id) for t in existing)
            raise ValueError(f'Task {task_name} đã tồn tại (ID {ids}); mở kiểm tra, không tạo trùng hoặc xóa.')
        # Temp files stay under the ignored local directory, not in the submitted repo.
        local = ROOT / 'local'
        local.mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(prefix='day24-', dir=local) as tmp:
            bundle = build_bundle(frame_data, Path(tmp) / 'frames.zip')
            spec = {'name': task_name, 'segment_size': len(frames),
                    'labels': [{'name': name, 'type': 'cuboid', 'color': LABEL_COLORS[name]}
                               for name in sorted(CLASSES)]}
            task = client.tasks.create_from_data(spec=spec, resource_type=ResourceType.LOCAL,
                                                 resources=[str(bundle)], data_params={'image_quality': 70,
                                                 'sorting_method': 'lexicographical'})
        print(f'Task đã tạo: {args.host.rstrip("/")}/tasks/{task.id}', flush=True)
        meta = task.get_meta()
        names = [Path(f.name).stem.removesuffix('_pcd') for f in meta.frames]
        if len(names) != 6 or set(names) != set(frames):
            raise ValueError(f'Task {task.id} có danh sách frame không khớp; kiểm tra trên CVAT trước khi tiếp tục.')
        indices = {name: i for i, name in enumerate(names)}
        labels = {label.name: label.id for label in task.get_labels()}
        shapes = []
        for row in rows:
            points = [float(row[k]) for k in ('x', 'y', 'z')] + [0., 0., float(row['yaw'])]
            points += [float(row[k]) for k in ('l', 'w', 'h')] + [0.] * 7
            shapes.append(models.LabeledShapeRequest(type='cuboid', frame=indices[row['frame']],
                          label_id=labels[row['class']], points=points, occluded=row['occluded'] == '1'))
        if shapes:
            task.update_annotations(models.PatchedLabeledDataRequest(shapes=shapes))
        print(f'Đã nạp {len(shapes)} cuboid từ {source}. CVAT cấp ID mới; audit cũ không còn khớp ID.')


def export(args):
    from cvat_sdk import make_client
    frames = assigned(args.part)
    secret = password()
    with make_client(args.host, credentials=(args.user, secret)) as client:
        task = client.tasks.retrieve(args.task)
        names = [Path(f.name).stem.removesuffix('_pcd') for f in task.get_meta().frames]
        if len(names) != 6 or set(names) != set(frames):
            raise ValueError('Task không đúng 6 frame của phần ' + args.part)
    out = ROOT / 'ket-qua/snapshots' / f'r1_{args.part}_T.csv'
    out.parent.mkdir(parents=True, exist_ok=True)
    if out.exists() and not args.replace:
        raise ValueError(f'{out} đã tồn tại. Dùng --replace để lưu bản cũ và ghi lại.')
    local = ROOT / 'local'
    local.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='day24-export-', dir=local) as tmp:
        temp = Path(tmp) / 'snapshot.csv'
        env = os.environ.copy()
        env['CVAT_PASSWORD'] = secret
        cmd = [sys.executable, '-X', 'utf8', str(ROOT / 'scripts/export_snapshot.py'), '--host', args.host,
               '--user', args.user, '--task', str(args.task), '--out', str(temp)]
        subprocess.run(cmd, check=True, env=env)
        read_boxes(temp, frames)
        if out.exists():
            backup_dir = local / 'snapshot-backups' / datetime.now().strftime('%Y%m%d-%H%M%S-%f')
            backup_dir.mkdir(parents=True)
            shutil.copy2(out, backup_dir / out.name)
            print(f'Bản cũ: {backup_dir / out.name}')
        shutil.copyfile(temp, out)
    print(f'Đã xuất {out}. Cần làm lại K1/K2 và cập nhật audit, QC, báo cáo liên quan.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    for name in ('tao', 'xuat'):
        p = sub.add_parser(name)
        p.add_argument('--part', choices=[f'L{i}' for i in range(1, 6)], required=True)
        p.add_argument('--host', default='http://localhost:8080')
        p.add_argument('--user', required=True)
        if name == 'tao':
            p.add_argument('--data', type=Path, required=True)
            p.add_argument('--day14', type=Path, required=True)
            p.add_argument('--source', type=Path, help='Snapshot nguồn; mặc định r2_Ln_K2.csv')
            p.set_defaults(func=create)
        else:
            p.add_argument('--task', type=int, required=True)
            p.add_argument('--replace', action='store_true')
            p.set_defaults(func=export)
    args = parser.parse_args()
    try:
        args.func(args)
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError) as exc:
        parser.exit(2, f'Lỗi: {exc}\n')


if __name__ == '__main__':
    main()
