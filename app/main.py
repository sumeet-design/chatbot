from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

load_dotenv()

from app.api.chat import router as chat_router  # noqa: E402
from app.config import get_settings  # noqa: E402
from app.logging_config import configure_logging, get_logger  # noqa: E402

settings = get_settings()
configure_logging(settings.log_level)
logger = get_logger("main")
logger.info(
    "Starting GeoAssistant. model=%s backend=%s",
    settings.gemini_model,
    settings.backend_base_url,
)

app = FastAPI(
    title="Blackprint GeoAssistant",
    description="LLM-powered geospatial chatbot with MCP tools",
    version="0.1.0",
)

origins = [o.strip() for o in settings.cors_origins.split(",") if o.strip()]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins or ["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(chat_router)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
