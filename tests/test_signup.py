from src.app import activities


def test_successful_signup(client):
    # Arrange
    activity = "Chess Club"
    email = "tester@example.com"
    assert email not in activities[activity]["participants"]

    # Act
    response = client.post(f"/activities/{activity}/signup", params={"email": email})

    # Assert
    assert response.status_code == 200
    assert email in activities[activity]["participants"]
    assert "Signed up" in response.json().get("message", "")


def test_duplicate_signup_returns_400(client):
    # Arrange
    activity = "Chess Club"
    email = "dup@example.com"
    # ensure email is present
    if email not in activities[activity]["participants"]:
        activities[activity]["participants"].append(email)

    # Act
    response = client.post(f"/activities/{activity}/signup", params={"email": email})

    # Assert
    assert response.status_code == 400


def test_signup_activity_not_found_returns_404(client):
    # Arrange
    activity = "Nonexistent Activity"
    email = "noone@example.com"

    # Act
    response = client.post(f"/activities/{activity}/signup", params={"email": email})

    # Assert
    assert response.status_code == 404
