from fastapi.testclient import TestClient

from src.app import activities, app


client = TestClient(app)


def test_unregister_removes_participant(monkeypatch):
    monkeypatch.setitem(
        activities,
        "Test Activity",
        {
            "description": "",
            "schedule": "",
            "max_participants": 2,
            "participants": ["student@example.com", "student@example.com"],
        },
    )

    response = client.delete(
        "/activities/Test%20Activity/signup",
        params={"email": "student@example.com"},
    )

    assert response.status_code == 200
    assert response.json() == {
        "message": "Unregistered student@example.com from Test Activity"
    }
    assert activities["Test Activity"]["participants"] == []


def test_unregister_returns_not_found_for_unregistered_participant(monkeypatch):
    monkeypatch.setitem(
        activities,
        "Test Activity",
        {
            "description": "",
            "schedule": "",
            "max_participants": 2,
            "participants": [],
        },
    )

    response = client.delete(
        "/activities/Test%20Activity/signup",
        params={"email": "student@example.com"},
    )

    assert response.status_code == 404
    assert activities["Test Activity"]["participants"] == []
