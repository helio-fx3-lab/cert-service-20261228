"""Answers GET / with the build's name. A build made with FAIL_PERCENT > 0 answers that share with 500."""
import os, random
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
BUILD, FAIL = os.environ["BUILD_NAME"], int(os.environ["FAIL_PERCENT"])
class H(BaseHTTPRequestHandler):
    def do_GET(self):
        ok = self.path == "/ready" or random.randrange(100) >= FAIL
        body = (BUILD + "\n").encode()
        self.send_response(200 if ok else 500)
        self.send_header("X-Build", BUILD); self.send_header("Content-Length", str(len(body))); self.end_headers()
        self.wfile.write(body)
    def log_message(self, *a): pass
class S(ThreadingHTTPServer): request_queue_size = 128
S(("", 8080), H).serve_forever()
