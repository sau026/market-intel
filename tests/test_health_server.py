"""Tests for the local health HTTP server."""

import json
import threading
import urllib.request
from http.server import ThreadingHTTPServer

from market_intel.dashboard.health_server import create_health_handler


def test_health_route() -> None:
    """Verify that GET /health returns status ok."""
    server = ThreadingHTTPServer(("127.0.0.1", 0), create_health_handler())
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()

    try:
        port = server.server_address[1]
        with urllib.request.urlopen(f"http://127.0.0.1:{port}/health") as response:
            assert response.status == 200
            assert response.headers["Content-Type"].startswith("application/json")
            assert json.loads(response.read()) == {"status": "ok"}
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=2)
