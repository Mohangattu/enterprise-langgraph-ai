"""
logger.py

Centralized logging configuration.
"""

import logging
import os

from core.settings import settings


def setup_logger(name: str) -> logging.Logger:
    """
    Create and configure a logger.
    """

    # Create log directory
    os.makedirs(
        os.path.dirname(settings.LOG_FILE),
        exist_ok=True,
    )

    logger = logging.getLogger(name)

    if logger.hasHandlers():
        return logger

    logger.setLevel(settings.LOG_LEVEL)

    formatter = logging.Formatter(
        fmt=(
            "%(asctime)s | "
            "%(levelname)s | "
            "%(name)s | "
            "%(message)s"
        ),
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    # Console Handler
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    # File Handler
    file_handler = logging.FileHandler(
        settings.LOG_FILE
    )
    file_handler.setFormatter(formatter)

    logger.addHandler(console_handler)
    logger.addHandler(file_handler)

    logger.propagate = False

    return logger


logger = setup_logger("EnterpriseAI")