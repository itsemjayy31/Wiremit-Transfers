from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_create_transfer_invalid_amount():
    response = client.post(
        "/transfers",
        json={
            "customer_id": 1,
            "recipient_id": 1,
            "amount": 5
        }
    )
    assert response.status_code == 400


def test_create_transfer_wrong_recipient():
    response = client.post(
        "/transfers",
        json={
            "customer_id": 1,
            "recipient_id": 3,
            "amount": 100
        }
    )
    assert response.status_code == 400


def test_get_existing_transfer():
    response = client.get("/transfers/1")
    assert response.status_code == 200
    assert response.json()["id"] == 1 