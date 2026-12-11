"""Run box rules and lot rules over a group's six lots, then write batch_report.json.

    python src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv
    python src/batch_checks.py data --fixed ket-qua --out ket-qua/batch_report_sau_sua.json

`data` holds lo1 … lo6 from the coach's zip, each with prelabel.json and lidar/<frame>.bin.
With --fixed DIR, a lot whose DIR/lo<n>_fixed.json exists is read from that file instead.

Two kinds of rules, found by name:
  rule_*(box, ctx)        -> list of E codes for one box
  batch_rule_*(lot, ctx)  -> {"flag": bool, "type": "L-…", "evidence": {...}} for a whole lot
`lot` is the list of every box in the lot (all frames). `ctx` gives ctx.points_in(box),
ctx.ground_z(box) and ctx.neighbors(box, r), each read from the frame the box belongs to.
Rules follow audit_plan.md: base, dimensions, horizontal point-center displacement and
Cyclist/Car heading. Reports retain sample sizes, distance buckets and peer-lot comparisons.
All script flags are candidates; point counts and nearby-car headings are not ground truth.
"""

import argparse
from collections import Counter
import csv
import json
import math
from pathlib import Path
import re
import statistics
import sys

import numpy as np

# Table 4.3: (min, max) of length, width, height in metres
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}
# Median box base (z - h/2) per class over the VF reference labels, in metres
REF_BASE = {"Car": -1.74, "Truck": -1.65, "Bus": -1.73, "Cyclist": -1.56, "Pedestrian": -1.46}
LOT_TYPES = ("L-YAW", "L-SIZE", "L-Z", "L-XY", "L-OTHER", "L-NONE")
MAX_RANGE = 50.0
MIN_CLASS = 5
MIN_POINTS = 10


