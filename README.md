# Highway Speed Monitoring & Auto-Challan System

An end-to-end Python project that:
- Ingests real-time (or simulated) car speed data
- Looks up car owner details
- Applies speed rules (>100 warning, >120 challan)
- Sends emails (warning/challan)
- Generates PDF challans
- Stores all events in SQLite
- Provides a Streamlit dashboard for monitoring

## Architecture

```
[Sensor/Camera Feed] -> [Ingestion (sim or Kafka)] -> [Processor]
                                         |                |
                                         v                v
                                       SQLite <---- PDF/Email Service
                                            \----> Streamlit Dashboard
```

## Tech Stack

- Python 3.10+
- SQLite (file DB)
- ReportLab (PDF)
- Streamlit (dashboard)
- SMTPLib (email) or AWS SES/SendGrid (optional)
- dotenv for config

## Quick Start

1) Create and activate a virtualenv, then install deps:
```bash
pip install -r requirements.txt
```

2) Configure environment variables:
- Copy `.env.example` to `.env` and fill values:
  - `SMTP_HOST`, `SMTP_PORT`, `SMTP_USER`, `SMTP_PASS`, `MAIL_FROM`
  - Optionally `FINE_AMOUNT` (default 2000)
  - Optionally `SPEED_WARN=100` and `SPEED_CHALLAN=120`
  - `DB_PATH` (default: traffic.db in project root)

3) Load sample cars:
```bash
python -m src.db --init --load-sample data/cars.csv
```

4) Run the **real-time processor** with simulated stream:
```bash
python -m src.main --simulate
```

5) Open the **dashboard**:
```bash
streamlit run dashboard/app.py
```

## Real-time Options

- **Simulated**: built-in generator emits random speeds for existing cars.
- **Kafka** (optional): if you have a Kafka topic delivering `{"car_number": "...", "speed": 123, "timestamp": "..."}`
  - Install kafka-python, set `KAFKA_BOOTSTRAP` and `KAFKA_TOPIC`, then:
  ```bash
  python -m src.main --kafka
  ```

## Email Notes

- For Gmail, create an **App Password** and use it as `SMTP_PASS`. Do **not** use your main password.
- In dev, you can set `DRY_RUN_EMAIL=true` to log emails instead of sending.

## Project Structure

```
highway-speed-monitor/
├─ README.md
├─ requirements.txt
├─ .env.example
├─ data/
│  └─ cars.csv
├─ src/
│  ├─ config.py
│  ├─ db.py
│  ├─ emailer.py
│  ├─ pdf_gen.py
│  ├─ processor.py
│  ├─ ingest_simulator.py
│  ├─ kafka_consumer.py
│  └─ main.py
├─ dashboard/
│  └─ app.py
└─ tests/
   └─ test_processor.py
```

## Legal & Accuracy Disclaimer

This project is for educational/demo purposes. Real-world traffic enforcement requires certified devices, legal processes, secure data handling, and privacy & compliance controls.

