import csv
import importlib.util
from pathlib import Path
import io
import unittest
from unittest.mock import patch


spec = importlib.util.spec_from_file_location('lam_lai_vong_t', Path(__file__).resolve().parents[1] / 'scripts/lam_lai_vong_t.py')
repair = importlib.util.module_from_spec(spec)
spec.loader.exec_module(repair)


class RepairSnapshotTests(unittest.TestCase):
    def test_all_parts_have_six_frames_and_valid_current_snapshots(self):
        for number in range(1, 6):
            part = f'L{number}'
            frames = repair.assigned(part)
            self.assertEqual(len(set(frames)), 6)
            path = repair.ROOT / 'ket-qua/snapshots' / f'r2_{part}_K2.csv'
            self.assertTrue(repair.read_boxes(path, frames))

    def test_snapshot_rejects_other_frames_and_duplicate_ids(self):
        path = Path('boxes.csv')
        row = dict(zip(repair.FIELDS, ['s01f01', '1', 'Car', '0', '0', '0', '4', '2', '1', '0', '1']))
        stream = io.StringIO(newline='')
        writer = csv.DictWriter(stream, fieldnames=repair.FIELDS)
        writer.writeheader()
        writer.writerow(row)
        writer.writerow(row)
        content = stream.getvalue()
        with patch.object(Path, 'open', side_effect=lambda *a, **k: io.StringIO(content)):
            with self.assertRaises(ValueError):
                repair.read_boxes(path, ['s01f02'])
            with self.assertRaises(ValueError):
                repair.read_boxes(path, ['s01f01'])

    def test_existing_output_requires_explicit_replace(self):
        # CVAT metadata is checked before the destination is considered.
        class Client:
            def __enter__(self): return self
            def __exit__(self, *args): pass
            @property
            def tasks(self): return self
            def retrieve(self, _): return self
            def get_meta(self):
                from types import SimpleNamespace
                return SimpleNamespace(frames=[SimpleNamespace(name=f + '.pcd') for f in repair.assigned('L2')])

        from types import SimpleNamespace
        args = SimpleNamespace(part='L2', task=1, host='http://localhost:8080', user='test', replace=False)
        with patch('cvat_sdk.make_client', return_value=Client()), patch.object(repair, 'password', return_value='test'):
            with self.assertRaisesRegex(ValueError, 'đã tồn tại'):
                repair.export(args)


if __name__ == '__main__':
    unittest.main()
