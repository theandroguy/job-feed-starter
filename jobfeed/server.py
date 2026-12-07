import json, os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

from jobfeed.feed import load, search

JOBS = load(Path(__file__).resolve().parent.parent / "data" / "jobs.json")

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        url = urlsplit(self.path)
        if url.path != "/jobs":
            return self.reply(404, {"error": "try /jobs?city=Pune&q=analyst"})
        query = parse_qs(url.query)
        city = query.get("city", [None])[0]
        role = query.get("q", [None])[0]
        self.reply(200, search(JOBS, city=city, role_contains=role))

    def reply(self, status, data):
        body = json.dumps(data).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    print(f"Serving on http://localhost:{port}/jobs")
    ThreadingHTTPServer(("0.0.0.0", port), Handler).serve_forever()
