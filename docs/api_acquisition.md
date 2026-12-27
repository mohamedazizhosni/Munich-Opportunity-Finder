# API acquisition and employer verification · B03.1

**27 December 2026.** How the project requests structured data, reads it safely and
checks employers against a public register.
Lesson: [notebook 03](../notebooks/03_api_and_structured_data_acquisition.ipynb) ·
HTML counterpart: [html_parsing.md](html_parsing.md)

## Architecture

| Module | Responsibility | Must not do |
| --- | --- | --- |
| `api_client.py` | Send GET requests: spacing, timeouts, retries, errors | Know about companies or jobs |
| `pagination.py` | Walk through pages with a hard limit | Send requests itself |
| `structured_data.py` | Read JSON and XML values safely | Guess or clean values |
| `gleif.py` | GLEIF queries and field mapping | Decide who matches |
| `employer_verification.py` | Decide whether a search identifies an employer | Send requests |
| `vacancies.py` | Read Arbeitnow listings, classify titles | Save anything |
| `geography.py` | Apply the [workplace list](discovery/geography.md) | Guess a workplace |
| `xml_feed.py` | Read a fictional ATS feed, for practice | Claim to read real vendor feeds |
| `scripts/` | Connect the parts, write files | Contain rules |

There is no common "source adapter" class. Two sources share an HTTP client and a page
loop because they really behave the same there. Their fields have nothing in common.

## Reading responses

A REST API offers resources at documented addresses. Each request is independent, so it
carries its own filters and page number.

| In the response | Result |
| --- | --- |
| Optional value absent, `null` or blank | `None` |
| Empty list | A valid answer: nothing found |
| Wrong type, or a required value missing | `StructuredDataError` |
| Body is not JSON, or XML is malformed | `StructuredDataError` |

XML is parsed strictly. External entities are not expanded and nothing is downloaded, so
a feed cannot read local files. Searches must name the XML namespace.

## Requests, retries and limits

| Situation | Behavior |
| --- | --- |
| Connection lost, timeout, 429, 500, 502, 503, 504 | Retry up to `MOF_MAX_RETRIES` times, waiting 1 s, then 2 s |
| `Retry-After` up to 30 s | Wait exactly that long |
| `Retry-After` above 30 s | Stop. Retrying sooner would ignore the server |
| 400, 401, 403, 404, redirects, TLS failure | Stop at once |

Requests to one source are at least `MOF_REQUEST_DELAY_SECONDS` apart. The default of one
second keeps us within GLEIF's documented 60 requests per minute. Page loops stop after
`MOF_MAX_PAGES`, mark the result as truncated, and reject a repeated page.

**Authentication.** Neither source in use needs a key. Future keys belong in `.env`, which
Git ignores. Query strings are never logged, because some APIs carry keys there.

## Employer verification with GLEIF

