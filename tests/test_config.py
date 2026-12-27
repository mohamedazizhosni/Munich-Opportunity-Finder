from pathlib import Path

import pytest
from pydantic import ValidationError

from munich_opportunity_finder.config import Settings


def test_defaults_match_example():
    settings = Settings()
    assert settings.app_name == "Munich Opportunity Finder"
    assert settings.environment == "development"
    assert settings.log_level == "INFO"
    assert settings.http_timeout_seconds == 15
    assert settings.max_retries == 2
    assert settings.request_delay_seconds == 1
    assert settings.max_pages == 5
    assert settings.gleif_api_url == "https://api.gleif.org/api/v1"
    example = Path(__file__).resolve().parents[1] / ".env.example"
    assert example.is_file()
    assert Settings(_env_file=example) == settings


def test_environment_overrides_dotenv_and_defaults(monkeypatch, tmp_path):
    dotenv = tmp_path / ".env"
    dotenv.write_text("MOF_ENVIRONMENT=test\nMOF_LOG_LEVEL=WARNING\n", encoding="utf-8")
    monkeypatch.setenv("MOF_APP_NAME", "Local demo")
    monkeypatch.setenv("MOF_LOG_LEVEL", "debug")
    monkeypatch.setenv("MOF_HTTP_TIMEOUT_SECONDS", "3.5")
    monkeypatch.setenv("MOF_MAX_RETRIES", "0")
    monkeypatch.setenv("MOF_REQUEST_DELAY_SECONDS", "0.25")
    settings = Settings(_env_file=dotenv)
    assert settings.app_name == "Local demo"
    assert settings.environment == "test"
    assert settings.log_level == "DEBUG"
    assert settings.http_timeout_seconds == 3.5
    assert settings.max_retries == 0
    assert settings.request_delay_seconds == 0.25


@pytest.mark.parametrize(
    ("field", "value"),
    [
        ("app_name", "  "),
        ("environment", "unknown"),
        ("log_level", "VERBOSE"),
        ("data_dir", ""),
        ("http_timeout_seconds", "0"),
        ("http_timeout_seconds", "NaN"),
        ("http_timeout_seconds", "slow"),
        ("max_retries", "-1"),
        ("max_retries", "1.5"),
        ("request_delay_seconds", "-0.1"),
        ("request_delay_seconds", "inf"),
        ("max_pages", "0"),
        ("gleif_api_url", "http://api.gleif.org"),
        ("gleif_api_url", "https://api.gleif.org/api/v1/"),
    ],
)
def test_invalid_setting_is_rejected(monkeypatch, field, value):
    monkeypatch.setenv(f"MOF_{field.upper()}", value)
    with pytest.raises(ValidationError) as error:
        Settings()
    assert error.value.errors()[0]["loc"] == (field,)


def test_paths_are_relative_to_project_even_after_chdir(monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)
    root = Path(__file__).resolve().parents[1]
    assert Settings().data_dir == root / "data"
    monkeypatch.setenv("MOF_DATA_DIR", "local/records")
    assert Settings().data_dir == root / "local" / "records"


def test_absolute_data_root_does_not_create_directories(monkeypatch, tmp_path):
    data = tmp_path / "records"
    monkeypatch.setenv("MOF_DATA_DIR", str(data))
    settings = Settings()
    assert settings.bronze_dir == data / "bronze"
    assert settings.silver_dir == data / "silver"
    assert settings.quarantine_dir == data / "quarantine"
    assert settings.exports_dir == data / "exports"
    assert not data.exists()
