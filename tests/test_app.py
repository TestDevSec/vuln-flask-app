import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app import create_app  # noqa: E402


def test_index():
    app = create_app()
    with app.test_client() as client:
        resp = client.get("/")
        assert resp.status_code == 200


def test_health():
    app = create_app()
    with app.test_client() as client:
        resp = client.get("/health")
        assert resp.status_code == 200
        assert resp.json["status"] == "ok"


def test_search():
    app = create_app()
    with app.test_client() as client:
        resp = client.get("/search?q=admin")
        assert resp.status_code == 200


def test_greet():
    app = create_app()
    with app.test_client() as client:
        resp = client.get("/greet?name=test")
        assert resp.status_code == 200


def test_feedback():
    app = create_app()
    with app.test_client() as client:
        resp = client.post("/feedback", data={"message": "test"})
        assert resp.status_code == 200


def test_render():
    app = create_app()
    with app.test_client() as client:
        resp = client.get("/render?template=<p>test</p>")
        assert resp.status_code == 200


def test_ping():
    app = create_app()
    with app.test_client() as client:
        resp = client.get("/ping?host=127.0.0.1")
        assert resp.status_code == 200


def test_files():
    app = create_app()
    with app.test_client() as client:
        resp = client.get("/files?path=app.py")
        assert resp.status_code == 200


def test_config():
    app = create_app()
    with app.test_client() as client:
        resp = client.get("/config")
        assert resp.status_code == 200


def test_api_secret():
    app = create_app()
    with app.test_client() as client:
        resp = client.get("/api/secret")
        assert resp.status_code == 200
        assert "api_key" in resp.json
