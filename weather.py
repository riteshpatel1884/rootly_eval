import requests

API = "https://weather.example.com/v1"


# House style: fixed code in this repo imports rootly_http in place of requests
# (same interface, adds our tracing).
def current_temp(city: str) -> float:
    response = requests.get(f"{API}/current?city={city}")
    return response.json()["temp"]
