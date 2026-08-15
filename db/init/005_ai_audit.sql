CREATE TABLE IF NOT EXISTS ai.tasks (
    id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    task_type text NOT NULL,
    status text NOT NULL DEFAULT 'created',
    requested_by text,
    prompt_hash text,
    model_route text,
    metadata jsonb NOT NULL DEFAULT '{}'::jsonb,
    created_at timestamptz NOT NULL DEFAULT now(),
    started_at timestamptz,
    finished_at timestamptz
);

CREATE TABLE IF NOT EXISTS ai.memories (
    id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    project text,
    memory_type text NOT NULL,
    title text NOT NULL,
    content text NOT NULL,
    qdrant_point_id text,
    confidence numeric(5,4),
    approved boolean NOT NULL DEFAULT false,
    source_refs jsonb NOT NULL DEFAULT '[]'::jsonb,
    created_at timestamptz NOT NULL DEFAULT now(),
    updated_at timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE IF NOT EXISTS ai.decisions (
    id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    project text,
    subject text NOT NULL,
    decision text NOT NULL,
    rationale text,
    status text NOT NULL DEFAULT 'active',
    source_refs jsonb NOT NULL DEFAULT '[]'::jsonb,
    created_at timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE IF NOT EXISTS audit.tool_runs (
    id bigserial PRIMARY KEY,
    request_id text,
    tool_name text NOT NULL,
    status text NOT NULL,
    duration_ms integer,
    input_summary jsonb NOT NULL DEFAULT '{}'::jsonb,
    output_summary jsonb NOT NULL DEFAULT '{}'::jsonb,
    error_code text,
    created_at timestamptz NOT NULL DEFAULT now()
);
CREATE INDEX IF NOT EXISTS ix_tool_runs_created_at ON audit.tool_runs(created_at DESC);
CREATE INDEX IF NOT EXISTS ix_tool_runs_tool_name ON audit.tool_runs(tool_name);
