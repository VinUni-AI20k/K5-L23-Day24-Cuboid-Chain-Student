"""Selftest on a synthetic point cloud: no VF data needed. Run: python -m unittest discover tests"""

import csv
import json
import math
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
FIELDS = "frame,id,class,x,y,z,l,w,h,yaw,occluded".split(",")


def scene():
    """Flat ground at z=-1.7 plus three solid cars."""
    rng = np.random.default_rng(0)
    ground = np.c_[rng.uniform(-30, 30, (40000, 2)), np.full(40000, -1.7)]
    cars = []
    for cx in (10.0, 20.0, -12.0):
        cars.append(np.c_[rng.uniform(cx - 2.2, cx + 2.2, 800), rng.uniform(-0.9, 0.9, 800),
                          rng.uniform(-1.7, -0.2, 800)])
    pts = np.vstack([ground, *cars])
    return np.c_[pts, np.zeros(len(pts))].astype("<f4")


def car(i, x, z=-0.95, l=4.4, yaw=0.0):
    return {"frame": "s01f00", "id": str(i), "class": "Car", "x": x, "y": 0, "z": z,
            "l": l, "w": 1.8, "h": 1.5, "yaw": yaw, "occluded": 0}


def write(path, rows):
    with path.open("w", newline="") as h:
        w = csv.DictWriter(h, FIELDS)
        w.writeheader()
        w.writerows(rows)


def run(*args):
    return subprocess.run([sys.executable, *map(str, args)], capture_output=True, text=True, check=True)


class ToolTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        temp = tempfile.TemporaryDirectory(prefix="day24-tools-")
        cls.addClassCleanup(temp.cleanup)
        cls.tmp = Path(temp.name)
        lidar = cls.tmp / "vf" / "sequence_01" / "lidar"
        lidar.mkdir(parents=True)
        scene().tofile(lidar / "000000.bin")
        snaps = cls.tmp / "snap"
        snaps.mkdir()
        # T: box 1 floats 0.6 m, box 2 shrunk 30%, box 3 correct. K1 fixed box 1 only.
        write(snaps / "r1_L1_T.csv", [car(1, 10, z=-0.35), car(2, 20, l=3.0), car(3, -12)])
        write(snaps / "r1_L1_K1.csv", [car(1, 10), car(2, 20, l=3.0), car(3, -12)])
        write(snaps / "r1_L1_K2.csv", [car(1, 10), car(2, 20), car(3, -12)])
        cls.audit = cls.tmp / "audit.csv"
        head = (ROOT / "templates/audit_log_r1.csv").read_text().strip().split(",")
        with cls.audit.open("w", newline="") as h:
            w = csv.DictWriter(h, head)
            w.writeheader()
            base = dict(round="1", lat="L1", frame="s01f00", **{"class": "Car"}, tac_gia="A",
                        muc="chinh", da_sua="co", nguon_loi="T", ghi_chu="")
            w.writerow(dict(base, box_id="1", nguoi_kiem="B", luot="2", ma_loi="E2"))
            w.writerow(dict(base, box_id="2", nguoi_kiem="C", luot="3", ma_loi="E3"))
            w.writerow(dict(base, box_id="", nguoi_kiem="C", luot="3", ma_loi="E5"))
        cls.snaps = snaps

    def test_starter_rules(self):
        out = run(SCRIPTS / "checks_starter.py", self.snaps / "r1_L1_T.csv", "--data-vf", self.tmp / "vf").stdout
        self.assertIn("s01f00,1,E2,R_DAY", out)
        self.assertIn("s01f00,2,E3,R_SIZE", out)
        self.assertNotIn(",3,", out)

    def test_eval_uses_prefix_snapshots(self):
        out = run(SCRIPTS / "script_eval.py", SCRIPTS / "checks_starter.py", self.audit,
                  "--snapshots", self.snaps, "--data-vf", self.tmp / "vf", "--round", "1",
                  "--flags-out", self.tmp / "flags.csv").stdout
        res = json.loads(out)
        self.assertEqual(res["recall"], 1.0)
        self.assertEqual(res["audit_ngoai_mau"], {"E5": 1})
        self.assertEqual(sorted(res["snapshot_da_chay"]), ["r1_L1_K1.csv", "r1_L1_T.csv"])

    def test_eval_counts_flags_on_snapshots_without_audit(self):
        audit = self.tmp / "one-row.csv"
        audit.write_text(
            "round,lat,frame,box_id,luot,ma_loi\n1,L1,s01f00,1,2,E2\n",
            encoding="utf-8",
        )
        result = json.loads(run(SCRIPTS / "script_eval.py", SCRIPTS / "checks_starter.py", audit,
                                "--snapshots", self.snaps, "--data-vf", self.tmp / "vf", "--round", "1").stdout)
        self.assertEqual(result["snapshot_da_chay"], ["r1_L1_K1.csv", "r1_L1_T.csv"])
        self.assertEqual((result["khop"], result["co"], result["precision_toi_thieu"]), (1, 3, 0.333))

    def test_eval_keeps_every_rule_for_one_audited_error(self):
        checks = self.tmp / "overlapping_checks.py"
        checks.write_text(
            (SCRIPTS / "checks_starter.py").read_text(encoding="utf-8")
            + "\n\ndef rule_confirm_day(box, ctx):\n    return rule_day(box, ctx) * 2\n",
            encoding="utf-8",
        )
        flags = self.tmp / "overlapping_flags.csv"
        result = json.loads(run(
            SCRIPTS / "script_eval.py", checks, self.audit, "--snapshots", self.snaps,
            "--data-vf", self.tmp / "vf", "--round", "1", "--flags-out", flags,
        ).stdout)
        self.assertEqual((result["co"], result["khop"]), (3, 2))
        self.assertEqual(result["theo_ma_loi"]["E2"]["co"], 1)
        for label in ("R_DAY", "R_CONFIRM_DAY"):
            self.assertEqual(result["theo_luat"][label]["co"], 1)
            self.assertEqual(result["theo_luat"][label]["khop"], 1)
        rows = list(csv.DictReader(flags.read_text(encoding="utf-8").splitlines()))
        self.assertCountEqual(
            [row["luat"] for row in rows if row["ma_loi"] == "E2" and row["khop_audit"] == "1"],
            ["R_DAY", "R_CONFIRM_DAY"],
        )

    def test_session_can_write_utf8_without_shell_redirection(self):
        frames, output = self.tmp / "assigned.txt", self.tmp / "schedule-output.csv"
        frames.write_text("\n".join(f"s01f{i:02d}" for i in range(18)), encoding="utf-8")
        run(SCRIPTS / "session.py", frames, "Nhóm A", "B", "C", "--out", output)
        rows = list(csv.DictReader(output.read_text(encoding="utf-8").splitlines()))
        self.assertEqual(rows[0]["T"], "Nhóm A")

    def test_prelabel_cost_counts_vertical_and_height_edits(self):
        pre, final = self.tmp / "pre-geometry.csv", self.tmp / "final-geometry.csv"
        write(pre, [car(1, 10, z=-0.35), dict(car(2, 20), h=2.0)])
        write(final, [car(1, 10), car(2, 20)])
        total = json.loads(run(SCRIPTS / "prelabel.py", "cost", pre, final).stdout)
        self.assertEqual((total["kept"], total["edited"], total["chi_phi_sua"]), (0, 2, 1.0))

    def test_session_round2_swaps_reviewers(self):
        frames = self.tmp / "frames.txt"
        frames.write_text("\n".join(f"s01f{i:02d}" for i in range(18)))
        r1 = list(csv.DictReader(run(SCRIPTS / "session.py", frames, "A", "B", "C").stdout.splitlines()))
        r2 = list(csv.DictReader(run(SCRIPTS / "session.py", frames, "A", "B", "C", "--round", "2").stdout.splitlines()))
        for a, b in zip(r1, r2):
            self.assertEqual((a["K1"], a["K2"]), (b["K2"], b["K1"]))
            self.assertEqual(len({b["T"], b["K1"], b["K2"]}), 3)

    def test_prelabel_cost_counts_frames_left_empty(self):
        # f1's only prelabel was deleted, f2's was kept: the deletion must still cost 0.3
        pre, fin = self.tmp / "pre.csv", self.tmp / "fin.csv"
        write(pre, [car(1, 10), dict(car(2, 20), frame="s01f01")])
        write(fin, [dict(car(2, 20), frame="s01f01")])
        total = json.loads(run(SCRIPTS / "prelabel.py", "cost", pre, fin).stdout)
        self.assertEqual((total["deleted"], total["kept"], total["chi_phi_sua"]), (1, 1, 0.3))

    def fake_cvat(self, name):
        """Env that runs a script against tests/fake_cvat: a 3D task with start_frame=2, frames s01f02..s01f04."""
        state = self.tmp / f"{name}.json"
        env = dict(os.environ, PYTHONPATH=str(ROOT / "tests" / "fake_cvat"), FAKE_CVAT_STATE=str(state),
                   CVAT_PASSWORD="fake")
        return state, env

    def test_prelabel_push_uses_task_relative_frames(self):
        state, env = self.fake_cvat("push")
        pre = self.tmp / "push.csv"
        write(pre, [dict(car(1, 10), frame="s01f03"), dict(car(2, 20), frame="s01f04")])
        subprocess.run([sys.executable, SCRIPTS / "prelabel.py", "push", pre, "--host", "fake",
                        "--user", "u", "--task", "1"], env=env, capture_output=True, encoding="utf-8", check=True)
        pushed = json.loads(state.read_text())
        self.assertEqual([(s["frame"], s["points"][0]) for s in pushed], [(1, 10.0), (2, 20.0)])

    def test_export_maps_task_relative_frames(self):
        state, env = self.fake_cvat("export")
        cuboid = lambda frame, x: dict(type="cuboid", frame=frame, label_id=1,
                                       points=[x, 0, -0.95, 0, 0, 0, 4.4, 1.8, 1.5] + [0] * 7)
        state.write_text(json.dumps([cuboid(0, 10), cuboid(2, 20)]))
        out = self.tmp / "export.csv"
        subprocess.run([sys.executable, SCRIPTS / "export_snapshot.py", "--host", "fake", "--user", "u",
                        "--task", "1", "--out", out], env=env, capture_output=True, text=True, check=True)
        with out.open(newline="", encoding="utf-8") as source:
            rows = list(csv.DictReader(source))
        self.assertEqual([(r["frame"], float(r["x"])) for r in rows], [("s01f02", 10.0), ("s01f04", 20.0)])

    def test_bev_viz(self):
        try:
            import matplotlib  # noqa: F401
        except ImportError:
            self.skipTest("matplotlib chưa cài")
        flags = self.tmp / "f.csv"
        flags.write_text("frame,box_id,ma_loi,luat\ns01f00,1,E2,R_DAY\n")
        subprocess.run([sys.executable, SCRIPTS / "bev_viz.py", flags, "--snapshot", self.snaps / "r1_L1_T.csv",
                        "--data-vf", self.tmp / "vf", "--out", self.tmp / "img"],
                       capture_output=True, encoding="utf-8", check=True)
        self.assertTrue((self.tmp / "img" / "s01f00_1.png").stat().st_size > 1000)


if __name__ == "__main__":
    unittest.main()
