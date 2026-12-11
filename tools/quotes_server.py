#!/usr/bin/env python3
"""Serve the interview's quotes endpoint locally using only Python's standard library."""

import argparse
import json
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlsplit

QUOTES = [
    {"_id": "q1", "content": "The unexamined life is not worth living.", "author": "Socrates"},
    {"_id": "q2", "content": "Knowledge is power.", "author": "Francis Bacon"},
    {"_id": "q3", "content": "What is done cannot be undone.", "author": "William Shakespeare"},
]


class QuotesHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        url = urlsplit(self.path)
        if url.path != "/quotes/random":
            self.send_json(404, {"message": "Endpoint not found"})
            return

        value = parse_qs(url.query, keep_blank_values=True).get("limit", ["1"])[0]
        try:
            limit = int(value)
            if not 1 <= limit <= 50:
                raise ValueError
        except ValueError:
            self.send_json(400, {"message": "limit must be an integer from 1 to 50"})
            return

        time.sleep(0.75)
        if self.server.fail_requests:
            self.send_json(503, {"message": "Service unavailable"})
        else:
            self.send_json(200, QUOTES[:limit])

    def send_json(self, status, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument("--fail", action="store_true", help="Respond with HTTP 503")
    args = parser.parse_args()

    with ThreadingHTTPServer(("127.0.0.1", args.port), QuotesHandler) as server:
        server.fail_requests = args.fail
        print(f"Quotes API: http://127.0.0.1:{server.server_port}/", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
