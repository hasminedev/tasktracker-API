import pytest

from app import create_app
from app.tasks import reset_store


@pytest.fixture
def client():
    reset_store()
    app = create_app({"TESTING": True})

    with app.test_client() as test_client:
        yield test_client

    reset_store()
