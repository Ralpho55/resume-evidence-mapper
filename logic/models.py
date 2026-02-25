from dataclasses import dataclass
from enum import Enum
from typing import Tuple, Dict, Any


class RequirementImportance(str, Enum):
    MUST = "MUST"
    NICE = "NICE"


class EvaluationStatus(str, Enum):
    SUPPORTED = "SUPPORTED"
    PARTIAL = "PARTIAL"
    UNSUPPORTED = "UNSUPPORTED"
    ABSTAIN = "ABSTAIN"

class FinalLabel(str, Enum):
    STRONG_MATCH = "STRONG_MATCH"
    BORDERLINE = "BORDERLINE"
    WEAK_MATCH = "WEAK_MATCH"

@dataclass(frozen=True)
class RequirementMapping:
    code: str
    importance: RequirementImportance
    status: EvaluationStatus
    rationale: str
    evidence_ids: Tuple[str, ...]



@dataclass(frozen=True)
class RequirementEvaluation:
    code: str
    importance: RequirementImportance
    status: EvaluationStatus
    points_awarded: float
    evidence_ids: Tuple[str, ...]
    rationale: str


@dataclass(frozen=True)
class DecisionLogEntry:
    rule_id: str
    condition: Dict[str, Any]
    effect: Dict[str, Any]
    description: str


@dataclass(frozen=True)
class EvaluationSummary:
    must_coverage: float
    nice_coverage: float
    raw_score: float
    normalized_score: float
    has_must_gap: bool
    unsupported_must_requirements: Tuple[str, ...]
    abstained_must_requirements: Tuple[str, ...]
    must_gap_penalty_multiplier: float 
    final_score: float


@dataclass(frozen=True)
class EvaluationResult:
    evaluations: Tuple[RequirementEvaluation, ...]
    summary: EvaluationSummary
    decision_log: Tuple[DecisionLogEntry, ...]
    label: FinalLabel
