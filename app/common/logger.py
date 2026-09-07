import logging
import os

from datetime import datetime


# =========================================================
# Log directory
# =========================================================

LOG_DIR = "logs"

os.makedirs(
    LOG_DIR,
    exist_ok=True
)


# =========================================================
# Log file
# =========================================================

log_file = os.path.join(
    LOG_DIR,
    f"log_{datetime.now().strftime('%Y-%m-%d')}.log"
)

# Shared formatter

formatter = logging.Formatter(
    "%(asctime)s | "
    "%(levelname)s | "
    "%(name)s | "
    "%(message)s"
)


# =========================================================
# Shared handlers
# =========================================================

file_handler = logging.FileHandler(
    log_file,
    encoding="utf-8"
)

file_handler.setFormatter(
    formatter
)


console_handler = logging.StreamHandler()

console_handler.setFormatter(
    formatter
)


# =========================================================
# Logger factory
# =========================================================

def get_logger(name: str):
    """
    Returns a configured logger for a module.

    Example:

    logger = get_logger(__name__)
    """

    logger = logging.getLogger(
        name
    )

    logger.setLevel(
        logging.INFO
    )


    # Prevent duplicate handlers when modules
    # are reloaded, especially with Streamlit.
    if not logger.handlers:

        logger.addHandler(
            file_handler
        )

        logger.addHandler(
            console_handler
        )


    # Prevent logs from propagating to the root
    # logger and appearing twice.
    logger.propagate = False


    return logger