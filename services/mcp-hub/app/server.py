from __future__ import annotations

import os
import time
from typing import Any

from mcp.server import MCPServer

from .adapters.arvento import ArventoClient
from .adapters.fuel import fuel_sources_status
from .adapters.google_maps import GoogleMapsClient
from .adapters.wialon import WialonClient
from .audit import write_tool_audit

mcp = MCPServer("Fleet AI MCP Hub")
wialon = WialonClient()
arvento = ArventoClient()
gmaps = GoogleMapsClient()


def _summary(value: Any) -> dict[str, Any]:
    if isinstance(value, dict):
        return {"keys": list(value.keys())[:20], "count": value.get("count", value.get("total"))}
    if isinstance(value, list):
        return {"count": len(value)}
    return {"type": type(value).__name__}


async def _run(tool: str, fn, input_summary: dict[str, Any] | None = None):
    started = time.monotonic()
    try:
        result = await fn()
        write_tool_audit(
            tool,
            "success",
            duration_ms=int((time.monotonic() - started) * 1000),
            input_summary=input_summary,
            output_summary=_summary(result),
        )
        return result
    except Exception as exc:
        write_tool_audit(
            tool,
            "error",
            duration_ms=int((time.monotonic() - started) * 1000),
            input_summary=input_summary,
            error_code=type(exc).__name__,
        )
        raise


@mcp.tool()
def system_capabilities() -> dict[str, Any]:
    """Return configured integration capabilities without exposing any secret values."""
    return {
        "wialon": {"configured": wialon.configured, "mode": "read-only tools in v0.1"},
        "arvento": {"configured": arvento.configured, "mode": "read-only tools in v0.1"},
        "google_maps": {"configured": gmaps.configured, "mode": "server-side geocode/routes"},
        "fuel": fuel_sources_status(),
        "policy": "No production writes, deploys or trading operations are exposed by this bootstrap.",
    }


@mcp.tool()
async def wialon_list_units(name_mask: str = "*") -> dict[str, Any]:
    """List Wialon units by name mask. Read-only. Includes basic info and latest position when available."""
    return await _run("wialon_list_units", lambda: wialon.list_units(name_mask), {"name_mask": name_mask})


@mcp.tool()
async def wialon_get_unit(unit_id: int) -> dict[str, Any]:
    """Get one Wialon unit by numeric item ID. Read-only."""
    return await _run("wialon_get_unit", lambda: wialon.get_unit(unit_id), {"unit_id": unit_id})


@mcp.tool()
async def arvento_list_vehicles() -> dict[str, Any]:
    """List vehicles from Arvento GetVehicleInfo. Credentials stay inside the adapter."""
    return await _run("arvento_list_vehicles", arvento.list_vehicles)


@mcp.tool()
async def arvento_list_nodes() -> dict[str, Any]:
    """List Arvento nodes/devices using GetNodes. Read-only."""
    return await _run("arvento_list_nodes", arvento.list_nodes)


@mcp.tool()
async def arvento_vehicle_status() -> Any:
    """Get latest Arvento vehicle positions through GetVehicleStatusJSON. Read-only."""
    return await _run("arvento_vehicle_status", arvento.vehicle_status)


@mcp.tool()
def fuel_sources() -> dict[str, Any]:
    """Show Petrol, Shell and Turpak adapter configuration status. Petrol is a first-class fuel source."""
    return fuel_sources_status()


@mcp.tool()
async def google_geocode(address: str) -> dict[str, Any]:
    """Geocode an address using the server-side restricted Google Maps key."""
    return await _run("google_geocode", lambda: gmaps.geocode(address), {"address": address[:200]})


@mcp.tool()
async def google_reverse_geocode(latitude: float, longitude: float) -> dict[str, Any]:
    """Reverse geocode coordinates using Google Maps."""
    return await _run(
        "google_reverse_geocode",
        lambda: gmaps.reverse_geocode(latitude, longitude),
        {"latitude": latitude, "longitude": longitude},
    )


@mcp.tool()
async def google_compute_route(
    origin_lat: float,
    origin_lng: float,
    destination_lat: float,
    destination_lng: float,
) -> dict[str, Any]:
    """Compute a driving route using Google Routes API. Read-only external enrichment."""
    return await _run(
        "google_compute_route",
        lambda: gmaps.compute_route(origin_lat, origin_lng, destination_lat, destination_lng),
        {
            "origin_lat": origin_lat,
            "origin_lng": origin_lng,
            "destination_lat": destination_lat,
            "destination_lng": destination_lng,
        },
    )


if __name__ == "__main__":
    mcp.run(
        transport="streamable-http",
        host="0.0.0.0",
        port=int(os.getenv("MCP_PORT", "8000")),
        stateless_http=True,
        json_response=True,
    )
