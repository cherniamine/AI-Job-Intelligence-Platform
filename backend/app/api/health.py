"""Unversioned probes used by Docker and orchestrators."""

from fastapi import APIRouter, Response, status

from app.api.deps import HealthServiceDep
from app.schemas.health import LivenessResponse, SystemStatus

router = APIRouter(prefix="/health", tags=["health"])


@router.get("/live", summary="Process is running")
def live() -> LivenessResponse:
    return LivenessResponse()


@router.get(
    "/ready",
    summary="Dependencies are usable",
    responses={503: {"model": SystemStatus, "description": "A dependency is unavailable"}},
)
def ready(service: HealthServiceDep, response: Response) -> SystemStatus:
    result = service.status()
    if result.status != "ok":
        response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE
    return result
