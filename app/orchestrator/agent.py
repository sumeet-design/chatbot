from __future__ import annotations

import uuid
from typing import Any

from google.genai import types

from app.backend_client import BackendClient
from app.config import get_settings
from app.llm.gemini_client import (
    GeminiClient,
    LLMError,
    LLMQuotaError,
    content_from_history,
    extract_function_calls,
    parse_json_response,
    response_text,
)
from app.llm.prompts import SYSTEM_PROMPT, build_user_message
from app.logging_config import get_logger
from app.mcp.registry import SessionToolCache, TOOL_BY_NAME, execute_tool
from app.orchestrator.brand_args import (
    SearchKind,
    brand_query_scope,
    detect_search_kind,
    extract_search_value,
    finalize_brands_near_point_args,
    normalize_brands_post_body,
    normalize_search_brands_args,
    requires_spatial_context,
    resolve_brands_filter,
)
from app.models.chat import (
    ChatRequest,
    ChatResponse,
    MapAction,
    ToolSource,
)

logger = get_logger("agent")


_SESSION_CACHES: dict[str, SessionToolCache] = {}
_BRAND_SEARCH_KIND: dict[str, SearchKind] = {}
_BRAND_SEARCH_VALUE: dict[str, str] = {}


def _session_cache(session_id: str) -> SessionToolCache:
    if session_id not in _SESSION_CACHES:
        _SESSION_CACHES[session_id] = SessionToolCache()
    return _SESSION_CACHES[session_id]


def _enrich_tool_args(
    args: dict[str, Any],
    request: ChatRequest,
    tool_name: str = "",
    user_message: str = "",
    session_id: str = "",
    search_value: str | None = None,
) -> dict[str, Any]:
    """Fill lat/lng/city from map context when tools need them."""
    ctx = request.context
    enriched = dict(args)

    if ctx.city and "config_city" not in enriched:
        enriched.setdefault("config_city", ctx.city)
    if ctx.city and "city" not in enriched:
        enriched.setdefault("city", ctx.city)

    spec = TOOL_BY_NAME.get(tool_name)
    spatial = requires_spatial_context(user_message)
    use_map_points = bool(ctx.points) and spatial

    if tool_name == "brands_near_point":
        scope = brand_query_scope(user_message)
        search_kind = _BRAND_SEARCH_KIND.get(session_id)
        resolved_value = search_value or _BRAND_SEARCH_VALUE.get(session_id)
        enriched = finalize_brands_near_point_args(
            enriched,
            scope=scope,
            catchment_wkt=ctx.catchment_wkt if spatial else None,
            points=ctx.points if spatial else [],
            radius_m=ctx.radius_m if spatial else None,
            search_kind=search_kind,
            search_value=resolved_value,
        )
    elif use_map_points and spec and "lat" in spec.properties:
        point = ctx.points[0]
        enriched["lat"] = point.lat
        enriched["lng"] = point.lng

    if ctx.fid is not None and "fid" not in enriched:
        enriched.setdefault("fid", ctx.fid)

    if tool_name != "brands_near_point" and spatial and ctx.radius_m and "radius" not in enriched:
        enriched.setdefault("radius", ctx.radius_m)

    if (
        spatial
        and tool_name != "brands_near_point"
        and ctx.catchment_wkt
        and spec
        and "catchment" in spec.properties
    ):
        enriched["catchment"] = ctx.catchment_wkt

    if tool_name in ("brands_near_point", "property_search"):
        for key in ("lat", "lng"):
            if key in enriched and isinstance(enriched[key], (int, float)):
                enriched[key] = str(enriched[key])

    return enriched


def _parse_actions(raw_actions: Any) -> list[MapAction]:
    if not isinstance(raw_actions, list):
        return []
    actions: list[MapAction] = []
    for item in raw_actions:
        if not isinstance(item, dict) or "type" not in item:
            continue
        try:
            actions.append(MapAction.model_validate(item))
        except Exception:
            continue
    return actions


