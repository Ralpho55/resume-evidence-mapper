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

        "why_current_evidence_is_weak":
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

        "why_current_evidence_is_weak":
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

        "why_current_evidence_is_weak":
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

        "why_current_evidence_is_weak":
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
    
    "API_DESIGN_01": {
        "upgrade_goal":
            "Demonstrate explicit ownership of API contract design, not only endpoint implementation.",

        "why_current_evidence_is_weak":
            "Current evidence shows API implementation, but not clear proof of designing request/response "
            "contracts, route structure, validation behavior, or versioning decisions.",

        "recommended_evidence": (
            "documented endpoint contract",
            "request and response schemas",
            "validation rules and error response format",
            "API route organization rationale",
            "sample API documentation or OpenAPI-style spec",
        ),

        "smallest_credible_project_step":
            "Document one backend project's API surface with endpoint purpose, input schema, output schema, "
            "validation behavior, and error responses.",

        "expected_status_after_upgrade": "SUPPORTED",

        "notes":
            "The requirement is satisfied more credibly by showing deliberate contract design decisions, "
            "not just the existence of routes."
    },

    "TESTING_INTEGRATION_01": {
        "upgrade_goal":
            "Demonstrate integration testing of real backend component interactions.",

        "why_current_evidence_is_weak":
            "Testing is implied, but there is no strong evidence of tests verifying interactions across "
            "multiple layers such as routes, services, persistence, or external integrations.",

        "recommended_evidence": (
            "integration tests for API endpoints",
            "tests covering request-to-service-to-database flow",
            "tests for error handling across component boundaries",
            "documented test setup using isolated fixtures or test database",
        ),

        "smallest_credible_project_step":
            "Add a small integration test suite for one backend project that exercises actual endpoint behavior "
            "through multiple layers and document what is being verified.",

        "expected_status_after_upgrade": "SUPPORTED",

        "notes":
            "Integration evidence should prove that components work together correctly, not only that isolated units pass."
    },

    "SYSTEM_DESIGN_01": {
        "upgrade_goal":
            "Demonstrate deliberate backend system design thinking and architectural reasoning.",

        "why_current_evidence_is_weak":
            "Current evidence suggests some architectural awareness, but does not clearly show explicit decisions "
            "about component boundaries, data flow, responsibilities, or tradeoffs.",

        "recommended_evidence": (
            "architecture diagram",
            "module responsibility breakdown",
            "data flow explanation",
            "design tradeoff notes",
            "reasoning about scalability, maintainability, or failure handling",
        ),

        "smallest_credible_project_step":
            "Create a short architecture note for one backend project explaining major components, "
            "their responsibilities, key data flows, and at least two design tradeoffs.",

        "expected_status_after_upgrade": "SUPPORTED",

        "notes":
            "For this project level, strong system design evidence is clear architecture reasoning, "
            "not necessarily distributed systems complexity."
    },

    "FRONTEND_INTEGRATION_01": {
        "upgrade_goal":
            "Demonstrate credible backend-to-frontend integration awareness at the interface boundary.",

        "why_current_evidence_is_weak":
            "The resume suggests backend work consumed by frontend clients, but does not explicitly document "
            "how backend contracts, payloads, or error behavior were shaped for frontend integration.",

        "recommended_evidence": (
            "documented API consumption by frontend client",
            "example request and response payloads",
            "CORS or client integration handling",
            "error contract examples used by UI",
            "notes on backend choices made to support frontend usability",
        ),

        "smallest_credible_project_step":
            "Add a short integration note to one project showing how the backend is consumed by a frontend, "
            "including payload shape, validation errors, and any client-facing design considerations.",

        "expected_status_after_upgrade": "SUPPORTED",

        "notes":
            "This requirement is about interface coordination and practical integration, not claiming frontend ownership."
    },

    "DEVOPS_AWARENESS_01": {
        "upgrade_goal":
            "Demonstrate practical awareness of deployment and delivery workflow fundamentals.",

        "why_current_evidence_is_weak":
            "Current evidence does not show deployment workflow knowledge, CI/CD usage, environment handling, "
            "or repeatable execution practices for backend projects.",

        "recommended_evidence": (
            "basic CI workflow",
            "test automation on push or pull request",
            "environment variable management",
            "deployment steps documentation",
            "runbook for local and staged execution",
        ),

        "smallest_credible_project_step":
            "Add a simple CI pipeline that runs tests for one backend project and document how the project is configured "
            "and executed across environments.",

        "expected_status_after_upgrade": "SUPPORTED",

        "notes":
            "For an early-career backend candidate, DevOps awareness means showing disciplined workflow understanding, "
            "not deep platform engineering."
    },

    "CONTAINER_AWARE_01": {
        "upgrade_goal":
            "Demonstrate practical container usage for backend project execution and consistency.",

        "why_current_evidence_is_weak":
            "There is currently no explicit evidence of Docker or container-based project setup, which leaves the "
            "candidate unable to prove familiarity with a common backend delivery tool.",

        "recommended_evidence": (
            "Dockerfile for backend service",
            "docker-compose setup for app and database",
            "containerized local development workflow",
            "README instructions for build and run steps",
        ),

        "smallest_credible_project_step":
            "Containerize one backend project with a Dockerfile and, if relevant, a compose file for its dependencies, "
            "then document how to run it reproducibly.",

        "expected_status_after_upgrade": "SUPPORTED",

        "notes":
            "The evidence should show the candidate can package and run a backend service consistently, not just mention Docker."
    },

}

