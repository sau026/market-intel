"""Health route for the dashboard server."""

from typing import Any

from pydantic import BaseModel


class HealthStatus(BaseModel):
    """Response returned by the health endpoint."""

    status: str


def get_health() -> tuple[int, dict[str, Any]]:
    """Return the local service health response."""
    payload = HealthStatus(status="ok")
    return 200, payload.model_dump()
