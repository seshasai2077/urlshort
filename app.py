from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import secrets

links = {}

class App(BaseHTTPRequestHandler):
    def reply(self, code, text="", location=None):
        self.send_response(code)
        if location:
            self.send_header("Location", location)
        self.end_headers()
        self.wfile.write(text.encode())

    def do_GET(self):
        key = self.path.strip("/")
        if key == "health":
            self.reply(200, "ok")
        elif key in links:
            self.reply(302, location=links[key])
        else:
            self.reply(404, "not found")

    def do_POST(self):
        size = int(self.headers.get("Content-Length", 0))
        url = self.rfile.read(size).decode().strip()
        if self.path != "/shorten" or not url.startswith(("http://", "https://")) or len(url.split()) != 1:
            return self.reply(400, "bad request")
        key = secrets.token_hex(3)
        links[key] = url
        self.reply(201, key)

ThreadingHTTPServer(("0.0.0.0", 8000), App).serve_forever()
