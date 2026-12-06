import sqlite3

import pandas as pd

DB = "data/output.db"
COLS = ["id", "time", "date", "mag", "mag_type", "place", "region", "depth", "depth_class",
        "latitude", "longitude", "status", "type", "alert", "felt", "sig", "tsunami", "net", "energy"]

CREATE = """
CREATE TABLE IF NOT EXISTS earthquakes (
    id TEXT PRIMARY KEY,
    time TEXT NOT NULL,
    date TEXT NOT NULL,
    mag REAL NOT NULL,
    mag_type TEXT,
    place TEXT,
    region TEXT,
    depth REAL NOT NULL,
    depth_class TEXT,
    latitude REAL NOT NULL,
    longitude REAL NOT NULL,
    status TEXT,
    type TEXT,
    alert TEXT,
    felt INTEGER,
    sig INTEGER,
    tsunami INTEGER,
    net TEXT,
    energy REAL
)
"""


def load(df, db=DB):
    df = df.rename(columns={"magType": "mag_type"})
    df["time"] = df["time"].dt.strftime("%Y-%m-%d %H:%M:%S")
    rows = df[COLS].astype(object).values.tolist()

    conn = sqlite3.connect(db)
    conn.execute(CREATE)
    try:
        with conn:
            cur = conn.executemany(
                f"INSERT OR IGNORE INTO earthquakes ({', '.join(COLS)}) VALUES ({', '.join('?' * len(COLS))})",
                rows)
    except sqlite3.Error as e:
        conn.close()
        raise SystemExit(f"db error: {e}")
    inserted = cur.rowcount
    total = conn.execute("SELECT COUNT(*) FROM earthquakes").fetchone()[0]
    conn.close()
    print("inserted:", inserted, "total in db:", total)
    return inserted, total


def verify(db=DB):
    print("LOADER VERIFICATIOn")
    conn = sqlite3.connect(db)
    print(pd.read_sql("SELECT COUNT(*) AS n, COUNT(DISTINCT id) AS unique_ids FROM earthquakes", conn))
    print(pd.read_sql("SELECT region, COUNT(*) AS n, ROUND(AVG(mag), 2) AS avg_mag FROM earthquakes "
                      "GROUP BY region ORDER BY n DESC LIMIT 5", conn))
    print(pd.read_sql("SELECT time, place, mag FROM earthquakes ORDER BY mag DESC LIMIT 5", conn))
    conn.close()
