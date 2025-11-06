import logging

# Create a custom logger
logger = logging.getLogger("my_app")
logger.setLevel(logging.DEBUG)

# Create a console handler
console_handler = logging.StreamHandler()
console_handler.setLevel(logging.INFO)

# Define a formatter and add it to the handler
formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")
console_handler.setFormatter(formatter)

# Add the handler to the logger
logger.addHandler(console_handler)

# Example log messages
logger.debug("Debugging application startup")
logger.info("Application initialized successfully")
logger.warning("Low disk space")