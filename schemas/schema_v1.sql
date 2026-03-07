-- schema_v1.sql
-- Evidence-Bound Resume–Job Alignment Auditor
-- Postgres schema v1 (deterministic + auditable)
--
-- Notes:
-- - Uses UUID primary keys (pgcrypto).
-- - Stores evaluation outputs append-only (audit friendly).
-- - Enforces core integrity via enums, FKs, UNIQUE, and CHECK constraints.

BEGIN;


-- Extensions
CREATE EXTENSION IF NOT EXISTS pgcrypto;

-- ENUM types

DO $$
BEGIN
    IF NOT EXISTS (SELECT 1 FROM pg_type WHERE typname = 'requirement_importance') THEN
        CREATE TYPE requirement_importance AS ENUM ('MUST', 'NICE');
    END IF;

    IF NOT EXISTS (SELECT 1 FROM pg_type WHERE typname = 'evaluation_status') THEN
        CREATE TYPE evaluation_status AS ENUM ('SUPPORTED', 'PARTIAL', 'UNSUPPORTED', 'ABSTAIN');
    END IF;

    IF NOT EXISTS (SELECT 1 FROM pg_type WHERE typname = 'final_label') THEN
        CREATE TYPE final_label AS ENUM ('STRONG_MATCH', 'BORDERLINE', 'WEAK_MATCH');
    END IF;

    IF NOT EXISTS (SELECT 1 FROM pg_type WHERE typname = 'mapping_confidence') THEN
        CREATE TYPE mapping_confidence AS ENUM ('EXPLICIT', 'IMPLIED');
    END IF;

    IF NOT EXISTS (SELECT 1 FROM pg_type WHERE typname = 'evidence_type') THEN
        CREATE TYPE evidence_type AS ENUM ('INTERNSHIP', 'ACADEMIC_PROJECT', 'APPLIED_PROJECT', 'EDUCATION');
    END IF;

    IF NOT EXISTS (SELECT 1 FROM pg_type WHERE typname = 'evidence_strength') THEN
        CREATE TYPE evidence_strength AS ENUM ('LOW', 'MEDIUM', 'HIGH');
    END IF;
END $$;

-- Layer 1: Global taxonomy

