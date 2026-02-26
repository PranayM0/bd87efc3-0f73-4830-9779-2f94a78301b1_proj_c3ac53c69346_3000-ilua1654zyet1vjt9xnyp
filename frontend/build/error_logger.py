from http.server import HTTPServer, BaseHTTPRequestHandler
import json
import os
from datetime import datetime

ERROR_LOG  = "/var/log/supervisor/client_errors.log"
EVENT_LOG  = "/var/log/supervisor/client_events.log"

class ErrorHandler(BaseHTTPRequestHandler):

    def do_OPTIONS(self):
        """Handle CORS preflight from browser"""
        self.send_response(204)
        self._cors_headers()
        self.end_headers()

    def do_POST(self):
        try:
            length  = int(self.headers.get("Content-Length", 0))
            payload = json.loads(self.rfile.read(length))
            
            entry = {
                "ts":    datetime.now().isoformat(),
                "data":  payload
            }

            # Route errors vs generic events to separate files
            log_file = ERROR_LOG if payload.get("type") in (
                "error", "unhandledRejection"
            ) else EVENT_LOG

            with open(log_file, "a") as f:
                f.write(json.dumps(entry) + "\n")

        except Exception as e:
            # Write parse failures to error logger's own stderr
            # Supervisor captures this in error_logger.err.log
            import sys
            print(f"[error_logger] Failed to parse payload: {e}", 
                  file=sys.stderr, flush=True)

        finally:
            self.send_response(204)
            self._cors_headers()
            self.end_headers()

    def _cors_headers(self):
        self.send_header("Access-Control-Allow-Origin",  "*")
        self.send_header("Access-Control-Allow-Methods", "POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")

    def log_message(self, *args):
        pass  # Silence all HTTP access logs — agent doesn't need them


if __name__ == "__main__":
    os.makedirs(os.path.dirname(ERROR_LOG), exist_ok=True)
    print(f"[error_logger] Listening on port 9000", flush=True)
    print(f"[error_logger] Writing errors → {ERROR_LOG}", flush=True)
    print(f"[error_logger] Writing events → {EVENT_LOG}", flush=True)
    HTTPServer(("0.0.0.0", 9000), ErrorHandler).serve_forever()
