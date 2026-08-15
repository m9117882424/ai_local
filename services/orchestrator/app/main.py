from __future__ import annotations

import os
from typing import Literal

from fastapi import FastAPI, Header, HTTPException
from openai import AsyncOpenAI
from pydantic import BaseModel, Field

app = FastAPI(title="Fleet AI Orchestrator", version="0.1.0")

LITELLM_BASE_URL = os.getenv("LITELLM_BASE_URL", "http://litellm:4000/v1")
LITELLM_MASTER_KEY = os.getenv("LITELLM_MASTER_KEY", "")
DEFAULT_MODEL = os.getenv("DEFAULT_MODEL", "local-coder")
INTERNAL_KEY = os.getenv("FLEET_AI_INTERNAL_KEY", "")
MCP_URL = os.getenv("MCP_URL", "http://mcp-hub:8000/mcp")

client = AsyncOpenAI(base_url=LITELLM_BASE_URL, api_key=LITELLM_MASTER_KEY or "not-set")


class Message(BaseModel):
    role: Literal["system", "user", "assistant"]
    content: str


class ChatRequest(BaseModel):
    messages: list[Message] = Field(min_length=1)
    model: str = DEFAULT_MODEL
    temperature: float = 0.2
    max_tokens: int = 4096


def authorize(key: str | None) -> None:
    if INTERNAL_KEY and key != INTERNAL_KEY:
        raise HTTPException(status_code=401, detail="invalid internal key")


@app.get("/health")
async def health() -> dict:
    return {
        "status": "ok",
        "default_model": DEFAULT_MODEL,
        "mcp_url": MCP_URL,
        "note": "v0.1 gateway; Qwen Code is the primary coding-agent host",
    }


@app.get("/v1/models")
async def models(x_fleet_ai_key: str | None = Header(default=None)):
    authorize(x_fleet_ai_key)
    result = await client.models.list()
    return {"data": [m.model_dump() for m in result.data]}


@app.post("/v1/chat")
async def chat(req: ChatRequest, x_fleet_ai_key: str | None = Header(default=None)):
    authorize(x_fleet_ai_key)
    response = await client.chat.completions.create(
        model=req.model,
        messages=[m.model_dump() for m in req.messages],
        temperature=req.temperature,
        max_tokens=req.max_tokens,
    )
    choice = response.choices[0]
    return {
        "model": response.model,
        "content": choice.message.content,
        "finish_reason": choice.finish_reason,
        "usage": response.usage.model_dump() if response.usage else None,
    }
