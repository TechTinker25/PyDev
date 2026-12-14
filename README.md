# Weather Prediction AI Chatbot

A Python + Streamlit weather chatbot. It looks up a city, retrieves current weather and a forecast, and answers common questions in a chat interface.

## Features
- Search for a city by name.
- Show current temperature, feels-like temperature, humidity, and wind.
- Display a daily forecast for 1–7 days.
- Ask natural-language questions about rain, temperature, wind, and the forecast.
- Uses Open-Meteo weather and geocoding services; no API key is required.

## Important note
This project does not train a separate machine-learning model. It uses forecasts produced by Open-Meteo's numerical weather-prediction service and a lightweight intent-based chatbot to explain the forecast. Do not describe it as a custom-trained ML weather model.

## Setup (Windows PowerShell)

```powershell
# 1. Open this project folder
cd weather_prediction_ai_chatbot

# 2. Create a virtual environment
python -m venv venv

# 3. Activate it
.\venv\Scripts\Activate.ps1

# 4. Install dependencies
pip install -r requirements.txt

# 5. Run the application
streamlit run app.py
```

If PowerShell blocks activation, run the app using:
```powershell
.\venv\Scripts\python.exe -m streamlit run app.py
```

## Example questions
- Will it rain tomorrow?
- Should I carry an umbrella?
- What is the temperature today?
- How windy will it be tomorrow?
- Show me the forecast.

## Project structure

```text
weather_prediction_ai_chatbot/
├── app.py
├── chatbot.py
├── weather_service.py
├── requirements.txt
└── README.md
```
