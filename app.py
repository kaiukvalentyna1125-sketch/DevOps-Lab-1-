"""Простий вебзастосунок для лабораторних робіт з DevOps.

Команди:
    python app.py build  – зібрати статичну сторінку в папку site/
    python app.py serve  – запустити локальний сервер на http://127.0.0.1:8000
"""

import html
import sys
from datetime import date
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

from main import project_info

SITE_DIR = Path("site")


def render_page(info: dict, build_date: date) -> str:
    """Повертає HTML-сторінку з інформацією про проєкт."""
    rows = "\n".join(
        f"      <li><b>{html.escape(key)}:</b> {html.escape(str(value))}</li>"
        for key, value in info.items()
    )
    return f"""<!DOCTYPE html>
<html lang="uk">
<head>
  <meta charset="utf-8">
  <title>DevOps Lab – {html.escape(info["назва"])}</title>
</head>
<body>
  <h1>DevOps Lab 2 – GitHub Actions</h1>
  <p>Сторінку зібрано і розгорнуто автоматично workflow GitHub Actions.</p>
  <ul>
{rows}
  </ul>
  <p>Дата збірки: {build_date:%d.%m.%Y}</p>
</body>
</html>
"""


def build_site(out_dir: Path = SITE_DIR) -> Path:
    """Записує index.html у вказану папку і повертає шлях до файлу."""
    out_dir.mkdir(parents=True, exist_ok=True)
    index = out_dir / "index.html"
    index.write_text(render_page(project_info(), date.today()), encoding="utf-8")
    return index


class PageHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        body = render_page(project_info(), date.today()).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def main(argv: list) -> int:
    command = argv[1] if len(argv) > 1 else "build"
    if command == "build":
        print(f"Сторінку збережено: {build_site()}")
        return 0
    if command == "serve":
        HTTPServer(("127.0.0.1", 8000), PageHandler).serve_forever()
        return 0
    print(f"Невідома команда: {command}")
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
