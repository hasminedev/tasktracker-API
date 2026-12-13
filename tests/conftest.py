import pytest

from app import create_app
from app.tasks import _tasks


@pytest.fixture
def client():
    _tasks.clear()
    app = create_app({"TESTING": True})
    with app.test_client() as test_client:
        yield test_client
    _tasks.clear()
