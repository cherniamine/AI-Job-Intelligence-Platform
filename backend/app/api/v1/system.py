from fastapi import APIRouter

from app.api.deps import HealthServiceDep
from app.schemas.health import SystemStatus

router = APIRouter(prefix="/system", tags=["system"])


@router.get("/status", summary="Platform status for the user interface")
def system_status(service: HealthServiceDep) -> SystemStatus:
    """Always answers 200 when the API runs; ``status`` tells whether it is degraded."""
    return service.status()
