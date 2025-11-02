import streamlit as st
import pandas as pd
import requests
import plotly.express as px

API_BASE = "http://localhost:8000/weather"

st.set_page_config(page_title="My Weather Dashboard", layout="wide")

st.title("🌤️ My Weather Station Dashboard")

# --- Current Weather ---
st.header("Current Weather")

try:
    response = requests.get(f"{API_BASE}/current")
    response.raise_for_status()
    current = response.json()

    col1, col2, col3 = st.columns(3)
    col1.metric("Temperature (°C)", f"{current['temperature']:.1f}")
    col2.metric("Humidity (%)", f"{current['humidity']}")
    col3.metric("Pressure (hPa)", f"{current['pressure']:.1f}")

    col4, col5 = st.columns(2)
    col4.metric("Wind Speed (m/s)", f"{current['wind_speed']:.1f}")
    col5.metric("Wind Direction (°)", f"{current['wind_direction']:.0f}")

    st.caption(f"Last updated: {current['timestamp']}")
except Exception as e:
    st.error(f"Could not fetch current weather: {e}")


# --- Temperature Time Series ---
st.header("Temperature Time Series")

try:
    response = requests.get(f"{API_BASE}/temperature_timeseries")
    response.raise_for_status()
    temp_data = response.json()
    df = pd.DataFrame(temp_data)

    # Convert timestamp column
    if "timestamp" in df.columns:
        df["timestamp"] = pd.to_datetime(df["timestamp"])

    fig = px.line(df, x="timestamp", y="temperature", title="Temperature Over Time")
    st.plotly_chart(fig, use_container_width=True)
except Exception as e:
    st.error(f"Could not fetch temperature data: {e}")

