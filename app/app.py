import os
import socket
from datetime import datetime

from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def hola():
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <title>Hola Mundo DevOps</title>
  <style>
    body {{ font-family: Arial, sans-serif; background: #0b1e35; color: #fff;
           display: flex; align-items: center; justify-content: center; height: 100vh; margin: 0; }}
    .card {{ text-align: center; padding: 40px 60px; border-radius: 16px; background: #13304f; }}
    h1 {{ margin: 0 0 10px; font-size: 42px; }}
    p {{ color: #c7d4e8; margin: 6px 0; }}
  </style>
</head>
<body>
  <div class="card">
    <h1>¡Hola Mundo! 🐳</h1>
    <p>App en Python + Flask dentro de un contenedor Docker</p>
    <p>Versión {os.getenv("APP_VERSION", "1.0.0")} · Contenedor: {socket.gethostname()}</p>
    <p>Brayan Beltre · 2021-1634 · ITLA</p>
  </div>
</body>
</html>"""


@app.route("/health")
def health():
    return jsonify(estado="ok", hora=datetime.now().isoformat(timespec="seconds"))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "5000")))
