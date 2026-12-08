"""Local read-only engineering studio; no external services."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit, parse_qs
from engineering.check import ROOT, load, validate

class Handler(BaseHTTPRequestHandler):
    def send(self, body, kind="text/html; charset=utf-8", status=200):
        if isinstance(body, str):
            body = body.encode()
        self.send_response(status)
        self.send_header("Content-Type", kind)
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        url = urlsplit(self.path)
        if url.path == "/":
            return self.send((ROOT / "engineering/studio.html").read_text())
        if url.path == "/prototype":
            return self.send((ROOT / "prototypes/product.html").read_text())
        if url.path == "/api/state":
            try:
                state = load()
                return self.send(json.dumps({"state":state,"errors":validate(state)}), "application/json")
            except (ValueError, OSError, KeyError, TypeError) as e:
                return self.send(json.dumps({"error":str(e)}), "application/json", 500)
        if url.path == "/api/doc":
            path = parse_qs(url.query).get("path", [""])[0]
            try:
                allowed = {d["path"] for d in load()["documents"]}
                target = (ROOT / path).resolve()
                if path in allowed and target.is_relative_to(ROOT) and target.is_file():
                    return self.send(target.read_text(), "text/plain; charset=utf-8")
            except (ValueError, OSError, KeyError, TypeError):
                pass
        return self.send("Not found", "text/plain", 404)

if __name__ == "__main__":
    print("Engineering Studio: http://127.0.0.1:8501")
    ThreadingHTTPServer(("127.0.0.1", 8501), Handler).serve_forever()
