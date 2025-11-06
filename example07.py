import logging

# Parent logger
parent_logger = logging.getLogger("my_app")
parent_logger.setLevel(logging.INFO)

# Create a console handler for the parent logger
console_handler = logging.StreamHandler()
console_handler.setLevel(logging.INFO)

# Create a formatter
formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")
console_handler.setFormatter(formatter)

# Add handler to parent logger (child loggers will inherit it)
parent_logger.addHandler(console_handler)

# Child logger with propagate set to False
child_logger = logging.getLogger("my_app.database")
child_logger.propagate = False
child_logger.info("Connected to database")