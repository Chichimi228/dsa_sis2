import json

import pandas as pd
from kafka import KafkaConsumer
from kafka.errors import KafkaError

BROKER = "localhost:9092"
TOPIC = "earthquakes"


def consume(expected=None, path="data/consumed_data.csv"):
    try:
        consumer = KafkaConsumer(TOPIC, bootstrap_servers=BROKER, group_id="eq-group",
                                 auto_offset_reset="earliest", consumer_timeout_ms=15000)
    except KafkaError as e:
        raise SystemExit(f"kafka not available: {e}")

    records = []
    for msg in consumer:
        try:
            records.append(json.loads(msg.value.decode("utf-8")))
        except (json.JSONDecodeError, UnicodeDecodeError):
            print("bad message, offset", msg.offset)
        if expected and len(records) >= expected:
            break
    consumer.close()

    df = pd.DataFrame(records)
    df.to_csv(path, index=False)
    print("consumed:", len(df))
    return df


if __name__ == "__main__":
    consume()
