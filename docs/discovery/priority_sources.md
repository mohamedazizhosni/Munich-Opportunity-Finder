# Thirty sources to review first

**27 December 2026** · Scores rank research value. The [access gate](acquisition_matrix.md)
is independent. A high score never permits an import. Gate details, explicit
unknowns, terms and evidence are in [the registry](source_registry.json).
Scores are provisional. Read each six-number profile in order of geography,
technical fit, coverage, feasibility, update cadence and low maintenance.
The final two Getro boards share a vendor but require separate authorization.

| Rank | Source | Score | Inputs | Gate |
| ---: | --- | ---: | --- | --- |
| 1 | [Arbeitnow](#ar) | 89 | 4 / 4 / 5 / 5 / 5 / 4 | R |
| 2 | [Adzuna API](#adzuna) | 86 | 4 / 4 / 5 / 4 / 5 / 4 | K |
| 3 | [Munich Startup](#startup) | 85 | 5 / 5 / 5 / 2 / 3 / 3 | P |
| 4 | [TUM Job Portal](#tum) | 84 | 5 / 5 / 5 / 1 / 4 / 3 | A |
| 5 | [Fraunhofer](#fraun) | 83 | 5 / 5 / 4 / 2 / 4 / 3 | M |
| 6 | [DLR](#dlr) | 83 | 5 / 5 / 4 / 2 / 4 / 3 | M |
| 7 | [GLEIF LEI reference data](#gleif) | 83 | 4 / 3 / 5 / 5 / 4 / 5 | O |
| 8 | [Dealroom](#deal) | 82 | 4 / 5 / 5 / 2 / 4 / 3 | L |
| 9 | [TUM Venture Labs](#vlabs) | 81 | 5 / 5 / 4 / 2 / 3 / 3 | M |
| 10 | [WERK1](#werk) | 81 | 5 / 5 / 4 / 2 / 3 / 3 | P |
| 11 | [Bundesagentur für Arbeit Jobsuche](#ba) | 81 | 5 / 4 / 5 / 1 / 5 / 3 | M |
| 12 | [Max Planck Society](#mpg) | 81 | 5 / 5 / 4 / 2 / 3 / 3 | M |
| 13 | [Bayern International · Key to Bavaria](#keybay) | 80 | 5 / 4 / 5 / 2 / 3 / 3 | P |
| 14 | [Wikidata](#wiki) | 80 | 4 / 3 / 5 / 4 / 4 / 5 | O |
| 15 | [LinkedIn Jobs](#linkedin) | 79 | 4 / 5 / 5 / 1 / 5 / 1 | B |
| 16 | [Helmholtz Munich](#helm) | 79 | 5 / 5 / 3 / 2 / 4 / 3 | M |
| 17 | [fortiss](#fortiss) | 79 | 5 / 5 / 3 / 2 / 4 / 3 | M |
| 18 | [appliedAI](#applied) | 79 | 5 / 5 / 3 / 2 / 4 / 3 | M |
| 19 | [IKOM TUM](#ikom) | 79 | 5 / 5 / 4 / 2 / 2 / 3 | M |
| 20 | [Greenhouse Job Board API](#greenhouse) | 79 | 3 / 5 / 4 / 4 / 4 / 3 | T |
| 21 | [Lever Postings](#lever) | 79 | 3 / 5 / 4 / 4 / 4 / 3 | T |
| 22 | [Ashby Job Postings](#ashby) | 79 | 3 / 5 / 4 / 4 / 4 / 3 | T |
| 23 | [Personio career feed](#personio) | 79 | 3 / 5 / 4 / 4 / 4 / 3 | T |
| 24 | [BMW Group · careers](#co-bmw-group) | 79 | 5 / 5 / 3 / 2 / 4 / 3 | M |
| 25 | [Allianz Technology · careers](#co-allianz-technology) | 79 | 5 / 5 / 3 / 2 / 4 / 3 | M |
| 26 | [Rohde & Schwarz · careers](#co-rohde-schwarz) | 79 | 5 / 5 / 3 / 2 / 4 / 3 | M |
| 27 | [Apple · careers](#co-apple) | 79 | 5 / 5 / 3 / 2 / 4 / 3 | B |
| 28 | [Amazon · careers](#co-amazon) | 79 | 5 / 5 / 3 / 2 / 4 / 3 | M |
| 29 | [UVC Partners portfolio](#uvc) | 78 | 4 / 5 / 4 / 2 / 4 / 3 | P |
| 30 | [HTGF Portfolio Jobs](#htgf) | 78 | 4 / 5 / 4 / 2 / 4 / 3 | P |

## Decision notes

<a id="ar"></a>

### 1. Arbeitnow

Germany-focused developer route and location metadata make a narrow preview cheap. Look for company_name, title, location, remote, tags, URL.

- **Where to check** — Filter returned location and remote flag locally.
- **Route** — documented personal lookup only, no archive. JSON. API public job board API, feed unknown, export unknown.
- **Conditions** — API offered for side projects. Site terms limit material to personal temporary viewing. No persistent mirror. Commercial use needs agreement. Authentication no API key. Quota unknown. Paging page and links.next.
- **Cost** — low effort, low maintenance risk.
- **Next** — Use the documented link for the next page only if needed. No repeated crawl. Resolve cache and closure rules first.
- **Evidence** — [Arbeitnow](https://www.arbeitnow.com/blog/job-board-api) · [ref 2](https://www.arbeitnow.com/terms)

<a id="adzuna"></a>

### 2. Adzuna API

Geographic search and explicit personal job-search terms fit a private internship search. Look for job ID, company, location, title, redirect link.

- **Where to check** — Germany endpoint and where parameter for town. Inspect returned place.
- **Route** — register with provider and verify plan before use. JSON. API documented search API, feed unknown, export unknown.
- **Conditions** — Personal search permitted under terms. Plan limits, attribution and removal apply. Full text or published derived figures need license. Delete on termination. Authentication app ID and key. Quota account plan. Paging page in path and results_per_page.
- **Cost** — low effort, low maintenance risk.
- **Next** — Use German results with a town query. Confirm evaluation versus continuing plan, attribution, link and removal rules in account.
- **Evidence** — [Adzuna API](https://developer.adzuna.com/docs/search) · [ref 2](https://developer.adzuna.com/docs/terms_of_service) · [ref 3](https://developer.adzuna.com/overview)

<a id="startup"></a>

### 3. Munich Startup

Strong local discovery breadth across industries and startup stages. Look for startup, description, industry, stage, team size.

- **Where to check** — Start with local directory then verify individual address.
- **Route** — request owner-approved export or tenant grant. HTML. API unknown, feed unknown, export unknown.
- **Conditions** — Current reuse unknown. Former map terms lead to login. No database copying. Authentication public initial view. Quota unknown. Paging Load more UI.
- **Cost** — high effort, medium maintenance risk.
- **Next** — Ask for a dated company-only file covering sites and domains. Do not query excluded API routes or infer a paging protocol.
- **Evidence** — [Munich Startup](https://www.munich-startup.de/en/startups-and-ecosystem) · [ref 2](https://www.munich-startup.de/en/startups/) · [ref 3](https://www.munich-startup.de/robots.txt) · [ref 4](https://www.munich-startup.de/en/imprint) · [ref 5](https://www.munich-startup.de/en/signup/terms-of-use-for-the-startup-map/)

<a id="tum"></a>

### 4. TUM Job Portal

Student-focused roles and subject-specific subscriptions avoid directory crawling. Look for employer, role, city, job type, language.

- **Where to check** — Personal search by town or Computer Science, Data, AI subject feed.
- **Route** — native alert or personal subscription only. HTML and advertised RSS. API unknown, feed official RSS subscriptions, export unknown.
- **Conditions** — Sections 3–4 restrict downloading, copying, distribution and linking. Native feed subscription only, no archive. Authentication search public, feed authentication unknown. Quota unknown. Paging unknown.
- **Cost** — high effort, medium maintenance risk.
- **Next** — Choose the Computer Science, Data, AI feed in the official UI. Subscription cannot be treated as a historical import license.
- **Evidence** — `https://jobportal.community.tum.de/` · `https://jobportal.community.tum.de/feeds?language=en` · `https://jobportal.community.tum.de/robots.txt` · `https://jobportal.community.tum.de/agb` · `https://jobportal.community.tum.de/nutzungsbedingungen`

<a id="fraun"></a>

### 5. Fraunhofer

Scientific programming, security and applied research across local institutes. Look for institute, title, workplace, student track.

- **Where to check** — Look for München and Garching separately.
- **Route** — human review, no automated import. HTML. API unknown, feed unknown, export unknown.
- **Conditions** — No approved job feed or archive rights confirmed. Authentication unknown. Quota unknown. Paging unknown.
- **Cost** — high effort, medium maintenance risk.
- **Next** — Check Garching and Munich institute pages separately. Capture no vacancy text without a feed agreement.
- **Evidence** — [Fraunhofer](https://jobs.fraunhofer.de/) · [ref 2](https://jobs.fraunhofer.de/job/Garching-bei-M%C3%BCnchen-Initiativbewerbung-f%C3%BCr-wissenschaftliche-Position-am-Fraunhofer-AISEC-%28all-genders%29-85748/1452767533) · [ref 3](https://jobs.fraunhofer.de/job/M%C3%BCnchen-Working-Student-in-Business-Development-80686/1467631433)

<a id="dlr"></a>

### 6. DLR

Oberpfaffenhofen contributes research computing and robotics opportunities outside the city. Look for student openings, workplace, research area.

- **Where to check** — Use Oberpfaffenhofen and Weßling variants.
- **Route** — human review, no automated import. HTML. API unknown, feed unknown, export unknown.
- **Conditions** — No programmatic listing reuse confirmed. Authentication unknown. Quota unknown. Paging unknown.
- **Cost** — high effort, medium maintenance risk.
- **Next** — Review location and internship type for each post. A job may sit at a different DLR site.
- **Evidence** — [DLR](https://www.dlr.de/en/careers/jobs) · [ref 2](https://www.dlr.de/en/dlr/locations-and-offices/oberpfaffenhofen) · [ref 3](https://jobs.dlr.de/job/Praktikant-%28Geo-%29-Informatik-Softwareentwicklung-und-Datenintegration-%28wmd%29/7061-de_DE)

<a id="gleif"></a>

### 7. GLEIF LEI reference data

Identifiers reduce corporate name ambiguity when coverage exists. Look for LEI, legal name, headquarters, entity status.

- **Where to check** — Confirm known company using legal name. Treat HQ as separate from workplace.
- **Route** — official open-data route within terms. JSON:API. API documented LEI API, feed unknown, export LEI downloads.
- **Conditions** — CC0 reference data via offered service. Respect service terms, no implied endorsement. Authentication no key for B01 query. Quota 60/min/user. Paging page[number] and page[size].
- **Cost** — low effort, low maintenance risk.
- **Next** — Use single-record lookup for known names. Keep verification dates and do not infer hiring from ACTIVE.
- **Evidence** — [GLEIF LEI reference data](https://www.gleif.org/en/lei-data/gleif-api/) · [ref 2](https://documenter.getpostman.com/view/7679680/SVYrrxuU?version=latest) · [ref 3](https://api.gleif.org/robots.txt) · [ref 4](https://www.gleif.org/en/meta/lei-data-terms-of-use/) · [ref 5](https://api.gleif.org/api/v1/lei-records?filter%5Bentity.legalName%5D=Bayerische+Motoren+Werke+Aktiengesellschaft&page%5Bnumber%5D=1&page%5Bsize%5D=1)

<a id="deal"></a>

### 8. Dealroom

Large potential ecosystem coverage with structured enrichment but restrictive extraction conditions. Look for companies, funding, sectors, locations.

- **Where to check** — Use Munich ecosystem or city, separate HQ from operating sites.
- **Route** — license or written scope before any import. web and API. API licensed API, feed unknown, export plan specific.
- **Conditions** — Extraction and sharing require explicit plan rights. Verify retention, downstream use and expiry. Authentication account and licensed key. Quota plan specific. Paging unknown.
- **Cost** — high effort, medium maintenance risk.
- **Next** — Ask for a written scope covering local academic or personal storage and expiry. Treat Munich Insights as overlapping coverage.
- **Evidence** — [Dealroom](https://dealroom.co/) · [ref 2](https://dealroom.co/pricing/) · [ref 3](https://insights.munich-startup.de/intro) · [ref 4](https://dealroom.co/terms-and-conditions) · [ref 5](https://dealroom.co/cities/munich/)

<a id="vlabs"></a>

### 9. TUM Venture Labs

Local deep-tech and software ventures provide early research leads. Look for research teams, products, sectors.

- **Where to check** — Choose Munich labs, exclude Heilbronn-only teams.
- **Route** — human review, no automated import. HTML. API unknown, feed unknown, export unknown.
- **Conditions** — Legal notice gives no verified reuse permission. Authentication unknown. Quota unknown. Paging unknown.
- **Cost** — high effort, medium maintenance risk.
- **Next** — Look for incorporated spinouts with actual Munich teams. Ask for approved, non-personal team metadata.
- **Evidence** — [TUM Venture Labs](https://www.tum-venture-labs.de/labs/) · [ref 2](https://www.tum-venture-labs.de/teams/plan4better/) · [ref 3](https://www.tum-venture-labs.de/legal-notice/) · [ref 4](https://www.tum-venture-labs.de/robots.txt)

<a id="werk"></a>

### 10. WERK1

Munich digital resident and alumni cohorts provide a focused candidate pool. Look for digital startups, residents and alumni.

- **Where to check** — Use residents first, then verify alumni addresses.
- **Route** — request owner-approved export or tenant grant. HTML. API unknown, feed unknown, export unknown.
- **Conditions** — No operator-approved local data copy identified. Authentication unknown. Quota unknown. Paging unknown.
- **Cost** — high effort, medium maintenance risk.
- **Next** — Request a dated roster and rights to preserve research fields. Confirm where alumni operate today.
- **Evidence** — [WERK1](https://www.werk1.com/community/startups-and-alumni/) · [ref 2](https://en.werk1.com/) · [ref 3](https://www.werk1.com/impressum/)

<a id="ba"></a>

### 11. Bundesagentur für Arbeit Jobsuche

Public employment exchange covers smaller municipalities and carries internship titles. Look for title, employer, location, internship.

- **Where to check** — Search München and each surrounding town plus Praktikum.
- **Route** — human review, no automated import. HTML. API unknown, feed unknown, export unknown.
- **Conditions** — No authorized public search-data interface verified. Authentication unknown. Quota unknown. Paging unknown.
- **Cost** — high effort, medium maintenance risk.
- **Next** — Use native search and check the application link. Never rely on an undocumented search backend or employer submission API.
- **Evidence** — [Bundesagentur für Arbeit Jobsuche](https://www.arbeitsagentur.de/jobsuche/) · [ref 2](https://www.arbeitsagentur.de/jobsuche/jobdetail/12462-1663927-1-S) · [ref 3](https://www.arbeitsagentur.de/unternehmen/arbeitskraefte/hr-ba-xml-schnittstelle) · [ref 4](https://www.arbeitsagentur.de/nutzungsbedingungen-jobboerse) · [ref 5](https://www.arbeitsagentur.de/robots.txt) · [ref 6](https://www.arbeitsagentur.de/arbeitslos-arbeit-finden/bewerbungstraining/job-finden)

<a id="mpg"></a>

### 12. Max Planck Society

Multiple institutes widen applied research coverage. Look for institute, discipline, openings.

- **Where to check** — Combine job type with region, check Garching or Martinsried campus.
- **Route** — human review, no automated import. HTML. API unknown, feed unknown, export unknown.
- **Conditions** — Institute-specific recruitment rights unknown. Authentication unknown. Quota unknown. Paging unknown.
- **Cost** — high effort, medium maintenance risk.
- **Next** — Combine job type with region, then check institute eligibility and campus. Visiting research status may differ from employment.
- **Evidence** — [Max Planck Society](https://www.mpg.de/jobboard) · [ref 2](https://www.mpa-garching.mpg.de/28003/FAQ_about_MPA) · [ref 3](https://www.mpp.mpg.de/fileadmin/user_upload/Informatiker_Tier2_Garching_2022_extension.pdf#page=1)

<a id="keybay"></a>

### 13. Bayern International · Key to Bavaria

Sector taxonomy and company profiles provide location clues for mid-sized employers. Look for company, address, website, sector, competence, size band.

- **Where to check** — Compare profile address and site in each target town.
- **Route** — request owner-approved export or tenant grant. HTML. API unknown, feed unknown, export unknown.
- **Conditions** — Terms protect database rights and prohibit impermissible advertising. No extraction or retention grant identified. Authentication unknown. Quota unknown. Paging previous and next profile controls.
- **Cost** — high effort, medium maintenance risk.
- **Next** — Review address and competencies in the directory. Ask operator about licensed sector export and avoid contact fields.
- **Evidence** — [Bayern International · Key to Bavaria](https://www.keytobavaria.de/) · [ref 2](https://www.bayern-international.de/newsroom/news/upgrade-fuer-die-firmendatenbank-key-to-bavaria) · [ref 3](https://www.keytobavaria.de/hilfe-zur-suche) · [ref 4](https://www.keytobavaria.de/nutzungsbedingungen/)

<a id="wiki"></a>

### 14. Wikidata

Open identifiers and official websites help reconcile names across career channels. Look for entity ID, labels, location statements, official URLs.

- **Where to check** — Inspect office and location statements separately from P159 headquarters.
- **Route** — official open-data route within terms. JSON or RDF. API documented multiple options, feed unknown, export database dumps.
- **Conditions** — Structured statements CC0 only. Excludes media and linked pages. Respect access policies. Authentication public dumps. Quota unknown. Paging snapshot.
- **Cost** — low effort, low maintenance risk.
- **Next** — Use a permitted snapshot. Require separate office evidence and keep qualifiers. Ignore media and external content.
- **Evidence** — [Wikidata](https://www.wikidata.org/wiki/Wikidata%3AData_access/en) · [ref 2](https://www.wikidata.org/wiki/Wikidata%3ADatabase_download) · [ref 3](https://www.wikidata.org/robots.txt) · [ref 4](https://www.wikidata.org/wiki/Wikidata:Data_access)

<a id="linkedin"></a>

### 15. LinkedIn Jobs

High perceived opportunity breadth but automation is restricted. Look for company, title, location.

- **Where to check** — Munich and internships in native search.
- **Route** — native search only, no scraping or copying. HTML. API unknown, feed unknown, export unknown.
- **Conditions** — No scraping under user agreement. Do not copy profiles. Authentication unknown. Quota unknown. Paging unknown.
- **Cost** — high effort, high maintenance risk.
- **Next** — Use native job alerts and revisit employer-hosted vacancies directly. Do not export results or profiles.
- **Evidence** — [LinkedIn Jobs](https://www.linkedin.com/jobs/) · [ref 2](https://de.linkedin.com/jobs/view/builder-intern-at-tacto-4407547497) · [ref 3](https://www.linkedin.com/help/recruiter/answer/a1341387) · [ref 4](https://www.linkedin.com/legal/user-agreement) · [ref 5](https://www.linkedin.com/help/linkedin/answer/a511279/job-alerts-on-linkedin?lang=en)

<a id="helm"></a>

### 16. Helmholtz Munich

Research area and career-level controls can narrow scientific computing searches. Look for position, research area, career level, location.

- **Where to check** — Use location filter then confirm Neuherberg or Munich.
- **Route** — human review, no automated import. HTML. API unknown, feed unknown, export unknown.
- **Conditions** — No storage or API rights established. Authentication unknown. Quota unknown. Paging unknown.
- **Cost** — high effort, medium maintenance risk.
- **Next** — Use filters for research teams and inspect Neuherberg versus Munich. Ask about university internship terms.
- **Evidence** — [Helmholtz Munich](https://www.helmholtz-munich.de/en/career/jobs) · [ref 2](https://www.helmholtz-munich.de/en/career) · [ref 3](https://www.helmholtz-munich.de/about-us/werkfeuerwehr) · [ref 4](https://www.helmholtz-munich.de/unsere-standorte)

<a id="fortiss"></a>

### 17. fortiss

A software research focus offers a strong fit for applied CS. Look for software and AI research positions.

- **Where to check** — Check Munich role and employer contact page.
- **Route** — human review, no automated import. HTML. API unknown, feed unknown, export unknown.
- **Conditions** — Imprint gives no job reuse license. Authentication unknown. Quota unknown. Paging unknown.
- **Cost** — high effort, medium maintenance risk.
- **Next** — Read student requirements on institutional postings. Verify application timing and whether internships are distinguished from theses.
- **Evidence** — [fortiss](https://recruitment.fortiss.org/eng) · [ref 2](https://www.fortiss.org/en/contact) · [ref 3](https://www.fortiss.org/en/imprint)

<a id="applied"></a>

### 18. appliedAI

Excellent domain fit but advertised senior positions do not establish internships. Look for AI team, engineering and architecture roles, locations.

- **Where to check** — Require Munich option, exclude Heilbronn only.
- **Route** — human review, no automated import. HTML. API unknown, feed unknown, export unknown.
- **Conditions** — Employer listings for manual review only. Archive rights unknown. Authentication unknown. Quota unknown. Paging unknown.
- **Cost** — high effort, medium maintenance risk.
- **Next** — Select Munich rather than Heilbronn-only roles. Check official careers updates and student eligibility.
- **Evidence** — [appliedAI](https://www.appliedai.de/en/company/career/) · [ref 2](https://www.appliedai.de/unternehmen/karriere/staff-ai-engineer-m-f-x-industrial-ai-engineering/) · [ref 3](https://www.appliedai.de/) · [ref 4](https://www.appliedai.de/en/imprint/)

<a id="ikom"></a>

### 19. IKOM TUM

Local technical campus fair brings employers directly to students. Look for exhibitors, event, recruiting presence.

- **Where to check** — Review Garching edition then verify workplaces.
- **Route** — human review, no automated import. HTML. API unknown, feed unknown, export unknown.
- **Conditions** — Fair participation is a signal only. No copying rights assumed. Authentication unknown. Quota unknown. Paging unknown.
- **Cost** — high effort, medium maintenance risk.
- **Next** — Review current exhibitors, event dates and internship contacts in the fair UI. Seek a permitted exhibitor export for historical use.
- **Evidence** — [IKOM TUM](https://ikom-tum.de/ikom) · [ref 2](https://ikom-tum.de/de/messen/ikom/2026/aussteller/019dafd3-8fd6-7bf7-a38a-fb5ecfc23de8) · [ref 3](https://ikom-tum.de/de/start-up) · [ref 4](https://ikom-tum.de/de/messen/ikom/2026/aussteller/019eb791-dceb-7c24-878a-10d6763ed995)

<a id="greenhouse"></a>

### 20. Greenhouse Job Board API

One interface can cover multiple verified employer boards with published identifiers. Look for post ID, title, location, updated time, URL.

- **Where to check** — Inspect posting location and offices.
- **Route** — documented tenant integration subject to explicit approval. JSON. API Job Board list GET, feed unknown, export unknown.
- **Conditions** — Public GET documented. Third-party personal aggregation and retention unknown. Authentication no auth for public GET. Quota unknown. Paging list response.
- **Cost** — low effort, medium maintenance risk.
- **Next** — Confirm employer-hosted board token via its careers link. Only published GET records under approved use.
- **Evidence** — [Greenhouse Job Board API](https://docs.greenhouse.io/job-board.html) · [ref 2](https://developers.greenhouse.io/) · [ref 3](https://job-boards.greenhouse.io/isaraerospace/jobs/4802021101)

<a id="lever"></a>

### 21. Lever Postings

A documented listing API has a bounded pagination model. Look for posting ID, text, categories, hosted URL.

- **Where to check** — Check categories.location and multi-site options.
- **Route** — documented tenant integration subject to explicit approval. JSON. API Postings v0, feed unknown, export unknown.
- **Conditions** — Published company postings. Personal reuse and retention unknown. Authentication public listing route. Quota unknown. Paging skip and limit.
- **Cost** — low effort, medium maintenance risk.
- **Next** — Confirm FINN tenant and hosting region independently. Request machine access and deletion rules before connecting.
- **Evidence** — [Lever Postings](https://github.com/lever/postings-api) · [ref 2](https://jobs.lever.co/finn/f1303629-1f66-4df7-bc68-52e056aac899)

<a id="ashby"></a>

### 22. Ashby Job Postings

Structured postings can expose remote and secondary locations for tech teams. Look for title, job URL, location, isListed.

- **Where to check** — Use primary and secondary locations.
- **Route** — documented tenant integration subject to explicit approval. JSON. API posting-api job-board GET, feed unknown, export unknown.
- **Conditions** — Public board docs cover organization display. Archive rights unknown. Authentication no key shown for public example. Quota unknown. Paging board list.
- **Cost** — low effort, medium maintenance risk.
- **Next** — Confirm one board with the employer. Ignore unlisted roles, including direct-link listings.
- **Evidence** — [Ashby Job Postings](https://developers.ashbyhq.com/docs/public-job-posting-api) · [ref 2](https://jobs.ashbyhq.com/the-exploration-company/f2896f11-11f5-4e70-95bf-ec991672bd66/)

<a id="personio"></a>

### 23. Personio career feed

Several Munich-area employers share career hosting and provide German student-role labels. Look for position ID, title, office, department.

- **Where to check** — Normalize office and language variants.
- **Route** — documented tenant integration subject to explicit approval. XML. API unknown, feed employer-enabled XML, export unknown.
- **Conditions** — Corporate site integration documented. Third-party collection and retention unknown. Authentication activation required, reader key unknown. Quota unknown. Paging feed snapshot.
- **Cost** — low effort, medium maintenance risk.
- **Next** — Request enabled XML directly. Preserve position ID across language variants and review employer permissions separately.
- **Evidence** — [Personio career feed](https://support.personio.de/hc/en-us/articles/207576365-Integrate-jobs-from-Personio-into-your-website-via-XML) · [ref 2](https://tngtech.jobs.personio.de/job/98585?language=de) · [ref 3](https://insempra-gmbh.jobs.personio.de/job/2942568)

<a id="co-bmw-group"></a>

### 24. BMW Group · careers

Official local software and AI internship evidence plus separate mobility research campus. Look for internship or program, employer, site.

- **Where to check** — Require named job site even when local operations exist.
- **Route** — human review, no automated import. HTML. API unknown, feed unknown, export unknown.
- **Conditions** — Automated access and historical reuse are unverified. Authentication unknown. Quota unknown. Paging unknown.
- **Cost** — high effort, medium maintenance risk.
- **Next** — Consult the current Job Finder. Verify which site is the workplace, including Unterschleißheim. No history rights established.
- **Evidence** — [BMW Group · careers](https://www.bmwgroup.jobs/de/en/jobs.html) · [ref 2](https://www.bmwgroup.jobs/en/jobfinder/job-description-copy.202753.html) · [ref 3](https://www.bmwgroup.jobs/content/grpw/websites/bmwgroup_com/de/general/anfahrt-autonomous-driving-campus.html) · [ref 4](https://www.arbeitsagentur.de/jobsuche/jobdetail/12462-1663927-1-S)

<a id="co-allianz-technology"></a>

### 25. Allianz Technology · careers

Underwrites suburban coverage through an AI team at Unterföhring. Look for internship or program, employer, site.

- **Where to check** — Require named job site even when local operations exist.
- **Route** — human review, no automated import. HTML. API unknown, feed unknown, export unknown.
- **Conditions** — Automated access and historical reuse are unverified. Authentication unknown. Quota unknown. Paging unknown.
- **Cost** — high effort, medium maintenance risk.
- **Next** — Recheck role ID, group entity and location. Privacy notice is not an acquisition license.
- **Evidence** — [Allianz Technology · careers](https://careers.allianz.com/de/de/job/111282) · [ref 2](https://careers.allianz.com/global/en/privacy-notice)

<a id="co-rohde-schwarz"></a>

### 26. Rohde & Schwarz · careers

Local software development internship evidence outside generic job boards. Look for internship or program, employer, site.

- **Where to check** — Require named job site even when local operations exist.
- **Route** — human review, no automated import. HTML. API unknown, feed unknown, export unknown.
- **Conditions** — Regional terms protect site materials. German careers-specific reuse unconfirmed. Authentication unknown. Quota unknown. Paging unknown.
- **Cost** — high effort, medium maintenance risk.
- **Next** — Confirm current student role and review applicable country terms. Do not republish the listing.
- **Evidence** — [Rohde & Schwarz · careers](https://www.rohde-schwarz.com/in/career/jobs/intern-emc-software-development-m-f-d_251563-1723712.html) · [ref 2](https://www.rohde-schwarz.com/uk/general-information/terms-of-website-use_101516.html) · [ref 3](https://www.rohde-schwarz.com/us/career/jobs/working-student-software-development-m-f-d-1-1_251563-1700552.html)

<a id="co-apple"></a>

### 27. Apple · careers

Student search pairs a Munich location with a technical internship category. Look for internship or program, employer, site.

- **Where to check** — Require named job site even when local operations exist.
- **Route** — native search only, no scraping or copying. HTML. API unknown, feed unknown, export unknown.
- **Conditions** — General website terms restrict automated monitoring. Confirm jobs-site scope. No storage. Authentication unknown. Quota unknown. Paging unknown.
- **Cost** — high effort, medium maintenance risk.
- **Next** — Use native search. Respect restrictions on automated monitoring and copying. Check current role dates independently.
- **Evidence** — [Apple · careers](https://jobs.apple.com/en-us/search?location=munich-MUN&team=internships-STDNT-INTRN) · [ref 2](https://www.apple.com/legal/internet-services/terms/site.html)

<a id="co-amazon"></a>

### 28. Amazon · careers

Multi-office software internship explicitly lists Munich as an option. Look for internship or program, employer, site.

- **Where to check** — Require named job site even when local operations exist.
- **Route** — human review, no automated import. HTML. API unknown, feed unknown, export unknown.
- **Conditions** — Automated access and historical reuse are unverified. Authentication unknown. Quota unknown. Paging unknown.
- **Cost** — high effort, medium maintenance risk.
- **Next** — Check team assignment and hiring dates with the employer. Treat every city as a choice until assignment.
- **Evidence** — [Amazon · careers](https://www.amazon.jobs/en/jobs/10554701/2027-software-dev-engineer-intern-germany) · [ref 2](https://www.amazon.jobs/en/jobs/10562381/program-manager-working-student-2027)

<a id="uvc"></a>

### 29. UVC Partners portfolio

VC context connects local software companies to employer-specific listings. Look for portfolio, sectors, funding stage, linked jobs.

- **Where to check** — Use location field then confirm job workplace.
- **Route** — request owner-approved export or tenant grant. HTML. API Getro network only, feed unknown, export operator account.
- **Conditions** — Private-use restrictions. No UVC export grant. Getro account scope required. Authentication public view, API bearer key. Quota board unknown, API see getro. Paging Load more UI.
- **Cost** — high effort, medium maintenance risk.
- **Next** — Use native location filters and seek UVC permission for a narrow network file. Never reuse another board's access.
- **Evidence** — [UVC Partners portfolio](https://talent.uvcpartners.com/companies) · [ref 2](https://talent.uvcpartners.com/robots.txt) · [ref 3](https://developers.getro.com/) · [ref 4](https://help.getro.com/support/solutions/articles/65000190610-how-to-export-data-from-getro) · [ref 5](https://www.uvcpartners.com/privacy-policy)

<a id="htgf"></a>

### 30. HTGF Portfolio Jobs

Portfolio jobs show both direct employer links and regional hiring signals. Look for job title, employer, location, posting age.

- **Where to check** — Exclude remote-only and other regions by role location.
- **Route** — request owner-approved export or tenant grant. HTML. API Getro network only, feed unknown, export operator account.
- **Conditions** — No board reuse grant established. API access requires own network scope. Authentication public view, API bearer key. Quota board unknown, API see getro. Paging Load more UI.
- **Cost** — high effort, medium maintenance risk.
- **Next** — Verify Munich placement, exclude remote-only roles and ask the network owner for scoped access.
- **Evidence** — [HTGF Portfolio Jobs](https://startupjobs.htgf.de/jobs) · [ref 2](https://startupjobs.htgf.de/robots.txt) · [ref 3](https://developers.getro.com/) · [ref 4](https://www.htgf.de/en/legal-notices/)
