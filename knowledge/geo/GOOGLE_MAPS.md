# Google Maps Platform

Server-side integration starts with:
- Geocoding API
- Routes API

Planned:
- Roads API
- Places API
- Route Optimization API

Use separate restricted keys for server-side web services and browser Maps JavaScript usage. Server keys should be restricted by server IP/CIDR and by the exact APIs enabled.

Security guidance: https://developers.google.com/maps/api-security-best-practices
Routes setup: https://developers.google.com/maps/documentation/routes/get-api-key

Do not treat Google-derived route distance as the authoritative fleet odometer without an explicit metric definition. It is enrichment/verification data.
