from fastapi.testclient import TestClient

from src.app import activities, app


client = TestClient(app)


def test_student_can_be_removed_from_activity():
    activity_name = "Chess Club"
    email = "newstudent@example.com"

    if email in activities[activity_name]["participants"]:
        activities[activity_name]["participants"].remove(email)

    signup_response = client.post(f"/activities/{activity_name}/signup?email={email}")
    assert signup_response.status_code == 200
    assert email in activities[activity_name]["participants"]

    unregister_response = client.delete(f"/activities/{activity_name}/signup?email={email}")
    assert unregister_response.status_code == 200
    assert email not in activities[activity_name]["participants"]
