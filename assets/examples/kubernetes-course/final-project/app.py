import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import psycopg


class Orders(BaseHTTPRequestHandler):
    def respond(self, status, payload):
        data = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path not in ("/health", "/orders"):
            self.respond(404, {"error": "unknown path"})
            return
        try:
            with psycopg.connect(connect_timeout=2) as db:
                if self.path == "/health":
                    db.execute("SELECT 1 FROM orders LIMIT 1")
                    result = {"status": "ready"}
                else:
                    row = db.execute("SELECT count(*) FROM orders").fetchone()
                    result = {"orders": row[0]}
        except psycopg.Error:
            self.respond(503, {"error": "ledger unavailable"})
            return
        self.respond(200, result)

    def do_POST(self):
        if self.path != "/orders":
            self.respond(404, {"error": "unknown path"})
            return
        try:
            with psycopg.connect(connect_timeout=2) as db:
                row = db.execute("INSERT INTO orders DEFAULT VALUES RETURNING id").fetchone()
        except psycopg.Error:
            self.respond(503, {"error": "ledger unavailable"})
            return
        self.respond(201, {"order_id": row[0]})


ThreadingHTTPServer(("0.0.0.0", 8080), Orders).serve_forever()
