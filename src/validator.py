import time

import pandas as pd
import pandera.pandas as pa
from pandera import Check

NOW_MS = int(time.time() * 1000)

schema = pa.DataFrameSchema({
    "id": pa.Column(str, unique=True, report_duplicates="exclude_first"),
    "mag": pa.Column(float, Check.in_range(-1, 10), coerce=True),
    "depth": pa.Column(float, Check.in_range(-10, 800), coerce=True),
    "latitude": pa.Column(float, Check.in_range(-90, 90), coerce=True),
    "longitude": pa.Column(float, Check.in_range(-180, 180), coerce=True),
    "time": pa.Column("int64", Check.in_range(1577836800000, NOW_MS), coerce=True),
    "status": pa.Column(str, Check.isin(["automatic", "reviewed", "deleted"])),
})


def make_test_records(df):
    base = df.iloc[0].to_dict()
    return pd.DataFrame([
        {**base, "id": "TEST_1", "mag": 15.0},
        {**base, "id": "TEST_2", "mag": None, "status": "unknown"},
        {**base, "id": "TEST_3", "time": NOW_MS * 2, "latitude": 200.0},
    ])


def validate(df, path="data/invalid_records.csv"):
    df = pd.concat([df, make_test_records(df)], ignore_index=True)
    try:
        schema.validate(df, lazy=True)
        bad = []
    except pa.errors.SchemaErrors as e:
        errors = e.failure_cases.dropna(subset=["index"])
        print(errors[["index", "column", "check", "failure_case"]].to_string(index=False))
        bad = errors["index"].astype(int).unique()

    invalid = df.loc[bad]
    valid = df.drop(index=bad)
    valid = valid[~valid["id"].str.startswith("TEST_")].reset_index(drop=True)
    invalid.to_csv(path, index=False)
    print("valid:", len(valid), "invalid:", len(invalid))
    return valid, invalid


if __name__ == "__main__":
    validate(pd.read_csv("data/consumed_data.csv"))