GLEIF publishes the register of Legal Entity Identifiers under
[CC0](https://www.gleif.org/en/meta/lei-data-terms-of-use/). The
[API](https://api.gleif.org/docs) needs no key. We search legal names in Germany.

A candidate is **matched** only with one active entity of the same name in a complete
result list, **and** a second piece of evidence:

- a brand name, such as Celonis, also needs a headquarters in the Munich area
- a full legal name, such as SAP SE, must be identical including its legal form

Full legal names were entered by hand from general knowledge and have not been checked
against each company's imprint. The sample is in
[gleif_sample.csv](../config/gleif_sample.csv).

| Status | Meaning |
| --- | --- |
| `matched` | The rules above hold |
| `ambiguous` | Something was found, but a person must decide |
| `no_match` | GLEIF returned nothing. The employer can still exist |
| `request_failed` | We do not know, because the request failed |
| `not_applicable` | Not a separate company |

**Four different facts.** Legal headquarters, operational workplace, employer identity and
internship location are never derived from each other. GLEIF supports only the first and
part of the third. An active entity may not be hiring.

### Results, 27 December 2026

20 candidates, 19 searches, 19 responses with HTTP 200, no retries.
[Full table](experiments/gleif_verification_2026-12-27.csv).

| Status | Count | Candidates |
| --- | ---: | --- |
| matched | 14 | BMW, Siemens, Bosch, Rohde & Schwarz, Infineon, SAP, Celonis, Personio, Isar Aerospace, Quantum Systems, KONUX, Proxima Fusion, TNG, MaibornWolff |
| ambiguous | 3 | Helsing, Agile Robots, Fraunhofer-Gesellschaft |
| no_match | 2 | DLR, fortiss |
| not_applicable | 1 | Stadt München IT@M |

- **Helsing** has two active entities, an SE and a GmbH. The internship contract would show which one hires.
- **Agile Robots** appears only as an inactive AG, so it may have changed its legal form.
- **Fraunhofer** has a longer registered name than the one we searched for.
- **Bosch and SAP** have headquarters outside the area. Their local workplaces need separate evidence.
- The sample was chosen by hand. Its match rate does not apply to all 132 candidates.

## Recruitment interfaces

Checked against official documentation on 27 December 2026. "Unknown" means the
documentation we read does not say.

| Interface | Access and format | Useful fields | Pages and limits | Reuse | Decision |
| --- | --- | --- | --- | --- | --- |
| [Arbeitnow](https://www.arbeitnow.com/blog/job-board-api) | Public GET, no key, JSON | slug, company, title, description, location, job types, created date, URL | `page`, `links.next`, 300 per page. Response header showed a limit of 50 | [Personal, temporary viewing](https://www.arbeitnow.com/terms). Link back | **Tested, never saved** |
| [Adzuna](https://developer.adzuna.com/docs/search) | Free app ID and key, JSON | ID, title, company, location, created date, short description, redirect URL | Page in path, `results_per_page`. Limits shown in account | [Personal job search allowed](https://developer.adzuna.com/docs/terms_of_service). Attribution, delete on termination | **Best next step, needs your key** |
| [Jooble](https://help.jooble.org/en/support/solutions/articles/60001448238-rest-api-documentation) | Key per country, POST, JSON | ID, title, location, snippet, type, link | `page`. Limit unknown | Retention unknown | Wait |
| [Greenhouse](https://docs.greenhouse.io/job-board.html) | Public GET per employer, JSON | ID, title, location, updated date, URL, optional description | Whole board at once. May be rate limited | Third-party reuse unknown | Ask employer |
| [Lever](https://github.com/lever/postings-api) | Public GET per employer, JSON | ID, title, location, commitment, description, apply URL | `skip` and `limit`. Read limit unknown | Third-party reuse unknown | Ask employer |
| [Ashby](https://developers.ashbyhq.com/docs/public-job-posting-api) | Public GET per employer, JSON | title, location, employment type, published date, apply URL | Whole board at once. Limit unknown | Third-party reuse unknown | Ask employer |
| [SmartRecruiters](https://developers.smartrecruiters.com/docs/posting-api) | Documents API key and OAuth, JSON | ID, title, location | See its rate-limit guide | Third-party reuse unknown | Ask employer |
| Personio | XML feed an employer can enable | Not rechecked: the help page refused our request | Unknown | Unknown | Ask employer |

**To get your own Adzuna key:** register at
[developer.adzuna.com/signup](https://developer.adzuna.com/signup), choose personal job
search as the purpose, and read the limits shown in your account. Keep the app ID and key
in a password manager until the adapter exists. Do not paste them into chat, code or a
notebook.

### Arbeitnow preview

Twelve requests on 27 December 2026 returned 2,957 distinct listings from 20 to 27
December. Results are printed and never written to disk, so listings are not reproduced
here. The keyword and location screens are broad filters, not a match score, and every
listing has an unknown current status until its employer page is checked.

```powershell
uv run --locked python scripts/preview_internships.py --pages 5
```

## Stored data

| File | Content | In Git |
| --- | --- | --- |
| `data/bronze/gleif/<time>.jsonl` | Complete GLEIF responses with query, URL, status and time | No |
| `data/exports/gleif_verification_<time>.csv` | One decision per candidate | No |
| `docs/experiments/gleif_verification_2026-12-27.csv` | Reviewed copy: 20 organizations, CC0 | Yes |

Raw pages can include sole traders, which means personal names and addresses, so they stay
local. Each run writes new files and changes nothing older. These are experimental records.
They do not update the employer seeds. No vacancies are stored.

```powershell
uv run --locked python scripts/verify_employers.py
```

## Your implementation task

Complete `collect_offset_pages(fetch_page, limit, max_pages)` in `pagination.py`. Lever
pages this way. `fetch_page(offset, limit)` returns a list with no "next" information.

1. Start at offset 0 and increase it by `limit`.
2. A page with fewer than `limit` items is the last one. Return `truncated=False`.
3. If the total is an exact multiple of `limit`, one extra empty page ends the loop.
4. After `max_pages` full pages, stop and return `truncated=True`.
5. A non-empty page identical to an earlier one raises `StructuredDataError`.

Use `collect_numbered_pages` as a guide. Delete the four `@b03_exercise` markers, then run:

```powershell
uv run --locked pytest -v tests/test_structured_data.py -k exercise
```

## Decisions and trade-offs

- **Caution over coverage.** Uncertain matches go to a person. That costs time but avoids
  attaching the wrong company to an internship.
- **Small retry logic of our own.** Requests' built-in retry adapter could replace part of
  it. Ours is short, testable without waiting, and stops on a long `Retry-After`.
- **Whole responses in Bronze.** Mapping mistakes can be fixed later without new requests.
- **Dataclasses for now.** Pydantic validation belongs to B03.2.

## Limits and next stages

- The JSONL files are a first step towards Bronze. B03.2 can validate them, standardize
  names such as Munich and München, and send doubtful records to quarantine.
- GLEIF covers only organizations with an LEI, and we search only current legal names.
- Title keywords miss unusual titles, and a job description is never read.
- Arbeitnow cannot be searched by place, so rare local roles need many pages.
- No automated schedule exists. A person starts each run.
