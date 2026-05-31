"""Declarative registry of Blackprint backend endpoints exposed as LLM tools.

Single source of truth derived from api_payloads.md. Each EndpointSpec is turned
into a Gemini function declaration and a generic HTTP handler, so adding a new
backend capability is just adding a row here.

Excluded on purpose:
- Auth/credential endpoints (signin/signup/verify/forgot-password): nonsensical and
  unsafe for an in-app assistant that already runs with the user's token.
- Multipart/binary endpoints (CSV upload/validate, xlsx export): need file handling
  that does not fit a chat tool call.
- Raw cache CRUD (/cache/*): internal plumbing, not user-facing.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Literal

Method = Literal["get", "post", "put", "delete"]


@dataclass(frozen=True)
class EndpointSpec:
    name: str
    method: Method
    path: str
    description: str
    properties: dict[str, Any] = field(default_factory=dict)
    required: tuple[str, ...] = ()
    path_params: tuple[str, ...] = ()
    string_fields: tuple[str, ...] = ()

    @property
    def parameters(self) -> dict[str, Any]:
        return {
            "type": "object",
            "properties": self.properties,
            **({"required": list(self.required)} if self.required else {}),
        }

    @property
    def endpoint(self) -> str:
        return self.path


# Common reusable property fragments
_LATLNG_NUM = {"lat": {"type": "number"}, "lng": {"type": "number"}}
_LATLNG_STR = {"lat": {"type": "string"}, "lng": {"type": "string"}}
_CITY = {"config_city": {"type": "string", "description": "City config, e.g. 'mexico', 'queretaro'"}}
_RADIUS = {"radius": {"type": "integer", "description": "Radius in meters (default 2000)"}}


def _area_props(extra: dict[str, Any] | None = None) -> dict[str, Any]:
    props: dict[str, Any] = {
        **_LATLNG_NUM,
        **_CITY,
        **_RADIUS,
        "catchment": {"type": "string", "description": "WKT polygon, optional"},
    }
    if extra:
        props.update(extra)
    return props


ENDPOINTS: list[EndpointSpec] = [
    # ----------------------- Area analysis -----------------------
    EndpointSpec(
        "area_traffic_summary", "post", "/area-analysis/traffic-summary",
        "Foot/vehicle traffic summary for a catchment around lat/lng. Use for 'traffic here'.",
        _area_props(), ("lat", "lng"),
    ),
    EndpointSpec(
        "area_traffic_patterns", "post", "/area-analysis/traffic-patterns",
        "Traffic patterns over time (hourly/weekly) for a location.",
        _area_props(), ("lat", "lng"),
    ),
    EndpointSpec(
        "area_demographics", "post", "/area-analysis/demographics",
        "Population, age, income and demographic profile for an area around lat/lng.",
        _area_props(), ("lat", "lng"),
    ),
    EndpointSpec(
        "area_pois", "post", "/area-analysis/poisdata",
        "Points of interest and nearby businesses/competitors around a point. "
        "Use to count or list businesses of a type (e.g. gyms, OXXO stores).",
        _area_props(), ("lat", "lng"),
    ),
    EndpointSpec(
        "area_poi_buckets", "post", "/area-analysis/pois-bucket-distribution",
        "Distribution of POIs by category bucket for an area.",
        _area_props(), ("lat", "lng"),
    ),
    EndpointSpec(
        "area_spending", "post", "/area-analysis/spending-info",
        "Household spending profile for an area. Optional 'categories' (clave values) filter.",
        _area_props({"categories": {"type": "array", "items": {"type": "string"}}}),
        ("lat", "lng"),
    ),
    EndpointSpec(
        "area_site_score", "post", "/area-analysis/index-scores-average",
        "Site suitability/index scores for a location. Use when judging if a place is "
        "good for a business (e.g. 'is this a good spot for a gym').",
        _area_props(), ("lat", "lng"),
    ),
    # ----------------------- Property -----------------------
    EndpointSpec(
        "property_search", "post", "/property",
        "Look up property details by fid or by lat/lng.",
        {**_LATLNG_STR, "fid": {"type": "integer"}, **_CITY,
         "availability": {"type": "string"}, "property_type": {"type": "string"}},
        string_fields=("lat", "lng"),
    ),
    EndpointSpec(
        "property_traffic", "post", "/property/traffic",
        "Traffic metrics for a specific property fid.",
        {"fid": {"type": "integer"}, **_CITY}, ("fid",),
    ),
    EndpointSpec(
        "property_marketinfo", "get", "/property/marketinfo",
        "Market info for a property by external listing id.",
        {"spot2_id": {"type": "string"}, "inmuebles24_id": {"type": "string"},
         "propiedades_id": {"type": "string"}, **_CITY},
    ),
    EndpointSpec(
        "property_commercial_growth", "get", "/property/commercial-growth",
        "Commercial growth indicators for a city.", {**_CITY},
    ),
    EndpointSpec(
        "property_requested", "get", "/property/requested",
        "List properties the user has requested info on.", {},
    ),
    EndpointSpec(
        "property_user_list", "get", "/property/userproperty",
        "List the user's saved/shortlisted properties.", {},
    ),
    EndpointSpec(
        "property_request_info", "post", "/property/requestinfo",
        "Submit a request for more info on a property (write action).",
        {"fid": {"type": "integer"}, **_CITY},
    ),
    EndpointSpec(
        "property_shortlist", "put", "/property/userproperty",
        "Shortlist/unshortlist a property for the user (write action).",
        {"fid": {"type": "integer"}, "shortlisted": {"type": "boolean"}}, ("fid",),
    ),
    EndpointSpec(
        "property_layer", "get", "/layers/property-layer",
        "Property layer geojson/config for the map.", {**_CITY},
    ),
    # ----------------------- Market -----------------------
    EndpointSpec(
        "market_listings_filter", "post", "/market/listing/filter",
        "Search market property listings with filters (price, keywords, polygon).",
        {"city": {"type": "string"}, "municipality_id": {"type": "integer"},
         "polygon": {"type": "string"}, "keywords": {"type": "string"},
         "price_min": {"type": "number"}, "price_max": {"type": "number"},
         "page": {"type": "integer"}, "page_size": {"type": "integer"}},
    ),
    EndpointSpec(
        "market_property_types", "get", "/market/propertytypes",
        "List available property types for market search.", {},
    ),
    # ----------------------- POIs / brands / spending -----------------------
    EndpointSpec(
        "search_brands", "get", "/searchbrands",
        "Autocomplete step before POST /brands. Use exactly ONE of: "
        "chain_id (brand chains, e.g. oxxo), brand_name (individual store names), "
        "or business_category (business types). Returns 'brand' (chain id) and 'name'. "
        "No location params.",
        {"brand_name": {"type": "string", "description": "Store/business name prefix"},
         "chain_id": {"type": "string", "description": "Brand chain id prefix (e.g. oxxo)"},
         "business_category": {"type": "string", "description": "Business category prefix"},
         **_CITY},
    ),
    EndpointSpec(
        "brands_near_point", "post", "/brands",
        "Fetch brand/store locations for a city. Match frontend POST /brands payload: "
        "chain → brand_names; store name → business_names; category → business_category. "
        "City-wide (entire config_city): pass only the filter + config_city — omit lat/lng/radius/catchment. "
        "Visible map area: pass catchment (viewport WKT) + filter, omit lat/lng/radius. "
        "Do NOT use category/subcategories for chain brands like OXXO.",
        {**_LATLNG_STR, **_RADIUS,
         "brand_names": {"type": "string", "description": "Chain id(s) from search_brands 'brand' field"},
         "business_names": {"type": "string", "description": "Store name(s) from search_brands"},
         "business_category": {"type": "string", "description": "Category from search_brands"},
         "category": {"type": "string", "description": "POI main category only, not chain brands"},
         "subcategories": {"type": "string"},
         "subsubcategories": {"type": "string"},
         "catchment": {"type": "string", "description": "Viewport polygon WKT from map context"},
         "fid": {"type": "integer"},
         **_CITY},
        string_fields=("lat", "lng"),
    ),
    EndpointSpec(
        "business_categories", "get", "/pois/business_categories",
        "List business categories used for POI analysis.", {**_CITY},
    ),
    EndpointSpec(
        "poi_hierarchy", "get", "/pois/hierarchy",
        "POI category hierarchy for filters.", {**_CITY},
    ),
    EndpointSpec(
        "attractor_business_map", "get", "/pois/attractor_business_map",
        "Mapping of attractor business types.", {**_CITY},
    ),
    EndpointSpec(
        "spending_hierarchy", "get", "/spending/hierarchy",
        "Spending category hierarchy.", {**_CITY},
    ),
    # ----------------------- Location & rules -----------------------
    EndpointSpec(
        "municipalities", "get", "/municipalities",
        "List municipalities for a city.", {"city": {"type": "string"}},
    ),
    EndpointSpec(
        "rules_cities", "get", "/rules/cities",
        "List cities available on the platform.", {},
    ),
    EndpointSpec(
        "rules_for_feature", "get", "/rules/{feature_id}",
        "Get rules for a feature by id.",
        {"feature_id": {"type": "string"}}, ("feature_id",), ("feature_id",),
    ),
    EndpointSpec(
        "rules_evaluate", "post", "/rules/evaluate",
        "Evaluate feature eligibility for a context.",
        {"feature_id": {"type": "string"},
         "context": {"type": "object", "description": "Arbitrary context object"}},
        ("feature_id", "context"),
    ),
    # ----------------------- User -----------------------
    EndpointSpec(
        "user_details", "get", "/user/getuser",
        "Get the current user's profile details.", {},
    ),
    EndpointSpec(
        "user_settings_get", "get", "/user/settings/",
        "Get the current user's settings.", {},
    ),
    # ----------------------- Portfolio (read) -----------------------
    EndpointSpec(
        "portfolio_folders_list", "get", "/portfolio/folders/list",
        "List the user's portfolio folders.", {},
    ),
    EndpointSpec(
        "portfolio_folders_recent", "get", "/portfolio/folders/",
        "List recent portfolio folders.", {},
    ),
    EndpointSpec(
        "portfolio_folder_detail", "get", "/portfolio/folders/{folder_id}",
        "Get items in a portfolio folder.",
        {"folder_id": {"type": "string"}}, ("folder_id",), ("folder_id",),
    ),
    EndpointSpec(
        "portfolio_schema", "get", "/portfolio/schema/{folder_id}",
        "Get the table schema for a portfolio folder.",
        {"folder_id": {"type": "string"}}, ("folder_id",), ("folder_id",),
    ),
    # ----------------------- Portfolio (write) -----------------------
    EndpointSpec(
        "portfolio_folder_create", "post", "/portfolio/folders/create",
        "Create a new portfolio folder (write action).",
        {"name": {"type": "string"}, "description": {"type": "string"}}, ("name",),
    ),
    EndpointSpec(
        "portfolio_folder_add_property", "post", "/portfolio/folders/{folder_id}/property",
        "Add a property to a portfolio folder (write action).",
        {"folder_id": {"type": "string"}, "fid": {"type": "integer"}},
        ("folder_id",), ("folder_id",),
    ),
    EndpointSpec(
        "portfolio_add_analysis", "post", "/portfolio/folders/{folder_id}/analysis",
        "Save an analysis into a portfolio folder (write action).",
        {"folder_id": {"type": "string"}, "name": {"type": "string"},
         "payload": {"type": "object"}},
        ("folder_id",), ("folder_id",),
    ),
    EndpointSpec(
        "portfolio_location_add", "post", "/portfolio/location",
        "Add a single location to the portfolio (write action).",
        {"lat": {"type": "number"}, "lng": {"type": "number"},
         "name": {"type": "string"}, "folder_id": {"type": "string"}},
    ),
    EndpointSpec(
        "portfolio_folder_delete", "delete", "/portfolio/folders/{folder_id}",
        "Delete a portfolio folder (destructive write action).",
        {"folder_id": {"type": "string"}}, ("folder_id",), ("folder_id",),
    ),
    # ----------------------- Saved search / layers -----------------------
    EndpointSpec(
        "saved_search_get", "get", "/savesearch/",
        "Load the user's saved searches.", {},
    ),
    EndpointSpec(
        "layer_config_get", "get", "/layers/layer-config",
        "Get saved layer filter configs.", {},
    ),
    # ----------------------- Index / status -----------------------
    EndpointSpec(
        "index_status", "get", "/index/status",
        "Get index calculation status.", {},
    ),
    EndpointSpec(
        "user_requests_list", "get", "/index/user-request",
        "List the user's index/service requests.", {},
    ),
]


ENDPOINT_BY_NAME: dict[str, EndpointSpec] = {e.name: e for e in ENDPOINTS}
