import os

from sqlalchemy import create_engine

DEFAULT_URL = "postgresql://user:password@localhost:5433/weather"


def get_engine():
    return create_engine(os.environ.get("DATABASE_URL") or DEFAULT_URL)