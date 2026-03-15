import pytest
import os
from app import createApp, db

@pytest.fixture
def app():
    os.environ['FLASK_ENV'] = 'test'
    app = createApp('test')
    
    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()

@pytest.fixture
def client(app):
    return app.test_client()

@pytest.fixture
def runner(app):
    return app.test_cli_runner()
