import os, socket, http.server

def db():
    host = os.environ.get("DB_HOST", "postgres")
    try:
        socket.create_connection((host, 5432), timeout=2).close()
        return f"reachable at {host}:5432"
    except OSError as error:
        return f"unreachable ({error})"

class Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        secret = os.environ.get("APP_SECRET", "")
        body = "\n".join([
            f"ployz preview test (greeting branch, second push), commit {os.environ.get('COMMIT', 'unknown')}",
            f"APP_SECRET: {'set, ' + str(len(secret)) + ' characters' if secret else 'not set'}",
            f"postgres: {db()}",
        ]) + "\n"
        self.send_response(200)
        self.send_header("content-type", "text/plain")
        self.end_headers()
        self.wfile.write(body.encode())

http.server.ThreadingHTTPServer(("", int(os.environ.get("PORT", "8080"))), Handler).serve_forever()
