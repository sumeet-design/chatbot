from __future__ import annotations

import time
from typing import Any

import httpx

from app.config import get_settings
from app.logging_config import get_logger

logger = get_logger("backend")


class BackendError(Exception):
    def __init__(self, status_code: int, detail: str):
        self.status_code = status_code
        self.detail = detail
        super().__init__(detail)


class BackendClient:
    def __init__(self, auth_token: str):
        settings = get_settings()
        self._base = settings.backend_base_url.rstrip("/")
        self._auth = auth_token
        self._client = httpx.Client(timeout=60.0, follow_redirects=True)

    def close(self) -> None:
        self._client.close()

    def _headers(self) -> dict[str, str]:
        headers: dict[str, str] = {"Content-Type": "application/json"}
        if self._auth:
            headers["Authorization"] = f"Bearer {self._auth}"
        return headers

    def request(
        self,
        method: str,
        path: str,
        *,
        params: dict[str, Any] | None = None,
        body: dict[str, Any] | None = None,
    ) -> Any:
        url = f"{self._base}{path}"
        verb = method.upper()
        started = time.perf_counter()
        try:
            response = self._client.request(
                verb,
                url,
                headers=self._headers(),
                params=params,
                json=body if verb in ("POST", "PUT", "PATCH") else None,
            )
        except httpx.HTTPError as exc:
            logger.error("HTTP %s %s failed: %s", verb, path, exc)
            raise BackendError(0, f"Network error calling {path}: {exc}") from exc

        elapsed_ms = (time.perf_counter() - started) * 1000
        logger.info(
            "%s %s -> %s (%.0f ms)", verb, path, response.status_code, elapsed_ms
        )
        return self._parse(response)

    def get(self, path: str, *, params: dict[str, Any] | None = None) -> Any:
        return self.request("GET", path, params=params)

    def post(self, path: str, *, body: dict[str, Any] | None = None) -> Any:
        return self.request("POST", path, body=body or {})

    def put(self, path: str, *, body: dict[str, Any] | None = None) -> Any:
        return self.request("PUT", path, body=body or {})

    def delete(self, path: str, *, params: dict[str, Any] | None = None) -> Any:
        return self.request("DELETE", path, params=params)

    def _parse(self, response: httpx.Response) -> Any:
        if response.status_code >= 400:
            detail = response.text[:500] if response.text else response.reason_phrase
            raise BackendError(response.status_code, detail)
        if not response.content:
            return {}
        try:
            return response.json()
        except Exception:
            return {"raw": response.text[:2000]}
