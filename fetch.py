"""Fetch current weather for Usui Pass from Open-Meteo and write docs/weather.json (compact, for VRChat string loading)."""
import json, urllib.request, datetime
LAT, LON = 36.3533, 138.7063
URL = ("https://api.open-meteo.com/v1/forecast"
       f"?latitude={LAT}&longitude={LON}"
       "&current=temperature_2m,relative_humidity_2m,precipitation,rain,showers,snowfall,weather_code,cloud_cover,"
       "wind_speed_10m,wind_direction_10m,wind_gusts_10m,is_day,visibility"
       "&hourly=weather_code,cloud_cover,precipitation,temperature_2m"
       "&daily=sunrise,sunset&timezone=Asia%2FTokyo&forecast_days=2")
req = urllib.request.Request(URL, headers={"User-Agent": "vrc-weather-relay"})
with urllib.request.urlopen(req, timeout=30) as r:
    src = json.load(r)
out = {
    "v": 1,
    "fetched_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    "lat": LAT, "lon": LON, "tz": src.get("timezone"),
    "current": src["current"],
    "hourly": {k: src["hourly"][k][:24] for k in ("time", "weather_code", "cloud_cover", "precipitation", "temperature_2m")},
    "daily": src["daily"],
    "attribution": "Weather data by Open-Meteo.com (CC BY 4.0)",
}
with open("docs/weather.json", "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, separators=(",", ":"))
print(out["current"])
