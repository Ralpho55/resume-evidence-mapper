"""
Upgrade playbook for requirement gaps.

Each entry defines:
- why the requirement matters
- what upgrade goal should be achieved
- what evidence would credibly support the requirement
- the smallest realistic step to upgrade the evidence

This dictionary is intentionally small in v1.
It only includes requirements that currently appear as PARTIAL in the Bayt evaluation.
"""

UPGRADE_PLAYBOOK = {

    "WEB_SECURITY_01": {
        "upgrade_goal":
            "Demonstrate explicit backend security implementation beyond coursework exposure.",

        "why_current_evidence_is_partial":
            "Current evidence shows coursework-level exposure but no clear implementation "
            "of authentication, request validation, or other backend security protections.",

        "recommended_evidence": (
            "authentication flow implementation",
            "password hashing or token/session handling",
            "input validation for API requests",
            "security section in project README explaining mitigations",
        ),

        "smallest_credible_project_step":
            "Add authentication and request validation to a backend project and document "
            "the security decisions and risks addressed.",

        "expected_status_after_upgrade": "SUPPORTED",

        "notes":
            "Backend roles expect developers to understand common security risks and "
            "show evidence of implementing basic protections."
    },


    "CODE_QUALITY_01": {
        "upgrade_goal":
            "Demonstrate maintainable backend code structure and explicit quality practices.",

        "why_current_evidence_is_partial":
            "Projects demonstrate backend implementation but lack explicit evidence of "
            "maintainability practices such as refactoring, structure decisions, or "
            "quality-oriented documentation.",

        "recommended_evidence": (
            "refactored module structure",
            "clear separation of responsibilities across modules",
            "validation models or typed structures",
            "tests around core business logic",
            "documentation explaining code organization decisions",
        ),

        "smallest_credible_project_step":
            "Refactor one backend module to improve structure, add validation or type "
            "models, include tests for core logic, and document why the structure "
            "improves maintainability.",

        "expected_status_after_upgrade": "SUPPORTED",

        "notes":
            "Quality evidence should show deliberate design and maintainability thinking, "
            "not just working code."
    },


    "TESTING_UNIT_01": {
        "upgrade_goal":
            "Show systematic unit testing of backend logic.",

        "why_current_evidence_is_partial":
            "Testing is mentioned but not strongly evidenced with clearly structured "
            "unit tests covering important logic paths.",

        "recommended_evidence": (
            "unit tests targeting evaluator logic",
            "tests covering edge cases and failure scenarios",
            "tests validating deterministic rule behavior",
        ),

        "smallest_credible_project_step":
            "Expand unit tests around the evaluator or scoring rules to cover edge cases "
            "and confirm deterministic behavior.",

        "expected_status_after_upgrade": "SUPPORTED",

        "notes":
            "Testing should demonstrate the ability to isolate logic and verify expected behavior."
    },


    "SQL_CORE_01": {
        "upgrade_goal":
            "Demonstrate practical relational database usage and SQL reasoning.",

        "why_current_evidence_is_partial":
            "Relational exposure exists but does not clearly show the candidate writing "
            "and reasoning about SQL queries or schema design.",

        "recommended_evidence": (
            "relational database schema",
            "SQL queries using joins and filters",
            "constraints or indexing decisions",
            "example queries solving real retrieval problems",
        ),

        "smallest_credible_project_step":
            "Add a relational schema and several meaningful SQL queries to a project, "
            "then document what each query demonstrates.",

        "expected_status_after_upgrade": "SUPPORTED",

        "notes":
            "Backend roles typically expect direct interaction with relational databases."
    },

}