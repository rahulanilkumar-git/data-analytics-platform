import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app import create_app, db


class TestConfig:
    TESTING = True
    SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    UPLOAD_FOLDER = "test_uploads"
    AZURE_STORAGE_CONNECTION_STRING = ""
    AZURE_STORAGE_CONTAINER = "analytics"
    POWER_BI_WORKSPACE_ID = ""
    POWER_BI_DATASET_ID = ""
    POWER_BI_TENANT_ID = ""
    POWER_BI_CLIENT_ID = ""
    POWER_BI_CLIENT_SECRET = ""
    SCHEDULER_ENABLED = False
    CELERY_BROKER_URL = "memory://"
    CELERY_RESULT_BACKEND = "cache+memory://"


@pytest.fixture()
def app():
    app = create_app(TestConfig)
    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()


@pytest.fixture()
def client(app):
    return app.test_client()
