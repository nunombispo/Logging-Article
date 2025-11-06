import logging
import database

# Global logging configuration
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)

try:
    database.connect()
except Exception as e:
    logging.error("Error during startup: %s", e)