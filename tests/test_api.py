from fastapi.testclient import TestClient

from api import app

client = TestClient(app)


def test_demo():
    assert client.get("/demo").json()["errors"] == 5


def test_upload():
    files = {"file": "2026-01-01 10:00:00 ERROR boom"}
    assert client.post("/analyze", files=files).json()["errors"] == 1


def test_dashboard_page():
    assert client.get("/").status_code == 200
