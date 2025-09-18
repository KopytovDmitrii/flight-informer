import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_list_chats():
    """Test that list chats endpoint works with user_id parameter"""
    response = client.get("/chat/v1/chats?user_id=123")
    assert response.status_code == 200
    assert "items" in response.json()

def test_create_chat():
    """Test that create chat endpoint works"""
    response = client.post("/chat/v1/chats", json={"user_id": "123", "airport": "DXB"})
    assert response.status_code == 201