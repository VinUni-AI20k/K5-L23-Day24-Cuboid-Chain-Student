"""Measure flag recall/precision against the audit log on the snapshot each reviewer actually saw.

An audit row from lượt 2 describes an error K1 found in the author's snapshot (r<round>_<lat>_T.csv);
a row from lượt 3 describes an error K2 found in K1's snapshot (r<round>_<lat>_K1.csv). Running the
script on the K2 snapshot would score it against errors that were already fixed, so this tool runs
your checks on those pre-fix snapshots instead.

Precision here is a lower bound: a flag with no audit row may be an error the reviewers also missed.
Open such flags with bev_viz.py before calling them false alarms.
"""

import argparse
from collections import Counter
import csv
import importlib.util
import json
from pathlib import Path
import sys

PASS_SNAPSHOT = {"2": "T", "3": "K1"}


def load_checks(path):
    spec = importlib.util.spec_from_file_location("checks_under_test", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def run_rules(checks, snapshot, data_vf):
    """Return {(frame, id, code): rule_label} for every flag raised on one snapshot."""
    rules = [(f"R_{name[5:].upper()}", rule) for name, rule in vars(checks).items()
             if name.startswith("rule_") and callable(rule)]
    boxes = checks.load_snapshot(snapshot)
    flags = {}
    for frame, rows in boxes.items():
        ctx = checks.Context(checks.load_points(data_vf, frame), rows)
        for box in rows:
            for label, rule in rules:
                for code in rule(box, ctx):
                    flags.setdefault((frame, box["id"], code), label)
    ids = {(box["frame"], box["id"]) for rows in boxes.values() for box in rows}
    return flags, ids


def ratio(a, b):
    return round(a / b, 3) if b else None


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("checks", type=Path, help="checks.py của nhóm")
    parser.add_argument("audit", type=Path, help="audit_log_r1.csv hoặc audit_log_r2.csv")
    parser.add_argument("--snapshots", type=Path, required=True, help="Thư mục chứa r<round>_L<n>_T/K1.csv")
    parser.add_argument("--data-vf", type=Path, required=True)
    parser.add_argument("--round", choices=("1", "2"), required=True)
    parser.add_argument("--flags-out", type=Path, help="Ghi mọi cờ kèm cột khop_audit để mở lại bằng bev_viz.py")
    args = parser.parse_args()
    try:
        checks = load_checks(args.checks)
        with args.audit.open(newline="", encoding="utf-8-sig") as handle:
            reader = csv.DictReader(handle)
            if not {"round", "lat", "frame", "box_id", "luot", "ma_loi"} <= set(reader.fieldnames or ()):
                raise ValueError("Nhật ký thiếu round, lat, frame, box_id, luot hoặc ma_loi")
            audit = [r for r in reader if r["round"] == args.round and r["ma_loi"]]
        cache = {}
        observed, outside = set(), Counter()
        for row in audit:
            if row["luot"] not in PASS_SNAPSHOT:
                raise ValueError(f"luot phải là 2 hoặc 3: {row}")
            name = f"r{args.round}_{row['lat']}_{PASS_SNAPSHOT[row['luot']]}.csv"
            if name not in cache:
                cache[name] = run_rules(checks, args.snapshots / name, args.data_vf)
            key = (name, row["frame"], row["box_id"].strip(), row["ma_loi"])
            if key[2] and key[1:3] in cache[name][1]:
                observed.add(key)
            else:  # E5 (no box) or an ID that is not in that snapshot
                outside[row["ma_loi"]] += 1
        raised = {(name, *k): label for name, (flags, _) in cache.items() for k, label in flags.items()}
    except (OSError, ValueError, AttributeError) as exc:
        parser.exit(2, f"{exc}\n")

    hits = observed & raised.keys()
    by_code = {}
    for code in sorted({k[3] for k in observed | raised.keys()}):
        obs = {k for k in observed if k[3] == code}
        ras = {k for k in raised if k[3] == code}
        by_code[code] = {"audit": len(obs), "co": len(ras), "khop": len(obs & ras),
                         "recall": ratio(len(obs & ras), len(obs)), "precision_toi_thieu": ratio(len(obs & ras), len(ras))}
    by_rule = Counter(raised.values())
    rule_hits = Counter(raised[k] for k in hits)
    summary = {
        "snapshot_da_chay": sorted(cache),
        "audit_so_duoc": len(observed), "audit_ngoai_mau": dict(outside),
        "co": len(raised), "khop": len(hits),
        "recall": ratio(len(hits), len(observed)),
        "precision_toi_thieu": ratio(len(hits), len(raised)),
        "theo_ma_loi": by_code,
        "theo_luat": {r: {"co": n, "khop": rule_hits[r], "precision_toi_thieu": ratio(rule_hits[r], n)}
                      for r, n in sorted(by_rule.items())},
    }
    if args.flags_out:
        with args.flags_out.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(("snapshot", "frame", "box_id", "ma_loi", "luat", "khop_audit"))
            for key in sorted(raised):
                writer.writerow((*key, raised[key], int(key in hits)))
    json.dump(summary, sys.stdout, ensure_ascii=False, indent=2)
    print()


if __name__ == "__main__":
    main()
