# Arvento Report Web Service — bootstrap notes

Official service index: https://ws.arvento.com/v1/report.asmx

The official service exposes SOAP plus HTTP GET/POST operations. Credentials are Username/PIN1/PIN2 and stay inside the adapter.

## Implemented v0.1 read tools
- `GetVehicleInfo` — list vehicles.
- `GetNodes` — list devices/nodes.
- `GetVehicleStatusJSON` — latest positions in JSON form.

Official pages:
- https://ws.arvento.com/v1/report.asmx?op=GetVehicleInfo
- https://ws.arvento.com/v1/report.asmx?op=GetVehicleStatusJSON

## High-priority planned methods
- `GetGroups`
- `IdleVehiclesReport`
- `IdlingDurationReport`
- `FuelConsumptionReport`
- CANBUS / OBD general, fuel and odometer reports
- driver/device mappings
- building/zone reports

## Parser rule
Arvento XML DataSet schemas can vary by operation/account. Preserve raw responses for diagnostics and normalize through tested adapters; do not guess field semantics from names alone.
