from __future__ import annotations

from fastapi import APIRouter, Header, HTTPException

from app.models.chat import ChatRequest, ChatResponse
from app.orchestrator.agent import run_chat

router = APIRouter(prefix="/v1", tags=["chat"])


@router.post("/chat", response_model=ChatResponse)
async def chat(
    request: ChatRequest,
    authorization: str | None = Header(default=None),
) -> ChatResponse:
    if not authorization or not authorization.lower().startswith("bearer "):
        raise HTTPException(status_code=401, detail="Authorization Bearer token required")

    token = authorization.split(" ", 1)[1].strip()
    if not token:
        raise HTTPException(status_code=401, detail="Empty bearer token")

    try:
        return await run_chat(request, auth_token=token)
    except ValueError as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc
