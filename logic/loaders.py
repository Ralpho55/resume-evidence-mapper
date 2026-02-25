import yaml
from pathlib import Path
from typing import Tuple

from .models import (
    RequirementMapping,
    RequirementImportance,
    EvaluationStatus,
)


def load_requirement_mappings(
    path: Path,
) -> Tuple[RequirementMapping, ...]:

    with path.open("r", encoding="utf-8") as f:
        data = yaml.safe_load(f)

    evidence_items = data.get("evidence_links", []) if isinstance(data, dict) else data

    return tuple(
        RequirementMapping(
            code=item["code"],
            importance=RequirementImportance(item["importance"]),
            status=EvaluationStatus(item["status"]),
            evidence_ids=tuple(item["evidence_ids"]),
            rationale=item["rationale"],
        )
        for item in evidence_items
    )