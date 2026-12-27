import logging
import os

import pytest

from munich_opportunity_finder.config import Settings


@pytest.fixture(autouse=True)
def isolate_settings(monkeypatch):
    """Keep local overrides out of tests and restore them after each test."""
    for key in list(os.environ):
        if key.upper().startswith("MOF_"):
            monkeypatch.delenv(key)
    monkeypatch.setitem(Settings.model_config, "env_file", None)


@pytest.fixture(autouse=True)
def restore_log_level():
    logger = logging.getLogger("munich_opportunity_finder")
    original = logger.level
    yield
    logger.setLevel(original)
