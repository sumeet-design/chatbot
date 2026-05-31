from __future__ import annotations

from typing import Any, Literal

from pydantic import BaseModel, Field


class MapPoint(BaseModel):
    lat: float
    lng: float


class MapContext(BaseModel):
    city: str | None = None
    points: list[MapPoint] = Field(default_factory=list)
    radius_m: int | None = 2000
    catchment_wkt: str | None = None
    fid: int | None = None
    page: str = "map"


class ChatMessage(BaseModel):
    role: Literal["user", "assistant"]
    content: str


class ChatRequest(BaseModel):
    message: str
    session_id: str | None = None
    context: MapContext = Field(default_factory=MapContext)
    history: list[ChatMessage] = Field(default_factory=list)


class ToolSource(BaseModel):
    tool: str
    endpoint: str


class MapAction(BaseModel):
    type: Literal["fly_to", "open_property_card", "set_analysis_tab"]
    lat: float | None = None
    lng: float | None = None
    zoom: float | None = 14
    fid: int | None = None
    tab: str | None = None


class ChatResponse(BaseModel):
    answer: str
    sources: list[ToolSource] = Field(default_factory=list)
    actions: list[MapAction] = Field(default_factory=list)
    session_id: str
