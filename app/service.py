from datetime import date

from sqlalchemy.orm import Session

from app import repository
from app.database import get_engine


def get_weather(country, date_text, city=""):
    day = date.fromisoformat(date_text.strip())
    with Session(get_engine()) as session:
        return repository.find_weather(session, country.strip(), day, city.strip())
