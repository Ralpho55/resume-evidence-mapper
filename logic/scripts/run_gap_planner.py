from pathlib import Path
import sys

# Ensure project root is on sys.path so `logic` can be imported
ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from logic.evaluator import evaluate
from logic.loaders import load_requirement_mappings
from logic.gap_planner import build_gap_upgrade_plan



def print_plan(plan) -> None:
    print("\n=== GAP UPGRADE PLAN ===")
    print(f"Job ID: {plan.target_job_id}")
    print(f"Current Label: {plan.current_label.value}")
    print(plan.summary)

    print("\nHIGH PRIORITY")
    if not plan.highest_priority_gaps:
        print("- None")
    else:
        for item in plan.highest_priority_gaps:
            print(f"- {item.requirement_code}")
            print(f"  Goal: {item.upgrade_goal}")
            print(f"  Smallest step: {item.smallest_credible_project_step}")

    print("\nQUICK WINS")
    if not plan.quick_wins:
        print("- None")
    else:
        for item in plan.quick_wins:
            print(f"- {item.requirement_code}")
            print(f"  Goal: {item.upgrade_goal}")
            print(f"  Smallest step: {item.smallest_credible_project_step}")

    print("\nLONGER TERM")
    if not plan.longer_term_gaps:
        print("- None")
    else:
        for item in plan.longer_term_gaps:
            print(f"- {item.requirement_code}")
            print(f"  Goal: {item.upgrade_goal}")
            print(f"  Smallest step: {item.smallest_credible_project_step}")

#path = ROOT / "data" / "gold" / "backend_yorkpress_evidence_mapping.yaml"
path = ROOT / "data" / "gold" / "backend_bayt_evidence_mapping.yaml"



mappings = load_requirement_mappings(path)

result = evaluate(mappings)

#plan = build_gap_upgrade_plan("JD003", result)
plan = build_gap_upgrade_plan("JD005", result)


print("=== EVALUATION RESULT ===")
print(f"Label: {result.label.value}")
print(f"Final Score: {result.summary.final_score:.3f}")
print(f"Must Coverage: {result.summary.must_coverage:.3f}")
print(f"Nice Coverage: {result.summary.nice_coverage:.3f}")

print_plan(plan)