FAMILY_FALLBACK_PLAYBOOK = {
    "API": {
        "why_current_evidence_is_weak":
            "Current evidence does not clearly demonstrate deliberate API contract design, validation behavior, or interface decisions.",
        "upgrade_goal":
            "Demonstrate explicit backend API design capability.",
        "recommended_evidence": (
            "documented endpoint contracts",
            "request and response schemas",
            "validation and error response rules",
            "API design notes or spec",
        ),
        "smallest_credible_project_step":
            "Document one backend API with endpoint purpose, input and output schemas, validation, and error handling.",
        "expected_status_after_upgrade": "SUPPORTED",
        "notes":
            "Family fallback guidance for API-related requirements.",
    },
    "TESTING": {
        "why_current_evidence_is_weak":
            "Current evidence does not clearly demonstrate systematic backend testing coverage.",
        "upgrade_goal":
            "Demonstrate stronger backend testing practice.",
        "recommended_evidence": (
            "unit or integration tests",
            "edge-case coverage",
            "documented test setup",
            "proof of repeatable test execution",
        ),
        "smallest_credible_project_step":
            "Add a focused test suite for one backend project and document what logic or interactions it verifies.",
        "expected_status_after_upgrade": "SUPPORTED",
        "notes":
            "Family fallback guidance for testing-related requirements.",
    },
    "SQL": {
        "why_current_evidence_is_weak":
            "Current evidence does not clearly demonstrate practical relational database usage or SQL reasoning.",
        "upgrade_goal":
            "Demonstrate applied SQL and relational design capability.",
        "recommended_evidence": (
            "schema design",
            "joins and filtering queries",
            "constraints or indexing choices",
            "documented SQL examples",
        ),
        "smallest_credible_project_step":
            "Add a small relational schema and several meaningful SQL queries to a backend project, then explain what they show.",
        "expected_status_after_upgrade": "SUPPORTED",
        "notes":
            "Family fallback guidance for SQL-related requirements.",
    },
    "SYSTEM": {
        "why_current_evidence_is_weak":
            "Current evidence does not clearly document architecture decisions, component boundaries, or system tradeoffs.",
        "upgrade_goal":
            "Demonstrate backend system design reasoning.",
        "recommended_evidence": (
            "architecture diagram",
            "component responsibility notes",
            "data flow explanation",
            "design tradeoff writeup",
        ),
        "smallest_credible_project_step":
            "Write a short architecture note for one backend project covering components, responsibilities, flows, and tradeoffs.",
        "expected_status_after_upgrade": "SUPPORTED",
        "notes":
            "Family fallback guidance for system-design-related requirements.",
    },
    "DEVOPS": {
        "why_current_evidence_is_weak":
            "Current evidence does not demonstrate deployment workflow, automation, or environment management practices.",
        "upgrade_goal":
            "Demonstrate practical delivery workflow awareness.",
        "recommended_evidence": (
            "CI workflow",
            "automated test execution",
            "environment configuration handling",
            "deployment or run instructions",
        ),
        "smallest_credible_project_step":
            "Add a simple CI pipeline to one backend project and document how it is configured and run.",
        "expected_status_after_upgrade": "SUPPORTED",
        "notes":
            "Family fallback guidance for DevOps-related requirements.",
    },
    "CONTAINER": {
        "why_current_evidence_is_weak":
            "Current evidence does not demonstrate containerized backend execution or packaging.",
        "upgrade_goal":
            "Demonstrate practical container usage for backend projects.",
        "recommended_evidence": (
            "Dockerfile",
            "compose configuration if needed",
            "containerized run workflow",
            "README run instructions",
        ),
        "smallest_credible_project_step":
            "Containerize one backend project and document how to build and run it consistently.",
        "expected_status_after_upgrade": "SUPPORTED",
        "notes":
            "Family fallback guidance for container-related requirements.",
    },
    "WEB_SECURITY": {
        "why_current_evidence_is_weak":
            "Current evidence does not clearly demonstrate backend security protections or implementation decisions.",
        "upgrade_goal":
            "Demonstrate practical backend security implementation.",
        "recommended_evidence": (
            "authentication or authorization flow",
            "input validation",
            "security mitigation notes",
            "documented secure handling choices",
        ),
        "smallest_credible_project_step":
            "Add authentication and request validation to one backend project and document the protections implemented.",
        "expected_status_after_upgrade": "SUPPORTED",
        "notes":
            "Family fallback guidance for security-related requirements.",
    },
    "FRONTEND": {
        "why_current_evidence_is_weak":
            "Current evidence does not clearly show backend-to-frontend interface coordination or client-facing contract design.",
        "upgrade_goal":
            "Demonstrate practical backend integration support for frontend clients.",
        "recommended_evidence": (
            "example payloads",
            "documented client-facing API behavior",
            "error contract examples",
            "integration notes",
        ),
        "smallest_credible_project_step":
            "Document how one backend API is consumed by a frontend, including payloads, validation errors, and integration considerations.",
        "expected_status_after_upgrade": "SUPPORTED",
        "notes":
            "Family fallback guidance for frontend-integration-related requirements.",
    },
}



