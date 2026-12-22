"""One logger per pytest worker: console + its own log file.

When we run with -n 2 there are two worker processes. Writing both to one
file would mix their lines, so each worker gets a separate file:
logs/test_master.log, logs/test_gw0.log, logs/test_gw1.log ...
"""
import logging
from pathlib import Path

from config import settings

_LOGGERS = {}


def get_logger(worker_id: str = "master") -> logging.Logger:
    """Return a configured logger, creating it once per worker."""
    if worker_id in _LOGGERS:
        return _LOGGERS[worker_id]

    settings.ensure_dirs()
    name = f"toolshop.{worker_id}"
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)
    logger.propagate = False
    logger.handlers.clear()

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)-7s | %(name)s | %(message)s"
    )

    console = logging.StreamHandler()
    console.setFormatter(formatter)
    logger.addHandler(console)

    file_handler = logging.FileHandler(
        Path(settings.LOG_DIR) / f"test_{worker_id}.log",
        mode="w",
        encoding="utf-8",
    )
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

    _LOGGERS[worker_id] = logger
    return logger
