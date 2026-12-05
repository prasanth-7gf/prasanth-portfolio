import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from time import monotonic
from urllib.parse import parse_qs, urlparse

# Fictional fitted coefficients for a one-feature example.
weights = {"bias": 8.0, "per_order": 2.5, "version": "demo-v1"}

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        start = monotonic()
        request = urlparse(self.path)
        if request.path == "/health":
            self.respond(200, {"status": "ready"})
            return
        if request.path != "/predict":
            self.respond(404, {"error": "unknown path"})
            return
        try:
            queued = int(parse_qs(request.query)["queue"][0])
            if not 0 <= queued <= 100:
                raise ValueError("out of range")
        except (ValueError, KeyError, IndexError):
            self.respond(400, {"error": "queue must be an integer from 0 to 100"})
            return
        prediction = weights["bias"] + weights["per_order"] * queued
        self.respond(200, {"minutes": prediction, "model": weights["version"]})
        print(f"prediction version={weights['version']} duration_ms={(monotonic()-start)*1000:.2f}", flush=True)

    def respond(self, code, payload):
        body = json.dumps(payload).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

ThreadingHTTPServer(("0.0.0.0", 8080), Handler).serve_forever()
