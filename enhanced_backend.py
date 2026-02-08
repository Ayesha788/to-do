from http.server import HTTPServer, BaseHTTPRequestHandler
import json
import urllib.parse
import re

class TodoRequestHandler(BaseHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

    def set_cors_headers(self):
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, PUT, DELETE, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type, Authorization')

    def do_OPTIONS(self):
        self.send_response(200)
        self.set_cors_headers()
        self.end_headers()

    def do_GET(self):
        parsed_path = urllib.parse.urlparse(self.path)

        # Handle API endpoints
        if parsed_path.path == '/':
            self.send_response(200)
            self.set_cors_headers()
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            response = {"message": "Welcome to the Todo API"}
            self.wfile.write(json.dumps(response).encode())
        elif parsed_path.path == '/health':
            self.send_response(200)
            self.set_cors_headers()
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            response = {"status": "healthy"}
            self.wfile.write(json.dumps(response).encode())
        elif parsed_path.path.startswith('/api/v1/tasks'):
            # Handle task listing
            self.send_response(200)
            self.set_cors_headers()
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            response = {"tasks": []}  # Empty list as placeholder
            self.wfile.write(json.dumps(response).encode())
        elif parsed_path.path.startswith('/api/auth'):
            # Handle auth endpoints - return basic structure
            self.send_response(200)
            self.set_cors_headers()
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            response = {"authenticated": False, "user": None}
            self.wfile.write(json.dumps(response).encode())
        else:
            # Send 404 for other paths
            self.send_response(404)
            self.set_cors_headers()
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            response = {"error": "Not Found"}
            self.wfile.write(json.dumps(response).encode())

    def do_POST(self):
        parsed_path = urllib.parse.urlparse(self.path)
        content_length = int(self.headers['Content-Length'])
        post_data = self.rfile.read(content_length).decode('utf-8')

        if parsed_path.path.startswith('/api/v1/tasks'):
            # Handle task creation
            self.send_response(201)
            self.set_cors_headers()
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            response = {"id": "1", "title": "Sample task", "completed": False}
            self.wfile.write(json.dumps(response).encode())
        elif parsed_path.path.startswith('/api/auth/signup'):
            # Handle signup
            self.send_response(200)
            self.set_cors_headers()
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            response = {"success": True, "message": "Account created successfully", "user": {"id": "1", "email": "user@example.com"}}
            self.wfile.write(json.dumps(response).encode())
        elif parsed_path.path.startswith('/api/auth/login'):
            # Handle login
            self.send_response(200)
            self.set_cors_headers()
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            response = {"success": True, "message": "Login successful", "user": {"id": "1", "email": "user@example.com"}, "token": "fake-jwt-token"}
            self.wfile.write(json.dumps(response).encode())
        elif parsed_path.path.startswith('/api/auth/logout'):
            # Handle logout
            self.send_response(200)
            self.set_cors_headers()
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            response = {"success": True, "message": "Logged out successfully"}
            self.wfile.write(json.dumps(response).encode())
        else:
            self.send_response(404)
            self.set_cors_headers()
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            response = {"error": "Not Found"}
            self.wfile.write(json.dumps(response).encode())

def run_server(port=8000):
    # Listen on localhost to accept both IPv4 and IPv6 connections
    server_address = ('127.0.0.1', port)  # Use IPv4 localhost
    httpd = HTTPServer(server_address, TodoRequestHandler)
    print(f'Starting Enhanced Todo API server on http://127.0.0.1:{port}...')
    print(f'Server endpoints:')
    print(f'  GET  / - API root')
    print(f'  GET  /health - Health check')
    print(f'  GET  /api/v1/tasks - Get tasks')
    print(f'  POST /api/v1/tasks - Create task')
    print(f'  POST /api/auth/signup - User signup')
    print(f'  POST /api/auth/login - User login')
    print(f'  POST /api/auth/logout - User logout')
    httpd.serve_forever()

if __name__ == '__main__':
    import os
    port = int(os.getenv("PORT", 8000))
    run_server(port)