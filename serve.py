#!/usr/bin/env python3
"""Static file server for the RM Que AI AutoBots platform marketing site.

Serves ~/rmque-agents-website/public/ (the read-only marketing page) on
127.0.0.1:8091. The dedicated Cloudflare tunnel
(com.rmque.agentswebsite-tunnel) exposes it as
https://agents.rmqueonlinebusiness.com.

Visitors can only GET static files from the public/ folder — there is
nothing else on this port: no admin page, no API, no login, no data.
"""
import http.server
import os
import re
import socketserver
from pathlib import Path

ROOT = Path(__file__).resolve().parent / "public"
PORT = 8091


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def end_headers(self):
        # Static, rarely-changed content: let the Cloudflare edge cache it.
        self.send_header("Cache-Control", "public, max-age=3600")
        # Advertise seekable files — without this browsers treat hero.mp4 as
        # unseekable and can refuse to auto-loop it.
        self.send_header("Accept-Ranges", "bytes")
        super().end_headers()

    def send_head(self):
        """Serve single byte-ranges (HTTP 206) for video seek + loop support."""
        rng = self.headers.get("Range")
        if not rng:
            return super().send_head()
        m = re.fullmatch(r"bytes=(\d*)-(\d*)", rng.strip())
        if not m or (not m.group(1) and not m.group(2)):
            return super().send_head()
        path = self.translate_path(self.path)
        if os.path.isdir(path) or not os.path.isfile(path):
            return super().send_head()
        size = os.path.getsize(path)
        if m.group(1) == "":  # suffix range: last N bytes
            start, end = max(0, size - int(m.group(2))), size - 1
        else:
            start = int(m.group(1))
            end = min(int(m.group(2)), size - 1) if m.group(2) else size - 1
        if start >= size or start > end:
            self.send_response(416)
            self.send_header("Content-Range", f"bytes */{size}")
            self.end_headers()
            return None
        f = open(path, "rb")
        f.seek(start)
        self.send_response(206)
        self.send_header("Content-Type", self.guess_type(path))
        self.send_header("Content-Range", f"bytes {start}-{end}/{size}")
        self.send_header("Content-Length", str(end - start + 1))
        self.end_headers()
        if self.command == "HEAD":
            f.close()
            return None
        return f

    def log_message(self, fmt, *args):
        pass  # keep launchd logs quiet


class Server(socketserver.ThreadingMixIn, http.server.HTTPServer):
    daemon_threads = True
    allow_reuse_address = True


def main():
    with Server(("127.0.0.1", PORT), Handler) as httpd:
        print(f"serving {ROOT} on 127.0.0.1:{PORT}")
        httpd.serve_forever()


if __name__ == "__main__":
    main()
