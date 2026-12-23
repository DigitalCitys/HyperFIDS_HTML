from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer 
import json
import sqlite3
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent

def connect_db(db, sqlcommand): # Uses sqlite
    conn = sqlite3.connect(db)
    conn.row_factory = sqlite3.Row
    c = conn.cursor()
    c.execute(sqlcommand)
    table = c.fetchall()
    conn.close()
    return [dict(r) for r in table]

class RequestHandler(SimpleHTTPRequestHandler): # This class was made to carry out the functionality for showing the SQL data in the web browser without Flask, which this program used to be powered by.
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def do_GET(self):
        apiurl = urlsplit(self.path).path

        if apiurl == "/":
            body = (ROOT / "templates" / "arrivals.html").read_bytes()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return

        if apiurl.startswith("/static/"):
            requested_file = Path(self.translate_path(apiurl)).resolve()
            static_root = (ROOT / "static").resolve()
            if requested_file.is_file() and static_root in requested_file.parents:
                super().do_GET()
            else:
                self.send_error(404)
            return

        if apiurl != "/api/flights":
            self.send_error(404)
            return
        
        try:
            rows = connect_db(ROOT / 'flightdata.db', 'SELECT * FROM flights')
        except Exception as e:
            self.send_error(500, str(e))
            return
        body = json.dumps(rows).encode('utf-8')
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(body)


if __name__ == '__main__':
    server = ThreadingHTTPServer(("127.0.0.1", 5000), RequestHandler)
    try:
        server.serve_forever()
    finally:
        server.server_close()