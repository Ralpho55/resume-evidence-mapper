from dataclasses import dataclass
from enum import Enum
from typing import List, Optional


class RequirementImportance(str, Enum):
    MUST = "must"
    NICE = "nice"


class EvaluationStatus(str, Enum):
    SUPPORTED = "SUPPORTED"
    PARTIAL = "PARTIAL"
    UNSUPPORTED = "UNSUPPORTED"
    ABSTAIN = "ABSTAIN"


@dataclass(frozen=True)
class RequirementEvaluation:
    code: str
    importance: RequirementImportance
    status: EvaluationStatus
    points_awarded: float
    rationale: str


@dataclass(frozen=True)
class DecisionLogEntry:
    rule_id: str
    description: str
    affected_requirement: Optional[str]
    value: float


@dataclass(frozen=True)
class EvaluationSummary:
    must_coverage: float
    nice_coverage: float
    overall_score: float
    label: str
    must_gap_penalty_applied: bool


@dataclass(frozen=True)
class EvaluationResult:
    summary: EvaluationSummary
    requirements: List[RequirementEvaluation]
    decision_log: List[DecisionLogEntry]
