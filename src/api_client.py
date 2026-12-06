import time
from datetime import datetime, timedelta, timezone

import pandas as pd
import requests

URL = "https://earthquake.usgs.gov/fdsnws/event/1/query"


def fetch(start, end, retries=3):
    params = {
        "format": "geojson",
        "minmagnitude": 2.5,
        "orderby": "time-asc",
        "starttime": start.strftime("%Y-%m-%dT%H:%M:%S"),
        "endtime": end.strftime("%Y-%m-%dT%H:%M:%S"),
    }
    for i in range(retries):
        try:
            r = requests.get(URL, params=params, timeout=30)
            if r.status_code == 204:
                return []
            r.raise_for_status()
            return r.json()["features"]
        except (requests.RequestException, ValueError, KeyError) as e:
            print("request failed:", e)
            time.sleep(2 ** i)
    return []


def collect(days=30, path="data/raw_data.csv"):
    end = datetime.now(timezone.utc)
    start = end - timedelta(days=days)
    features = []
    while start < end:
        stop = min(start + timedelta(days=7), end)
        features += fetch(start, stop)
        start = stop

    rows = []
    for f in features:
        lon, lat, depth = f["geometry"]["coordinates"]
        rows.append({"id": f["id"], **f["properties"], "longitude": lon, "latitude": lat, "depth": depth})

    df = pd.DataFrame(rows)
    print(df.head())
    df.to_csv(path, index=False)
    print("collected:", len(df))
    return df


if __name__ == "__main__":
    collect()
