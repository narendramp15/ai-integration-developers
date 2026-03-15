from fastapi.testclient import TestClient
from app.api.main import app

client = TestClient(app)

def test_chat():
    response = client.post("/chat", json={"message": "Hello"})
    assert response.status_code == 200