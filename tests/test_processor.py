import os, sqlite3
from src.db import init_db, get_conn
from src.processor import handle_event
from src.db import load_cars_from_csv

def setup_module(module):
    # fresh DB for tests
    if os.path.exists("traffic.db"):
        os.remove("traffic.db")
    init_db()
    # load cars
    with open("data/cars.csv","w") as f:
        f.write("car_number,owner_name,email\nX1,Test User,test@example.com\n")
    load_cars_from_csv("data/cars.csv")

def test_warning():
    res = handle_event({"car_number":"X1","speed":110})
    assert res["status"] == "warning"

def test_challan():
    res = handle_event({"car_number":"X1","speed":130})
    assert res["status"] == "challan"
