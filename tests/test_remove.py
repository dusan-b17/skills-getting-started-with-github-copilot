from src.app import activities


def test_successful_remove(client):
    # Arrange
    activity = "Chess Club"
    # pick an existing participant
    email = activities[activity]["participants"][0]
    assert email in activities[activity]["participants"]

    # Act
    response = client.delete(f"/activities/{activity}/participants", params={"email": email})

    # Assert
    assert response.status_code == 200
    assert email not in activities[activity]["participants"]


def test_remove_not_signed_up_returns_400(client):
    # Arrange
    activity = "Chess Club"
    email = "not-signed@example.com"
    assert email not in activities[activity]["participants"]

    # Act
    response = client.delete(f"/activities/{activity}/participants", params={"email": email})

    # Assert
    assert response.status_code == 400


def test_remove_activity_not_found_returns_404(client):
    # Arrange
    activity = "No Such Activity"
    email = "nobody@example.com"

    # Act
    response = client.delete(f"/activities/{activity}/participants", params={"email": email})

    # Assert
    assert response.status_code == 404
