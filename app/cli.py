from app.service import get_weather


def print_record(w):
    aq = w.air_quality
    print("=" * 50)
    print(f"{w.country}, {w.location_name}, {w.last_updated}")
    print(f"Температура: {w.temperature_celsius} °C")
    print(f"Вітер: {w.wind_kph} км/год, {w.wind_direction} ({w.wind_degree}°)")
    print(f"Схід: {w.sunrise:%H:%M}, захід: {w.sunset:%H:%M}")
    print(f"CO: {aq.carbon_monoxide}, O3: {aq.ozone}")
    print(f"NO2: {aq.nitrogen_dioxide}, SO2: {aq.sulphur_dioxide}")
    print(f"PM2.5: {aq.pm2_5}, PM10: {aq.pm10}")
    print(f"EPA: {aq.us_epa_index}, DEFRA: {aq.gb_defra_index}")
    print(f"Чи варто виходити: {'так' if aq.should_go_outside else 'ні'}")


def main():
    country = input("Країна (англійською): ")
    date_text = input("Дата (РРРР-ММ-ДД): ")
    city = input("Місто (Enter - усі): ")
    try:
        records = get_weather(country, date_text, city)
    except ValueError:
        print("Невірний формат дати")
        return
    if not records:
        print("Даних немає")
        return
    for record in records:
        print_record(record)


if __name__ == "__main__":
    main()
