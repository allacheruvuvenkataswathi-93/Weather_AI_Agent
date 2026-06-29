import requests

cities = {
    "Mumbai": (19.0760, 72.8777),
    "London": (51.5072, -0.1276),
    "New York": (40.7128, -74.0060),
    "Tokyo": (35.6762, 139.6503),
    "Sydney": (-33.8688, 151.2093)
}


def get_weather(city):
    lat, lon = cities[city]

    url = (
        f"https://api.open-meteo.com/v1/forecast?"
        f"latitude={lat}&longitude={lon}"
        f"&current=temperature_2m,relative_humidity_2m,wind_speed_10m"
    )

    response = requests.get(url)
    data = response.json()

    return {
        "City": city,
        "Temperature": data["current"]["temperature_2m"],
        "Humidity": data["current"]["relative_humidity_2m"],
        "Wind Speed": data["current"]["wind_speed_10m"],
    }


if __name__ == "__main__":
    for city in cities:
        print(get_weather(city))