from __future__ import annotations

import json
import os
import re
from typing import Any

import httpx
from defusedxml import ElementTree as ET


class ArventoError(RuntimeError):
    pass


def _local(tag: str) -> str:
    return tag.rsplit("}", 1)[-1]


def dataset_xml_to_rows(xml_text: str) -> list[dict[str, str | None]]:
    root = ET.fromstring(xml_text)
    rows: list[dict[str, str | None]] = []
    for elem in root.iter():
        children = list(elem)
        if not children:
            continue
        if all(len(list(child)) == 0 for child in children):
            row = {_local(child.tag): child.text for child in children}
            if row and not all(key.lower() in {"element", "complextype"} for key in row):
                rows.append(row)
    # Deduplicate identical rows while preserving order.
    seen: set[str] = set()
    unique: list[dict[str, str | None]] = []
    for row in rows:
        key = json.dumps(row, sort_keys=True, ensure_ascii=False)
        if key not in seen:
            seen.add(key)
            unique.append(row)
    return unique


class ArventoClient:
    def __init__(self) -> None:
        self.base_url = os.getenv("ARVENTO_BASE_URL", "https://ws.arvento.com/v1/report.asmx").rstrip("/")
        self.username = os.getenv("ARVENTO_USERNAME", "")
        self.pin1 = os.getenv("ARVENTO_PIN1", "")
        self.pin2 = os.getenv("ARVENTO_PIN2", "")

    @property
    def configured(self) -> bool:
        return bool(self.username and self.pin1 and self.pin2)

    def _auth(self) -> dict[str, str]:
        if not self.configured:
            raise ArventoError("Arvento credentials are not configured")
        return {"Username": self.username, "PIN1": self.pin1, "PIN2": self.pin2}

    async def _post(self, operation: str, extra: dict[str, str] | None = None) -> str:
        data = self._auth()
        if extra:
            data.update(extra)
        url = f"{self.base_url}/{operation}"
        async with httpx.AsyncClient(timeout=60.0, follow_redirects=True) as client:
            response = await client.post(url, data=data)
            response.raise_for_status()
            return response.text

    async def list_vehicles(self) -> dict[str, Any]:
        text = await self._post("GetVehicleInfo")
        rows = dataset_xml_to_rows(text)
        return {"count": len(rows), "items": rows}

    async def list_nodes(self) -> dict[str, Any]:
        text = await self._post("GetNodes")
        rows = dataset_xml_to_rows(text)
        return {"count": len(rows), "items": rows}

    async def vehicle_status(self) -> Any:
        text = (await self._post("GetVehicleStatusJSON", {"callBack": ""})).strip()
        # Depending on endpoint configuration, JSON may be wrapped in XML or JSONP.
        try:
            return json.loads(text)
        except json.JSONDecodeError:
            pass
        match = re.search(r"\((\{.*\}|\[.*\])\)\s*;?\s*$", text, flags=re.S)
        if match:
            try:
                return json.loads(match.group(1))
            except json.JSONDecodeError:
                pass
        try:
            root = ET.fromstring(text)
            candidate = "".join(root.itertext()).strip()
            if candidate:
                return json.loads(candidate)
        except Exception:
            pass
        return {"raw": text[:20000], "note": "Response could not be normalized automatically"}
