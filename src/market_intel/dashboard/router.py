"""Common HTTP route dispatcher for the dashboard server."""

from typing import Any

from market_intel.dashboard.routes.health import get_health


ROUTES: dict[str, Any] = {
    "/health": get_health,
}


def dispatch(method: str, path: str) -> tuple[int, dict[str, Any]]:
    """Dispatch an HTTP method and path to a registered route."""
    if method != "GET":
        return 405, {"detail": "method not allowed"}

    handler = ROUTES.get(path)
    if handler is None:
        return 404, {"detail": "not found"}

    return handler()
