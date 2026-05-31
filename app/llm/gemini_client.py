from __future__ import annotations

import json
import re
from typing import Any

from google import genai
from google.genai import errors as genai_errors
from google.genai import types

from app.config import get_settings
from app.logging_config import get_logger
from app.mcp.registry import gemini_function_declarations

logger = get_logger("llm")


class LLMQuotaError(Exception):
    """Raised when every candidate model is rate-limited / out of quota."""

    def __init__(self, message: str, retry_seconds: float | None = None):
        self.retry_seconds = retry_seconds
        super().__init__(message)


class LLMError(Exception):
    pass


def _retry_seconds_from_error(exc: genai_errors.ClientError) -> float | None:
    match = re.search(r"retry in ([0-9.]+)s", str(exc))
    if match:
        try:
            return float(match.group(1))
        except ValueError:
            return None
    return None


class GeminiClient:
    def __init__(self) -> None:
        settings = get_settings()
        if not settings.gemini_api_key:
            raise ValueError("GEMINI_API_KEY is not configured")
        self._client = genai.Client(api_key=settings.gemini_api_key)
        self._models = settings.model_candidates
        self._tools = gemini_function_declarations()
        logger.info("Gemini client ready. models=%s tools=%d", self._models, len(self._tools))

    def _generate(
        self,
        *,
        system: str,
        contents: list[types.Content],
        with_tools: bool,
    ) -> types.GenerateContentResponse:
        config_kwargs: dict[str, Any] = {
            "system_instruction": system,
            "temperature": 0.2,
        }
        if with_tools:
            config_kwargs["tools"] = [types.Tool(function_declarations=self._tools)]

        last_quota_retry: float | None = None
        last_error: Exception | None = None

        for model in self._models:
            try:
                logger.info("LLM call model=%s with_tools=%s", model, with_tools)
                response = self._client.models.generate_content(
                    model=model,
                    contents=contents,
                    config=types.GenerateContentConfig(**config_kwargs),
                )
                usage = getattr(response, "usage_metadata", None)
                if usage is not None:
                    logger.info(
                        "LLM ok model=%s prompt_tokens=%s candidates_tokens=%s",
                        model,
                        getattr(usage, "prompt_token_count", "?"),
                        getattr(usage, "candidates_token_count", "?"),
                    )
                return response
            except genai_errors.ClientError as exc:
                last_error = exc
                if getattr(exc, "code", None) == 429 or "RESOURCE_EXHAUSTED" in str(exc):
                    last_quota_retry = _retry_seconds_from_error(exc)
                    logger.warning("Model %s rate-limited (429). Trying next candidate.", model)
                    continue
                logger.warning("Model %s client error: %s. Trying next candidate.", model, exc)
                continue
            except genai_errors.ServerError as exc:
                last_error = exc
                logger.warning("Model %s server error: %s. Trying next candidate.", model, exc)
                continue

        if last_quota_retry is not None or (
            last_error is not None and "RESOURCE_EXHAUSTED" in str(last_error)
        ):
            raise LLMQuotaError(
                "All Gemini models are out of quota or rate-limited.",
                retry_seconds=last_quota_retry,
            )
        raise LLMError(f"Gemini request failed: {last_error}")

    def generate_with_tools(
        self, *, system: str, contents: list[types.Content]
    ) -> types.GenerateContentResponse:
        return self._generate(system=system, contents=contents, with_tools=True)

    def generate_text(
        self, *, system: str, contents: list[types.Content]
    ) -> types.GenerateContentResponse:
        return self._generate(system=system, contents=contents, with_tools=False)


def content_from_history(
    history: list[dict[str, str]],
    user_message: str,
) -> list[types.Content]:
    contents: list[types.Content] = []
    for item in history:
        role = "user" if item["role"] == "user" else "model"
        contents.append(
            types.Content(role=role, parts=[types.Part(text=item["content"])])
        )
    contents.append(
        types.Content(role="user", parts=[types.Part(text=user_message)])
    )
    return contents


def parse_json_response(text: str) -> dict[str, Any]:
    cleaned = text.strip()
    if cleaned.startswith("```"):
        lines = cleaned.split("\n")
        cleaned = "\n".join(lines[1:-1] if lines[-1].strip() == "```" else lines[1:])
        cleaned = cleaned.removeprefix("json").strip()
    try:
        return json.loads(cleaned)
    except json.JSONDecodeError:
        return {"answer": text, "actions": []}


def extract_function_calls(response: types.GenerateContentResponse) -> list[dict[str, Any]]:
    calls: list[dict[str, Any]] = []
    if not response.candidates:
        return calls
    for part in response.candidates[0].content.parts or []:
        if part.function_call:
            fc = part.function_call
            args = dict(fc.args) if fc.args else {}
            calls.append({"name": fc.name, "args": args})
    return calls


def response_text(response: types.GenerateContentResponse) -> str:
    if not response.candidates:
        return ""
    parts = response.candidates[0].content.parts or []
    texts = [p.text for p in parts if p.text]
    return "\n".join(texts)
