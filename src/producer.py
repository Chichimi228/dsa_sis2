import json

import pandas as pd
from kafka import KafkaProducer
from kafka.admin import KafkaAdminClient, NewTopic
from kafka.errors import KafkaError, TopicAlreadyExistsError

BROKER = "localhost:9092"
TOPIC = "earthquakes"


def create_topic():
    admin = KafkaAdminClient(bootstrap_servers=BROKER)
    try:
        admin.create_topics([NewTopic(TOPIC, num_partitions=1, replication_factor=1)])
    except TopicAlreadyExistsError:
        pass
    admin.close()


def produce(path="data/raw_data.csv"):
    records = json.loads(pd.read_csv(path).to_json(orient="records"))
    try:
        create_topic()
        producer = KafkaProducer(bootstrap_servers=BROKER,
                                 value_serializer=lambda v: json.dumps(v).encode("utf-8"))
    except KafkaError as e:
        raise SystemExit(f"kafka not available: {e}")

    sent = 0
    for rec in records:
        try:
            producer.send(TOPIC, rec).get(timeout=10)
            sent += 1
        except KafkaError as e:
            print("send failed:", e)
    producer.close()
    print("published:", sent)
    return sent


if __name__ == "__main__":
    produce()
