"""FastAPI dependencies."""

from typing import Annotated

from fastapi import Depends, Request

from app.services.health import HealthService


def get_health_service(request: Request) -> HealthService:
    return HealthService(request.app.state.engine, request.app.state.settings.app_env)


HealthServiceDep = Annotated[HealthService, Depends(get_health_service)]
