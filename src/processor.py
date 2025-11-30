import sqlite3, uuid, logging
from datetime import datetime
from .config import SPEED_WARN, SPEED_CHALLAN, FINE_AMOUNT
from .pdf_gen import generate_challan_pdf
from .emailer import send_email
from .db import get_conn

logger = logging.getLogger(__name__)

def lookup_owner(car_number: str):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT owner_name, email FROM cars WHERE car_number = ?", (car_number,))
    row = cur.fetchone()
    conn.close()
    if not row:
        return None
    return {"owner_name": row[0], "email": row[1]}

def record_violation(car_number: str, speed: int, vtype: str, challan_id: str | None, fine_amount: int | None):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO violations(car_number, speed, type, issue_ts, challan_id, fine_amount) VALUES (?, ?, ?, ?, ?, ?)",
        (car_number, speed, vtype, datetime.now().strftime("%Y-%m-%d %H:%M:%S"), challan_id, fine_amount)
    )
    conn.commit()
    conn.close()

def handle_event(event: dict):
    """
    event = {"car_number": "UP85AZ5489", "speed": 127, "timestamp": "..."}
    """
    car_number = event.get("car_number","").strip()
    speed = int(event.get("speed", 0))

    owner = lookup_owner(car_number)
    if not owner:
        logger.warning("Unknown car: %s", car_number)
        return {"status": "unknown_car"}

    owner_name = owner["owner_name"]
    email = owner["email"]

    if speed > SPEED_CHALLAN:
        challan_id = f"CH-{uuid.uuid4().hex[:8].upper()}"
        pdf_path = generate_challan_pdf(
            out_path=f"challan_{car_number}_{challan_id}.pdf",
            challan_id=challan_id,
            car_number=car_number,
            owner_name=owner_name,
            speed=speed,
            fine_amount=FINE_AMOUNT
        )
        subject = f"Challan Issued for {car_number}"
        body = f"Dear {owner_name},\n\nYour car {car_number} was recorded at {speed} km/h (> {SPEED_CHALLAN}).\nChallan ID: {challan_id}.\nPlease see attached PDF."
        send_email(email, subject, body, attachment_path=pdf_path)
        record_violation(car_number, speed, "Challan", challan_id, FINE_AMOUNT)
        logger.info("Challan issued to %s (%s)", owner_name, car_number)
        return {"status": "challan", "challan_id": challan_id, "pdf": pdf_path}

    if speed > SPEED_WARN:
        subject = f"Speed Warning for {car_number}"
        body = f"Dear {owner_name},\n\nYour car {car_number} was recorded at {speed} km/h (> {SPEED_WARN}). Please slow down."
        send_email(email, subject, body, attachment_path=None)
        record_violation(car_number, speed, "Warning", None, None)
        logger.info("Warning sent to %s (%s)", owner_name, car_number)
        return {"status": "warning"}

    logger.debug("Speed OK for %s: %s", car_number, speed)
    return {"status": "ok"}
