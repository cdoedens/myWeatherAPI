# file: weather_data.py
import pandas as pd
from pathlib import Path
from datetime import date
import numpy as np


def read_lufft():
    base_dir = Path(__file__).resolve().parent
    file_path = base_dir / "sample-station-data-clean.txt"
    df = pd.read_csv(
        file_path,
        sep=';',
        header=None,
        names=[
            "timestamp",
            "temperature",
            "humidity",
            "wind_speed",
            "wind_direction",
            "pressure"
        ]
    )
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    return df


def current_weather():
    df = read_lufft()
    latest_row = df.loc[df['timestamp'].idxmax()]
    return latest_row.to_dict()


def today_max_temp():
    df = read_lufft()
    today = pd.Timestamp(date.today())
    today_data = df[df['timestamp'].dt.date == today.date()]
    if today_data.empty:
        return None
    return today_data['temperature'].max()


def today_min_temp():
    df = read_lufft()
    today = pd.Timestamp(date.today())
    today_data = df[df['timestamp'].dt.date == today.date()]
    if today_data.empty:
        return None
    return today_data['temperature'].min()

def temp_timeseries():
    df = read_lufft()
    df["timestamp"] = df["timestamp"].astype(str)
    return df[["timestamp", "temperature"]].to_dict(orient="records")

