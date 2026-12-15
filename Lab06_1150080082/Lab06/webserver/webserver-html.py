import os
from pathlib import Path
from http.server import BaseHTTPRequestHandler, HTTPServer

PORT = int(os.environ.get('LAB6_PORT', 8080))
BASE = Path(__file__).resolve().parent 
PAGES = {"/": "index.html", "/admin": "admin.html"}

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path in PAGES:
            file_path = BASE / PAGES[self.path]
            body = file_path.read_bytes()
            self.send_response(200)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
        else:
            body = "Page not found".encode("utf-8")
            self.send_response(404)
            self.send_header('Content-Type', 'text/plain; charset=utf-8')

        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)

if __name__ == '__main__':
    server = HTTPServer(("127.0.0.1", PORT), Handler)
    print(f"Server listening on http://127.0.0.1:{PORT}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    server.server_close()