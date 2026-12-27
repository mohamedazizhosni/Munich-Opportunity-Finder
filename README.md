# Munich Opportunity Finder

Munich Opportunity Finder is a local project for researching employers and
finding software engineering and AI/ML internships in and around Munich.

**Current status (B03.1)**: Two scripts use real public APIs. One checks employers
against the GLEIF company register: 14 of 20 sample employers were matched on 27
December 2026. The other previews possible Munich internships from Arbeitnow without
saving them. A tested parser also reads one fictional HTML directory layout. The CLI
itself still only validates settings and configures logging. Two functions are left as
learning exercises. Validated datasets, database storage, AI matching and the user
interface are planned.

## Development approach

The project will start with employer data. The first goal is to verify 500
Munich-area employers, subject to permitted access and available evidence.
Internship discovery and matching will follow.

The planned architecture is a modular monolith with a Medallion-inspired
data flow. Bronze preserves source records, Silver holds validated records
and Gold will provide curated results for the application. Records that need
review go into quarantine.

## Local setup

Use Python 3.13 and an external installation of uv (verified with 0.14.0).
Run these commands in PowerShell from the repository root.

```powershell
uv sync --locked --inexact
uv run --locked python -c "import sys; print(sys.version, sys.executable)"
uv run --locked munich-opportunity-finder
```

With default settings the CLI writes one INFO message to standard error.

```text
2026-12-27 14:49:14 | INFO | munich_opportunity_finder | Munich Opportunity Finder started (development)
```

uv uses the project environment in `.venv` and includes the development
group by default. `--locked` requires an up-to-date `uv.lock`. The
`--inexact` option preserves compatible extra tools already installed locally.
For a clean environment with only the locked project dependencies, use
`uv sync --locked` instead. This can remove undeclared tools from `.venv`.

In VS Code, select `.venv\Scripts\python.exe` as the Python interpreter.
The `uv run` commands work without manually activating the environment.

## Configuration

`Settings` in `src/munich_opportunity_finder/config.py` uses Pydantic Settings.
Shell variables take precedence over a repository-root `.env` file, which
overrides the defaults below. All settings are optional. To persist local
overrides, copy `.env.example` to `.env` if you do not already have one.
Keep the application name public because it appears in the startup log.

| Variable | Default | Accepted values |
| --- | --- | --- |
| `MOF_APP_NAME` | Munich Opportunity Finder | Nonempty, single-line name |
| `MOF_ENVIRONMENT` | `development` | `development`, `test`, `staging`, `production` |
| `MOF_LOG_LEVEL` | `INFO` | `DEBUG`, `INFO`, `WARNING`, `ERROR`, `CRITICAL` |
| `MOF_DATA_DIR` | `data` | Absolute path or path relative to the repository root |
| `MOF_HTTP_TIMEOUT_SECONDS` | `15` | Positive, finite seconds |
| `MOF_MAX_RETRIES` | `2` | Nonnegative integer, zero disables retries |
| `MOF_REQUEST_DELAY_SECONDS` | `1` | Nonnegative, finite seconds between requests to one source |
| `MOF_MAX_PAGES` | `5` | Positive integer, page limit per search |
| `MOF_GLEIF_API_URL` | `https://api.gleif.org/api/v1` | HTTPS address without a trailing slash |

The editable installation resolves `bronze`, `silver`, `quarantine` and
`exports` beneath the data directory, independent of the working directory.
Loading settings creates no directories. If you change the data root, check
that Git ignores the new location before storing any data there.

The API client uses the HTTP values. Keep the delay at 1 or more for GLEIF, which
allows 60 requests per minute. These settings grant no permission to collect data.
Each source needs its own access review.

## Logging and tests

The command registered in `pyproject.toml` calls `munich_opportunity_finder.main`.
Invalid settings stop startup with a nonzero exit code and the affected
variable names. After validation, startup configures Python's standard
`logging` module. Package modules can use `logging.getLogger(__name__)`.
The console shows the timestamp, severity, logger name and message.
DEBUG adds a configuration message. WARNING and higher suppress both
normal startup messages. Avoid logging settings dumps, credentials or CVs.

