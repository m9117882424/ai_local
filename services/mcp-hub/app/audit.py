from __future__ import annotations

import json
import os
from typing import Any

import psycopg

DATABASE_URL = os.getenv("DATABASE_URL", "")


def write_tool_audit(
    tool_name: str,
    status: str,
    *,
    duration_ms: int | None = None,
    input_summary: dict[str, Any] | None = None,
    output_summary: dict[str, Any] | None = None,
    error_code: str | None = None,
) -> None:
    if not DATABASE_URL:
        return
    try:
        with psycopg.connect(DATABASE_URL, connect_timeout=3) as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    INSERT INTO audit.tool_runs
                        (tool_name, status, duration_ms, input_summary, output_summary, error_code)
                    VALUES (%s, %s, %s, %s::jsonb, %s::jsonb, %s)
                    """,
                    (
                        tool_name,
                        status,
                        duration_ms,
                        json.dumps(input_summary or {}, ensure_ascii=False),
                        json.dumps(output_summary or {}, ensure_ascii=False),
                        error_code,
                    ),
                )
            conn.commit()
    except Exception:
        # Audit failure must never leak credentials or break a read-only business tool.
        return
