from typing import Dict, List, Tuple

from .models import (
    RequirementImportance,
    EvaluationStatus,
    FinalLabel,
    RequirementMapping,
    RequirementEvaluation,
    DecisionLogEntry,
    EvaluationSummary,
    EvaluationResult,
)

from .rules import SCORING_TABLE, MUST_GAP_PENALTY_MULTIPLIER, LABEL_THRESHOLDS


def score_requirement(mapping: RequirementMapping) -> RequirementEvaluation:
    points = SCORING_TABLE[mapping.importance][mapping.status]

    return RequirementEvaluation(
        code=mapping.code,
        importance=mapping.importance,
        status=mapping.status,
        points_awarded=points,
        evidence_ids=mapping.evidence_ids,
        rationale=mapping.rationale,
    )

def compute_summary(
    evaluations: Tuple[RequirementEvaluation, ...]
) -> EvaluationSummary:

    must_total = sum(
        1 for e in evaluations
        if e.importance == RequirementImportance.MUST
    )

    nice_total = sum(
        1 for e in evaluations
        if e.importance == RequirementImportance.NICE
    )

    must_supported_total = sum(
        1 for e in evaluations
        if e.importance == RequirementImportance.MUST
        and e.status == EvaluationStatus.SUPPORTED
    )

    nice_supported_total = sum(
        1 for e in evaluations
        if e.importance == RequirementImportance.NICE
        and e.status == EvaluationStatus.SUPPORTED
    )

    must_coverage = 1.0 if must_total == 0 else must_supported_total / must_total
    nice_coverage = 1.0 if nice_total == 0 else nice_supported_total / nice_total

    raw_score = sum(e.points_awarded for e in evaluations)

    max_possible_score = (must_total * 1.0) + (nice_total * 0.5)

    normalized_score = 1.0 if max_possible_score == 0 else (raw_score / max_possible_score)


    unsupported_must_requirements = tuple(
        e.code for e in evaluations
        if e.importance == RequirementImportance.MUST
        and e.status == EvaluationStatus.UNSUPPORTED
    )

    abstained_must_requirements = tuple(
        e.code for e in evaluations
        if e.importance == RequirementImportance.MUST
        and e.status == EvaluationStatus.ABSTAIN
    )

    has_must_gap = (
        len(unsupported_must_requirements) > 0
        or len(abstained_must_requirements) > 0
    )


    return EvaluationSummary(
        must_coverage=must_coverage,
        nice_coverage=nice_coverage,
        raw_score=raw_score,
        normalized_score=normalized_score,
        has_must_gap=has_must_gap,
        unsupported_must_requirements=unsupported_must_requirements,
        abstained_must_requirements=abstained_must_requirements,
        must_gap_penalty_multiplier=1.0,
        final_score=normalized_score,
    )
def apply_must_gap_penalty(
    summary: EvaluationSummary) -> Tuple[EvaluationSummary, Tuple[DecisionLogEntry, ...]]:
    if not summary.has_must_gap:
        return summary, ()
    else:
        updated_summary = EvaluationSummary(
            must_coverage=summary.must_coverage,
            nice_coverage=summary.nice_coverage,
            raw_score=summary.raw_score,
            normalized_score=summary.normalized_score,
            has_must_gap=summary.has_must_gap,
            unsupported_must_requirements=summary.unsupported_must_requirements,
            abstained_must_requirements=summary.abstained_must_requirements,
            must_gap_penalty_multiplier=MUST_GAP_PENALTY_MULTIPLIER,
            final_score=summary.normalized_score * MUST_GAP_PENALTY_MULTIPLIER,
        )
        log_entry = DecisionLogEntry(
            rule_id="MUST_GAP_PENALTY",
            condition={
                "unsupported_must_count": len(summary.unsupported_must_requirements),
                "unsupported_must_codes": summary.unsupported_must_requirements,
                "abstained_must_count": len(summary.abstained_must_requirements),
                "abstained_must_codes": summary.abstained_must_requirements,
            },
            effect={"penalty_multiplier": MUST_GAP_PENALTY_MULTIPLIER, 
            "applied_to": "normalized_score",
            "resulting_score": updated_summary.final_score,
            },
            description="Applied MUST gap penalty due to unsupported or abstained MUST requirements.",
        )
        return updated_summary, (log_entry,)

def assign_label(summary: EvaluationSummary) -> FinalLabel:

    # STRONG_MATCH
    if (
        summary.must_coverage >= 0.85
        and summary.final_score >= 0.75
        and len(summary.unsupported_must_requirements) == 0
    ):
        return FinalLabel.STRONG_MATCH

    # BORDERLINE
    if (
        summary.must_coverage >= 0.65
        and summary.final_score >= 0.55
    ):
        return FinalLabel.BORDERLINE

    # WEAK_MATCH
    return FinalLabel.WEAK_MATCH

def evaluate(mappings: Tuple[RequirementMapping, ...]) -> EvaluationResult:
    evaluations = tuple(score_requirement(m) for m in mappings)
    summary = compute_summary(evaluations)
    summary, log_entries = apply_must_gap_penalty(summary)
    label = assign_label(summary)
    return EvaluationResult(
        evaluations=evaluations,
        summary=summary,
        decision_log = log_entries,
        label=label,
    )

