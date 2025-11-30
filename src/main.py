import argparse, logging
from .db import init_db, load_cars_from_csv, get_conn
from .processor import handle_event
from .ingest_simulator import simulated_stream
try:
    from .kafka_consumer import consume_kafka
except Exception:
    consume_kafka = None

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")

def callback(event: dict):
    res = handle_event(event)
    logging.info("Event %s -> %s", event, res)

def get_all_car_numbers():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT car_number FROM cars")
    cars = [r[0] for r in cur.fetchall()]
    conn.close()
    return cars

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--simulate", action="store_true", help="Run with simulated stream")
    ap.add_argument("--kafka", action="store_true", help="Run Kafka consumer (requires kafka-python)")
    ap.add_argument("--load-cars", type=str, help="CSV to load cars then exit")
    args = ap.parse_args()

    init_db()
    if args.load_cars:
        load_cars_from_csv(args.load_cars)
        raise SystemExit(0)

    if args.kafka:
        if consume_kafka is None:
            raise RuntimeError("kafka-python not installed or import failed")
        consume_kafka(callback)
    else:
        car_numbers = get_all_car_numbers()
        if not car_numbers:
            print("No cars in DB. Load with: python -m src.db --init --load-sample data/cars.csv")
            raise SystemExit(1)
        simulated_stream(car_numbers, callback)
