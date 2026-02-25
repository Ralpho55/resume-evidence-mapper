import pytest
from pathlib import Path

from logic.evaluator import evaluate
from logic.loaders import load_requirement_mappings
from logic.models import FinalLabel


def test_bayt_golden():

    path = Path("data/gold/backend_bayt_evidence_mapping.yaml")

    mappings = load_requirement_mappings(path)

    result = evaluate(mappings)

    # ---- LABEL ----
    assert result.label == FinalLabel.BORDERLINE

    # ---- SUMMARY METRICS ----
    assert result.summary.must_coverage == pytest.approx(0.7777777777777778)
    assert result.summary.nice_coverage == pytest.approx(0.0)

    assert result.summary.raw_score == pytest.approx(9.5)
    assert result.summary.normalized_score == pytest.approx(0.7916666666666666)
    assert result.summary.final_score == pytest.approx(0.7916666666666666)

    # ---- MUST GAP SIGNALS ----
    assert result.summary.has_must_gap is False
    assert result.summary.unsupported_must_requirements == ()
    assert result.summary.abstained_must_requirements == ()

    # ---- DECISION LOG ----
    assert result.decision_log == ()