import sqlite3

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd


def save(name, title, xlabel, ylabel):
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.tight_layout()
    plt.savefig(f"figures/{name}.png")
    plt.close()


def analyze(db="data/output.db"):
    conn = sqlite3.connect(db)
    df = pd.read_sql("SELECT * FROM earthquakes", conn)
    conn.close()

    print(df.shape)
    print(df.dtypes)
    print(df[["mag", "depth", "sig", "felt"]].describe().round(2))
    print(df["depth_class"].value_counts())
    print(df["mag_type"].value_counts().head())
    print(df.groupby("depth_class")[["mag", "sig"]].mean().round(2))

    plt.hist(df["mag"], bins=30)
    save("mag_hist", "Magnitude distribution", "Magnitude", "Count")

    df.groupby("date").size().plot()
    plt.xticks(rotation=45)
    save("daily_count", "Earthquakes per day", "Date", "Count")

    df["region"].value_counts().head(10).sort_values().plot.barh()
    save("top_regions", "Top 10 regions", "Count", "Region")

    for cls, part in df.groupby("depth_class"):
        plt.scatter(part["longitude"], part["latitude"], s=part["mag"] ** 2, alpha=0.5, label=cls)
    plt.legend(title="Depth")
    save("map", "Earthquake locations", "Longitude", "Latitude")

    print("figures saved")
