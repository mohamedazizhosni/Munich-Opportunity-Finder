# From an employer lead to an internship

**Review date 2026-12-27.** [The CSV](employer_seeds.csv) is a research queue
of organizations or hiring brands. One line is one candidate, even when a group
has multiple locations. It contains short original observations from official
pages and employer-hosted postings discovered through web search. Indexed
evidence can be stale. URLs are citations, not guaranteed active listings.
No job descriptions, contact lists, applicant details or personal profiles are stored.

## Read the evidence before filtering

| CSV value | Minimum evidence used here | What remains to check |
| --- | --- | --- |
| `lead` | Plausible source, address, HQ, customer, geography filter or third-party listing | Obtain a current first-party workplace or office reference |
| `local_employer` | Employer-controlled site, team description or job naming a workplace | Verify internship, hiring entity and dates |
| `internship_evidence` | An employer or employer-authorized careers channel explicitly describes a local internship or student program offering internships | Verify that a suitable technical internship is accepting applications now |

These are mutually exclusive evidence tiers. Local presence is supported for
the last two tiers, with no claim of legal-entity due diligence. Where a role
gives several locations, a local option is evidence of recruitment only.
A student job, thesis, apprenticeship or school placement alone does not
qualify as a university internship. `currently_accepting` stays unknown for
every row. Even an explicit internship title may have expired. Technical
evidence includes adjacent engineering. Inspect actual software tasks.

## Verification procedure

1. Start with the CSV and follow the evidence, including supporting URLs.
   Look up the official careers site from the corporate domain when a link
   has expired. Check that the employer links to the tenant, and distinguish
   subsidiaries, staffing companies and client sites. Record checked date,
   entity, host, city and evidence type. Do not copy entire postings.
2. Keep the display name and legal employer separate. Compare the corporate
   domain, register ID or LEI where available. Use a normalized brand only
   to propose a merge. Manually resolve overlaps such as MAN and TRATON,
   Agile Robots and its related robotics brands, or a group and its local
   subsidiary. Keep institutes as sites of their parent unless they hire
   independently. A missing LEI is insufficient reason to exclude a startup.
3. [Apply the workplace rules](geography.md) to the specific opening. An HQ
   or registry address can help identify a firm but cannot verify a workplace.
   The additional-site column includes aliases and address-only clues.
   Confirm the actual municipality for campuses spanning multiple towns.
4. Look for Praktikum, Pflichtpraktikum, internship, intern and student
   researcher. Record enrollment, compulsory status, degree, start, duration,
   language, on-site expectation and application deadline independently.
   Full-time experienced roles indicate a team, not student eligibility.
5. Favor software engineering, backend, full-stack, software or systems
   architecture, ML, generative AI, LLM applications, NLP, vision, robotics
   software, relevant data engineering and applied research. Exclude standalone
   cloud infrastructure, platform operations and cloud-only engineering from
   personalized matching. A software job using a cloud service can still fit.
   Sector and target fields are search hypotheses, not evidence of vacancies.
6. Confirm an accepting internship only from a dated live application page.
   Recheck before applying. Record last seen, closure and provenance only
   under an authorized retention policy. Expired evidence becomes historical.
   If a page disappears, mark the record for review. Avoid treating a temporary
   failure as closure.

## Duplicate and quality controls

- Keep source ID, organization ID and vacancy ID separate. Retain the same
  source ID when a representative posting expires. Track the canonical tenant
  and employer ID, then the native vacancy ID. Strip marketing parameters only
  when they do not carry routing information. Prefer the employer page over a
  syndicator. When no stable ID exists, review title, workplace and start date.
- `platform_hint` is based on a hosted evidence URL, including secondary
  evidence. Verify current routing before any integration. A corporate
  brand like Personio or SAP is not evidence that it uses its own ATS.
- Treat the CSV as a dated manual research file. Use the organization's
  direct evidence URL when the linked source ID points to a network, institute
  or newsroom. The machine registry describes channels and the CSV describes
  employers. Never add these counts together.
- In a future permitted pilot, measure unique verified workplaces, live eligible
  placements, duplicate fraction, stale links, minutes per confirmation and
  incremental coverage by municipality. Only then revise scores or project
  progress toward 500. No estimated recall is reported here.
