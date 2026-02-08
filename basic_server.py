from http.server import HTTPServer, BaseHTTPRequestHandler
import json
import urllib.parse

class TodoRequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed_path = urllib.parse.urlparse(self.path)

        if parsed_path.path == '/':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            response = {"message": "Welcome to the Todo API"}
            self.wfile.write(json.dumps(response).encode())
        elif parsed_path.path == '/health':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            response = {"status": "healthy"}
            self.wfile.write(json.dumps(response).encode())
        else:
            self.send_response(404)
            self.end_headers()

def run_server(port=8000):
    server_address = ('', port)
    httpd = HTTPServer(server_address, TodoRequestHandler)
    print(f'Starting Todo API server on port {port}...')
    httpd.serve_forever()

if __name__ == '__main__':
    import os
    port = int(os.getenv("PORT", 8000))
    run_server(port)