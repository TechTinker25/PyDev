import streamlit as st
from weather_service import geocode_city, get_forecast, format_daily_forecast


st.set_page_config(page_title="Weather Prediction ", layout="wide", initial_sidebar_state="collapsed")

st.title("Weather Prediction", anchor=False)
col_city, col_days, col_btn = st.columns([2, 2, 1])
with col_city:
    city = st.text_input("Enter city", value="Pune")
with col_days:
    days = st.slider("Next Week days", min_value=1, max_value=7, value=5)
with col_btn:
    st.markdown('<div style="margin-top: 28px;"></div>', unsafe_allow_html=True)
    get_weather = st.button("Get weather", type="primary", use_container_width=True)
st.divider()

if "weather_data" not in st.session_state:
    st.session_state.weather_data = None
if "location_data" not in st.session_state:
    st.session_state.location_data = None
if "chat" not in st.session_state:
    st.session_state.chat = []

if get_weather or st.session_state.weather_data is None:
    if city.strip():
        with st.spinner("Finding location and loading forecast..."):
            try:
                location = geocode_city(city.strip())
                if not location:
                    st.error("I couldn't find that city. Check the spelling and try again.")
                else:
                    data = get_forecast(location["latitude"], location["longitude"], days)
                    st.session_state.location_data = location
                    st.session_state.weather_data = data
                    st.session_state.chat = []
            except Exception as exc:
                st.error(f"Unable to load weather data: {exc}")
    else:
        st.warning("Please enter a city.")

location = st.session_state.location_data
weather = st.session_state.weather_data

if location and weather:
    st.subheader(f"Weather in {location['name']}, {location.get('country', '')}", anchor=False)
    current = weather.get("current", {})
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Temperature", f"{current.get('temperature_2m', '—')} °C")
    c2.metric("Feels like", f"{current.get('apparent_temperature', '—')} °C")
    c3.metric("Humidity", f"{current.get('relative_humidity_2m', '—')}%")
    c4.metric("Wind speed", f"{current.get('wind_speed_10m', '—')} km/h")

    st.subheader("Daily forecast", anchor=False)
    forecast_df = format_daily_forecast(weather)
    allowed_columns = ["Date", "Condition", "Min (°C)", "Max (°C)", "Rain chance (%)"]
    forecast_df = forecast_df[[col for col in allowed_columns if col in forecast_df.columns]]
    st.dataframe(
        forecast_df,
        use_container_width=True,
        hide_index=True,
        column_order=allowed_columns,
    )

    for item in st.session_state.chat:
        with st.chat_message(item["role"]):
            st.markdown(item["content"])
