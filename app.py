from http.server import BaseHTTPRequestHandler, HTTPServer

def metrics():
    return '# HELP cloudshield_up Demo service availability\n# TYPE cloudshield_up gauge\ncloudshield_up 1\n'

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path not in ('/metrics', '/health'):
            self.send_error(404)
            return
        body = (metrics() if self.path == '/metrics' else 'OK').encode()
        self.send_response(200)
        self.send_header('Content-Type', 'text/plain; charset=utf-8')
        self.end_headers()
        self.wfile.write(body)

if __name__ == '__main__':
    HTTPServer(('0.0.0.0', 8000), Handler).serve_forever()
