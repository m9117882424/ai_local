import httpx
import pytest

from app.adapters.wialon import WialonClient


@pytest.mark.asyncio
async def test_wialon_uses_form_encoded_post(monkeypatch):
    calls = []
    original_client = httpx.AsyncClient

    async def handler(request: httpx.Request) -> httpx.Response:
        calls.append(request)
        body = request.content.decode()
        assert request.method == "POST"
        assert "svc=token%2Flogin" in body
        assert "params=" in body
        return httpx.Response(200, json={"eid": "sid-1"})

    class FakeClient:
        def __init__(self, *args, **kwargs):
            self._client = original_client(transport=httpx.MockTransport(handler))

        async def __aenter__(self):
            return self._client

        async def __aexit__(self, *exc):
            await self._client.aclose()

    monkeypatch.setattr(httpx, "AsyncClient", FakeClient)
    monkeypatch.setenv("WIALON_TOKEN", "x" * 72)
    client = WialonClient()
    sid = await client.login()
    assert sid == "sid-1"
    assert len(calls) == 1
