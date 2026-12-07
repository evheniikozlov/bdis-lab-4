from datetime import date, time

from sqlalchemy import Enum, ForeignKey, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship

WIND_DIRECTION_TYPE = Enum(
    "N", "NNE", "NE", "ENE", "E", "ESE", "SE", "SSE",
    "S", "SSW", "SW", "WSW", "W", "WNW", "NW", "NNW",
    name="winddirection",
)


class Base(DeclarativeBase):
    pass


class Weather(Base):
    __tablename__ = "weather"

    id: Mapped[int] = mapped_column(primary_key=True)
    country: Mapped[str] = mapped_column(String(100))
    location_name: Mapped[str] = mapped_column(String(200))
    last_updated: Mapped[date]
    sunrise: Mapped[time]
    sunset: Mapped[time]
    wind_degree: Mapped[int]
    wind_kph: Mapped[float]
    wind_direction: Mapped[str] = mapped_column(WIND_DIRECTION_TYPE)
    temperature_celsius: Mapped[float]

    air_quality: Mapped["AirQuality"] = relationship(back_populates="weather")


class AirQuality(Base):
    __tablename__ = "air_quality"

    id: Mapped[int] = mapped_column(primary_key=True)
    weather_id: Mapped[int] = mapped_column(ForeignKey("weather.id"), unique=True)
    carbon_monoxide: Mapped[float | None]
    ozone: Mapped[float | None]
    nitrogen_dioxide: Mapped[float | None]
    sulphur_dioxide: Mapped[float | None]
    pm2_5: Mapped[float | None]
    pm10: Mapped[float | None]
    us_epa_index: Mapped[int | None]
    gb_defra_index: Mapped[int | None]
    should_go_outside: Mapped[bool]

    weather: Mapped[Weather] = relationship(back_populates="air_quality")
