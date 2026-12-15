import os
from http.server import BaseHTTPRequestHandler, HTTPServer

PORT = int(os.environ.get('LAB6_PORT', 8080))

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            status, text = 200, "Hello, this is a simple HTTP server!"
        elif self.path == "/admin":
            status, text = 200, "Welcome to the admin page!"
        else:
            status, text = 404, "Page not found"

        body = text.encode('utf-8')
        self.send_response(status)
        self.send_header('Content-Type', 'text/plain; charset=utf-8')
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)

if __name__ == '__main__':
    server = HTTPServer(('127.0.0.1', PORT), Handler)
    print(f"Server listening on http://127.0.0.1:{PORT}/")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    server.server_close()
    
