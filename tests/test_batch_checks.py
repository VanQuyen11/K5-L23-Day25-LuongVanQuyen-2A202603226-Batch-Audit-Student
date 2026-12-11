"""Known numerical perturbations for the planned rules; no VF data is used."""

import math
import unittest

import numpy as np

from src import batch_checks as batch


class SyntheticContext(batch.LotContext):
    def __init__(self, boxes, offset=(0, 0), n_points=20):
        super().__init__("unused", boxes)
        self.offset = offset
        self.n_points = n_points

    def points_in(self, box):
        center = [box["x"] + self.offset[0], box["y"] + self.offset[1], box["z"], 0]
        return np.tile(center, (self.n_points, 1))

    def ground_z(self, box):
        return -1.7


def cars(n=6):
    return [dict(frame=f"s01f{i:02}", box_id="p1", label="Car", x=10, y=0,
                 z=-0.95, l=4.4, w=1.8, h=1.5, yaw=0) for i in range(n)]


class BatchRulesTest(unittest.TestCase):
    def test_normal_and_known_height_perturbation(self):
        boxes = cars()
        context = SyntheticContext(boxes)
        self.assertFalse(batch.batch_rule_base(boxes, context)["flag"])
        self.assertFalse(batch.batch_rule_size(boxes, context)["flag"])
        self.assertFalse(batch.batch_rule_xy(boxes, context)["flag"])
        for box in boxes:
            box["z"] += 0.6
        self.assertEqual(batch.batch_rule_base(boxes, SyntheticContext(boxes))["type"], "L-Z")

    def test_size_change_is_detected_with_class_scope(self):
        boxes = cars()
        for box in boxes:
            box["l"] *= 0.5
        result = batch.batch_rule_size(boxes, SyntheticContext(boxes))
        self.assertEqual(result["type"], "L-SIZE")
        self.assertEqual(result["evidence"]["candidate_classes"], ["Car"])

    def test_consistent_xy_and_sparse_point_guard(self):
        boxes = cars()
        context = SyntheticContext(boxes, offset=(0.5, 0))
        self.assertEqual(batch.batch_rule_xy(boxes, context)["type"], "L-XY")
        context = SyntheticContext(boxes, offset=(0.5, 0), n_points=4)
        self.assertFalse(batch.batch_rule_xy(boxes, context)["flag"])
        self.assertIsNone(batch.class_metrics(boxes, context)["Car"]["centroid_shift_norm"])

    def test_heading_flip_and_angle_wrap(self):
        boxes = cars()
        cyclists = [dict(box, box_id="p2", label="Cyclist", x=11, l=2, w=0.7, h=1.7,
                         yaw=math.pi) for box in boxes]
        lot = boxes + cyclists
        self.assertEqual(batch.batch_rule_yaw(lot, SyntheticContext(lot))["type"], "L-YAW")
        for car, cyclist in zip(boxes, cyclists):
            car["yaw"] = math.radians(359)
            cyclist["yaw"] = math.radians(1)
        self.assertFalse(batch.batch_rule_yaw(lot, SyntheticContext(lot))["flag"])

    def test_small_class_does_not_support_a_lot_claim(self):
        boxes = cars(4)
        for box in boxes:
            box["l"] = 1
            box["z"] += 0.6
        context = SyntheticContext(boxes, offset=(0.5, 0))
        for rule in (batch.batch_rule_size, batch.batch_rule_base, batch.batch_rule_xy):
            self.assertFalse(rule(boxes, context)["flag"])


if __name__ == "__main__":
    unittest.main()
