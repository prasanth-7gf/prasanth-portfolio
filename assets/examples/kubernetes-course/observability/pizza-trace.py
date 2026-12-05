import os
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.request import Request, urlopen
from uuid import uuid4

role = os.environ["ROLE"]
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/health":
            self.send_response(200)
            self.end_headers()
            return
        trace_id = self.headers.get("X-Trace-Id") or uuid4().hex
        start = time.monotonic()
        if role == "counter":
            request = Request("http://pizza-oven:8080/", headers={"X-Trace-Id": trace_id})
            with urlopen(request, timeout=4) as result:
                result.read()
        else:
            time.sleep(0.08)
        print(f"trace={trace_id} span={role} duration_ms={int((time.monotonic()-start)*1000)}", flush=True)
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"order accepted\n")

ThreadingHTTPServer(("0.0.0.0", 8080), Handler).serve_forever()
