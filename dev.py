"""Run the studio's live local preview with Python 3."""
import argparse
import io
import os
import subprocess
import sys
import tempfile
import threading
import time
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent
DIST = ROOT / "dist"
SOURCES = [ROOT / "build.py", ROOT / "content.py"]
REVISION_PATH = "/__studio_dev__/revision"

# The revision is embedded when the page is served, so a save during page load is observed.
RELOAD_SCRIPT = """<script>
(() => {
  const initial = "REVISION";
  async function check() {
    try {
      const response = await fetch("/__studio_dev__/revision", {cache: "no-store"});
      if (response.ok && (await response.text()) !== initial) {
        location.reload();
        return;
      }
    } catch (_) { /* The local server may be restarting. */ }
    setTimeout(check, 650);
  }
  check();
})();
</script>"""


def stamp(path):
    stat = path.stat()
    return stat.st_mtime_ns, stat.st_size


class Preview:
    def __init__(self):
        self.lock = threading.Lock()
        self.signature = None
        self.source_signature = None
        self.pages = {}
        self.revision = str(time.time_ns())

    def refresh(self):
        with self.lock:
            assets = {}
            for path in DIST.rglob("*"):
                try:
                    if path.is_file():
                        assets[path] = stamp(path)
                except FileNotFoundError:
                    continue  # Editors can replace a file between listing and reading it.
            sources = tuple(stamp(p) if p.exists() else None for p in SOURCES)
            signature = (assets, sources)
            if signature == self.signature:
                return
            self.signature = signature
            if sources != self.source_signature:
                self.source_signature = sources
                # Build in isolation. A broken template never replaces the last working pages.
                with tempfile.TemporaryDirectory() as work:
                    output = Path(work) / "dist"
                    output.mkdir()
                    result = subprocess.run(
                        [sys.executable, "-B", "-X", "pycache_prefix=" + work, str(SOURCES[0])],
                        cwd=work, check=False,
                    )
                    if result.returncode == 0:
                        newest = max(s[0] for s in sources if s)
                        self.pages = {
                            p.name: (newest, p.read_bytes()) for p in output.glob("*.html")
                        }
                    else:
                        print("Build failed. Fix the error above and save again.", flush=True)
            self.revision = str(time.time_ns())

    def html(self, path):
        item = self.pages.get(path.name) if path.parent == DIST else None
        if item and (not path.is_file() or item[0] >= path.stat().st_mtime_ns):
            return item[1]
        return path.read_bytes()


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(DIST), **kwargs)

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def send_head(self):
        state = self.server.preview
        url = urlsplit(self.path).path
        if url == REVISION_PATH:
            state.refresh()
            return self.response_bytes("text/plain", state.revision.encode())
        path = Path(self.translate_path(url))
        if url.endswith("/"):
            path = path / "index.html"
        if path.suffix != ".html":
            del self.headers["If-Modified-Since"]
            return super().send_head()
        state.refresh()
        try:
            with state.lock:
                raw = state.html(path)
                revision = state.revision
        except FileNotFoundError:
            self.send_error(404)
            return None
        script = RELOAD_SCRIPT.replace("REVISION", revision).encode()
        page, end, tail = raw.rpartition(b"</body>")
        return self.response_bytes("text/html; charset=utf-8", page + script + end + tail if end else raw + script)

    def response_bytes(self, content_type, data):
        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        return io.BytesIO(data)

    def log_request(self, code="-", size="-"):
        if self.path != REVISION_PATH:
            super().log_request(code, size)


def git(*args):
    result = subprocess.run(
        ["git", *args], cwd=ROOT, capture_output=True, text=True, check=True,
        stdin=subprocess.DEVNULL, timeout=25,
        env={**os.environ, "GIT_TERMINAL_PROMPT": "0"},
    )
    return result.stdout.strip()


def follow_main():
    previous = None
    while True:
        try:
            if git("branch", "--show-current") != "main" or git("status", "--porcelain"):
                message = "GitHub sync paused while you have local changes or are on another branch."
            else:
                git("fetch", "--quiet", "--no-tags", "origin", "main")
                target = git("rev-parse", "FETCH_HEAD")
                if target == git("rev-parse", "HEAD"):
                    message = "GitHub main is up to date."
                elif git("branch", "--show-current") == "main" and not git("status", "--porcelain"):
                    git("merge", "--ff-only", target)
                    message = "Synced GitHub main at " + git("rev-parse", "--short", "HEAD") + "."
                else:
                    message = "GitHub sync paused while editing."
        except (OSError, subprocess.SubprocessError):
            message = "Automatic update unavailable. Preview is running; sync will retry in 30 seconds."
        if message != previous:
            print(message, flush=True)
            previous = message
        time.sleep(30)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", default=8000, type=int)
    parser.add_argument("--sync", action="store_true", help="Follow origin/main when local main is clean.")
    args = parser.parse_args()
    try:
        server = ThreadingHTTPServer(("127.0.0.1", args.port), Handler)
    except OSError as error:
        parser.exit(1, f"Could not start localhost on port {args.port}: {error}. Try --port 8001.\n")
    with server:
        server.preview = Preview()
        server.preview.refresh()
        if args.sync:
            threading.Thread(target=follow_main, daemon=True).start()
        print(f"Live preview at http://localhost:{server.server_port}/  (Ctrl+C to stop)", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
