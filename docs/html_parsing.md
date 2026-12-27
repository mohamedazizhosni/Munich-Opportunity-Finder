# HTML parsing · B02

**27 December 2026.** How the project turns one HTML page into employer records.
Code: [html_parsing.py](../src/munich_opportunity_finder/html_parsing.py) ·
Tests: [test_html_parsing.py](../tests/test_html_parsing.py) ·
Lesson: [notebook 02](../notebooks/02_html_parsing_and_extraction.ipynb)

## Where parsing sits

| Stage | Responsibility | Status |
| --- | --- | --- |
| Acquisition | Permission, requests, retries, raw bytes | Planned |
| **Parsing** | **Markup to records, exactly as published** | **B02, one layout** |
| Validation | Is a record acceptable? Route it to Silver or quarantine | Planned |
| Normalization | Munich = München, legal names, duplicate employers | Planned |
| Persistence | Bronze, Silver, quarantine and export files | Planned |

`parse_employer_directory(html, source_url)` sends no requests and writes no
files. The same input always gives the same output. This lets us rerun a fixed
parser on stored pages without contacting a site again.

Pass `bytes` when they are available. Beautiful Soup then reads the encoding
declared in the page. Requests can guess wrong when a server omits it.

## The supported layout

The parser reads one fictional layout. A real site needs its own parser.

| Field | Selector | Required |
| --- | --- | --- |
| `source_record_id` | `data-employer-id` on the card | no |
| `employer_name` | `.employer-name` | **yes** |
| `description` | `.employer-description` | no |
| `location` | `.employer-location` | no |
| `website_url` | `a.employer-website` | no |
| `career_url` | `a.employer-careers` | no |
| `industry` | `.employer-industry` | no |
| `source_url` | supplied by the caller | **yes** |

Cards are `article.employer-card` inside `section.employer-directory`. Records
keep page order and duplicates. Deciding that two cards are the same company is
a later business decision.

## Missing data and errors

| Situation | Result |
| --- | --- |
| Optional value absent or blank | `None`, no issue |
| Name absent or blank | No record, `missing_required` issue |
| Link is `#`, `mailto:`, `javascript:`, a bare `https://` or broken | `None`, `unusable_url` issue |
| An unclosed tag swallowed the next card | `None`, `ambiguous_structure` issue. For a name, no record |
| Page states there are no results | Empty result |
| Empty document, login page or unknown card markup | `HtmlStructureError` |
| `source_url` is not absolute HTTP(S) | `ValueError` |

A site redesign must fail loudly. Returning an empty list would look like
"no employers today". Issues carry the card number and source URL so a future
quarantine step can show where each one came from.

**Nested cards.** When a closing tag is missing, the parser nests the next card
inside the current one. A plain `card.select_one(".employer-location")` could
then give one company another company's location. `_find_in_card` accepts only
elements whose closest card is the current one.

## Tool choices

**Beautiful Soup and lxml.** lxml is the fast engine that builds the tree.
Beautiful Soup is the friendlier interface on top of it. We use both:
`BeautifulSoup(html, "lxml")`. The engine is named explicitly because engines
repair broken HTML differently. For example, `html.parser` reads
`<li>A<li>B` as nested items, while lxml separates them.

**CSS selectors and XPath.** The parser uses CSS because it is short and matches
the class names seen in browser tools. XPath, through lxml directly, can also
select by text and move to parents or siblings. Use it when a layout needs that.
Beautiful Soup does not support XPath.

## Real source experiments

**None were run.** The [source registry](discovery/source_registry.json) lists 191
sources with HTML, and none is cleared for automated collection: 173 need
individual review, 10 need the owner's permission, 5 are limited to their own
interface, and the other 3 are held behind a subscription, key or tenant approval.
The cleared reference sources, GLEIF and Wikidata, provide JSON or RDF.

| Candidate | Why it fits | Blocker |
| --- | --- | --- |
| Munich Startup (`startup`) | Broad local startup directory | Reuse rights unknown, owner approval needed |
| Key to Bavaria (`keybay`) | Company, address, website and sector | Terms protect database rights |
| WERK1 (`werk`) | Munich digital startups | No approved data copy |
| gate Garching (`gate`) | Resident startups with descriptions | No import grant found |
| Fraunhofer (`fraun`), fortiss (`fortiss`) | Local research roles | Manual review only |

To unblock one, ask its operator for a dated company-only export or written
permission covering the pages, fields, storage period and request rate.

## Your implementation task

Complete `parse_employer_table` in `html_parsing.py`. It reads
[employer_table.html](../tests/fixtures/html/employer_table.html) and returns a
`ParseResult`, like the card parser.

1. Load the document with `_load_document`. Raise `HtmlStructureError` if there
   is no `table.employer-table`.
2. Read the header texts. Match cells to columns **by header, not position**.
3. For each body row, read the ID from `data-employer-id`, then the name,
   location, industry and website link. A column may be absent.
4. Report a row without a name as `missing_required`, numbering rows from 1.
5. The table publishes no description or career URL. Leave them as `None`.

Reuse `_document_base_url`, `_clean_text` and `_resolve_http_url`. Python's
`dict(zip(headers, cells))` is a useful starting point.

Delete the four `@b02_exercise` markers in the test file, then run:

```powershell
uv run --locked pytest -v tests/test_html_parsing.py -k exercise
```

Until then these tests show as `xfailed`, meaning an expected failure.

## Next stages and limits

- A future acquisition step saves permitted raw pages to Bronze. The parser reads
  them, validation sends records to Silver, and issues go to quarantine.
- Only one fictional card layout is supported, with one page per call. There is
  no pagination and no JavaScript rendering.
- Broken markup can still lose a value. It is reported whenever an element
  contains another card, but other damage may only appear as `None`.
- URLs are checked for shape only. Nobody has checked that they open.
- Table cells that span rows or columns are outside the exercise.
