"""Each test gets a fresh, empty, in-memory database."""
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.database import Base, get_db
from app.main import app

RIDE = {"title": "Sunrise run", "meetup": "Clermont", "max_riders": 2}


@pytest.fixture
def client():
    engine = create_engine(
        "sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool
    )
    Base.metadata.create_all(engine)
    TestSession = sessionmaker(bind=engine)

    def test_db():
        with TestSession() as db:
            yield db

    app.dependency_overrides[get_db] = test_db
    yield TestClient(app)
    app.dependency_overrides.clear()


def join(client, name, ride_id=1):
    return client.post(f"/rides/{ride_id}/join", json={"name": name})


# These pass already.
def test_create_and_list(client):
    assert client.post("/rides", json=RIDE).status_code == 201
    assert client.get("/rides").json()[0]["title"] == "Sunrise run"


def test_bad_input_is_rejected(client):
    assert client.post("/rides", json={**RIDE, "max_riders": 0}).status_code == 422


def test_missing_ride_is_404(client):
    assert client.get("/rides/99").status_code == 404


# These fail until join_ride is written.
def test_join(client):
    client.post("/rides", json=RIDE)
    response = join(client, "Lou")
    assert response.status_code == 201
    assert response.json()["riders"][0]["name"] == "Lou"


def test_join_missing_ride(client):
    assert join(client, "Lou", ride_id=99).status_code == 404


def test_cannot_join_twice(client):
    client.post("/rides", json=RIDE)
    join(client, "Lou")
    assert join(client, "Lou").status_code == 409


def test_cannot_join_full_ride(client):
    client.post("/rides", json=RIDE)
    join(client, "Lou")
    join(client, "Bella")
    assert join(client, "Nina").status_code == 409
