import random, time, threading
from typing import Callable

def simulated_stream(car_numbers: list[str], callback: Callable[[dict], None], interval_sec: float = 1.5):
    while True:
        car = random.choice(car_numbers)
        speed = random.randint(80, 140)
        event = {"car_number": car, "speed": speed}
        callback(event)
        time.sleep(interval_sec)
