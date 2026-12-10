"""Verify QC handoff records cannot replace missing review or edit annotations."""

import csv
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import numpy as np

ROOT = Path(__file__).resolve().parents[1]


class QCHandoffTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="qc-handoff-")
        self.addCleanup(self.temp.cleanup)
        self.directory = Path(self.temp.name)
        self.output = self.directory / "gate"
        self.snapshot = self.directory / "r2_L3_T.csv"
        self.schedule = self.directory / "schedule.csv"
        self.guideline = self.directory / "guideline.md"
        self.schedule.write_text(
            "lat,frames,T,K1,K2\nL3,s03f05 s03f15 s03f25 s03f35 s03f45 s03f55,Trai,Hung,Huong\n",
            encoding="utf-8")
        self.guideline.write_text("# Synthetic guideline for tests only\n", encoding="utf-8")
        self.snapshot.write_text(
            "frame,id,class,x,y,z,l,w,h,yaw,occluded\n"
            "s03f05,1,Car,15,0,-0.95,4.4,1.8,1.5,0,0\n", encoding="utf-8")
        self.data = self.directory / "vf"
        lidar = self.data / "sequence_03/lidar"
        lidar.mkdir(parents=True)
        points = np.array([[15, 0, -.8, 0], [15.1, 0, -.8, 0],
                           [15.2, 0, -.8, 0], [15.3, 0, -.8, 0]], dtype="<f4")
        for index in range(6):
            points.tofile(lidar / f"{index:06}.bin")

    def run_gate(self, *extra, guideline=True):
        args = [sys.executable, "-X", "utf8", str(ROOT / "ket-qua/qc_handoff.py"),
                str(self.snapshot), "--round", "2", "--part", "L3", "--stage", "T",
                "--schedule", str(self.schedule), "--data-vf", str(self.data),
                "--out-dir", str(self.output)]
        if guideline:
            args += ["--guideline", str(self.guideline)]
        return subprocess.run(args + list(extra), capture_output=True, text=True,
                              encoding="utf-8", env=dict(os.environ, PYTHONUTF8="1"))

    def test_round2_requires_guideline_before_creating_records(self):
        result = self.run_gate(guideline=False)
        self.assertEqual(result.returncode, 2)
        self.assertFalse(self.output.exists())

    def test_schedule_prevents_wrong_reviewer(self):
        result = self.run_gate("--member", "Quang")
        self.assertEqual(result.returncode, 2)
        self.assertFalse(self.output.exists())

    def test_rejects_nonfinite_scope(self):
        result = self.run_gate("--max-distance", "nan")
        self.assertEqual(result.returncode, 2)
        self.assertFalse(self.output.exists())

    def test_flags_require_real_resolution_and_do_not_modify_snapshot(self):
        original = self.snapshot.read_bytes()
        result = self.run_gate()
        self.assertEqual(result.returncode, 3, result.stderr)
        report = self.output / "r2_L3_T_gate.json"
        data = json.loads(report.read_text(encoding="utf-8"))
        self.assertEqual((data["co_duy_nhat"], data["co_chua_xu_ly"]), (1, 1))
        self.assertEqual(data["trang_thai"], "pending_review")
        resolutions = self.output / "r2_L3_T_resolutions.csv"
        with resolutions.open(encoding="utf-8", newline="") as handle:
            reader = csv.DictReader(handle)
            fields, rows = reader.fieldnames, list(reader)
        def update(status, note):
            rows[0].update(trang_thai=status, ghi_chu=note)
            with resolutions.open("w", encoding="utf-8", newline="") as handle:
                writer = csv.DictWriter(handle, fields)
                writer.writeheader()
                writer.writerows(rows)
        update("da_sua", "Claimed fixed, but the same flag remains")
        self.assertEqual(self.run_gate().returncode, 3)
        update("giu", "")
        self.assertEqual(self.run_gate().returncode, 3)
        update("giu", "Synthetic real object has four returns; keep after inspection")
        result = self.run_gate()
        self.assertEqual(result.returncode, 0, result.stderr)
        data = json.loads(report.read_text(encoding="utf-8"))
        self.assertEqual(data["trang_thai"], "ready_to_handoff")
        self.assertEqual(data["snapshot_sha256"], hashlib.sha256(original).hexdigest())
        self.assertEqual(self.snapshot.read_bytes(), original)
        # A prior decision cannot silently clear a flag on another snapshot version.
        self.snapshot.write_bytes(original.replace(b",15,0,", b",15.01,0,"))
        result = self.run_gate()
        self.assertEqual(result.returncode, 3)
        data = json.loads(report.read_text(encoding="utf-8"))
        self.assertEqual(data["co_xu_ly_khac_phien_ban"], 1)


if __name__ == "__main__":
    unittest.main()
