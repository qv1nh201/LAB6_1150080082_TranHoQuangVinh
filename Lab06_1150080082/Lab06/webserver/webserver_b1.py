import os 
from http.server import BaseHTTPRequestHandler, HTTPServer 

Port = int(os.environ.get('LAB6_PORT', 8080))

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        body = "Hello, this is a simple HTTP server!".encode('utf-8')
        self.send_response(200)
        self.send_header('Content-Type', 'text/plain; charset=utf-8')
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)

if __name__ == '__main__':
    server = HTTPServer(('127.0.0.1', Port), Handler)
    print(f"server listening on port http://127.0.0.1:{Port}/")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    server.server_close()