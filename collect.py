import time, requests, pandas as pd

DISTRICTS = {            # add the other 21 yourself
    "Colombo": (6.93, 79.85),
    "Kandy":   (7.29, 80.63),
    "Galle":   (6.05, 80.22),
    "Jaffna":  (9.66, 80.01),
}
VARS = ["temperature_2m_max", "temperature_2m_min", "precipitation_sum",
        "relative_humidity_2m_mean", "surface_pressure_mean",
        "cloud_cover_mean", "wind_speed_10m_max"]

frames = []
for name, (lat, lon) in DISTRICTS.items():
    r = requests.get("https://archive-api.open-meteo.com/v1/archive", params={
        "latitude": lat, "longitude": lon,
        "start_date": "2015-01-01", "end_date": "2025-12-31",
        "daily": ",".join(VARS), "timezone": "Asia/Colombo"}, timeout=60)
    r.raise_for_status()
    df = pd.DataFrame(r.json()["daily"])
    df["district"] = name
    frames.append(df)
    time.sleep(10)       # be gentle with the free API

pd.concat(frames).to_csv("weather_raw.csv", index=False)