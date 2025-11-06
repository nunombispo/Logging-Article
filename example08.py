import logging
from logging.handlers import RotatingFileHandler

# Create a logger
logger = logging.getLogger("multi_handler_app")
logger.setLevel(logging.DEBUG)

# Create handlers
console_handler = logging.StreamHandler()
file_handler = RotatingFileHandler("app.log", maxBytes=5000, backupCount=3)

# Set levels for each handler
console_handler.setLevel(logging.INFO)
file_handler.setLevel(logging.DEBUG)

# Define formatters
console_format = logging.Formatter("%(levelname)s - %(message)s")
file_format = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")

# Attach formatters to handlers
console_handler.setFormatter(console_format)
file_handler.setFormatter(file_format)

# Add handlers to logger
logger.addHandler(console_handler)
logger.addHandler(file_handler)

# Log some messages
logger.debug("Debug message (file only)")
logger.info("Info message (console + file)")
logger.error("Error message (console + file)")