from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from app.main import app

IMAGES_DIR = Path(__file__).parent / "test_images"
ANALYZE = "/api/v1/fatigue/analyze"


@pytest.fixture(scope="module")
def client():
    with TestClient(app) as c:  # el "with" ejecuta el inicio y carga el modelo
        yield c


def test_health(client):
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


def test_analyze_sin_archivo(client):
    assert client.post(ANALYZE).status_code == 422


def test_analyze_archivo_vacio(client):
    r = client.post(ANALYZE, files={"file": ("a.jpg", b"", "image/jpeg")})
    assert r.status_code == 400


def test_analyze_formato_invalido(client):
    r = client.post(ANALYZE, files={"file": ("a.txt", b"hola", "text/plain")})
    assert r.status_code == 415


def test_analyze_imagen_danada(client):
    r = client.post(ANALYZE, files={"file": ("a.jpg", b"no soy una imagen", "image/jpeg")})
    assert r.status_code == 422


def test_analyze_con_foto_real(client):
    fotos = sorted(IMAGES_DIR.glob("*.jp*g"))
    if not fotos:
        pytest.skip("No hay fotos de prueba")
    r = client.post(ANALYZE, files={"file": (fotos[0].name, fotos[0].read_bytes(), "image/jpeg")})
    assert r.status_code == 200
    body = r.json()
    for campo in ("alert", "eye_state", "risk_level", "confidence"):
        assert campo in body


def test_history(client):
    r = client.get("/api/v1/fatigue/history")
    assert r.status_code == 200
    assert "total" in r.json() and "events" in r.json()