# Blackprint Geo Assistant

LLM-powered geospatial chatbot for the Blackprint platform. Uses **Gemini Flash**, **FastMCP** tools, and the Blackprint backend APIs documented in `api_payloads.md`.

## Setup

```bash
cd bp_chatbot
uv sync
cp .env.example .env
# Edit .env: GEMINI_API_KEY, BACKEND_BASE_URL
```

## Run chat service

```bash
uv run uvicorn app.main:app --reload --port 8001
```

Health check: `curl http://localhost:8001/health`

## Run with frontend

**Terminal 1** — chatbot (this repo):

```bash
uv run uvicorn app.main:app --reload --port 8001
```

**Terminal 2** — [blackprint-frontend](../blackprint-frontend):

```bash
# .env
CHATBOT_SERVICE_URL=http://localhost:8001
PUBLIC_BACKEND_BASE_URL=https://staging.blackprint.ai

npm run dev
```

Sign in on the map page, select a point, open **Geo Assistant** (bottom-left), and ask questions.

## Smoke tests

### 1. Service health

```bash
curl -s http://localhost:8001/health
# {"status":"ok"}
```

### 2. Chat API (requires auth + Gemini key)

```bash
export TOKEN="your_auth_token_from_browser_cookie"
curl -s -X POST http://localhost:8001/v1/chat \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "message": "What are the traffic patterns near this location?",
    "context": {
      "city": "queretaro",
      "points": [{"lat": 20.5888, "lng": -100.3899}],
      "radius_m": 2000,
      "page": "map"
    },
    "history": []
  }'
```

### 3. Frontend proxy

With Astro dev server running and `authToken` cookie set:

```bash
curl -s -X POST http://localhost:4321/api/chat \
  -H "Cookie: authToken=$TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"message":"List available cities","context":{"city":"mexico","points":[],"page":"map"},"history":[]}'
```

### 4. Manual UI checks

| Step | Expected |
|------|----------|
| Open map, place analysis pin | Context sent with lat/lng |
| Ask "Summarize foot traffic here" | Answer cites traffic tool data |
| Ask about demographics | Uses `area_demographics` |
| Response includes `fly_to` action | Map flies to pin |
| Ask about property when fid selected | Property card opens |

## MCP tools (full API coverage)

All tools are defined declaratively in [`app/mcp/endpoints.py`](app/mcp/endpoints.py) (single source of truth).
Adding a backend capability = adding one `EndpointSpec` row. 43 tools across GET/POST/PUT/DELETE:

- Area analysis: traffic summary/patterns, demographics, POIs, POI buckets, spending, site score
- Property: search, traffic, market info, commercial growth, requested, user list, request info, shortlist, layer
- Market: listings filter, property types
- POI/brand: search brands, brands near point, business categories, POI hierarchy, attractor map, spending hierarchy
- Location/rules: municipalities, cities, feature rules, rule evaluate
- User: details, settings
- Portfolio: folders list/recent/detail/schema, create, add property, add analysis, add location, delete
- Saved search, layer config, index status, user requests

Excluded by design: auth/credential endpoints, multipart/binary (CSV upload, xlsx export), raw cache CRUD.

## Logging

Structured logs under the `bp_chatbot.*` loggers show the full path of every request:

```
CHAT session=... city=... points=1 msg='how many oxxos...'
ROUND 1/3
LLM call model=gemini-2.0-flash with_tools=True
ROUND 1: 1 tool call(s): ['search_brands']
TOOL search_brands GET /searchbrands args={...}
GET /searchbrands -> 200 (1762 ms)
TOOL search_brands OK (1762 ms) keys=[...]
CHAT done session=... tools_used=2 answer_len=107
```

Set verbosity with `LOG_LEVEL` (default `INFO`; use `DEBUG` for more).

## Cost & resilience notes

- Model default: `gemini-2.0-flash` (override via `GEMINI_MODEL`).
- `GEMINI_FALLBACK_MODELS` is tried in order if the primary is rate-limited (429).
- On quota exhaustion the chat returns a friendly "out of quota, retry in Ns" message instead of a 500.
- Tool results are summarized before the next LLM turn; identical calls are cached per session.
