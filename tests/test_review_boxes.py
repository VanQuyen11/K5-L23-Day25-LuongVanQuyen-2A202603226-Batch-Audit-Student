"""The reviewer must supply observations; stale samples and exhausted budgets block writes."""

import csv
import json
from pathlib import Path

import pytest

from labkit.qc_contract import FIELDS, LOTS, population
from scripts import review_boxes as review


@pytest.fixture
def workspace(tmp_path, monkeypatch):
    files = {}
    for lot in LOTS:
        path = tmp_path / "data" / lot / "prelabel.json"
        path.parent.mkdir(parents=True)
        path.write_text(json.dumps({"frames": {"s01f00": [{"label": "Car", "x": 10, "y": 0, "z": -1,
                         "length": 4.4, "width": 1.8, "height": 1.5, "yaw": 0, "pp_id": 1}]}}))
        files[lot] = path
    (tmp_path / "ket-qua").mkdir()
    (tmp_path / "local").mkdir()
    key = next(key for key in population(files) if key[0] == "lo1")
    qc = dict(zip(FIELDS, (*key, "", "", "", "")))
    review.save(tmp_path / "ket-qua/qc.csv", FIELDS, [qc])
    review.save(tmp_path / "ket-qua/audit_log.csv", review.AUDIT_FIELDS, [])
    queue = {**qc, "pass": "2", "assigned_reviewer": "P2", "candidate_codes": ""}
    review.save(tmp_path / "local/audit_queue_v2.csv", list(queue), [queue])
    monkeypatch.setattr(review, "ROOT", tmp_path)
    return tmp_path


def inputs(monkeypatch, values):
    answers = iter(values)
    monkeypatch.setattr("builtins.input", lambda _: next(answers))


def test_skip_never_creates_an_opening(workspace, monkeypatch):
    monkeypatch.setattr("sys.argv", ["review", "audit"])
    inputs(monkeypatch, ["P4", "N"])
    assert review.main() == 0
    assert review.read_rows(workspace / "ket-qua/audit_log.csv") == []


def test_budget_limit_blocks_before_opening(workspace, monkeypatch):
    path = workspace / "ket-qua/audit_log.csv"
    rows = [{**dict.fromkeys(review.AUDIT_FIELDS, ""), "opened": "Y"} for _ in range(40)]
    review.save(path, review.AUDIT_FIELDS, rows)
    before = path.read_bytes()
    monkeypatch.setattr("sys.argv", ["review", "audit"])
    inputs(monkeypatch, ["P4"])
    assert review.main() == 1
    assert path.read_bytes() == before


def test_stale_qc_is_not_graded(workspace, monkeypatch):
    path = workspace / "ket-qua/qc.csv"
    rows = review.read_rows(path)
    rows[0]["lot_sha256"] = "0" * 64
    review.save(path, FIELDS, rows)
    before = path.read_bytes()
    monkeypatch.setattr("sys.argv", ["review", "qc"])
    inputs(monkeypatch, ["P4"])
    assert review.main() == 1
    assert path.read_bytes() == before


def test_qc_records_only_the_supplied_observation(workspace, monkeypatch):
    monkeypatch.setattr("sys.argv", ["review", "qc"])
    inputs(monkeypatch, ["P4", "Y", "OK", "fixture observation"])
    assert review.main() == 0
    row = review.read_rows(workspace / "ket-qua/qc.csv")[0]
    assert (row["reviewer"], row["code"], row["level"], row["note"]) == ("P4", "OK", "", "fixture observation")
