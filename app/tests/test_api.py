from fastapi.testclient import TestClient

from app.backend.api import app

client = TestClient(app)


# =========================================================
# Health endpoint
# =========================================================

def test_health_endpoint():

    response = client.get(
        "/health"
    )

    assert response.status_code == 200

    assert response.json() == {
        "status": "healthy"
    }


# =========================================================
# Invalid date
# =========================================================

def test_invalid_date_is_rejected():

    payload = {
        "origin": "Hannover",
        "destinations": [
            "Munich"
        ],
        "start_date": "banana",
        "end_date": "2026-09-20",
    }

    response = client.post(
        "/plan",
        json=payload
    )

    assert response.status_code == 422


# =========================================================
# Invalid date range
# =========================================================

def test_end_date_before_start_date():

    payload = {
        "origin": "Hannover",
        "destinations": [
            "Munich"
        ],
        "start_date": "2026-09-20",
        "end_date": "2026-09-10",
    }

    response = client.post(
        "/plan",
        json=payload
    )

    assert response.status_code == 422


# =========================================================
# Empty destination list
# =========================================================

def test_empty_destinations_are_rejected():

    payload = {
        "origin": "Hannover",
        "destinations": [],
        "start_date": "2026-09-10",
        "end_date": "2026-09-20",
    }

    response = client.post(
        "/plan",
        json=payload
    )

    assert response.status_code == 422