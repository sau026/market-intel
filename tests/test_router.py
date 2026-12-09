"""Tests for the common HTTP route router."""

from market_intel.dashboard.router import dispatch


def test_router_dispatches_health_route() -> None:
    """Verify that the shared router dispatches /health."""
    status_code, payload = dispatch("GET", "/health")

    assert status_code == 200
    assert payload == {"status": "ok"}


def test_router_returns_not_found() -> None:
    """Verify that unknown routes return 404."""
    status_code, payload = dispatch("GET", "/missing")

    assert status_code == 404
    assert payload == {"detail": "not found"}
