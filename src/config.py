import os
from dotenv import load_dotenv

# Get project root
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOTENV_PATH = os.path.join(BASE_DIR, ".env")

# Load environment variables
load_dotenv(DOTENV_PATH)

# --- Database ---
DB_PATH = os.getenv("DB_PATH", "traffic.db")

# --- SMTP / Email ---
SMTP_HOST = os.getenv("SMTP_HOST", "smtp.gmail.com")
SMTP_PORT = int(os.getenv("SMTP_PORT", 465))
SMTP_USER = os.getenv("SMTP_USER")
SMTP_PASS = os.getenv("SMTP_PASS")
MAIL_FROM = os.getenv("MAIL_FROM", SMTP_USER)
DRY_RUN_EMAIL = os.getenv("DRY_RUN_EMAIL", "true").lower() != "false"

# --- Speed rules ---
SPEED_WARN = int(os.getenv("SPEED_WARN", 100))
SPEED_CHALLAN = int(os.getenv("SPEED_CHALLAN", 120))
FINE_AMOUNT = int(os.getenv("FINE_AMOUNT", 2000))
