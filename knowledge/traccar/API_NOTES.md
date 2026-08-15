# Traccar integration notes

Status: planned after Wialon/Arvento pilot.

Rules:
- use the official Traccar API contract for the deployed server version;
- read-only tools first;
- never expose session/token credentials to the model;
- normalize device/vehicle identity through MDM rather than plate-only joins;
- preserve source timestamps and raw identifiers.