class LotContext:
    """Point clouds and boxes of one lot. Every method takes a box and uses that box's frame."""

    def __init__(self, lot_dir, boxes):
        self.lot_dir = Path(lot_dir)
        self.by_frame = {}
        for box in boxes:
            self.by_frame.setdefault(box["frame"], []).append(box)
        self._points = {}
        self._inside = {}
        self._ground = {}
        self.summary = None

    def points(self, frame):
        if frame not in self._points:
            path = self.lot_dir / "lidar" / f"{frame}.bin"
            if not path.is_file() or not path.stat().st_size or path.stat().st_size % 16:
                raise ValueError(f"{path}: thiếu hoặc sai kích thước BIN (float32 x 4)")
            self._points[frame] = np.fromfile(path, dtype="<f4").reshape(-1, 4)
        return self._points[frame]

    def footprint(self, box):
        pts = self.points(box["frame"])
        dx, dy = pts[:, 0] - box["x"], pts[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return pts, abs(c * dx + s * dy), abs(-s * dx + c * dy)

    def points_in(self, box):
        key = (box["frame"], box["box_id"])
        if key in self._inside:
            return self._inside[key]
        pts, u, v = self.footprint(box)
        self._inside[key] = pts[(u <= box["l"] / 2) & (v <= box["w"] / 2) & (abs(pts[:, 2] - box["z"]) <= box["h"] / 2)]
        return self._inside[key]

    def ground_z(self, box):
        """5th percentile of the ring 0–4 m around the footprint, or None when the ring is too sparse."""
        key = (box["frame"], box["box_id"])
        if key not in self._ground:
            self._ground[key] = self._estimate_ground(box)
        return self._ground[key]

    def _estimate_ground(self, box):
        pts, u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = pts[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def neighbors(self, box, radius):
        return [o for o in self.by_frame.get(box["frame"], ()) if o is not box
                and math.hypot(o["x"] - box["x"], o["y"] - box["y"]) <= radius]


def base(box):
    return box["z"] - box["h"] / 2


# ---- Box rules (Day 24). Each returns a list of E codes. ----

def rule_base(box, ctx):
    ground = ctx.ground_z(box)
    return ["E2"] if ground is not None and abs(base(box) - ground) > 0.3 else []


def rule_size(box, ctx):
    bounds = [(low * 0.85, high * 1.15) for low, high in SIZES[box["label"]]]
    return ["E3"] if any(not low <= box[k] <= high for k, (low, high) in zip("lwh", bounds)) else []


def rule_points(box, ctx):
    # Few points are a reason to look for E6, but a real object far away or occluded also has few.
    return ["E6"] if len(ctx.points_in(box)) < 5 else []


def centroid_offset(box, ctx):
    points = ctx.points_in(box)
    if len(points) < MIN_POINTS:
        return None
    center = np.mean(points[:, :2], axis=0)
    return float(center[0] - box["x"]), float(center[1] - box["y"])


def cyclist_heading(box, ctx):
    if box["label"] != "Cyclist":
        return None
    cars = [b for b in ctx.neighbors(box, 8) if b["label"] == "Car"]
    if not cars:
        return None
    car = min(cars, key=lambda b: math.hypot(b["x"] - box["x"], b["y"] - box["y"]))
    return abs((box["yaw"] - car["yaw"] + math.pi) % math.tau - math.pi)


def rule_centroid(box, ctx):
    offset = centroid_offset(box, ctx)
    return ["E7"] if offset is not None and math.hypot(*offset) > 0.3 else []


def rule_heading(box, ctx):
    # The nearest car is a proxy, not ground truth; camera confirmation is required.
    angle = cyclist_heading(box, ctx)
    return ["E1"] if angle is not None and angle > math.radians(135) else []


def class_metrics(lot, ctx):
    """Numeric evidence, including sample sizes. None means unavailable, never zero errors."""
    if ctx.summary is not None:
        return ctx.summary
    result = {}
    for cls in SIZES:
        boxes = [b for b in lot if b["label"] == cls]
        if not boxes:
            continue
        offsets = [o for b in boxes if (o := centroid_offset(b, ctx)) is not None]
        ground = [base(b) - z for b in boxes if (z := ctx.ground_z(b)) is not None]
        headings = [a for b in boxes if (a := cyclist_heading(b, ctx)) is not None]
        dx = statistics.median(o[0] for o in offsets) if offsets else None
        dy = statistics.median(o[1] for o in offsets) if offsets else None
        norm = math.hypot(dx, dy) if offsets else None
        aligned = 0
        if norm:
            aligned = sum(math.hypot(*o) > 1e-9 and
                          (o[0] * dx + o[1] * dy) / (math.hypot(*o) * norm) >= math.cos(math.pi / 4)
                          for o in offsets)
        inside = sum(all(low <= b[k] <= high for k, (low, high) in zip("lwh", SIZES[cls])) for b in boxes)
        result[cls] = {
            "n": len(boxes), "n_frames": len({b["frame"] for b in boxes}),
            "median_length": statistics.median(b["l"] for b in boxes),
            "median_width": statistics.median(b["w"] for b in boxes),
            "median_height": statistics.median(b["h"] for b in boxes),
            "inside_size_fraction": inside / len(boxes),
            "median_base": statistics.median(base(b) for b in boxes), "reference_base": REF_BASE[cls],
            "n_ground": len(ground), "median_ground_delta": statistics.median(ground) if ground else None,
            "n_centroid": len(offsets), "median_centroid_dx": dx, "median_centroid_dy": dy,
            "centroid_shift_norm": norm, "centroid_direction_fraction": aligned / len(offsets) if offsets else None,
            "n_heading_pairs": len(headings),
            "reversed_fraction": sum(a > math.radians(135) for a in headings) / len(headings) if headings else None,
        }
    ctx.summary = result
    return result


# ---- Lot rules. Each returns {"flag", "type", "evidence"}. ----

def batch_rule_base(lot, ctx):
    """H1: preliminary absolute base warning; local ground and other lots are evidence."""
    evidence, flag = {}, False
    for cls, ref in REF_BASE.items():
        values = [base(b) for b in lot if b["label"] == cls]
        if len(values) < 5:
            continue
        median = round(statistics.median(values), 3)
        evidence[f"median_base_{cls.lower()}"] = median
        evidence[f"n_{cls.lower()}"] = len(values)
        if abs(median - ref) > 0.25:
            flag = True
            evidence[f"ref_{cls.lower()}"] = ref
    return {"flag": flag, "type": "L-Z" if flag else "L-NONE", "evidence": evidence}


def batch_rule_size(lot, ctx):
    metrics = class_metrics(lot, ctx)
    suspect = []
    for cls, row in metrics.items():
        outside = any(not low <= row[key] <= high for key, (low, high) in
                      zip(("median_length", "median_width", "median_height"), SIZES[cls]))
        if row["n"] >= MIN_CLASS and outside and row["inside_size_fraction"] < 0.5:
            suspect.append(cls)
    return {"flag": bool(suspect), "type": "L-SIZE" if suspect else "L-NONE",
            "evidence": {"candidate_classes": suspect, "min_class": MIN_CLASS,
                         "outside_fraction_threshold": 0.5}}


def batch_rule_xy(lot, ctx):
    suspect = [cls for cls, row in class_metrics(lot, ctx).items()
               if row["n_centroid"] >= MIN_CLASS and row["centroid_shift_norm"] > 0.3
               and row["centroid_direction_fraction"] >= 0.6]
    return {"flag": bool(suspect), "type": "L-XY" if suspect else "L-NONE",
            "evidence": {"candidate_classes": suspect, "min_points": MIN_POINTS,
                         "min_boxes": MIN_CLASS, "shift_threshold_m": 0.3,
                         "direction_fraction_threshold": 0.6, "direction_tolerance_deg": 45}}


def batch_rule_yaw(lot, ctx):
    metrics = class_metrics(lot, ctx)
    row = metrics.get("Cyclist", {})
    flag = row.get("n_heading_pairs", 0) >= MIN_CLASS and row["reversed_fraction"] > 0.5
    return {"flag": flag, "type": "L-YAW" if flag else "L-NONE",
            "evidence": {"candidate_classes": ["Cyclist"] if flag else [],
                         "neighbor_radius_m": 8, "angle_threshold_deg": 135,
                         "fraction_threshold": 0.5, "min_pairs": MIN_CLASS,
                         "camera_confirmation_required": True}}


def read_lot(path):
    """Boxes of one lot file. box_id is p<n>, the box's position in its frame, as prelabel.py push and to-csv use."""
    doc = json.loads(Path(path).read_text(encoding="utf-8"))
    boxes = []
    for frame, items in sorted(doc["frames"].items()):
        if re.fullmatch(r"s\d{2}f\d{2}", frame) is None:
            raise ValueError(f"{path}: tên frame không đúng dạng sSSfII: {frame}")
        for n, raw in enumerate(items, 1):
            box = {k: float(raw[src]) for k, src in
                   (("x", "x"), ("y", "y"), ("z", "z"), ("l", "length"), ("w", "width"), ("h", "height"))}
            box["yaw"] = float(raw["yaw"]) % math.tau
            if not all(map(math.isfinite, box.values())) or min(box["l"], box["w"], box["h"]) <= 0:
                raise ValueError(f"{path} frame {frame} hộp {n}: số không hữu hạn hoặc kích thước <= 0")
            if raw["label"] not in SIZES:
                raise ValueError(f"{path} frame {frame} hộp {n}: lớp lạ {raw['label']!r}")
            if math.hypot(box["x"], box["y"]) > MAX_RANGE:
                continue
            boxes.append(dict(box, frame=frame, label=raw["label"], score=raw.get("score"),
                              box_id=f"p{n}"))
    return boxes


def find_lots(data_dir, fixed_dir=None):
    lots = {}
    for lot_dir in sorted(Path(data_dir).glob("lo*"), key=lambda p: (len(p.name), p.name)):
        if re.fullmatch(r"lo\d+", lot_dir.name) and (lot_dir / "prelabel.json").is_file():
            fixed = Path(fixed_dir) / f"{lot_dir.name}_fixed.json" if fixed_dir else None
            lots[lot_dir.name] = (lot_dir, fixed if fixed and fixed.is_file() else lot_dir / "prelabel.json")
    if not lots:
        raise ValueError(f"{data_dir}: không thấy lo<n>/prelabel.json")
    return lots


def class_table(name, boxes):
    rows = []
    for cls in SIZES:
        group = [b for b in boxes if b["label"] == cls]
        if not group:
            continue
        med = {k: statistics.median(b[k] for b in group) for k in "lwh"}
        inside = sum(all(low <= b[k] <= high for k, (low, high) in zip("lwh", SIZES[cls])) for b in group)
        rows.append((name, cls, len(group), *(round(med[k], 2) for k in "lwh"),
                     round(inside / len(group), 2), round(statistics.median(base(b) for b in group), 2)))
    return rows


def run(lots):
    box_rules = [(n, f) for n, f in globals().items() if n.startswith("rule_") and callable(f)]
    lot_rules = [(n, f) for n, f in globals().items() if n.startswith("batch_rule_") and callable(f)]
    report, flags, table, all_metrics = [], [], [], {}
    for name, (lot_dir, path) in lots.items():
        boxes = read_lot(path)
        ctx = LotContext(lot_dir, boxes)
        buckets = {}
        for box in boxes:
            distance = math.hypot(box["x"], box["y"])
            bucket = "0-15m" if distance < 15 else "15-30m" if distance <= 30 else "30-50m"
            group = buckets.setdefault((box["label"], bucket), {"n": 0, "n_flagged": 0, "counts": Counter()})
            group["n"] += 1
            codes = set()
            for rule_name, rule in box_rules:
                found = rule(box, ctx)
                codes.update(found)
                flags.extend((name, box["frame"], box["box_id"], box["label"], code, rule_name) for code in found)
            group["n_flagged"] += bool(codes)
            group["counts"].update(codes)
        metrics = class_metrics(boxes, ctx)
        all_metrics[name] = metrics
        rates = [{"class": cls, "distance": bucket, "n": row["n"],
                  "n_flagged": row["n_flagged"], "counts": dict(row["counts"]),
                  "rates": {code: n / row["n"] for code, n in row["counts"].items()}}
                 for (cls, bucket), row in sorted(buckets.items())]
        entries, checks = [], {}
        for rule_name, rule in lot_rules:
            result = rule(boxes, ctx)
            if result.get("type") not in LOT_TYPES or not isinstance(result.get("evidence", {}), dict):
                raise ValueError(f"{rule_name} trả type ngoài {LOT_TYPES} hoặc evidence không phải dict")
            checks[rule_name] = result
            if result.get("flag"):
                entries.append({"lot": name, "flag": True, "type": result["type"],
                                "evidence": dict(result.get("evidence", {})), "rule": rule_name})
        if not entries:
            entries = [{"lot": name, "flag": False, "type": "L-NONE", "evidence": {}}]
        for entry in entries:
            entry["evidence"].update(class_metrics=metrics, box_rates=rates, checks=checks,
                                     status="script_candidate_not_visually_confirmed")
        report.extend(entries)
        table.extend(class_table(name, boxes))
    # Leave-one-lot-out descriptive comparison; no post-hoc threshold changes.
    for entry in report:
        cross = {}
        for cls, row in all_metrics[entry["lot"]].items():
            peers = [(name, metrics[cls]) for name, metrics in all_metrics.items()
                     if name != entry["lot"] and cls in metrics and metrics[cls]["n"] >= MIN_CLASS]
            comparison = {"peer_lots": [name for name, _ in peers], "metrics": {}}
            for key, count_key in (("median_base", "n"), ("median_length", "n"),
                                   ("median_width", "n"), ("median_height", "n"),
                                   ("median_ground_delta", "n_ground"),
                                   ("median_centroid_dx", "n_centroid"), ("median_centroid_dy", "n_centroid"),
                                   ("reversed_fraction", "n_heading_pairs")):
                values = [other[key] for _, other in peers if other[count_key] >= MIN_CLASS and other[key] is not None]
                baseline = statistics.median(values) if values else None
                comparison["metrics"][key] = {
                    "peer_count": len(values), "peer_median": baseline,
                    "difference": row[key] - baseline if baseline is not None and row[key] is not None else None,
                    "ratio": row[key] / baseline if key in ("median_length", "median_width", "median_height")
                             and baseline and row[key] is not None else None}
            cross[cls] = comparison
        entry["evidence"]["cross_lot"] = cross
    return report, flags, table


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("data", type=Path, help="thư mục chứa lo1 … lo6")
    parser.add_argument("--fixed", type=Path, help="thư mục có lo<n>_fixed.json để dùng thay prelabel.json")
    parser.add_argument("--out", type=Path, default=Path("batch_report.json"))
    parser.add_argument("--flags", type=Path, help="ghi cờ từng box ra CSV")
    args = parser.parse_args()
    try:
        report, flags, table = run(find_lots(args.data, args.fixed))
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(2, f"{exc}\n")
    args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if args.flags:
        with args.flags.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(("lot", "frame", "box_id", "class", "code", "rule"))
            writer.writerows(flags)
    print("lot | class | n | l | w | h | trong_bang_4_3 | base")
    for row in table:
        print(" | ".join(map(str, row)))
    flagged = [f"{e['lot']}:{e['type']}" for e in report if e["flag"]]
    print(f"{len(flags)} cờ box, lô có cờ: {', '.join(flagged) or 'không'} -> {args.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
