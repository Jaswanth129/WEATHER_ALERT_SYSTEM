# Weather Alert System

## Overview

This project is a web-based weather monitoring and alert system that provides real-time weather information for any city.

Users can enter a city name to fetch current weather details such as temperature and wind speed. The system also continuously monitors weather conditions and triggers alerts when temperature exceeds a defined threshold.

---

## Features

* Search weather by city name
* Real-time weather data using external API
* Automatic alert system for high temperature
* Background scheduler for continuous monitoring
* Desktop notifications for alerts
* Simple web interface using FastAPI

---

## Technologies Used

* FastAPI
* Requests
* Schedule
* Plyer (for notifications)

---

## How It Works

1. User enters a city name
2. System converts city name to coordinates
3. Fetches weather data from Open-Meteo API
4. Displays current weather details
5. Background scheduler checks temperature periodically
6. Sends alert if temperature exceeds threshold

---

## Project Structure

```id="m9qj1f"
project/
│
├── main.py
├── requirements.txt
├── README.md
```

---

## Installation

1. Install dependencies:

```id="3y9b1k"
pip install -r requirements.txt
```

---

## Run the Application

```id="g2k9xm"
uvicorn main:app --reload
```

---

## Access the App

Open browser:

```id="7x8t2p"
http://127.0.0.1:8000
```

---

## API Endpoints

* `/` → Home page
* `/result` → Weather result (POST)
* `/weather/{city}` → Get weather data (API)
* `/alert` → Current alert city

---

## Alert Logic

* If temperature > 35°C → notification triggered
* Runs automatically every hour

---

## Limitations

* Depends on external API availability
* Alerts only based on temperature
* No database storage
* Basic UI

---

## Future Improvements

* Add weather conditions (rain, humidity, etc.)
* Add email/SMS alerts
* Improve UI with templates
* Add data visualization
* Support multiple cities

---

## Author

Budili Jaswanth Reddy
