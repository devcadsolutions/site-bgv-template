"""Build a single self-contained HTML file from index.html.

Every reference to assets/img/<file> is replaced with a base64 data URL, so
the page works as one file (for example as a claude.ai artifact, or to send
to a client as an attachment).

Usage:  python tools/build_single_file.py [output.html]
Default output: dist/index.single.html
"""
import base64
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
MIME = {".jpg": "jpeg", ".jpeg": "jpeg", ".png": "png", ".webp": "webp", ".gif": "gif", ".svg": "svg+xml"}


def inline(match):
    path = ROOT / match.group(0)
    data = base64.b64encode(path.read_bytes()).decode()
    return f"data:image/{MIME[path.suffix.lower()]};base64,{data}"


def main():
    out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "dist" / "index.single.html"
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    html = re.sub(r"assets/img/[\w.-]+\.(?:jpe?g|png|webp|gif|svg)", inline, html)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8", newline="")
    print(f"Wrote {out} ({out.stat().st_size / 1024:.0f} KB)")


if __name__ == "__main__":
    main()
