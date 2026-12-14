"""Flask-застосунок для ручного розгортання на AWS EC2 (ЛР № 4).

Запуск на сервері:  sudo gunicorn -b 0.0.0.0:80 web:app
"""

import html
import socket
from datetime import datetime, timezone

from flask import Flask

from main import project_info

app = Flask(__name__)


@app.route("/")
def index():
    rows = "".join(
        f"<li><b>{html.escape(key)}:</b> {html.escape(str(value))}</li>"
        for key, value in project_info().items()
    )
    now = datetime.now(timezone.utc)
    return f"""<!DOCTYPE html>
<html lang="uk">
<head><meta charset="utf-8"><title>DevOps Lab 4 – EC2</title></head>
<body>
  <h1>DevOps Lab 4 – Flask на AWS EC2</h1>
  <p>Застосунок розгорнуто вручну на віртуальному сервері EC2 і запущено через Gunicorn.</p>
  <ul>{rows}</ul>
  <p>Сервер: {html.escape(socket.gethostname())}</p>
  <p>Час відповіді (UTC): {now:%d.%m.%Y %H:%M:%S}</p>
</body>
</html>
"""


@app.route("/health")
def health():
    return {"status": "ok"}
