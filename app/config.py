from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    gemini_api_key: str = ""
    gemini_model: str = "gemini-2.0-flash"
    # Comma-separated models tried in order if the primary hits a quota/model error.
    gemini_fallback_models: str = "gemini-2.5-flash,gemini-1.5-flash"
    backend_base_url: str = "https://staging.blackprint.ai"
    cors_origins: str = "http://localhost:4321,http://127.0.0.1:4321"
    max_tool_rounds: int = 3
    max_history_messages: int = 6
    tool_result_max_chars: int = 4000
    log_level: str = "INFO"

    @property
    def model_candidates(self) -> list[str]:
        models = [self.gemini_model]
        for m in self.gemini_fallback_models.split(","):
            m = m.strip()
            if m and m not in models:
                models.append(m)
        return models


@lru_cache
def get_settings() -> Settings:
    return Settings()
