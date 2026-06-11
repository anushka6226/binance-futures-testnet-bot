import logging
import os

def setup_logger():

    os.makedirs("logs", exist_ok=True)

    logger = logging.getLogger("trading_bot")

    if logger.handlers:
        return logger

    logger.setLevel(logging.INFO)

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s"
    )

    file_handler = logging.FileHandler(
        "logs/trading.log"
    )

    file_handler.setFormatter(formatter)

    logger.addHandler(file_handler)

    return logger