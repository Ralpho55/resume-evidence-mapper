from typing import Dict, List

from .models import (
    RequirementImportance,
    EvaluationStatus,
    RequirementEvaluation,
    DecisionLogEntry,
    EvaluationSummary,
    EvaluationResult,
)

from .rules import SCORING_TABLE, MUST_GAP_PENALTY_MULTIPLIER, LABEL_THRESHOLDS

def evaluate_requirements(
    mapped_requirements: List[Dict],
) -> List[RequirementEvaluation]:
    evaluations: List[RequirementEvaluation] = []

    for req in mapped_requirements:
        importance = RequirementImportance(req["importance"])
        status = EvaluationStatus(req["status"])

        points = SCORING_TABLE[importance][status]

        evaluations.append(
            RequirementEvaluation(
                code=req["code"],
                importance=importance,
                status=status,
                points_awarded=points,
                rationale=req.get("rationale", ""),
            )
        )

    return evaluations

    
def compute_coverage(evaluations: List[RequirementEvaluation]):
    must_evals = [e for e in evaluations if e.importance == RequirementImportance.MUST]
    nice_evals = [e for e in evaluations if e.importance == RequirementImportance.NICE]

    must_points = sum(e.points_awarded for e in must_evals)
    max_must_points = len(must_evals)

    nice_points = sum(e.points_awarded for e in nice_evals)
    max_nice_points = len(nice_evals) * 0.5

    must_coverage = must_points / max_must_points if max_must_points else 1.0
    nice_coverage = nice_points / max_nice_points if max_nice_points else 0.0

    must_gap_exists = any(
        e.status in {EvaluationStatus.UNSUPPORTED, EvaluationStatus.ABSTAIN}
        for e in must_evals
    )

    return must_coverage, nice_coverage, must_gap_exists

def apply_penalties_and_label(
    must_coverage: float,
    nice_coverage: float,
    raw_score: float,
    must_gap_exists: bool,
):
    decision_log: List[DecisionLogEntry] = []
    final_score = raw_score

    if must_gap_exists:
        final_score *= MUST_GAP_PENALTY_MULTIPLIER
        decision_log.append(
            DecisionLogEntry(
                rule_id="MUST_GAP_PENALTY",
                description="At least one MUST requirement is UNSUPPORTED or ABSTAIN",
                affected_requirement=None,
                value=MUST_GAP_PENALTY_MULTIPLIER,
            )
        )

    # Determine label
    label = "WEAK_MATCH"
    for name, rule in LABEL_THRESHOLDS.items():
        if must_coverage >= rule["min_must_coverage"] and final_score >= rule["min_score"]:
            if rule["allow_must_gap"] or not must_gap_exists:
                label = name
                break

    return final_score, label, decision_log

def evaluate(mapped_requirements: List[Dict]) -> EvaluationResult:
    evaluations = evaluate_requirements(mapped_requirements)

    must_coverage, nice_coverage, must_gap_exists = compute_coverage(evaluations)

    raw_score = sum(e.points_awarded for e in evaluations)

    final_score, label, decision_log = apply_penalties_and_label(
        must_coverage,
        nice_coverage,
        raw_score,
        must_gap_exists,
    )

    summary = EvaluationSummary(
        must_coverage=must_coverage,
        nice_coverage=nice_coverage,
        overall_score=final_score,
        label=label,
        must_gap_penalty_applied=must_gap_exists,
    )

    return EvaluationResult(
        summary=summary,
        requirements=evaluations,
        decision_log=decision_log,
    )


