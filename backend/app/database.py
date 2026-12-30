"""Database engine, session factory, and the FastAPI session dependency."""

from collections.abc import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from app.config import settings

# `check_same_thread` is only needed for SQLite; it is ignored by other DBs.
connect_args = (
    {"check_same_thread": False}
    if settings.database_url.startswith("sqlite")
    else {}
)

# The engine manages the connections to the database. It is created once, when
# this module is first imported, and shared by the whole application.
engine = create_engine(settings.database_url, connect_args=connect_args)
# Creates one session for each request. Changes are saved only when the code calls
# commit() itself.
SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)


class Base(DeclarativeBase):
    """Base class for all ORM models."""


# Endpoints receive the session through `Depends(get_db)`. FastAPI runs the code
# after `yield` when the request is finished, also when the endpoint fails.
def get_db() -> Generator[Session, None, None]:
    """Yield a database session and guarantee it is closed afterwards."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
