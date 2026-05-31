from __future__ import annotations

from typing import Any, Literal

SearchKind = Literal["chain_id", "brand_name", "business_category"]

# Full POST /brands body keys — sparse payloads cause 500 (see brands.txt).
_BRANDS_PAYLOAD_KEYS = (
    "lat",
    "lng",
    "fid",
    "radius",
    "catchment",
    "brand_names",
    "business_names",
    "business_category",
    "category",
    "subcategories",
    "subsubcategories",
    "config_city",
    "rating_min",
    "rating_max",
    "popularity_min",
    "popularity_max",
)


def _brands_payload_template() -> dict[str, Any]:
    return {key: None for key in _BRANDS_PAYLOAD_KEYS}


def normalize_brands_post_body(args: dict[str, Any]) -> dict[str, Any]:
    """Merge args into the full frontend POST /brands body with explicit nulls."""
    out = _brands_payload_template()
    for key in _BRANDS_PAYLOAD_KEYS:
        if key in args:
            out[key] = args[key]
    return out


def detect_search_kind(search_args: dict[str, Any]) -> SearchKind | None:
    if search_args.get("chain_id"):
        return "chain_id"
    if search_args.get("brand_name"):
        return "brand_name"
    if search_args.get("business_category"):
        return "business_category"
    return None


_CHAIN_COUNT_PHRASES = (
    "how many",
    "count",
    "number of",
    "total ",
    "we have",
    "are there",
    "chains",
    "stores do",
    "locations",
    "brands do",
    "brands we",
)

_VIEWPORT_PHRASES = (
    "whole map",
    "complete map",
    "visible map",
    "current map",
    "this map",
    "on the map",
    "in view",
    "map view",
)

_CITYWIDE_PHRASES = (
    "in the city",
    "city-wide",
    "city wide",
    "entire city",
    "all of",
    "everywhere in",
    "whole state",
    "entire state",
)

_NEARBY_PHRASES = (
    "here",
    "nearby",
    "near me",
    "this point",
    "this location",
    "this area",
    "within",
    "around here",
)


def is_chain_count_query(message: str) -> bool:
    lower = message.lower()
    return any(p in lower for p in _CHAIN_COUNT_PHRASES)


def is_brand_chain_query(message: str) -> bool:
    """True when the user wants a brand chain, not one store by name."""
    lower = message.lower()
    if is_chain_count_query(message):
        return True
    return any(p in lower for p in (" brands", " chains", " stores", " locations"))


def requires_spatial_context(message: str) -> bool:
    """Only use map lat/lng/catchment when the user explicitly asks for a place on the map."""
    lower = message.lower()
    spatial = _VIEWPORT_PHRASES + _NEARBY_PHRASES + (
        "near ",
        "around ",
        "within ",
        "radius",
        "at this",
        "at the",
        "airport",
        "pin",
        "selected point",
    )
    return any(p in lower for p in spatial)


def normalize_search_brands_args(args: dict[str, Any], message: str) -> dict[str, Any]:
    """Prefer chain_id for chain/count questions when the LLM picked brand_name."""
    out = dict(args)
    if not is_brand_chain_query(message):
        return out
    if out.get("brand_name") and not out.get("chain_id"):
        name = str(out.pop("brand_name")).strip().lower().replace(" ", "_")
        out["chain_id"] = name
    elif out.get("chain_id"):
        out["chain_id"] = str(out["chain_id"]).strip().lower().replace(" ", "_")
    return out


def extract_chain_id_from_results(result: dict[str, Any]) -> str | None:
    items = result.get("items")
    if not isinstance(items, list):
        return None
    chain_ids: list[str] = []
    for item in items:
        if isinstance(item, dict) and item.get("brand"):
            chain_ids.append(str(item["brand"]).strip().lower())
    if not chain_ids:
        return None
    return max(set(chain_ids), key=chain_ids.count)


def resolve_brands_filter(
    search_kind: SearchKind | None,
    search_value: str | None,
    result: dict[str, Any] | None,
    message: str,
) -> tuple[SearchKind | None, str | None]:
    """Pick POST /brands filter: chain counts use brand_names (chain id), not one store name."""
    if result and is_brand_chain_query(message):
        chain = extract_chain_id_from_results(result)
        if chain:
            return "chain_id", chain

    if search_kind and result and not search_value:
        search_value = extract_search_value(result, search_kind)

    return search_kind, search_value


def remap_brands_filter_for_search_kind(
    args: dict[str, Any],
    search_kind: SearchKind | None,
    search_value: str | None = None,
) -> dict[str, Any]:
    """Map POST /brands filter field to match prior search_brands param (brands.txt)."""
    if not search_kind:
        return args

    out = dict(args)
    raw_value = search_value or (
        out.get("brand_names")
        or out.get("business_names")
        or out.get("business_category")
    )
    if not raw_value:
        return out

    out["brand_names"] = None
    out["business_names"] = None
    out["business_category"] = None

    if search_kind == "chain_id":
        out["brand_names"] = raw_value
    elif search_kind == "brand_name":
        out["business_names"] = raw_value
    else:
        out["business_category"] = raw_value

    return out


def extract_search_value(result: dict[str, Any], search_kind: SearchKind) -> str | None:
    """Pick the POST /brands filter value from search_brands tool output."""
    items = result.get("items")
    if not isinstance(items, list) or not items:
        return None
    first = items[0]
    if not isinstance(first, dict):
        return None
    if search_kind == "chain_id":
        val = first.get("brand")
    elif search_kind == "brand_name":
        val = first.get("name")
    else:
        val = first.get("business_category")
    return str(val) if val else None


def brand_query_scope(message: str) -> str:
    """Infer spatial scope for brand questions. Default city-wide unless user asks for map/nearby."""
    lower = message.lower()
    if any(p in lower for p in _VIEWPORT_PHRASES):
        return "viewport"
    if any(p in lower for p in _NEARBY_PHRASES):
        return "nearby"
    if any(p in lower for p in _CITYWIDE_PHRASES):
        return "citywide"
    return "citywide"


def finalize_brands_near_point_args(
    args: dict[str, Any],
    *,
    scope: str,
    catchment_wkt: str | None,
    points: list[Any],
    radius_m: int | None,
    search_kind: SearchKind | None = None,
    search_value: str | None = None,
) -> dict[str, Any]:
    """Shape POST /brands payload to match frontend contract (see brands.txt)."""
    merged = remap_brands_filter_for_search_kind(dict(args), search_kind, search_value)
    out = normalize_brands_post_body(merged)

    has_filter = bool(
        out.get("brand_names") or out.get("business_names") or out.get("business_category")
    )

    if scope == "viewport" and catchment_wkt:
        out["catchment"] = catchment_wkt
        out["lat"] = out["lng"] = out["radius"] = out["fid"] = None
        return out

    if has_filter or scope in ("citywide", "nearby"):
        # City-wide brand queries by default — no lat/lng/catchment unless viewport above.
        out["lat"] = out["lng"] = out["radius"] = out["catchment"] = out["fid"] = None
        return out

    # POI category browse near a pin — only when user explicitly asked for nearby/map.
    if points and scope == "nearby":
        point = points[0]
        out["lat"] = str(point.lat)
        out["lng"] = str(point.lng)
        if radius_m:
            out["radius"] = radius_m
    return out
