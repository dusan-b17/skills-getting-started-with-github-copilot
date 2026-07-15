from copy import deepcopy

import pytest
from fastapi.testclient import TestClient

from src.app import app, activities


@pytest.fixture
def client():
    """Provide a TestClient and restore in-memory `activities` after each test.

    AAA pattern is applied in tests; this fixture only manages setup/teardown.
    """
    original = deepcopy(activities)
    with TestClient(app) as c:
        yield c

    # Restore original in-memory state
    activities.clear()
    activities.update(original)
