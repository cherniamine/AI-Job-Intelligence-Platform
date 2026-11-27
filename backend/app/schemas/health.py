from datetime import datetime
from typing import Literal

from pydantic import BaseModel


class ComponentCheck(BaseModel):
    name: Literal["database", "pgvector", "migrations"]
    status: Literal["ok", "error"]
    detail: str
    latency_ms: float | None = None


class LivenessResponse(BaseModel):
    status: Literal["ok"] = "ok"


class SystemStatus(BaseModel):
    status: Literal["ok", "degraded"]
    version: str
    environment: str
    checked_at: datetime
    checks: list[ComponentCheck]
