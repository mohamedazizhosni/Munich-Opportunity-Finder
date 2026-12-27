# HTML fixtures

**Every file here is fictional.** The companies, IDs and markup were written for
this project on 27 December 2026. The `.example` domains are reserved and
cannot belong to a real company. Town names are real, to exercise German text.

There are no real-source snapshots. If one is ever permitted, store it in a
separate `real/` folder and record its URL, retrieval date and permission here.

| File | What it covers |
| --- | --- |
| `employer_directory.html` | Several complete cards, absolute and relative URLs, nested markup, German characters, an exact duplicate |
| `missing_fields.html` | One gap per card: name (absent and blank), description, location, website, career URL, industry and ID. Also unusable links |
| `malformed.html` | Unclosed tags, an unquoted attribute, a stray `&`, a broken URL |
| `empty.html` | A zero-byte document |
| `no_results.html` | A valid directory page with no matches |
| `unexpected_structure.html` | A login page instead of the directory |
| `redesigned_directory.html` | The directory container with unknown card markup |
| `employer_table.html` | A table layout, used by the notebook and the B02 exercise |

A loose link sits outside the directory in `employer_directory.html`. It checks
that navigation is not mistaken for employer data.