async def run_chat(
    request: ChatRequest,
    auth_token: str,
) -> ChatResponse:
    settings = get_settings()
    session_id = request.session_id or str(uuid.uuid4())
    cache = _session_cache(session_id)

    history = request.history[-settings.max_history_messages :]
    history_dicts = [{"role": m.role, "content": m.content} for m in history]

    user_message = build_user_message(request.message, request.context)
    contents = content_from_history(history_dicts, user_message)

    logger.info(
        "CHAT session=%s city=%s points=%d fid=%s msg=%r",
        session_id,
        request.context.city,
        len(request.context.points),
        request.context.fid,
        request.message[:120],
    )

    gemini = GeminiClient()
    client = BackendClient(auth_token=auth_token)
    sources: list[ToolSource] = []

    try:
        final_answer = ""
        final_actions: list[MapAction] = []
        had_tool_calls = False

        for round_idx in range(settings.max_tool_rounds):
            logger.info("ROUND %d/%d", round_idx + 1, settings.max_tool_rounds)
            response = gemini.generate_with_tools(
                system=SYSTEM_PROMPT,
                contents=contents,
            )
            calls = extract_function_calls(response)

            if not calls:
                text = response_text(response)
                logger.info("ROUND %d: no tool calls, finalizing", round_idx + 1)
                if text:
                    parsed = parse_json_response(text)
                    final_answer = parsed.get("answer", text)
                    final_actions = _parse_actions(parsed.get("actions", []))
                break

            logger.info(
                "ROUND %d: %d tool call(s): %s",
                round_idx + 1,
                len(calls),
                [c["name"] for c in calls],
            )
            had_tool_calls = True
            model_parts: list[types.Part] = []
            if response.candidates:
                model_parts = list(response.candidates[0].content.parts or [])

            contents.append(types.Content(role="model", parts=model_parts))

            tool_response_parts: list[types.Part] = []
            for call in calls:
                tool_name = call["name"]
                raw_args = call.get("args", {})
                if tool_name == "search_brands":
                    raw_args = normalize_search_brands_args(raw_args, request.message)
                    kind = detect_search_kind(raw_args)
                    if kind:
                        _BRAND_SEARCH_KIND[session_id] = kind
                args = _enrich_tool_args(
                    raw_args,
                    request,
                    tool_name,
                    request.message,
                    session_id,
                    _BRAND_SEARCH_VALUE.get(session_id),
                )
                spec = TOOL_BY_NAME.get(tool_name)
                endpoint = spec.endpoint if spec else ""

                result = execute_tool(client, tool_name, args, cache=cache)
                if tool_name == "search_brands" and "error" not in result:
                    kind, value = resolve_brands_filter(
                        _BRAND_SEARCH_KIND.get(session_id),
                        _BRAND_SEARCH_VALUE.get(session_id),
                        result,
                        request.message,
                    )
                    if kind:
                        _BRAND_SEARCH_KIND[session_id] = kind
                    if value:
                        _BRAND_SEARCH_VALUE[session_id] = value
                sources.append(ToolSource(tool=tool_name, endpoint=endpoint))

                tool_response_parts.append(
                    types.Part.from_function_response(
                        name=tool_name,
                        response={"result": result},
                    )
                )

            contents.append(types.Content(role="user", parts=tool_response_parts))

        if had_tool_calls and not final_answer:
            synthesis = gemini.generate_text(
                system=SYSTEM_PROMPT
                + "\n\nSummarize tool results for the user. Return JSON with answer and actions.",
                contents=contents,
            )
            text = response_text(synthesis)
            parsed = parse_json_response(text)
            final_answer = parsed.get(
                "answer",
                text or "I retrieved data but could not format a summary.",
            )
            final_actions = _parse_actions(parsed.get("actions", []))

        if not final_actions and request.context.points:
            p = request.context.points[0]
            final_actions = [
                MapAction(type="fly_to", lat=p.lat, lng=p.lng, zoom=14),
            ]

        logger.info(
            "CHAT done session=%s tools_used=%d answer_len=%d",
            session_id,
            len(sources),
            len(final_answer),
        )
        return ChatResponse(
            answer=final_answer,
            sources=sources,
            actions=final_actions,
            session_id=session_id,
        )
    except LLMQuotaError as exc:
        retry = (
            f" Please retry in about {int(exc.retry_seconds)}s."
            if exc.retry_seconds
            else " Please try again shortly."
        )
        logger.warning("CHAT quota error session=%s: %s", session_id, exc)
        return ChatResponse(
            answer=(
                "The AI service is temporarily out of quota or rate-limited."
                + retry
                + "\n\n(Tip: set a Gemini key with available quota or change GEMINI_MODEL.)"
            ),
            sources=sources,
            actions=[],
            session_id=session_id,
        )
    except LLMError as exc:
        logger.error("CHAT llm error session=%s: %s", session_id, exc)
        return ChatResponse(
            answer="The AI service had an error processing this request. Please try again.",
            sources=sources,
            actions=[],
            session_id=session_id,
        )
    finally:
        client.close()
