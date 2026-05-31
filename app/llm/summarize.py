from __future__ import annotations

import json
from typing import Any

from app.config import get_settings


def _truncate_text(value: str, max_len: int) -> str:
    if len(value) <= max_len:
        return value
    return value[: max_len - 3] + "..."


def _sample_list(items: list[Any], limit: int = 8) -> list[Any]:
    if len(items) <= limit:
        return items
    return items[:limit] + [{"_truncated": f"{len(items) - limit} more items"}]


def compact_tool_result(tool_name: str, payload: Any) -> dict[str, Any]:
    """Shrink backend JSON before sending to the LLM."""
    settings = get_settings()
    max_chars = settings.tool_result_max_chars

    if payload is None:
        return {"tool": tool_name, "data": None}

    if isinstance(payload, dict):
        data = payload.get("data", payload)
    else:
        data = payload

    compact: dict[str, Any] = {"tool": tool_name}

    if isinstance(data, dict) and tool_name == "brands_near_point":
        compact.update(_compact_brands_near_point(data))
    elif isinstance(data, dict):
        compact.update(_compact_dict(tool_name, data))
    elif isinstance(data, list):
        compact["items"] = _sample_list(data)
        compact["count"] = len(data)
    else:
        compact["value"] = data

    serialized = json.dumps(compact, default=str)
    if len(serialized) > max_chars:
        compact["_note"] = "Result truncated for token budget"
        compact["_preview"] = _truncate_text(serialized, max_chars)
        return {"tool": tool_name, "summary": compact["_preview"]}

    return compact


def _compact_brands_near_point(data: dict[str, Any]) -> dict[str, Any]:
    """Summarize POST /brands without sending hundreds of store rows to the LLM."""
    stores = data.get("response")
    if not isinstance(stores, list):
        return {"message": data.get("message")}

    out: dict[str, Any] = {
        "store_count": len(stores),
        "count": len(stores),
    }
    by_brand: dict[str, int] = {}
    for store in stores:
        if not isinstance(store, dict):
            continue
        label = store.get("brand") or store.get("names_pri") or "unknown"
        by_brand[str(label)] = by_brand.get(str(label), 0) + 1
    if by_brand:
        out["count_by_brand"] = by_brand
    out["stores_sample"] = _sample_list(stores, 5)
    if data.get("message"):
        out["message"] = data["message"]
    return out


def _compact_dict(tool_name: str, data: dict[str, Any]) -> dict[str, Any]:
    keys_priority = [
        "summary",
        "message",
        "status",
        "analysis_metrics",
        "brand_analysis",
        "total_pois",
        "total",
        "count",
        "average",
        "avg",
        "score",
        "population",
        "income",
        "traffic",
        "name",
        "title",
        "fid",
        "lat",
        "lng",
        "city",
        "municipality",
        "categories",
        "brands",
        "properties",
        "listings",
        "results",
        "data",
    ]

    out: dict[str, Any] = {}
    for key in keys_priority:
        if key in data:
            val = data[key]
            if isinstance(val, list):
                out[key] = _sample_list(val)
            elif isinstance(val, dict):
                out[key] = {k: val[k] for k in list(val.keys())[:12]}
            else:
                out[key] = val

    if not out:
        out = {k: data[k] for k in list(data.keys())[:15]}

    if tool_name.startswith("area_") and isinstance(data, dict):
        for nested in ("traffic", "demographics", "pois", "spending", "scores"):
            if nested in data and nested not in out:
                nested_val = data[nested]
                if isinstance(nested_val, dict):
                    out[nested] = {k: nested_val[k] for k in list(nested_val.keys())[:10]}
                elif isinstance(nested_val, list):
                    out[nested] = _sample_list(nested_val, 5)

    return out
