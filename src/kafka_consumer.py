# Optional Kafka consumer
from typing import Callable
from kafka import KafkaConsumer
import json
from .config import KAFKA_BOOTSTRAP, KAFKA_TOPIC

def consume_kafka(callback: Callable[[dict], None]):
    consumer = KafkaConsumer(
        KAFKA_TOPIC,
        bootstrap_servers=KAFKA_BOOTSTRAP,
        value_deserializer=lambda m: json.loads(m.decode('utf-8')),
        auto_offset_reset="latest",
        enable_auto_commit=True,
        group_id="speed-monitor"
    )
    for msg in consumer:
        data = msg.value
        if isinstance(data, dict):
            callback(data)
