# main.py
from fastapi import FastAPI
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from fastapi.middleware.cors import CORSMiddleware
import os, sys
import dbread

app = FastAPI(
    title="My Weather API",
    description="Test API serving data from local Lufft weather station data",
    version="0.1.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "Welcome to My Weather API for testing Lufft data"}

@app.get("/weather/current")
def get_current_weather():
    return dbread.current_weather()

@app.get("/weather/temperature_timeseries")
def get_temp_timeseries():
    return dbread.temp_timeseries()

@app.get("/weather/today/max_temp")
def get_today_max_temp():
    max_temp = dbread.today_max_temp()
    return {"max_temperature": max_temp}


@app.get("/weather/today/min_temp")
def get_today_min_temp():
    min_temp = dbread.today_min_temp()
    return {"min_temperature": min_temp}


