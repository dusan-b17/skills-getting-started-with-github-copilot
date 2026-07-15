from src.app import activities


def test_get_activities(client):
    # Arrange
    # client fixture provided by tests/conftest.py
    expected_keys = set(activities.keys())

    # Act
    response = client.get("/activities")

    # Assert
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, dict)
    assert set(data.keys()) == expected_keys
