import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_get_countries_of_arrivals():
    """Test that get countries of arrivals endpoint works"""
    response = client.get("/schedule/v1/airports/DXB/arrivals/countries")
    assert response.status_code == 200
    assert "items" in response.json()

def test_get_destinations_by_city():
    """Test that get destinations by city endpoint works"""
    response = client.get("/schedule/v1/airports/DXB/destinations/cities")
    assert response.status_code == 200
    assert "items" in response.json()