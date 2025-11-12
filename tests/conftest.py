import pytest
from paddockAnalyser import create_app 

@pytest.fixture
def app():
    app = create_app() # Or directly instantiate your Flask app
    app.config.update({
        "TESTING": True,
    })
    # Other setup like database initialization for testing
    yield app
    # Teardown logic if needed, e.g., cleaning up test database

@pytest.fixture
def client(app):
    return app.test_client()