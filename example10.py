import logging

class UserFilter(logging.Filter):
    def filter(self, record):
        return "user" in record.getMessage().lower()

logger = logging.getLogger("filter_example")
logger.setLevel(logging.DEBUG)

console_handler = logging.StreamHandler()
console_handler.addFilter(UserFilter())

formatter = logging.Formatter("%(levelname)s - %(message)s")
console_handler.setFormatter(formatter)
logger.addHandler(console_handler)

logger.info("User logged in")
logger.info("System update started")