"""Minimal stand-in for cvat_sdk so push/export can be tested without a CVAT server.

One 3D task whose data starts at source frame START_FRAME, like a real task created with
data_params={"start_frame": 2}. As in CVAT, annotation `frame` values are task-relative
indices into meta.frames (0..size-1), and shapes outside that range are dropped.
Shapes are kept in the JSON file named by FAKE_CVAT_STATE so a test can seed or inspect them.
"""

import json
import os
from contextlib import contextmanager
from pathlib import Path
from types import SimpleNamespace

START_FRAME = 2
FRAMES = [f"s01f{i:02d}.pcd" for i in range(START_FRAME, START_FRAME + 3)]
LABELS = {name: i for i, name in enumerate(("Car", "Truck", "Bus", "Cyclist", "Pedestrian"), 1)}


def _state():
    return Path(os.environ["FAKE_CVAT_STATE"])


class _Task:
    def get_meta(self):
        return SimpleNamespace(start_frame=START_FRAME, size=len(FRAMES),
                               frames=[SimpleNamespace(name=n) for n in FRAMES])

    def get_labels(self):
        return [SimpleNamespace(name=n, id=i) for n, i in LABELS.items()]

    def get_annotations(self):
        rows = json.loads(_state().read_text()) if _state().exists() else []
        shapes = [SimpleNamespace(id=n, type=SimpleNamespace(value=r["type"]), frame=r["frame"],
                                  label_id=r["label_id"], points=r["points"], occluded=False)
                  for n, r in enumerate(rows, 1)]
        return SimpleNamespace(shapes=shapes, tracks=[], tags=[])

    def update_annotations(self, data):
        rows = json.loads(_state().read_text()) if _state().exists() else []
        rows += [vars(s) for s in data.shapes if 0 <= s.frame < len(FRAMES)]
        _state().write_text(json.dumps(rows))


@contextmanager
def make_client(host, credentials):
    yield SimpleNamespace(tasks=SimpleNamespace(retrieve=lambda task_id: _Task()))


models = SimpleNamespace(LabeledShapeRequest=lambda **kw: SimpleNamespace(**kw),
                         PatchedLabeledDataRequest=lambda **kw: SimpleNamespace(**kw))
