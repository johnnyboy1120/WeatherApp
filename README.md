# WeatherApp

One of my earliest Python and Flask projects, originally developed before being uploaded to GitHub in January 2025. It displays current weather and temperatures in Celsius and Fahrenheit using [OpenWeather](https://openweathermap.org/).

The weather app lives in [Project Experiment](Project%20Experiment/). The rest of the repository includes the original [Flask-Backbone](https://github.com/abstractkitchen/flask-backbone) starter and early Python exercises.

## Run locally

From the repository root, with Python 3.10 or newer:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r "Project Experiment/requirements.txt"
cp .env.example .env
```

Add your own [OpenWeather API key](https://home.openweathermap.org/api_keys) to `.env` as `OPENWEATHER_API_KEY`. The real key stays on the server. The example file is blank.

```sh
cd "Project Experiment"
python -m flask --app backendweather run
```

Open [http://127.0.0.1:5000](http://127.0.0.1:5000) and search by city. The original **My Location** button uses the server's network location, so results may differ from the visitor's city on a hosted copy.

The Flask-Backbone starter is included under its [MIT license](LICENSE).
