# B01 · Employer and vacancy source inventory

**Reviewed 2026-12-27 (Europe/Berlin)** for every entry below. These are research
notes for a local internship search. No employer list was assembled.

## Decision

Start with **GLEIF** to check legal identity and headquarters for a known
company. For local startup discovery, prioritize **Munich Startup** for manual
research and ask the operator about a licensed export. Use **UVC Partners** to
cross-check portfolio membership if the operator authorizes access. For timely
vacancy alerts, try the **TUM Job Portal** subscription option.

A headquarters address, a portfolio investment and an internship in Munich
are three different claims. Verify workplace and hiring status separately.
An LEI search will miss employers without Legal Entity Identifiers.

## Evidence and limits

- **Observed** means a public page or policy was read via web research, or a
  direct HTTP result is stated. Web views can be cached or rendered. A visible
  card in one does not prove that Requests receives that card in raw HTML.
- **Direct checks** used one unauthenticated GET of `/robots.txt` per host
  below, without following redirects. All seven returned HTTP 200 and
  `text/plain`. One additional GET went to GLEIF's documented API. No listing
  pages were collected by script, no accounts were used and no API routes
  were reverse engineered. No load-more actions or feed downloads were made.
- **Unknown** means unverified in the linked material, including when a
  public API, key requirement or rate limit was not found. It does not imply
  unrestricted use. The decisions below are practical project choices.
  Recheck terms, crawler rules and quotas before a future implementation.
  A sitemap or an allowed path alone grants no dataset reuse rights.

## 1. Munich Startup · regional startup directory

