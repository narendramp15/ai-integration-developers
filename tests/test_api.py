from fastapi.testclient import TestClient
from app.api.main import app

client = TestClient(app)

def test_chat():
    res = client.post("/chat", json={"message":"hello"})
    assert res.status_code == 200