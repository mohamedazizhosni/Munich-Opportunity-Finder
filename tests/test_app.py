import os
from pathlib import Path
import re
import subprocess
import sysconfig

from munich_opportunity_finder import main
from munich_opportunity_finder.config import Settings


def test_main_starts_with_debug_logging(monkeypatch, caplog):
    monkeypatch.setenv("MOF_LOG_LEVEL", "DEBUG")
    monkeypatch.setenv("MOF_ENVIRONMENT", "test")
    main()
    assert caplog.messages == [
        "Configuration loaded",
        "Munich Opportunity Finder started (test)",
    ]


def run_cli(cwd, **overrides):
    scripts = Path(sysconfig.get_path("scripts"))
    suffix = ".exe" if os.name == "nt" else ""
    command = scripts / f"munich-opportunity-finder{suffix}"
    # Override every setting in the child process so a local .env cannot change it.
    defaults = {f"MOF_{k.upper()}": str(v) for k, v in Settings().model_dump().items()}
    return subprocess.run(
        [command],
        cwd=cwd,
        env={**os.environ, **defaults, **overrides},
        capture_output=True,
        text=True,
        timeout=15,
    )


def test_installed_cli_starts_outside_repository(tmp_path):
    result = run_cli(tmp_path)
    assert result.returncode == 0, result.stderr
    assert result.stdout == ""
    assert re.fullmatch(
        r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2} \| INFO \| munich_opportunity_finder \| "
        r"Munich Opportunity Finder started \(development\)\n",
        result.stderr,
    )
    assert not list(tmp_path.iterdir())


def test_cli_rejects_bad_input_without_echoing_it(tmp_path):
    result = run_cli(tmp_path, MOF_MAX_RETRIES="invalid-private-value")
    assert result.returncode != 0
    assert result.stdout == ""
    assert result.stderr.strip() == "Invalid configuration for MOF_MAX_RETRIES"
