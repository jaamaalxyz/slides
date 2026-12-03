#!/usr/bin/env python3
"""Local preview server for the slides.

Usage:  python3 scripts/preview.py [topic-path] [--port 8000]
Example: python3 scripts/preview.py chemistry/polymerization.html

Serves the repo root with caching disabled, so a normal browser refresh
always shows your latest edit. Press Ctrl+C to stop.
"""
import argparse
import functools
import http.server
import os
import socketserver
import threading
import webbrowser

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class NoCacheHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-store, max-age=0")
        super().end_headers()

    def log_message(self, fmt, *args):  # keep the terminal quiet
        pass


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("page", nargs="?", default="", help="e.g. chemistry/polymerization.html")
    ap.add_argument("--port", type=int, default=8000)
    ap.add_argument("--no-open", action="store_true", help="do not open the browser")
    args = ap.parse_args()

    handler = functools.partial(NoCacheHandler, directory=ROOT)
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(("127.0.0.1", args.port), handler) as httpd:
        url = f"http://localhost:{args.port}/{args.page}"
        print(f"Previewing {url}\nEdit a file, then refresh the browser (Cmd+R). Ctrl+C to stop.")
        if not args.no_open:
            threading.Timer(0.5, lambda: webbrowser.open(url)).start()
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nStopped.")


if __name__ == "__main__":
    main()
