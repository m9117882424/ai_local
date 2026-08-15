#!/usr/bin/env bash
set -Eeuo pipefail
psql -v ON_ERROR_STOP=1 --username "$POSTGRES_USER" --dbname "$POSTGRES_DB" <<SQL
SELECT 'CREATE DATABASE ${METABASE_DB_NAME:-metabase}'
WHERE NOT EXISTS (SELECT FROM pg_database WHERE datname = '${METABASE_DB_NAME:-metabase}')\gexec
SQL