**Observed.** The supplied [English startup URL](https://www.munich-startup.de/en/startups/)
redirected in the web view to [Startups & Ecosystem](https://www.munich-startup.de/en/startups-and-ecosystem).
This Munich-region directory exposes linked startup names and descriptions,
with controls for industry, business model, founding year, team size and stage.
The HTML view showed a **Load more** button. Reading initial listings did not
require signing in. Registration is offered to list a startup.

**Access.** [Robots](https://www.munich-startup.de/robots.txt) has a wildcard
allow for `/` and a more specific disallow for `/api/`. No numerical limit was
listed. The [former map terms](https://www.munich-startup.de/en/signup/terms-of-use-for-the-startup-map/)
appeared in older search results with restrictions on database copying, but
opening that URL led to [login](https://www.munich-startup.de/en/login).
Those older terms cannot establish current directory rights. The
[imprint](https://www.munich-startup.de/en/imprint) identifies the operator.
No current public directory API, licensed feed, export or key process was
confirmed. [Insights](https://insights.munich-startup.de/intro) is a separate
service and needs its own review.

**Unknown / decision.** The button suggests interactive loading. JavaScript
requirements, page parameters and cursors are unverified. Do not rely on old
indexed paging URLs. Best geographic fit for discovery. Use manual browsing
to find employer sites, and request permission for a defined export before
automated collection. Do not probe the excluded API.

## 2. UVC Partners · venture portfolio and careers

**Observed.** The [company board](https://talent.uvcpartners.com/companies)
is a public Getro HTML view with keyword and location controls, company
descriptions, sector labels, some funding stages and links to roles or
profiles. The portfolio covers multiple locations. Verify each Munich match
independently. The interface shows **Load more**. No sign-in was required to
see initial results.

**Access.** [Robots](https://talent.uvcpartners.com/robots.txt) lists
`User-agent: *`, `Allow: /` and `Crawl-delay: 1`. Treat that delay as a
crawler instruction, not a public API quota. The [operator's legal and privacy
page](https://www.uvcpartners.com/privacy-policy) limits copying of protected
content. Its scope for board data is unconfirmed. See the shared Getro route
below. No anonymous company export, feed or board-specific quota was verified.

**Unknown / decision.** The UI may use JavaScript for additional results.
Neither initial HTML completeness nor a paging protocol was verified.
Good secondary source for funding context and links to employers. Ask for
an authorized network export before importing anything.

## 3. HTGF · portfolio vacancies

**Observed.** [Portfolio Jobs](https://startupjobs.htgf.de/jobs) displays
Getro HTML job cards with employer, role, location or remote status, posting
age and job links. It includes opportunities beyond Munich. Public listings
were visible alongside a login link. The board offers **Load more**.

**Access.** [Robots](https://startupjobs.htgf.de/robots.txt) lists wildcard
`Allow: /` and `Crawl-delay: 1`. The [legal notices](https://www.htgf.de/en/legal-notices/)
did not establish a grant for automated vacancy collection. No public vacancy
feed, anonymous export or separate board quota was verified.

**Unknown / decision.** JavaScript and paging mechanics remain unknown.
Useful for vacancy discovery after location filtering. Prefer direct employer
verification or an operator-authorized jobs export.

### Getro access shared by UVC and HTGF

[Getro API v2](https://developers.getro.com/) documents JSON company and job
lists for an authorized network. It requires a bearer API key managed through
the admin portal. List requests use `page` and `per_page` (recommended maximum
100). The published limit is 30 requests per minute, with network traversal
once per six hours, calls spread across that interval and no duplicate
requests in the interval. These API rules do not describe the public UI.
[Account export instructions](https://help.getro.com/support/solutions/articles/65000190610-how-to-export-data-from-getro)
describe owner-side options. Neither board supplied this project with credentials
or an authorized file. No Getro API request was made.

## 4. TUM Job Portal · university careers

**Observed.** The portal at `https://jobportal.community.tum.de/` serves
public HTML for students and alumni. Search controls, company profiles,
roles, employer names, job types, languages and locations including Munich
were visible. Coverage is not constrained to Munich. Users can search without
registering. Employer services have separate account rules.

**Access.** Section 4 of the user terms restricts downloading, reproducing,
redistributing and linking to portal pages. The portal separately offers
personal RSS subscriptions by subject (including Computer Science, Data, AI)
or saved search criteria. The subscription instructions do not establish
permission for a local database of listings. Robots disallows `/` for
`JobboerseBot` and `metajobbot`. No wildcard group was present.

**Unknown / decision.** Search pagination, JavaScript requirements, actual
RSS payload, feed authentication, polling interval, bulk API and reuse
permission remain unverified. Use ordinary job search or the site's own RSS
subscription flow for alerts. No portal import or link publication planned.
Evidence addresses are recorded as plain text in light of the linking terms.

- `https://jobportal.community.tum.de/nutzungsbedingungen` (sections 3–4)
- `https://jobportal.community.tum.de/agb` (customer terms, section 10)
- `https://jobportal.community.tum.de/feeds?language=en` (RSS instructions)
- `https://jobportal.community.tum.de/robots.txt`

## 5. UnternehmerTUM · entrepreneurship center

**Observed.** The [English homepage](https://www.unternehmertum.de/en/)
and [startup programs](https://www.unternehmertum.de/en/offering/startups-scaleups/)
present Munich ecosystem programs, news and partner organizations with a
broader European reach. Public HTML is readable without a login. Partner
logos indicate relationships, not necessarily hiring. The [incubator
portfolio](https://incubator.unternehmertum.de/portfolio/) is a separate host
identified in search results. The main site's policy cannot clear that host.

**Access.** [Robots](https://www.unternehmertum.de/robots.txt) disallows
`/search` and `/en/search` for all agents. The [imprint's copyright section](https://www.unternehmertum.de/impressum)
limits downloads and copies to private, noncommercial use and discusses written
permission for wider reuse. No employer API, key scheme, export, feed or
published numeric quota was confirmed.

**Unknown / decision.** No employer pagination was identified on the home
page. JavaScript dependence is untested. Use for manual discovery of programs
and employer-owned websites. Review other hosts separately before use.

## 6. TUM Venture Labs · deep-tech teams

**Observed.** [Venture Labs](https://www.tum-venture-labs.de/) and its
[labs overview](https://www.tum-venture-labs.de/labs/) describe sector-specific
labs in Munich and other locations, including Heilbronn. Public HTML includes
lab navigation and expandable lists. An [example team page](https://www.tum-venture-labs.de/teams/plan4better/)
shows a venture and product description. A team may be pre-incorporation.

**Access.** [Robots](https://www.tum-venture-labs.de/robots.txt) disallows
`/cache/` for all agents. The [legal notice](https://www.tum-venture-labs.de/legal-notice/)
does not establish an employer-data reuse license. No authenticated session
was needed for the public view. No documented public employer API, key scheme,
feed, export or quota was identified.

**Unknown / decision.** Expandable controls may depend on JavaScript.
Company pagination was not established. Use as a manual lead source for
software and AI teams, then check legal entity, workplace and careers pages
independently. Seek authorization before collecting profiles.

## 7. GLEIF · open legal-entity reference data

**Observed.** This additional global source supports a narrow project need.
The [LEI data terms](https://www.gleif.org/en/meta/lei-data-terms-of-use/)
provide free access and CC0 reference data through the offered service,
subject to its conditions. Use the [official API](https://www.gleif.org/en/lei-data/gleif-api/)
and respect technical restrictions. This project has no GLEIF affiliation.
[Robots](https://api.gleif.org/robots.txt) returned an empty wildcard
`Disallow`. [API documentation](https://documenter.getpostman.com/view/7679680/SVYrrxuU?version=latest)
describes page numbers, page size and a rate limit of 60 requests per minute
per user. A single unauthenticated request worked without a key or JavaScript.

**Direct observation on 2026-12-27.** One GET to the
[one-record query](https://api.gleif.org/api/v1/lei-records?filter%5Bentity.legalName%5D=Bayerische+Motoren+Werke+Aktiengesellschaft&page%5Bnumber%5D=1&page%5Bsize%5D=1)
returned HTTP 200, `application/vnd.api+json`, 3,491 response-body bytes
as measured by Requests. Top-level keys were `meta`, `links` and `data`.
`meta.pagination` indicated page 1 of 1, total 1. Only first and last links
were present. The item identified Bayerische Motoren Werke Aktiengesellschaft
(LEI `YEH5ZCD6E441RHVHD759`), headquarters München, entity status ACTIVE.
The notebook uses a shortened, offline projection. No raw payload was saved.

**Decision.** This is a demonstrated route for checking legal names and
headquarters. A record can be stale and cannot confirm an internship or an
operating office. Do not infer the feasibility of 500 employers from this
single example. No repeated queries, crawling or production integration in B01.
