import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.database import get_db, Base
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# Use a synchronous engine for testing
sync_engine = create_engine("sqlite:///:memory:")
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=sync_engine)

@pytest.fixture(scope="module")
def client():
    Base.metadata.create_all(sync_engine)

    def override_get_db():
        try:
            db = TestingSessionLocal()
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app, base_url="http://testserver/auth/v1") as c:
        yield c

    Base.metadata.drop_all(sync_engine)
    app.dependency_overrides = {}

def test_login_redirect(client: TestClient):
    """Test that login endpoint returns a 302 redirect"""
    response = client.get("/login")
    assert response.status_code == 302
    assert "location" in response.headers

def test_get_current_user(client: TestClient):
    """Test that get current user endpoint returns user data"""
    response = client.get("/me")
    assert response.status_code == 200
    assert "id" in response.json()
    assert "email" in response.json()

def test_root_endpoint(client: TestClient):
    """Test that the root endpoint returns a message"""
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Auth Service for Flight Informer"}