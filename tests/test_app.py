"""Pruebas unitarias de la app Hola Mundo (pytest)."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "app"))

from app import app  # noqa: E402


def cliente():
    app.config["TESTING"] = True
    return app.test_client()


def test_inicio_responde_200():
    assert cliente().get("/").status_code == 200


def test_inicio_muestra_hola_mundo():
    assert "¡Hola Mundo!" in cliente().get("/").get_data(as_text=True)


def test_health_devuelve_ok():
    r = cliente().get("/health")
    assert r.status_code == 200
    assert r.get_json()["estado"] == "ok"


def test_ruta_inexistente_da_404():
    assert cliente().get("/no-existe").status_code == 404
