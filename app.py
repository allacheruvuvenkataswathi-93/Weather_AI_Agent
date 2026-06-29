import streamlit as st

from weather import get_weather
from prediction import predict
from kelly import kelly_criterion
from paper_trade import save_trade
from statistics import get_statistics

st.set_page_config(
    page_title="Weather AI Agent",
    layout="wide"
)

st.title("🌦️ Weather Prediction AI Agent")

st.write("Analyze weather predictions for 5 cities using AI and Kelly Criterion.")

cities = [
    "Mumbai",
    "London",
    "New York",
    "Tokyo",
    "Sydney"
]

if st.button("Analyze All Cities"):

    for city in cities:

        st.markdown("---")

        weather = get_weather(city)

        st.subheader(f"📍 {city}")

        st.write("### Current Weather")
        st.write(weather)

        result = predict(weather)

        st.write("### Prediction")
        st.write(result)

        probability = result["Confidence"] / 100

        bet = kelly_criterion(probability, 2.0)

        st.write("### Kelly Criterion")
        st.success(f"Recommended Bet Size: {bet}%")

        save_trade(
            city,
            result["Prediction"],
            result["Decision"],
            result["Confidence"],
            bet
        )

        st.success("✅ Paper Trade Saved")

st.markdown("---")

st.header("📊 Statistics")

stats = get_statistics()

st.write(stats)