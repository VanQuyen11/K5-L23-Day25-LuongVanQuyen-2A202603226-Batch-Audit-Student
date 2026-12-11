"""Prepare a reproducible review queue; selecting a box does not count as opening it.

python src/prepare_review.py --out local/audit_queue.csv
The queue contains no camera or point-cloud data. Actual observations belong in audit_log.csv.
"""

import argparse
import csv
import hashlib
import json
import math
from pathlib import Path
import random

from batch_checks import find_lots, read_lot


GROUP = "LuongVanQuyen-2A202603226"
REVIEWERS = {"2": dict(zip((f"lo{i}" for i in range(1, 7)), ("P2", "P2", "P3", "P3", "P4", "P1"))),
             "3": dict(zip((f"lo{i}" for i in range(1, 7)), ("P3", "P3", "P4", "P4", "P1", "P2")))}


def shape_matches(box, row):
    keys = (("x", "x"), ("y", "y"), ("z", "z"), ("l", "l"), ("w", "w"), ("h", "h"))
    return (box["frame"] == row["frame"] and box["label"] == row["class"]
            and all(abs(box[k] - float(row[r])) <= 0.0003 for k, r in keys)
            and abs((box["yaw"] - float(row["yaw"]) + math.pi) % math.tau - math.pi) <= 0.0003)


def select_boxes(boxes, count, rng, used_frames=None):
    pool = list(boxes)
    rng.shuffle(pool)
    chosen, frames = [], set(used_frames or ())
    for box in pool:
        if box["frame"] not in frames:
            chosen.append(box)
            frames.add(box["frame"])
            if len(chosen) == count:
                return chosen
    for box in pool:
        if box not in chosen:
            chosen.append(box)
            if len(chosen) == count:
                break
    return chosen


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=Path("data"))
    parser.add_argument("--fixed", type=Path, default=Path("ket-qua"))
    parser.add_argument("--flags", type=Path, default=Path("ket-qua/flags.csv"))
    parser.add_argument("--out", type=Path, default=Path("local/audit_queue.csv"))
    args = parser.parse_args()
    if args.out.exists():
        parser.error("Tệp hàng đợi đã có; dùng --out khác để giữ lịch sử chọn mẫu")
    flags = {}
    with args.flags.open(encoding="utf-8-sig", newline="") as handle:
        for row in csv.DictReader(handle):
            flags.setdefault((row["lot"], row["frame"], row["box_id"]), set()).add(row["code"])
    rng = random.Random(GROUP)
    rows = []
    for lot, (_, path) in find_lots(args.data, args.fixed).items():
        boxes = read_lot(path)
        if not boxes:
            continue
        raw = json.loads(path.read_text(encoding="utf-8"))["frames"]
        baseline = json.loads((args.data / lot / "prelabel.json").read_text(encoding="utf-8"))["frames"]
        source_flags = {}
        # Re-index flags by persistent pp_id where present: deleting a box renumbers pN.
        for frame, items in baseline.items():
            for i, box in enumerate(items, 1):
                identity = (frame, str(box.get("pp_id", f"p{i}")))
                source_flags[identity] = flags.get((lot, frame, f"p{i}"), set())
        for box in boxes:
            item = raw[box["frame"]][int(box["box_id"][1:]) - 1]
            box["pp_id"] = str(item.get("pp_id", ""))
            box["candidate_codes"] = sorted(source_flags.get((box["frame"], box["pp_id"] or box["box_id"]), set()))
        shuffled = list(boxes)
        rng.shuffle(shuffled)
        first = max(shuffled, key=lambda b: len(b["candidate_codes"]))
        initial = [first] + select_boxes([b for b in boxes if b is not first], 2, rng, {first["frame"]})
        verify = select_boxes([b for b in boxes if b not in initial], 2, rng)
        snapshot = Path("local/cvat_current") / f"{lot}.csv"
        shapes = []
        if snapshot.is_file():
            with snapshot.open(encoding="utf-8-sig", newline="") as handle:
                shapes = list(csv.DictReader(handle))
        task, job = 40 + int(lot[2:]), 50 + int(lot[2:])
        frame_index = {name: i for i, name in enumerate(sorted(raw))}
        canonical = json.dumps(raw, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
        digest = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
        for phase, selected in (("2", initial), ("3", verify)):
            for box in selected:
                matched = [r["id"] for r in shapes if shape_matches(box, r)]
                rows.append(dict(lot=lot, frame=box["frame"], box_id=box["box_id"],
                                 pp_id=box["pp_id"], cvat_shape_id=matched[0] if len(matched) == 1 else "",
                                 **{"class": box["label"], "pass": phase},
                                 assigned_reviewer=REVIEWERS[phase][lot],
                                 candidate_codes=";".join(box["candidate_codes"]),
                                 source_file=str(path), lot_sha256=digest,
                                 url=f"http://localhost:8080/tasks/{task}/jobs/{job}?frame={frame_index[box['frame']]}",
                                 status="selected_not_opened"))
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, list(rows[0]) if rows else ("lot", "status"))
        writer.writeheader()
        writer.writerows(rows)
    print(f"{len(rows)} box được chọn, chưa được xem -> {args.out}")


if __name__ == "__main__":
    main()
