import requests
import streamlit as st
from dotenv import load_dotenv
import os

load_dotenv()

API_KEY = os.getenv("WEATHER_API_KEY")

st.set_page_config(
    page_title="weather app",
    page_icon="☁"
)

st.title("⛅weather app")
st.write("Enter your city name and click the button to get your weather")

city = st.text_input("Enter the city name")

API_URL = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

if st.button("Fetch weather Data"):
    response = requests.get(API_URL)
    if response.status_code == 200:
        st.success("Data Fetched Successfully")
        data  = response.json()

        name = data["name"]
        country = data["sys"]["country"]
        st.subheader(f"weather data for {name},{country}")
        # Fetch data in varibles
        
        temperature = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        wind_speed = data["wind"]["speed"]
        weather = data["weather"][0]["main"]

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Temperature", f"🌡️{temperature}°C")
        col2.metric("humidity", f"💦{humidity}%")
        col3.metric("wind speed", f"💨{wind_speed} m/s")
        col4.metric("weather condition", f"⛅{weather}")

    else: st.error("invalid city name")
    

