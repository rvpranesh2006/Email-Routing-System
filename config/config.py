import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


# ==================================================
# EMAIL CONFIG
# ==================================================
EMAIL = os.getenv("EMAIL")

SMTP_SERVER = os.getenv("SMTP_SERVER", "smtp.gmail.com")
SMTP_PORT = int(os.getenv("SMTP_PORT", 465))
APP_PASSWORD = os.getenv("APP_PASSWORD")


# ==================================================
# RABBITMQ CONFIG
# ==================================================
RABBITMQ_HOST = os.getenv("RABBITMQ_HOST", "localhost")
RABBITMQ_PORT = int(os.getenv("RABBITMQ_PORT", 5672))

RABBITMQ_QUEUE = os.getenv("RABBITMQ_QUEUE", "email_queue")
RABBITMQ_EXCHANGE = os.getenv("RABBITMQ_EXCHANGE", "email_exchange")

DLQ_EXCHANGE = os.getenv("DLQ_EXCHANGE", "dlx_exchange")
DLQ_QUEUE = os.getenv("DLQ_QUEUE", "email_dlq")


# ==================================================
# ENCRYPTION CONFIG
# ==================================================
FERNET_KEY = os.getenv("FERNET_KEY")


# ==================================================
# OAUTH CONFIG (IMAP)
# ==================================================
CLIENT_ID = os.getenv("CLIENT_ID")
CLIENT_SECRET = os.getenv("CLIENT_SECRET")
TOKEN_URI = os.getenv("TOKEN_URI")
ENCRYPTED_REFRESH_TOKEN = os.getenv("ENCRYPTED_REFRESH_TOKEN")


# ==================================================
# ML / DECISION ENGINE CONFIG
# ==================================================
CONFIDENCE_THRESHOLD = float(
    os.getenv("CONFIDENCE_THRESHOLD", 0.75)
)


# ==================================================
# DEPARTMENT EMAIL ROUTING
# ==================================================
DEPARTMENT_EMAILS = {
    "hr": "cipprojecthr@gmail.com",
    "finance": "cipprojectfinance@gmail.com",
    "it support": "cipprojectitsupport@gmail.com",
    "complaints": "cipprojectcomplaint@gmail.com",
    "marketing": "cipprojectads@gmail.com"
}


# ==================================================
# FALLBACK / MANUAL REVIEW
# ==================================================
MANUAL_REVIEW_EMAIL = os.getenv(
    "MANUAL_REVIEW_EMAIL",
    "cipprojectmanual@gmail.com"
)


# ==================================================
# LOGGING CONFIG
# ==================================================
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")


# ==================================================
# RETRY CONFIG
# ==================================================
MAX_RETRIES = int(os.getenv("MAX_RETRIES", 3))
RETRY_DELAY = int(os.getenv("RETRY_DELAY", 5))
# Retry Configuration
MAX_RETRIES = 3
RETRY_DELAY = 5