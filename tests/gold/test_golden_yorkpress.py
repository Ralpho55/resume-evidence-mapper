import pytest
from pathlib import Path

from logic.evaluator import evaluate
from logic.loaders import load_requirement_mappings
from logic.models import FinalLabel


def test_yorkpress_golden():

    path = Path("data/gold/backend_yorkpress_evidence_mapping.yaml")

    mappings = load_requirement_mappings(path)

    result = evaluate(mappings)

    # LABEL
    assert result.label == FinalLabel.WEAK_MATCH

    # SUMMARY METRICS
    assert result.summary.must_coverage == pytest.approx(0.5)
    assert result.summary.nice_coverage == pytest.approx(0.0)

    assert result.summary.raw_score == pytest.approx(8.25)
    assert result.summary.normalized_score == pytest.approx(0.66)
    assert result.summary.final_score == pytest.approx(0.561)

    # MUST GAP SIGNALS
    
    assert result.summary.has_must_gap is True

    assert result.summary.unsupported_must_requirements == (
        "DEVOPS_AWARENESS_01",
        "CONTAINER_AWARE_01",
    )

    assert result.summary.abstained_must_requirements == ()

    # PENALTY
    assert result.summary.must_gap_penalty_multiplier == pytest.approx(0.85)

    # DECISION LOG
    assert len(result.decision_log) == 1

    log = result.decision_log[0]

    assert log.rule_id == "MUST_GAP_PENALTY"

    assert log.condition["unsupported_must_count"] == 2
    assert log.condition["unsupported_must_codes"] == (
        "DEVOPS_AWARENESS_01",
        "CONTAINER_AWARE_01",
    )

    assert log.condition["abstained_must_count"] == 0

    assert log.effect["penalty_multiplier"] == pytest.approx(0.85)
    assert log.effect["applied_to"] == "normalized_score"
    assert log.effect["resulting_score"] == pytest.approx(0.561)