from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse

import requests
import schedule
import time
import threading
from plyer import notification

app = FastAPI()

current_city = "Andhra Pradesh"


# convert city name to coordinates
def get_coordinates(city):
    try:
        url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}"
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()

        if "results" in data:
            result = data["results"][0]
            return result["latitude"], result["longitude"]

    except Exception as e:
        print("Error fetching coordinates:", e)

    return None, None


# fetch weather data
def get_weather(city):
    lat, lon = get_coordinates(city)

    if lat is None:
        return {"error": "city not found"}

    try:
        url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"

        response = requests.get(url)
        response.raise_for_status()
        data = response.json()

        weather = data.get("current_weather", {})

        return {
            "city": city,
            "temperature": weather.get("temperature"),
            "windspeed": weather.get("windspeed"),
            "winddirection": weather.get("winddirection"),
            # removed invalid "condition"
        }

    except Exception as e:
        return {"error": str(e)}


# Notification
def send_alert(message):
    print("Alert:", message)
    notification.notify(title="Weather Alert", message=message, timeout=5)


# Alert logic
def check_weather_conditions():
    global current_city
    city = current_city
    weather = get_weather(city)

    # fixed typo
    if "error" in weather:
        print(weather["error"])
        return

    temperature = weather.get("temperature")

    if temperature is None:
        print("Temperature data not available")
        return

    if temperature > 35:
        send_alert(f"High temperature alert in {city}: {temperature}°C")
    else:
        print(f"Normal weather in {city}: {temperature}°C")


# Scheduler
def run_scheduler():
    # fixed: hourly instead of minute
    schedule.every(1).hours.do(check_weather_conditions)

    while True:
        schedule.run_pending()
        time.sleep(1)


@app.on_event("startup")
def start_scheduler():
    threading.Thread(target=run_scheduler, daemon=True).start()


# Home page
@app.get("/", response_class=HTMLResponse)
def city_page():
    return f"""
    <html>
        <body>
           <h1>Weather App</h1>  
           <p><b>Current Alert City:</b> {current_city}</p>  
           <form action="/result" method="post">  
                <input type="text" name="city" placeholder="Enter city name" required>  
                <button type="submit">Get Weather</button>
            </form>    
        </body>
    </html>
    """


# Result page
@app.post("/result", response_class=HTMLResponse)
def result(city: str = Form(...)):
    """
    return f
    <html>
    <head>

    </head>

    <body>
        <div class="card">
            <h1>Weather in {data['city']}</h1>
            <p><strong>Temperature:</strong> {data['temperature']}°C</p>
            <p><strong>Windspeed:</strong> {data['windspeed']} km/h</p>
            <p><b>Alert is now set for:</b> {current_city}</p>

            <a href="/">Back</a>
        </div>
    </body>
    </html>
    """


# API routes
@app.get("/weather/{city}")
def weather_api(city: str):
    return get_weather(city)


# fixed route
@app.get("/alert")
def alert():
    return {"current_alert_city": current_city}
