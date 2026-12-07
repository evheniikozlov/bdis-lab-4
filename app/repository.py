from sqlalchemy import func, select
from sqlalchemy.orm import joinedload

from app.models import Weather


def find_weather(session, country, day, city=""):
    query = (
        select(Weather)
        .options(joinedload(Weather.air_quality))
        .where(func.lower(Weather.country) == country.lower(),
               Weather.last_updated == day)
        .order_by(Weather.location_name)
    )
    if city:
        query = query.where(func.lower(Weather.location_name) == city.lower())
    return session.scalars(query).all()