from dataclasses import dataclass
from typing import Tuple

from .models import RequirementImportance, EvaluationStatus, FinalLabel


@dataclass(frozen=True)
class GapUpgradeItem:
    requirement_code: str
    importance: RequirementImportance
    current_status: EvaluationStatus
    priority: str
    why_it_matters: str
    upgrade_goal: str
    recommended_evidence: Tuple[str, ...]
    smallest_credible_project_step: str
    expected_status_after_upgrade: EvaluationStatus
    notes: str


@dataclass(frozen=True)
class GapUpgradePlan:
    target_job_id: str
    current_label: FinalLabel
    highest_priority_gaps: Tuple[GapUpgradeItem, ...]
    quick_wins: Tuple[GapUpgradeItem, ...]
    longer_term_gaps: Tuple[GapUpgradeItem, ...]
    summary: str