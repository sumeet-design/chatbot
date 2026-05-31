from __future__ import annotations

import hashlib
import json
import time
from typing import Any

from app.backend_client import BackendClient, BackendError
from app.llm.summarize import compact_tool_result
from app.orchestrator.brand_args import normalize_brands_post_body
from app.logging_config import get_logger
from app.mcp.endpoints import ENDPOINT_BY_NAME, ENDPOINTS, EndpointSpec

logger = get_logger("tools")

# Public aliases kept stable for the rest of the app.
TOOL_BY_NAME: dict[str, EndpointSpec] = ENDPOINT_BY_NAME
TOOL_SPECS = ENDPOINTS


class SessionToolCache:
    def __init__(self) -> None:
        self._cache: dict[str, dict[str, Any]] = {}

    def _key(self, tool_name: str, args: dict[str, Any]) -> str:
        payload = json.dumps({"tool": tool_name, "args": args}, sort_keys=True, default=str)
        return hashlib.sha256(payload.encode()).hexdigest()

    def get(self, tool_name: str, args: dict[str, Any]) -> dict[str, Any] | None:
        return self._cache.get(self._key(tool_name, args))

    def set(self, tool_name: str, args: dict[str, Any], result: dict[str, Any]) -> None:
        self._cache[self._key(tool_name, args)] = result


def _filter_args(spec: EndpointSpec, args: dict[str, Any]) -> dict[str, Any]:
    """Drop params not declared on the tool schema (e.g. lat/lng on search_brands)."""
    allowed = set(spec.properties.keys())
    return {k: v for k, v in args.items() if k in allowed}


def _coerce(spec: EndpointSpec, args: dict[str, Any]) -> dict[str, Any]:
    out = dict(args)
    for fieldname in spec.string_fields:
        if fieldname in out and isinstance(out[fieldname], (int, float)):
            out[fieldname] = str(out[fieldname])
    return out


def _build_request(spec: EndpointSpec, args: dict[str, Any]) -> tuple[str, dict[str, Any]]:
    """Returns (resolved_path, remaining_args) after substituting path params."""
    path = spec.path
    remaining = dict(args)
    for pname in spec.path_params:
        value = remaining.pop(pname, None)
        if value is None:
            raise BackendError(0, f"Missing required path parameter '{pname}'")
        path = path.replace("{" + pname + "}", str(value))
    return path, remaining


def execute_tool(
    client: BackendClient,
    tool_name: str,
    args: dict[str, Any],
    cache: SessionToolCache | None = None,
) -> dict[str, Any]:
    spec = ENDPOINT_BY_NAME.get(tool_name)
    if not spec:
        logger.warning("Unknown tool requested: %s", tool_name)
        return {"error": f"Unknown tool: {tool_name}"}

    coerced = _coerce(spec, args)
    if tool_name == "brands_near_point":
        filtered = normalize_brands_post_body(_filter_args(spec, coerced))
    else:
        filtered = _filter_args(spec, coerced)

    if cache:
        cached = cache.get(tool_name, filtered)
        if cached is not None:
            logger.info("TOOL %s [CACHE HIT] %s", tool_name, _short(filtered))
            result = dict(cached)
            result["_cached"] = True
            return result

    logger.info("TOOL %s %s %s args=%s", tool_name, spec.method.upper(), spec.path, _short(filtered))
    started = time.perf_counter()
    try:
        path, payload = _build_request(spec, filtered)
        if spec.method in ("get", "delete"):
            raw = client.request(spec.method, path, params=payload)
        else:
            raw = client.request(spec.method, path, body=payload)
        result = compact_tool_result(tool_name, raw)
        result["endpoint"] = spec.path
        elapsed = (time.perf_counter() - started) * 1000
        logger.info("TOOL %s OK (%.0f ms) keys=%s", tool_name, elapsed, list(result.keys())[:8])
    except BackendError as exc:
        logger.warning("TOOL %s FAILED status=%s detail=%s", tool_name, exc.status_code, exc.detail[:200])
        return {"error": exc.detail, "status": exc.status_code, "tool": tool_name}
    except Exception as exc:  # noqa: BLE001
        logger.exception("TOOL %s crashed", tool_name)
        return {"error": str(exc), "tool": tool_name}

    if cache and "error" not in result:
        cache.set(tool_name, filtered, result)

    return result


def _short(args: dict[str, Any]) -> str:
    text = json.dumps(args, default=str)
    return text if len(text) <= 300 else text[:297] + "..."


def gemini_function_declarations() -> list[dict[str, Any]]:
    return [
        {
            "name": spec.name,
            "description": spec.description,
            "parameters": spec.parameters,
        }
        for spec in ENDPOINTS
    ]
