import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_interpret_user_question():
    """Test that interpret endpoint works"""
    response = client.post("/llm/v1/interpret", 
                          json={"airport": "DXB", "text": "What flights are arriving today?"})
    assert response.status_code == 200
    assert "answer" in response.json()
    assert "reasoning" in response.json()