"""Database connection. This is the only file that knows WHICH database we use."""
import os

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

# Settings like this come from the environment, never hard-coded secrets.
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./rides.db")

# SQLite needs this option because FastAPI uses several threads.
options = {"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}
engine = create_engine(DATABASE_URL, connect_args=options)
SessionLocal = sessionmaker(bind=engine)


class Base(DeclarativeBase):
    pass


def get_db():
    """Give each request its own database session, and always close it after."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
