# Wialon Remote API — bootstrap notes

Official documentation: https://help.wialon.com/en/api/user-guide/api-reference

## Authentication
Use `token/login` with a scoped token. The response includes `eid` (session ID). The model never receives the token; the adapter injects it.

Official method: https://help.wialon.com/en/api/user-guide/api-reference/token/login

## Implemented v0.1 read tools
- `core/search_items` for units (`avl_unit`).
- `core/search_item` for a unit by ID.

Official docs:
- https://help.wialon.com/en/api/user-guide/api-reference/core/search_items
- https://help.wialon.com/en/api/user-guide/api-reference/core/search_item

## Planned
- Unit groups, resources, sensors and geofences.
- Messages/trips.
- Reports: `report/exec_report`, result tables/rows, cleanup.

Important: Wialon allows only one report result in a session at a time; report workflows need their own session/locking and `cleanup_result`.
Official report method: https://help.wialon.com/en/api/user-guide/api-reference/report/exec_report

## Policy
Use a read-only/least-privilege token for the pilot. Write methods are not exposed in v0.1.
