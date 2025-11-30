import sqlite3
import csv
from pathlib import Path
from datetime import datetime
from .config import DB_PATH  # <-- import your DB path from config

SCHEMA_CARS = """
CREATE TABLE IF NOT EXISTS cars (
    car_number TEXT PRIMARY KEY,
    owner_name TEXT NOT NULL,
    email TEXT NOT NULL
);
"""

SCHEMA_VIOLATIONS = """
CREATE TABLE IF NOT EXISTS violations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    car_number TEXT NOT NULL,
    speed INTEGER NOT NULL,
    type TEXT NOT NULL,
    issue_ts TEXT NOT NULL,
    challan_id TEXT,
    fine_amount INTEGER,
    FOREIGN KEY(car_number) REFERENCES cars(car_number)
);
"""

def get_conn():
    return sqlite3.connect(DB_PATH)

def init_db():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute(SCHEMA_CARS)
    cur.execute(SCHEMA_VIOLATIONS)
    conn.commit()
    conn.close()
    print(f"Initialized DB at {DB_PATH}")

def load_cars_from_csv(csv_path: str):
    p = Path(csv_path)
    if not p.exists():
        raise FileNotFoundError(csv_path)
    conn = get_conn()
    cur = conn.cursor()

    # Clear table first
    cur.execute("DELETE FROM cars")

    with p.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            print(f"Inserting {row['car_number']}, {row['owner_name']}, {row['email']}")
            cur.execute("""
                INSERT INTO cars(car_number, owner_name, email)
                VALUES (?, ?, ?)
            """, (row["car_number"].strip(), row["owner_name"].strip(), row["email"].strip()))

    conn.commit()
    conn.close()
    print(f"Loaded cars from {csv_path}")
