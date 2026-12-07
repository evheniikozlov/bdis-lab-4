import pandas as pd
from sqlalchemy import Enum, text

from app.database import get_engine

CSV_PATH = "GlobalWeatherRepository.csv"

# назва в CSV -> назва в базі
COLUMNS = {
    "country": "country",
    "location_name": "location_name",
    "last_updated": "last_updated",
    "sunrise": "sunrise",
    "sunset": "sunset",
    "wind_degree": "wind_degree",
    "wind_kph": "wind_kph",
    "wind_direction": "wind_direction",
    "temperature_celsius": "temperature_celsius",
    "air_quality_Carbon_Monoxide": "air_quality_carbon_monoxide",
    "air_quality_Ozone": "air_quality_ozone",
    "air_quality_Nitrogen_dioxide": "air_quality_nitrogen_dioxide",
    "air_quality_Sulphur_dioxide": "air_quality_sulphur_dioxide",
    "air_quality_PM2.5": "air_quality_pm2_5",
    "air_quality_PM10": "air_quality_pm10",
    "air_quality_us-epa-index": "air_quality_us_epa_index",
    "air_quality_gb-defra-index": "air_quality_gb_defra_index",
}

WIND_DIRECTION_TYPE = Enum(
    "N", "NNE", "NE", "ENE", "E", "ESE", "SE", "SSE",
    "S", "SSW", "SW", "WSW", "W", "WNW", "NW", "NNW",
    name="winddirection",
)


def read_weather_csv(path):
    df = pd.read_csv(path, usecols=list(COLUMNS))
    df = df.rename(columns=COLUMNS)
    df["last_updated"] = pd.to_datetime(df["last_updated"]).dt.date
    for column in ("sunrise", "sunset"):
        df[column] = pd.to_datetime(df[column], format="%I:%M %p").dt.time
    return df


def load_weather(path, engine):
    with engine.connect() as connection:
        count = connection.execute(text("SELECT COUNT(*) FROM weather")).scalar()
    if count > 0:
        print(f"У таблиці вже є {count} рядків, завантаження пропущено")
        return

    df = read_weather_csv(path)
    df.to_sql(
        "weather",
        engine,
        if_exists="append",
        index=False,
        dtype={"wind_direction": WIND_DIRECTION_TYPE},
    )
    print(f"Завантажено {len(df)} записів")


if __name__ == "__main__":
    load_weather(CSV_PATH, get_engine())
