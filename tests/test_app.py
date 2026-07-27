from fastapi.testclient import TestClient

from src.app import app


client = TestClient(app)


def test_unregister_participant_removes_their_email():
    response = client.post(
        "/activities/Chess Club/signup?email=test.student@mergington.edu"
    )
    assert response.status_code == 200

    response = client.delete(
        "/activities/Chess Club/unregister?email=test.student@mergington.edu"
    )
    assert response.status_code == 200

    response = client.get("/activities")
    assert response.status_code == 200
    data = response.json()["Chess Club"]
    assert "test.student@mergington.edu" not in data["participants"]
