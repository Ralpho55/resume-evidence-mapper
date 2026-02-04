from .models import RequirementImportance, EvaluationStatus

# Points per requirement
SCORING_TABLE = {
    RequirementImportance.MUST: {
        EvaluationStatus.SUPPORTED: 1.0,
        EvaluationStatus.PARTIAL: 0.5,
        EvaluationStatus.UNSUPPORTED: 0.0,
        EvaluationStatus.ABSTAIN: 0.0,
    },
    RequirementImportance.NICE: {
        EvaluationStatus.SUPPORTED: 0.5,
        EvaluationStatus.PARTIAL: 0.25,
        EvaluationStatus.UNSUPPORTED: 0.0,
        EvaluationStatus.ABSTAIN: 0.0,
    },
}

# Penalties
MUST_GAP_PENALTY_MULTIPLIER = 0.85

# Label thresholds
LABEL_THRESHOLDS = {
    "STRONG_MATCH": {
        "min_must_coverage": 0.85,
        "min_score": 0.75,
        "allow_must_gap": False,
    },
    "BORDERLINE": {
        "min_must_coverage": 0.65,
        "min_score": 0.55,
        "allow_must_gap": True,
    },
}
