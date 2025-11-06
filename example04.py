import logging
from logging.handlers import RotatingFileHandler

# Create a rotating file handler
handler = RotatingFileHandler(
    "app.log", maxBytes=2000, backupCount=3
)

# Configure the logger
logging.basicConfig(
    level=logging.INFO,
    handlers=[handler],
    format="%(asctime)s - %(levelname)s - %(message)s"
)

for i in range(100):
    logging.info(f"Log message {i}")