import os

import requests
from dotenv import load_dotenv
from flask import Flask, render_template, request

load_dotenv()
app = Flask(__name__)
WEATHER_URL = "https://api.openweathermap.org/data/2.5/weather"


@app.get("/")
def home():
    return render_template("home.html")


@app.get("/about")
def about():
    return render_template("about.html")


@app.get("/citations")
def citations():
    return render_template("citations.html")


@app.get("/backend")
def get_weather():
    api_key = os.environ.get("OPENWEATHER_API_KEY", "").strip()
    if not api_key:
        return render_template("error.html", message="Weather service is currently unavailable."), 503

    try:
        city = request.args.get("city", "Vancouver").strip()
        if request.args.get("action") == "My Location":
            city = get_location()
        response = requests.get(
            WEATHER_URL,
            params={"q": city, "appid": api_key, "units": "metric"},
            timeout=5,
            allow_redirects=False,
        )
        if response.status_code == 404:
            return render_template("error.html", message="City not found. Try another city."), 404
        if response.status_code != 200:
            return render_template("error.html", message="Weather service is currently unavailable."), 502

        data = response.json()
        temp = int(data["main"]["temp"])
        return render_template(
            "weather.html",
            city_name=data["name"],
            weather_desc=data["weather"][0]["description"],
            temp=temp,
            ftemp=round(temp * 9 / 5 + 32, 2),
            feels_like=data["main"]["feels_like"],
        )
    except (requests.RequestException, KeyError, IndexError, TypeError, ValueError):
        return render_template("error.html", message="Weather service is currently unavailable."), 502


def get_location():
    response = requests.get("https://ipinfo.io/json", timeout=5)
    response.raise_for_status()
    return response.json()["city"]


if __name__ == "__main__":
    app.run()
