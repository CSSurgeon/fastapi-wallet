from typing import Generator

import pytest
from app.service.database import Base
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.service.dependency import get_db
from app.main import app 
DATABASE_URL = "sqlite:///./test.db"

test_engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})

TestSessionLocal = sessionmaker(autoflush=False,bind=test_engine)

def get_test_db() -> Generator[pytest.Session, None ,None]:
    db = TestSessionLocal()
    try:
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = get_test_db

@pytest.fixture()
def client():
    yield TestClient(app)

@pytest.fixture(autouse=True)
def setup_db():

    Base.metadata.create_all(bind=test_engine)
    yield 
    Base.metadata.drop_all(bind=test_engine)

@pytest.fixture
def db_session() -> Generator[Session, None, None]:
    db = TestSessionLocal()
    try:
        yield db
    finally:
        db.close()
        
