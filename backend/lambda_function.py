
import json
import os
import urllib.request
import urllib.parse
from datetime import datetime, timezone, timedelta

API_KEY = os.environ.get("OPENWEATHER_API_KEY")

IST = timezone(timedelta(hours=5, minutes=30))


def fetch_json(url):
    with urllib.request.urlopen(url, timeout=15) as response:
        return json.loads(response.read())


def get_weather(city):
    if not API_KEY:
        raise ValueError("Weather API key is not configured")

    city_query = urllib.parse.quote(city)

    geo_url = (
        f"https://api.openweathermap.org/geo/1.0/direct"
        f"?q={city_query}&limit=1&appid={API_KEY}"
    )

    locations = fetch_json(geo_url)

    if not locations:
        raise ValueError("City not found")

    lat = locations[0]["lat"]
    lon = locations[0]["lon"]
    city_name = locations[0]["name"]

    base = "https://api.openweathermap.org/data/2.5"

    weather_url = (
        f"{base}/weather?lat={lat}&lon={lon}"
        f"&appid={API_KEY}&units=metric"
    )

    air_url = (
        f"{base}/air_pollution?lat={lat}&lon={lon}"
        f"&appid={API_KEY}"
    )

    forecast_url = (
        f"{base}/forecast?lat={lat}&lon={lon}"
        f"&appid={API_KEY}&units=metric"
    )

    weather = fetch_json(weather_url)
    air = fetch_json(air_url)
    forecast = fetch_json(forecast_url)

    visibility = weather.get("visibility", 0)
    humidity = weather["main"]["humidity"]
    temperature = weather["main"]["temp"]

    pollution = air["list"][0]
    aqi = pollution["main"]["aqi"]
    pm25 = pollution["components"]["pm2_5"]

    best_time = find_best_time(forecast)

    return {
        "city": city_name,
        "weather": {
            "visibility": visibility,
            "temperature": temperature,
            "humidity": humidity
        },
        "air": {
            "aqi": aqi,
            "pm2_5": pm25
        },
        "best_time": best_time,
        "updated_at": datetime.now(IST).strftime(
            "%d %b %Y, %I:%M %p"
        )
    }


def find_best_time(forecast):
    now = datetime.now(IST)

    for item in forecast.get("list", []):
        forecast_time = datetime.fromtimestamp(
            item["dt"], tz=timezone.utc
        ).astimezone(IST)

        # Ignore forecast slots that are already in the past.
        if forecast_time <= now:
            continue

        visibility = item.get("visibility", 0)
        humidity = item["main"]["humidity"]

        if visibility >= 5000 and humidity < 85:
            return {
                "start": forecast_time.strftime("%d %b, %I:%M %p"),
                "end": "",
                "reason": (
                    f"Forecast visibility: {visibility} m; "
                    f"humidity: {humidity}%. "
                    "This is a forecast screening, not a safety guarantee. "
                    "Future AQI is not included."
                )
            }

    return {
        "start": "Not available",
        "end": "",
        "reason": (
            "No upcoming forecast period met the selected visibility "
            "and humidity criteria. Check local advisories."
        )
    }


def lambda_handler(event, context):
    try:
        params = event.get("queryStringParameters") or {}
        city = params.get("city", "Coimbatore")

        result = get_weather(city)

        return {
            "statusCode": 200,
            "headers": {
                "Content-Type": "application/json",
                "Access-Control-Allow-Origin": "*"
            },
            "body": json.dumps(result)
        }

    except Exception:
        return {
            "statusCode": 500,
            "headers": {
                "Content-Type": "application/json",
                "Access-Control-Allow-Origin": "*"
            },
            "body": json.dumps({
                "error": "Unable to fetch weather or forecast data."
            })
        }
