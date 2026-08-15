# Integration registry

## AI providers
- Local OpenAI-compatible inference through llama.cpp (pilot).
- OpenAI API through LiteLLM; exact model is configured in `.env` and not hard-coded.
- Anthropic API through LiteLLM; exact Claude model is configured in `.env`.

## Fleet
### Wialon
Pilot tools are read-only. Authentication is `token/login`; subsequent calls use the returned session ID. Wialon API calls use form-encoded POST requests.

Planned expansion: units/groups/resources/geozones/messages/reports/sensors/trips.

### Arvento
Pilot uses the official report web service HTTP POST methods:
- `GetVehicleInfo`
- `GetNodes`
- `GetVehicleStatusJSON`

Planned expansion is driven by verified methods actually required by our projects, including reports/CANBUS/operating data.

### Traccar
Adapter is planned. It will expose read operations first, then explicitly approved write operations if needed.

## Fuel
Fuel domain always includes:
- Petrol
- Shell
- Turpak
- internal normalized fuel facts

Provider contracts are not invented. Each adapter is implemented from real documentation/traffic samples and gets contract tests.

## Geo
Google Maps Platform pilot:
- geocoding/reverse geocoding
- Routes `computeRoutes`

Planned:
- Places
- Roads / snap-to-road
- Route Matrix
- Route Optimization

PostGIS remains the canonical spatial analysis layer.

## BI/Data
- PostgreSQL/PostGIS
- Metabase
- custom FastAPI/Next.js dashboards
- Excel/PDF report factory

## Documents
Planned document layer supports images/PDF/Office files, OCR, classification, extraction, validation and artifact storage.

## Enterprise/notifications
Planned adapters include 1C, email, Bitrix24, Telegram and MAX. Side-effecting tools require approval policies.
