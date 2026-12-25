# Application configuration file
import os
import secrets

SECRET_KEY = os.environ.get("FLASK_SECRET_KEY") or secrets.token_hex(32)
MIN_NBR_TASKS = int(os.environ.get("MIN_NBR_TASKS", "1"))
MAX_NBR_TASKS = int(os.environ.get("MAX_NBR_TASKS", "100"))
WAIT_TIME = float(os.environ.get("WAIT_TIME", "1"))
WEBHOOK_RECEIVER_URL = os.environ.get("WEBHOOK_RECEIVER_URL", "http://127.0.0.1:5001/consumetasks")
BROKER_URL = os.environ.get("BROKER_URL", "")
