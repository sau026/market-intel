"""Small local HTTP server for dashboard routes."""

import json
import logging
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any

from market_intel.dashboard.router import dispatch


LOGGER = logging.getLogger(__name__)


def create_health_handler() -> type[BaseHTTPRequestHandler]:
    """Create an HTTP handler backed by the common route router."""

    class HealthHandler(BaseHTTPRequestHandler):
        def do_GET(self) -> None:
            """Dispatch a GET request to a registered route."""
            status_code, payload = dispatch("GET", self.path)
            self._send_json(status_code, payload)

        def _send_json(self, status_code: int, payload: dict[str, Any]) -> None:
            """Send a JSON HTTP response."""
            body = json.dumps(payload).encode("utf-8")
            self.send_response(status_code)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, format: str, *args: Any) -> None:
            """Send server request logs through Python logging."""
            LOGGER.info("%s %s", format, args)

    return HealthHandler


def run_health_server(host: str = "127.0.0.1", port: int = 8000) -> None:
    """Run the local HTTP server until interrupted."""
    server = ThreadingHTTPServer((host, port), create_health_handler())
    LOGGER.info("Server listening at http://%s:%d", host, port)

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        LOGGER.info("Stopping server")
    finally:
        server.server_close()


def main() -> None:
    """Configure logging and run the server."""
    logging.basicConfig(level=logging.INFO)
    run_health_server()


if __name__ == "__main__":
    main()
