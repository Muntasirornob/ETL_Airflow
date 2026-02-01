import time
import requests
import pandas as pd
from datetime import datetime
from config.settings import API_KEY, LAT, LON


def extract_sales_data(path: str) -> pd.DataFrame:
    return pd.read_parquet(path)


def extract_weather_data(dates) -> pd.DataFrame:
    weather_data = []

    for date in dates:
        unix_timestamp = int(
            datetime.strptime(str(date), "%Y-%m-%d").timestamp()
        )

        url = (
            "https://api.openweathermap.org/data/2.5/weather"
            f"?lat={LAT}&lon={LON}&appid={API_KEY}&units=imperial"
        )

        response = requests.get(url, timeout=10)

        if response.status_code == 200:
            data = response.json()
            weather_data.append({
                "date": date,
                "temp": data["main"]["temp"],
                "humidity": data["main"]["humidity"],
                "weather_main": data["weather"][0]["main"],
                "weather_desc": data["weather"][0]["description"],
            })

        time.sleep(1)

    return pd.DataFrame(weather_data)
