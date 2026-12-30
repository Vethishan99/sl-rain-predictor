import time, requests, pandas as pd
import os

DISTRICTS = {             # approximate (lat, lon) of each district's main town
    "Colombo": (6.93, 79.85),
    "Kandy":   (7.29, 80.63),
    "Galle":   (6.05, 80.22),
    "Jaffna":  (9.66, 80.01),
    "Gampaha": (7.09, 80.00), 
    "Kalutara": (6.58, 79.96),
    "Matale": (7.47, 80.62), "Nuwara Eliya": (6.97, 80.78),
    "Matara": (5.95, 80.54), "Hambantota": (6.12, 81.12),
    "Kilinochchi": (9.39, 80.40), "Mannar": (8.98, 79.90),
    "Vavuniya": (8.75, 80.50), "Mullaitivu": (9.27, 80.81),
    "Batticaloa": (7.72, 81.70), "Ampara": (7.30, 81.67),
    "Trincomalee": (8.59, 81.21), "Kurunegala": (7.49, 80.36),
    "Puttalam": (8.04, 79.83), "Anuradhapura": (8.31, 80.40),
    "Polonnaruwa": (7.94, 81.00), "Badulla": (6.99, 81.06),
    "Monaragala": (6.87, 81.35), "Ratnapura": (6.68, 80.40),
    "Kegalle": (7.25, 80.35),
}
VARS = ["temperature_2m_max", "temperature_2m_min", "precipitation_sum",
        "relative_humidity_2m_mean", "surface_pressure_mean",
        "cloud_cover_mean", "wind_speed_10m_max"]

os.makedirs("data", exist_ok=True)

# reuse what you already downloaded
if os.path.exists("weather_raw.csv"):
    for name, g in pd.read_csv("weather_raw.csv").groupby("district"):
        g.to_csv(f"data/{name}.csv", index=False)

for name, (lat, lon) in DISTRICTS.items():
    path = f"data/{name}.csv"
    if os.path.exists(path):
        continue
    r = requests.get("https://archive-api.open-meteo.com/v1/archive", params={
        "latitude": lat, "longitude": lon,
        "start_date": "2015-01-01", "end_date": "2025-12-31",
        "daily": ",".join(VARS), "timezone": "Asia/Colombo"}, timeout=60)
    r.raise_for_status()
    df = pd.DataFrame(r.json()["daily"])
    df["district"] = name
    df.to_csv(path, index=False)
    print("saved", name)
    time.sleep(30)

pd.concat([pd.read_csv(f"data/{n}.csv") for n in DISTRICTS]).to_csv("weather_raw.csv", index=False)
print("done")