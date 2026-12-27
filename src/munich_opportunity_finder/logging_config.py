"""Console logging for the application and its child loggers."""

import logging

from .config import LogLevel


def configure_logging(level: LogLevel) -> None:
    # basicConfig leaves existing handlers (including pytest's) in place.
    logging.basicConfig(
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )
    logging.getLogger(__package__).setLevel(level)
