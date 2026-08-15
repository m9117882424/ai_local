from __future__ import annotations

import os
from typing import Any

import httpx


class GoogleMapsError(RuntimeError):
    pass


class GoogleMapsClient:
    def __init__(self) -> None:
        self.api_key = os.getenv("GOOGLE_MAPS_SERVER_KEY", "")

    @property
    def configured(self) -> bool:
        return bool(self.api_key)

    def _key(self) -> str:
        if not self.api_key:
            raise GoogleMapsError("GOOGLE_MAPS_SERVER_KEY is not configured")
        return self.api_key

    async def geocode(self, address: str) -> dict[str, Any]:
        async with httpx.AsyncClient(timeout=30.0) as client:
            r = await client.get(
                "https://maps.googleapis.com/maps/api/geocode/json",
                params={"address": address, "key": self._key()},
            )
            r.raise_for_status()
            data = r.json()
        return {"status": data.get("status"), "results": data.get("results", [])[:10]}

    async def reverse_geocode(self, latitude: float, longitude: float) -> dict[str, Any]:
        async with httpx.AsyncClient(timeout=30.0) as client:
            r = await client.get(
                "https://maps.googleapis.com/maps/api/geocode/json",
                params={"latlng": f"{latitude},{longitude}", "key": self._key()},
            )
            r.raise_for_status()
            data = r.json()
        return {"status": data.get("status"), "results": data.get("results", [])[:10]}

    async def compute_route(
        self,
        origin_lat: float,
        origin_lng: float,
        destination_lat: float,
        destination_lng: float,
    ) -> dict[str, Any]:
        body = {
            "origin": {"location": {"latLng": {"latitude": origin_lat, "longitude": origin_lng}}},
            "destination": {
                "location": {"latLng": {"latitude": destination_lat, "longitude": destination_lng}}
            },
            "travelMode": "DRIVE",
            "routingPreference": "TRAFFIC_AWARE",
        }
        headers = {
            "Content-Type": "application/json",
            "X-Goog-Api-Key": self._key(),
            "X-Goog-FieldMask": "routes.distanceMeters,routes.duration,routes.polyline.encodedPolyline",
        }
        async with httpx.AsyncClient(timeout=30.0) as client:
            r = await client.post(
                "https://routes.googleapis.com/directions/v2:computeRoutes",
                headers=headers,
                json=body,
            )
            r.raise_for_status()
            return r.json()
