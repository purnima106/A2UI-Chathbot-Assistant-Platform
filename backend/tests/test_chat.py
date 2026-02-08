from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_root():
    r = client.get("/")
    assert r.status_code == 200
    assert "message" in r.json()


def test_send_message():
    r = client.post("/api/chat/message", json={"message": "Hello, my email is test@example.com"})
    assert r.status_code == 200
    data = r.json()
    assert "component_type" in data or "componentType" in data
    assert "data" in data