Try a temporary override in PowerShell from the project root. The `finally`
block restores your previous setting.

```powershell
$previousLevel = $env:MOF_LOG_LEVEL
try {
    $env:MOF_LOG_LEVEL = "DEBUG"
    uv run --locked munich-opportunity-finder
} finally {
    $env:MOF_LOG_LEVEL = $previousLevel
}
```

Run the full suite or a single smoke test with pytest. Tests use temporary
files and local processes and require no network, database or API access.

```powershell
uv run --locked pytest -v
uv run --locked pytest -v tests/test_app.py::test_main_starts_with_debug_logging
```

Tests read saved files from `tests/fixtures/`. Eight show as `xfailed` until the B02
and B03.1 exercises are completed, four for each.

## API acquisition

These scripts send real requests. Run them from the repository root.

```powershell
uv run --locked python scripts/verify_employers.py
uv run --locked python scripts/preview_internships.py --pages 5
```

- **Employer check.** Looks up the employers in `config/gleif_sample.csv`. Uncertain
  results are marked ambiguous instead of guessed. Raw responses and a summary go to
  `data/`, which Git ignores.
- **Internship preview.** Prints listings from [Arbeitnow](https://www.arbeitnow.com) and
  saves nothing, as its terms allow only personal, temporary viewing. Always confirm a
  role on the employer's own page.

A company in the register is not proof of a Munich office or an open internship. See
[API acquisition](docs/api_acquisition.md) for the design, results, source conditions
and exercise, and `notebooks/03_api_and_structured_data_acquisition.ipynb` for the lesson.

## HTML parsing

```python
from munich_opportunity_finder.html_parsing import parse_employer_directory

result = parse_employer_directory(html, source_url)
result.records  # employers in page order, duplicates kept
result.issues   # fields that were required, unusable or ambiguous
```

- **Separate from downloading.** The parser receives HTML and its source URL. It
  sends no requests and writes no files. Validation, city-name cleanup,
  deduplication and storage belong to later stages.
- **Beautiful Soup with lxml.** lxml builds the tree and Beautiful Soup searches
  it with CSS selectors. XPath is taught in the notebook for harder layouts.
- **Clear failures.** Missing optional values are `None`. A card without a name
  is reported, not recorded. An empty or unexpected page raises
  `HtmlStructureError`.

No HTML source in the registry is cleared for automated collection yet. See
[HTML parsing](docs/html_parsing.md) for the design, limits, source blockers and
exercise, and `notebooks/02_html_parsing_and_extraction.ipynb` for the lessons.

## Tools

- **Runtime** — Requests for HTTP, Beautiful Soup and lxml for parsing,
  pandas for tables, Pydantic and pydantic-settings for validation and
  configuration, PyArrow for Parquet and openpyxl for Excel workbooks.
- **Development** — pytest for tests, JupyterLab for exploration and
  ipykernel for running Python in notebooks. Start JupyterLab with
  `uv run --locked jupyter lab`.

## Repository layout

| Path | Responsibility |
| --- | --- |
| `src/munich_opportunity_finder/` | Installable Python package and CLI entry point |
| `tests/` | Automated tests and non-sensitive fixtures |
| `notebooks/` | Exploratory analysis and learning exercises |
| `data/bronze/` | Original source records |
| `data/silver/` | Cleaned and validated records |
| `data/quarantine/` | Records held for review |
| `data/exports/` | Generated files for local use |
| `docs/` | Design decisions and data source notes |
| `scripts/` | Repeatable development and maintenance tasks |
| `config/` | Shared configuration without secrets |

## Data collection and privacy

Use permitted sources, observe their access rules and rate limits, and
record provenance. Collect only what is needed for internship research.
Keep datasets and exports under `data/`, CVs under `private/` and local
credentials in `.env`. These paths are ignored by Git. Use only dummy values
in `.env.example`. Review staged changes and clear sensitive notebook outputs
before committing.
