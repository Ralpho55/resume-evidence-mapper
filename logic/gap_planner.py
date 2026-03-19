from .models import RequirementImportance, EvaluationStatus, RequirementEvaluation, EvaluationResult
from .planner_models import GapUpgradeItem, GapUpgradePlan
from .upgrade_playbook import UPGRADE_PLAYBOOK, FAMILY_FALLBACK_PLAYBOOK


def assign_gap_priority(
    importance: RequirementImportance,
    status: EvaluationStatus,
) -> str:
    if status == EvaluationStatus.SUPPORTED:
        raise ValueError("SUPPORTED requirements should not be assigned a gap priority.")

    if importance == RequirementImportance.MUST:
        return "HIGH_PRIORITY"

    if importance == RequirementImportance.NICE and status == EvaluationStatus.PARTIAL:
        return "QUICK_WIN"

    return "LONGER_TERM"

def build_gap_upgrade_item(
    evaluation: RequirementEvaluation,
    priority: str,
    playbook_entry: dict,
) -> GapUpgradeItem:
    return GapUpgradeItem(
        requirement_code = evaluation.code,
        importance = evaluation.importance,
        current_status= evaluation.status,
        priority = priority,
        why_it_matters=playbook_entry["why_current_evidence_is_weak"],
        upgrade_goal=playbook_entry["upgrade_goal"],
        recommended_evidence=tuple(playbook_entry["recommended_evidence"]),
        smallest_credible_project_step=playbook_entry["smallest_credible_project_step"],
        expected_status_after_upgrade=EvaluationStatus[
            playbook_entry["expected_status_after_upgrade"]
        ],
        notes=playbook_entry["notes"],
    )

def get_requirement_family(requirement_code: str) -> str | None:
    if requirement_code.startswith("WEB_SECURITY_"):
        return "WEB_SECURITY"

    prefix = requirement_code.split("_", 1)[0]
    if prefix in FAMILY_FALLBACK_PLAYBOOK:
        return prefix

    return None


def resolve_playbook_entry(evaluation: RequirementEvaluation) -> dict:
    exact_entry = UPGRADE_PLAYBOOK.get(evaluation.code)
    if exact_entry:
        return exact_entry

    family = get_requirement_family(evaluation.code)
    if family:
        return FAMILY_FALLBACK_PLAYBOOK[family]

    return {
        "why_current_evidence_is_weak":
            "Current evidence does not sufficiently support this requirement.",
        "upgrade_goal":
            f"Demonstrate capability for requirement {evaluation.code}.",
        "recommended_evidence": (
            "concrete implementation",
            "documentation explaining the approach",
            "tests, usage, or outputs showing correctness",
        ),
        "smallest_credible_project_step":
            "Add a small but complete example demonstrating this requirement in a backend project.",
        "expected_status_after_upgrade": "SUPPORTED",
        "notes":
            "Generic fallback guidance used because no exact or family-specific playbook entry exists.",
    }

def build_gap_upgrade_plan(job_id: str,
    evaluation_result: EvaluationResult,
) -> GapUpgradePlan:
    highest_priority_gaps = []
    quick_wins = []
    longer_term_gaps = []
    for evaluation in evaluation_result.evaluations:
        if evaluation.status == EvaluationStatus.SUPPORTED:
            continue
        priority = assign_gap_priority(evaluation.importance, evaluation.status)
        playbook_entry = resolve_playbook_entry(evaluation)
        gap_upgrade_item = build_gap_upgrade_item(evaluation, priority, playbook_entry)
        if priority == "HIGH_PRIORITY":
            highest_priority_gaps.append(gap_upgrade_item)
        elif priority == "QUICK_WIN":
            quick_wins.append(gap_upgrade_item)
        else:
            longer_term_gaps.append(gap_upgrade_item)
    summary = (
        f"Current label: {evaluation_result.label.value}. "
        f"Highest-priority gaps: {len(highest_priority_gaps)}. "
        f"Quick wins: {len(quick_wins)}. "
        f"Longer-term gaps: {len(longer_term_gaps)}."
    )
    return GapUpgradePlan(
        target_job_id=job_id,
        current_label=evaluation_result.label,
        highest_priority_gaps=tuple(highest_priority_gaps),
        quick_wins=tuple(quick_wins),
        longer_term_gaps=tuple(longer_term_gaps),
        summary=summary,
    )

