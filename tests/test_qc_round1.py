"""Synthetic examples for the seven QC rules used in the round-1 report."""

import importlib.util
import math
import os
from pathlib import Path
import unittest
from unittest.mock import patch

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("round1_checks", ROOT / "ket-qua/checks.py")
checks = importlib.util.module_from_spec(SPEC)
with patch.dict(os.environ, {"QC_PROFILE": "conservative"}):
    SPEC.loader.exec_module(checks)


def box(ident="1", **values):
    return dict(dict(frame="s01f00", id=ident, cls="Car", x=15., y=0., z=-.95,
                     l=4.4, w=1.8, h=1.5, yaw=0., occluded=False), **values)


def scene(*objects):
    gx, gy = np.meshgrid(np.arange(0., 36., .3), np.arange(-10., 10., .3))
    parts = [np.c_[gx.ravel(), gy.ravel(), np.full(gx.size, -1.7)]]
    for obj in objects:
        x, y, z = np.meshgrid(np.linspace(-obj["l"] / 2, obj["l"] / 2, 41),
                              np.linspace(-obj["w"] / 2, obj["w"] / 2, 19),
                              np.linspace(-obj["h"] / 2, obj["h"] / 2, 11), indexing="ij")
        c, s = math.cos(obj["yaw"]), math.sin(obj["yaw"])
        parts.append(np.c_[obj["x"] + c * x.ravel() - s * y.ravel(),
                            obj["y"] + s * x.ravel() + c * y.ravel(), obj["z"] + z.ravel()])
    points = np.vstack(parts)
    return np.c_[points, np.zeros(len(points))]


class Round1QCTest(unittest.TestCase):
    def test_duplicate_requires_3d_overlap(self):
        a, b = box(), box("2", x=15.1)
        points = scene(a)
        self.assertEqual(checks.rule_dup(a, checks.Context(points, [a, b])), ["E6"])
        above = box("2", x=15.1, z=5.)
        self.assertEqual(checks.rule_dup(a, checks.Context(points, [a, above])), [])

    def test_center_detects_shift_with_dense_support(self):
        a = box()
        self.assertEqual(checks.rule_center(a, checks.Context(scene(box(x=16.5)), [a])), ["E7"])

    def test_center_accepts_centered_object(self):
        a = box()
        self.assertEqual(checks.rule_center(a, checks.Context(scene(a), [a])), [])

    def test_yaw_detects_axis_rotation(self):
        a = box()
        self.assertEqual(checks.rule_yaw(a, checks.Context(scene(box(yaw=math.radians(50))), [a])), ["E1"])

    def test_axis_yaw_cannot_resolve_front_back(self):
        # Known limitation: a symmetric cloud axis is unchanged by a 180-degree flip.
        a = box()
        self.assertEqual(checks.rule_yaw(a, checks.Context(scene(box(yaw=math.pi)), [a])), [])

    def test_occlusion_detects_foreground_and_keeps_marked_attribute(self):
        target, front = box(x=20.), box("2", x=10.)
        points = scene(target, front)
        self.assertEqual(checks.rule_occluded(target, checks.Context(points, [target, front])), ["E8"])
        marked = box(x=20., occluded=True)
        self.assertEqual(checks.rule_occluded(marked, checks.Context(points, [marked, front])), [])

    def test_known_false_flag_on_sparse_real_object(self):
        a = box()
        points = np.array([[15., 0., -.8, 0.], [15.1, 0., -.8, 0.],
                           [15.2, 0., -.8, 0.], [15.3, 0., -.8, 0.]])
        self.assertEqual(checks.rule_pts(a, checks.Context(points, [a])), ["E6"])

    def test_known_false_flag_on_open_foreground_structure(self):
        # Ground truth in this synthetic case: rays pass through the open frame.
        # Box-wide point support does not prove an opaque surface on every ray.
        target, frame = box(x=20.), box("2", x=10., cls="Truck")
        points = np.c_[np.linspace(9.5, 10.5, 30), np.full(30, .8),
                       np.linspace(-.4, -.1, 30), np.zeros(30)]
        self.assertEqual(checks.rule_occluded(target, checks.Context(points, [target, frame])), ["E8"])


if __name__ == "__main__":
    unittest.main()
