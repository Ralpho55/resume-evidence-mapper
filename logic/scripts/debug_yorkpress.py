from pathlib import Path
import sys

# Ensure project root is on sys.path so `logic` can be imported
ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from logic.evaluator import evaluate
from logic.loaders import load_requirement_mappings


path = ROOT / "data" / "gold" / "backend_yorkpress_evidence_mapping.yaml"

mappings = load_requirement_mappings(path)

result = evaluate(mappings)

print(result.summary)
print(result.label)
print(result.decision_log)