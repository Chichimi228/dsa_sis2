import numpy as np
import pandas as pd

COLS = ["id", "time", "mag", "magType", "place", "depth", "latitude", "longitude",
        "status", "type", "alert", "felt", "sig", "tsunami", "net"]
STATES = {"CA": "California", "NV": "Nevada", "AK": "Alaska", "HI": "Hawaii",
          "WA": "Washington", "OR": "Oregon", "UT": "Utah", "MX": "Mexico"}


def clean(df):
    df = df[COLS].copy()
    print("missing:\n", df.isna().sum()[lambda s: s > 0])
    df["felt"] = df["felt"].fillna(0).astype(int)
    df["alert"] = df["alert"].fillna("none")
    df["place"] = df["place"].fillna("Unknown")
    df["magType"] = df["magType"].fillna("unknown")

    print("duplicates:", df.duplicated("id").sum())
    df = df.drop_duplicates("id")

    df["time"] = pd.to_datetime(df["time"], unit="ms", utc=True)
    df["tsunami"] = df["tsunami"].astype(int)
    df["sig"] = df["sig"].astype(int)

    df["magType"] = df["magType"].str.strip().str.lower()
    df["region"] = df["place"].str.split(",").str[-1].str.strip().replace(STATES)
    df["region"] = df["region"].str.replace(r"\s+region$", "", regex=True).str.title()

    df["energy"] = np.power(10, 1.5 * df["mag"] + 4.8)
    df["depth_class"] = np.select([df["depth"] < 70, df["depth"] < 300], ["shallow", "intermediate"], "deep")
    df["date"] = df["time"].dt.strftime("%Y-%m-%d")

    print("cleaned:", len(df))
    return df.reset_index(drop=True)


def summarize(df):
    strong = df[(df["mag"] >= 4.5) & (df["depth_class"] == "shallow") & (df["status"] == "reviewed")]
    print("strong shallow reviewed:", len(strong))
    print("--------GROUP BY REGION--------")
    print(df.groupby("region")["mag"].agg(["count", "mean", "max"]).round(2)
            .sort_values("count", ascending=False).head(10))
    print("--------GROUP BY PIVOT--------")
    print(df.pivot_table(index="date", columns="depth_class", values="id",
                         aggfunc="count", fill_value=0).tail(7))