-- Canonical requirement taxonomy (one row per normalized code)
CREATE TABLE IF NOT EXISTS requirement (
    requirement_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    code TEXT NOT NULL UNIQUE,
    category TEXT NOT NULL,
    description TEXT NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

-- Layer 2: Jobs + job-specific requirement mapping

-- Job posting / role container (e.g., JD005)
CREATE TABLE IF NOT EXISTS job (
    job_id TEXT PRIMARY KEY,
    title TEXT,
    company TEXT,
    location TEXT,
    work_mode TEXT,
    seniority TEXT,
    role_cluster TEXT,
    source TEXT,
    notes TEXT,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

-- Job-specific requirement instantiation (importance + mapping confidence + rationale)
CREATE TABLE IF NOT EXISTS job_requirement (
    job_requirement_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    job_id TEXT NOT NULL REFERENCES job(job_id) ON DELETE CASCADE,
    requirement_id UUID NOT NULL REFERENCES requirement(requirement_id) ON DELETE RESTRICT,

    importance requirement_importance NOT NULL,
    confidence mapping_confidence NOT NULL,
    rationale TEXT NOT NULL,

    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),

    CONSTRAINT uq_job_requirement UNIQUE (job_id, requirement_id)
);

CREATE INDEX IF NOT EXISTS ix_job_requirement_job_id ON job_requirement(job_id);
CREATE INDEX IF NOT EXISTS ix_job_requirement_requirement_id ON job_requirement(requirement_id);


-- Layer 3: Candidate + evidence inventory

CREATE TABLE IF NOT EXISTS candidate (
    candidate_id TEXT PRIMARY KEY,          -- e.g., CAND_001
    name TEXT,
    degree TEXT,
    institution TEXT,
    graduation TEXT,                         -- kept as text (often "June 2025")
    gpa NUMERIC(3,2),
    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE IF NOT EXISTS evidence_item (
    evidence_item_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    candidate_id TEXT NOT NULL REFERENCES candidate(candidate_id) ON DELETE CASCADE,

    external_evidence_id TEXT NOT NULL UNIQUE,  -- e.g., E001
    type evidence_type NOT NULL,

    title TEXT NOT NULL,
    organization TEXT,
    timeframe TEXT,
    domain TEXT[],                              
    technologies TEXT[],                         

    strength evidence_strength,
    artifacts_available BOOLEAN NOT NULL DEFAULT FALSE,
    description TEXT,

    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE INDEX IF NOT EXISTS ix_evidence_item_candidate_id ON evidence_item(candidate_id);


-- Layer 4: Policy + evaluation outputs

-- Versioned deterministic scoring policy
CREATE TABLE IF NOT EXISTS policy (
    policy_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    version TEXT NOT NULL UNIQUE,

    -- points (mirrors scoring table)
    must_supported_points NUMERIC(4,2) NOT NULL,
    must_partial_points   NUMERIC(4,2) NOT NULL,
    nice_supported_points NUMERIC(4,2) NOT NULL,
    nice_partial_points   NUMERIC(4,2) NOT NULL,

    -- penalties
    must_gap_penalty_multiplier NUMERIC(4,3) NOT NULL CHECK (must_gap_penalty_multiplier > 0 AND must_gap_penalty_multiplier <= 1),

    -- thresholds
    strong_min_must_coverage NUMERIC(5,4) NOT NULL CHECK (strong_min_must_coverage >= 0 AND strong_min_must_coverage <= 1),
    strong_min_score         NUMERIC(5,4) NOT NULL CHECK (strong_min_score >= 0 AND strong_min_score <= 1),
    borderline_min_must_coverage NUMERIC(5,4) NOT NULL CHECK (borderline_min_must_coverage >= 0 AND borderline_min_must_coverage <= 1),
    borderline_min_score         NUMERIC(5,4) NOT NULL CHECK (borderline_min_score >= 0 AND borderline_min_score <= 1),

    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

-- One deterministic run of the evaluator (append-only)
CREATE TABLE IF NOT EXISTS evaluation (
    evaluation_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),

    job_id TEXT NOT NULL REFERENCES job(job_id) ON DELETE RESTRICT,
    candidate_id TEXT NOT NULL REFERENCES candidate(candidate_id) ON DELETE RESTRICT,
    policy_id UUID NOT NULL REFERENCES policy(policy_id) ON DELETE RESTRICT,

    raw_score NUMERIC(8,3) NOT NULL CHECK (raw_score >= 0),

    normalized_score NUMERIC(5,4) NOT NULL CHECK (normalized_score >= 0 AND normalized_score <= 1),
    must_coverage     NUMERIC(5,4) NOT NULL CHECK (must_coverage >= 0 AND must_coverage <= 1),
    nice_coverage     NUMERIC(5,4) NOT NULL CHECK (nice_coverage >= 0 AND nice_coverage <= 1),

    has_must_gap BOOLEAN NOT NULL,
    must_gap_penalty_multiplier NUMERIC(4,3) NOT NULL CHECK (must_gap_penalty_multiplier > 0 AND must_gap_penalty_multiplier <= 1),

    final_score NUMERIC(5,4) NOT NULL CHECK (final_score >= 0 AND final_score <= 1),
    label final_label NOT NULL,

    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),

    -- final_score should not exceed normalized_score if penalty_multiplier <= 1
    CONSTRAINT ck_final_le_normalized CHECK (final_score <= normalized_score + 0.0001)
);

CREATE INDEX IF NOT EXISTS ix_evaluation_job_id ON evaluation(job_id);
CREATE INDEX IF NOT EXISTS ix_evaluation_candidate_id ON evaluation(candidate_id);
CREATE INDEX IF NOT EXISTS ix_evaluation_policy_id ON evaluation(policy_id);

-- Per-requirement evaluation outcome inside a run
CREATE TABLE IF NOT EXISTS requirement_evaluation (
    requirement_evaluation_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),

    evaluation_id UUID NOT NULL REFERENCES evaluation(evaluation_id) ON DELETE CASCADE,
    job_requirement_id UUID NOT NULL REFERENCES job_requirement(job_requirement_id) ON DELETE RESTRICT,

    status evaluation_status NOT NULL,
    points_awarded NUMERIC(4,2) NOT NULL CHECK (points_awarded >= 0),
    rationale TEXT NOT NULL,

    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),

    CONSTRAINT uq_eval_jobreq UNIQUE (evaluation_id, job_requirement_id)
);

CREATE INDEX IF NOT EXISTS ix_requirement_evaluation_evaluation_id ON requirement_evaluation(evaluation_id);
CREATE INDEX IF NOT EXISTS ix_requirement_evaluation_job_requirement_id ON requirement_evaluation(job_requirement_id);

-- Join table: which evidence items were cited for a given requirement evaluation
CREATE TABLE IF NOT EXISTS requirement_evaluation_evidence (
    requirement_evaluation_id UUID NOT NULL REFERENCES requirement_evaluation(requirement_evaluation_id) ON DELETE CASCADE,
    evidence_item_id UUID NOT NULL REFERENCES evidence_item(evidence_item_id) ON DELETE RESTRICT,
    PRIMARY KEY (requirement_evaluation_id, evidence_item_id)
);

CREATE INDEX IF NOT EXISTS ix_req_eval_evidence_evidence_item_id ON requirement_evaluation_evidence(evidence_item_id);

-- Decision log entries emitted by scoring/policy rules (auditable trace)
CREATE TABLE IF NOT EXISTS decision_log_entry (
    decision_log_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    evaluation_id UUID NOT NULL REFERENCES evaluation(evaluation_id) ON DELETE CASCADE,

    rule_id TEXT NOT NULL,
    condition_json JSONB NOT NULL,
    effect_json JSONB NOT NULL,
    description TEXT NOT NULL,

    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE INDEX IF NOT EXISTS ix_decision_log_entry_evaluation_id ON decision_log_entry(evaluation_id);
CREATE INDEX IF NOT EXISTS ix_decision_log_entry_rule_id ON decision_log_entry(rule_id);

COMMIT;
