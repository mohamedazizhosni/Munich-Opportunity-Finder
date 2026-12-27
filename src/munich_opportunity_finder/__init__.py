import logging

from pydantic import ValidationError

from .config import Settings
from .logging_config import configure_logging


logger = logging.getLogger(__name__)


def main() -> None:
    try:
        settings = Settings()
    except ValidationError as exc:
        # Report the affected fields without echoing environment values.
        fields = ", ".join(f"MOF_{error['loc'][0].upper()}" for error in exc.errors())
        raise SystemExit(f"Invalid configuration for {fields}") from None

    configure_logging(settings.log_level)
    logger.debug("Configuration loaded")
    logger.info("%s started (%s)", settings.app_name, settings.environment)
