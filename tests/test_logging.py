import logging

import pytest

from munich_opportunity_finder.logging_config import configure_logging


@pytest.mark.parametrize("level", ["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"])
def test_module_logger_respects_threshold(level, caplog):
    configure_logging(level)
    logger = logging.getLogger("munich_opportunity_finder.example")
    threshold = logging.getLevelName(level)
    logger.log(threshold - 1, "below threshold")
    logger.log(threshold, "at threshold")
    assert caplog.record_tuples == [(logger.name, threshold, "at threshold")]


def test_repeated_setup_uses_one_console_handler(monkeypatch, capsys):
    # Simulate a fresh CLI process, temporarily isolating pytest's handlers.
    root = logging.getLogger()
    monkeypatch.setattr(root, "handlers", [])
    configure_logging("WARNING")
    first_handlers = root.handlers.copy()
    configure_logging("INFO")
    assert len(first_handlers) == 1
    assert root.handlers == first_handlers
    logging.getLogger("munich_opportunity_finder.example").info("only once")
    assert capsys.readouterr().err.count("only once") == 1
