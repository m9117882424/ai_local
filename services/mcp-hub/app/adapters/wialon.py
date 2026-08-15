from __future__ import annotations

import json
import os
import time
from typing import Any

import httpx


class WialonError(RuntimeError):
    pass


class WialonClient:
    def __init__(self) -> None:
        self.base_url = os.getenv("WIALON_BASE_URL", "https://hst-api.wialon.com/wialon/ajax.html")
        self.token = os.getenv("WIALON_TOKEN", "")
        self._sid: str | None = None
        self._sid_created_at = 0.0

    @property
    def configured(self) -> bool:
        return bool(self.token)

    async def _call(self, svc: str, params: dict[str, Any], sid: str | None = None) -> Any:
        query: dict[str, str] = {"svc": svc, "params": json.dumps(params, separators=(",", ":"))}
        if sid:
            query["sid"] = sid
        # Wialon Remote API documentation specifies form-encoded POST requests.
        async with httpx.AsyncClient(timeout=30.0, follow_redirects=True) as client:
            response = await client.post(self.base_url, data=query)
            response.raise_for_status()
            data = response.json()
        if isinstance(data, dict) and "error" in data:
            raise WialonError(f"Wialon API error code {data['error']} for {svc}")
        return data

    async def login(self) -> str:
        if not self.token:
            raise WialonError("WIALON_TOKEN is not configured")
        # Default Wialon sessions expire after a short idle period. Reuse a recent SID
        # to avoid creating a new session for every tool call while keeping logic simple.
        if self._sid and (time.monotonic() - self._sid_created_at) < 240:
            return self._sid
        data = await self._call("token/login", {"token": self.token, "fl": 1})
        sid = data.get("eid") if isinstance(data, dict) else None
        if not sid:
            raise WialonError("Wialon token/login did not return session id")
        self._sid = sid
        self._sid_created_at = time.monotonic()
        return sid

    async def list_units(self, name_mask: str = "*", flags: int = 1025) -> dict[str, Any]:
        sid = await self.login()
        data = await self._call(
            "core/search_items",
            {
                "spec": {
                    "itemsType": "avl_unit",
                    "propName": "sys_name",
                    "propValueMask": name_mask,
                    "sortType": "sys_name",
                    "propType": "property",
                    "or_logic": False,
                },
                "force": 1,
                "flags": flags,
                "from": 0,
                "to": 0,
            },
            sid=sid,
        )
        return {
            "total": data.get("totalItemsCount", 0),
            "items": data.get("items", []),
        }

    async def get_unit(self, unit_id: int, flags: int = 1025) -> dict[str, Any]:
        sid = await self.login()
        data = await self._call("core/search_item", {"id": unit_id, "flags": flags}, sid=sid)
        return data
