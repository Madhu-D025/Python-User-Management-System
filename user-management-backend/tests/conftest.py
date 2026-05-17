import pytest
from app.main import create_app
from app.db.session import Base
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import os

# Use an in-memory SQLite database for testing
os.environ["DATABASE_URL"] = "sqlite:///:memory:"
os.environ["JWT_SECRET_KEY"] = "test-secret"

test_engine = create_engine(
    "sqlite:///:memory:",
    connect_args={"check_same_thread": False}
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=test_engine)

# Patching SessionLocal in app.db.session
from app.db import session as db_session_module
db_session_module.SessionLocal = TestingSessionLocal

@pytest.fixture(scope="module")
def app():
    app_instance = create_app()
    app_instance.config.update({
        "TESTING": True,
    })
    
    Base.metadata.create_all(bind=test_engine)
    
    yield app_instance
    
    Base.metadata.drop_all(bind=test_engine)

@pytest.fixture(scope="module")
def client(app):
    return app.test_client()
