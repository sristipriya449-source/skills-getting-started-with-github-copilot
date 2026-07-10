from pathlib import Path

from fastapi.testclient import TestClient

from src.app import app


client = TestClient(app)


def test_duplicate_signup_is_rejected():
    email = "newstudent@mergington.edu"

    first_response = client.post("/activities/Chess Club/signup", params={"email": email})
    second_response = client.post("/activities/Chess Club/signup", params={"email": email})

    assert first_response.status_code == 200
    assert second_response.status_code == 400
    assert second_response.json()["detail"] == "Student is already signed up"


def test_participant_can_be_unregistered():
    activity_name = "Chess Club"
    email = "michael@mergington.edu"

    response = client.delete(f"/activities/{activity_name}/participants/{email}")

    assert response.status_code == 200
    activities = client.get("/activities").json()
    assert email not in activities[activity_name]["participants"]

    client.post(f"/activities/{activity_name}/signup", params={"email": email})


def test_new_activities_are_available():
    response = client.get("/activities")

    assert response.status_code == 200
    activities = response.json()

    for activity_name in [
        "Soccer Team",
        "Swimming Club",
        "Drama Club",
        "Painting Workshop",
        "Math Olympiad",
        "Debate Team",
    ]:
        assert activity_name in activities


def test_activity_cards_include_participants_data():
    html_path = Path("src/static/index.html")
    html = html_path.read_text()

    assert "participants" in html.lower()
