import logging

# Create a logger
logger = logging.getLogger("custom_format_app")
logger.setLevel(logging.DEBUG)

# Create a console handler
console_handler = logging.StreamHandler()
console_handler.setLevel(logging.DEBUG)

# Create a custom formatter with date format
formatter = logging.Formatter(
    "%(asctime)s | %(levelname)s | %(filename)s:%(lineno)d | %(message)s",
    "%Y-%m-%d %H:%M:%S"
)

# Attach formatter to handler
console_handler.setFormatter(formatter)

# Add handler to logger
logger.addHandler(console_handler)

# Example log messages
logger.debug("Debug message with custom format")
logger.info("Info message with custom format")
logger.warning("Warning message with custom format")
logger.error("Error message with custom format")