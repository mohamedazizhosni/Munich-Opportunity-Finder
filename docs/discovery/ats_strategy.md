# Recruitment interfaces and adapter order

**Research only · 27 December 2026.** An ATS vendor supplies a protocol.
A tenant is an employer or network using it. A hosted vacancy shows a possible
connection. It does not grant authorization or guarantee a feed is enabled.
All 14 integrations remain on hold for personal automated collection and
historical storage. No applications, internal jobs, profiles or CVs belong
in this design.

## Proposed sequence after review

1. **Authorized local file** with provenance, schema version, employer and
   source IDs, permitted fields and retention deadline. Validate header and
   scope before reading records. Start with an owner-supplied sample.
2. **Identity reference** via GLEIF name or LEI plus optional Wikidata
   structured snapshot. Separate the legal identity, workplace and hiring
   entities. No inference of vacancies from registration.
3. **Vacancy preview** via Arbeitnow only if transient noncommercial access
   fits the confirmed usage. Adzuna after obtaining the correct German plan.
   Jooble follows only after Germany-specific authorization. Do not retain
   copies under a preview-only grant.
4. **Employer postings** after a tenant approves access. Start with a
   Personio XML pilot given the observed hosts. Compare one Ashby and one
   Greenhouse board, then Lever and SmartRecruiters. Prefer employer vacancy
   IDs over search-result URLs.
5. **Networks and enterprise feeds** after separate agreements. Getro for
   approved portfolio networks. Then evaluate Recruitee, Pinpoint, Teamtailor,
   softgarden and a narrowly scoped Workable export. Defer Workday, SAP
   SuccessFactors and JOIN unless an owner provides a documented read channel.

## Fourteen interface decisions

### Greenhouse Job Board API

- **Evidence** · [Greenhouse Job Board API](https://docs.greenhouse.io/job-board.html) · [ref 2](https://developers.greenhouse.io/) · [ref 3](https://job-boards.greenhouse.io/isaraerospace/jobs/4802021101)
- **Route** · Job Board list GET. Feed unknown. JSON. Authentication no auth for public GET.
- **Controls** · Paging list response. Limit unknown. Inspect posting location and offices.
- **Permission** · Public GET documented. Third-party personal aggregation and retention unknown. Confirm employer-hosted board token via its careers link. Only published GET records under approved use.
- **Observed host clues** · [Isar Aerospace](https://job-boards.greenhouse.io/isaraerospace/jobs/4802021101)

### Lever Postings

- **Evidence** · [Lever Postings](https://github.com/lever/postings-api) · [ref 2](https://jobs.lever.co/finn/f1303629-1f66-4df7-bc68-52e056aac899)
- **Route** · Postings v0. Feed unknown. JSON. Authentication public listing route.
- **Controls** · Paging skip and limit. Limit unknown. Check categories.location and multi-site options.
- **Permission** · Published company postings. Personal reuse and retention unknown. Confirm FINN tenant and hosting region independently. Request machine access and deletion rules before connecting.
- **Observed host clues** · [FINN](https://jobs.lever.co/finn/f1303629-1f66-4df7-bc68-52e056aac899)

### Ashby Job Postings

- **Evidence** · [Ashby Job Postings](https://developers.ashbyhq.com/docs/public-job-posting-api) · [ref 2](https://jobs.ashbyhq.com/the-exploration-company/f2896f11-11f5-4e70-95bf-ec991672bd66/)
- **Route** · posting-api job-board GET. Feed unknown. JSON. Authentication no key shown for public example.
- **Controls** · Paging board list. Limit unknown. Use primary and secondary locations.
- **Permission** · Public board docs cover organization display. Archive rights unknown. Confirm one board with the employer. Ignore unlisted roles, including direct-link listings.
- **Observed host clues** · [The Exploration Company](https://jobs.ashbyhq.com/the-exploration-company/f2896f11-11f5-4e70-95bf-ec991672bd66/) · [TACTILIA robotics](https://jobs.ashbyhq.com/tactiliarobotics/cc2a8ec0-17c7-4a5c-863f-6ce0001831c2) · [Clera](https://jobs.ashbyhq.com/clera/8ac1ca93-b14d-4005-b7ae-a530a328a0b7)

### Personio career feed

- **Evidence** · [Personio career feed](https://support.personio.de/hc/en-us/articles/207576365-Integrate-jobs-from-Personio-into-your-website-via-XML) · [ref 2](https://tngtech.jobs.personio.de/job/98585?language=de) · [ref 3](https://insempra-gmbh.jobs.personio.de/job/2942568)
- **Route** · unknown. Feed employer-enabled XML. XML. Authentication activation required, reader key unknown.
- **Controls** · Paging feed snapshot. Limit unknown. Normalize office and language variants.
- **Permission** · Corporate site integration documented. Third-party collection and retention unknown. Request enabled XML directly. Preserve position ID across language variants and review employer permissions separately.
- **Observed host clues** · [TNG Technology Consulting](https://tngtech.jobs.personio.de/job/98585?language=de) · [Magazino](https://magazino.jobs.personio.de/job/2920522?language=en) · [Insempra](https://insempra-gmbh.jobs.personio.de/job/2942568) · [DyeMansion](https://dyemansion-gmbh.jobs.personio.de/job/2938763?language=en) · [MOLABO](https://molabo-gmbh.jobs.personio.de/job/841125) · [TRUSTEQ](https://trusteq-gmbh.jobs.personio.de/job/2938589?display=de&language=de) · [revel8](https://revel8.jobs.personio.de/job/2493203)

### SmartRecruiters Posting API

- **Evidence** · [SmartRecruiters Posting API](https://developers.smartrecruiters.com/docs/posting-api) · [ref 2](https://developers.smartrecruiters.com/docs/endpoints) · [ref 3](https://jobs.smartrecruiters.com/BoschGroup/744000167179938)
- **Route** · Posting API. Feed unknown. JSON. Authentication key or OAuth documented, public tenant requirements unknown.
- **Controls** · Paging unknown. Limit unknown. Review posting location, not corporate profile.
- **Permission** · Restrict to approved external postings. No internal credentials or storage rights assumed. Confirm permitted public company scope. Never access internal postings.
- **Observed host clues** · [Bosch](https://jobs.smartrecruiters.com/BoschGroup/744000167179938) · [zooplus](https://jobs.smartrecruiters.com/ZooplusSE/744000152202489-data-scientist-linear-optimization-all-genders-) · [Scalable Capital](https://jobs.smartrecruiters.com/scalablegmbh/744000167934709)

### Getro

- **Evidence** · [Getro](https://developers.getro.com/) · [ref 2](https://help.getro.com/support/solutions/articles/65000190610-how-to-export-data-from-getro)
- **Route** · API v2. Feed unknown. JSON. Authentication bearer API key.
- **Controls** · Paging page and per_page up to 100 recommended. Limit 30/min, network traversal every 6 hours at most, spread calls and avoid repeats. Use per-job location after network selection.
- **Permission** · Network administrator approval required. No cross-network reuse or applicant data. UVC and HTGF need separate grants. Check permitted history for each.
- **Observed host clues** · [UVC](https://talent.uvcpartners.com/companies) and [HTGF](https://startupjobs.htgf.de/jobs) have separate network boards.

### Teamtailor

- **Evidence** · [Teamtailor](https://docs.teamtailor.com/) · [ref 2](https://support.teamtailor.com/en/articles/5963369-use-our-teamtailor-api) · [ref 3](https://support.teamtailor.com/en/articles/8890189-self-import-via-api)
- **Route** · JSON API. Feed unknown. JSON:API. Authentication API key with scope.
- **Controls** · Paging page metadata. Limit Support guide cites 50 per 10 seconds for public API self-import. Confirm job scope.. Resolve locations attached to external jobs.
- **Permission** · No authorization for personal mirroring or retention established. Require public read scope only. Confirm quota and deletion obligations.
- **Observed host clues** · No tenant attributed in this seed set.

### Tellent Recruitee

- **Evidence** · [Tellent Recruitee](https://docs.recruitee.com/reference/offers) · [ref 2](https://docs.recruitee.com/reference/authentication-1)
- **Route** · careers site offers. Feed separate XML offer feed. JSON or XML. Authentication careers site token transition.
- **Controls** · Paging unknown. Limit unknown. Check offers by site and role location.
- **Permission** · Personal reuse and retention unknown. Separate XML conditions. Plan for Careers API token deadline 10 February 2027. Recheck before use.
- **Observed host clues** · No tenant attributed in this seed set.

### softgarden

- **Evidence** · [softgarden](https://dev.softgarden.de/career-websites-api/jobs-api/jobboard-api/) · [ref 2](https://dev.softgarden.de/career-websites-api/jobs-api/jobboard-api/get-jobboard/) · [ref 3](https://softgarden.com/en/terms/)
- **Route** · Career Websites JobBoard API. Feed unknown. JSON. Authentication client or user bearer token.
- **Controls** · Paging unknown. Limit unknown. Verify channel and job location.
- **Permission** · No reuse or employer permission confirmed. Confirm appropriate board and public fields with owner.
- **Observed host clues** · No tenant attributed in this seed set.

### Workday Recruiting

- **Evidence** · [Workday Recruiting](https://developer.workday.com/rest-api-explorer/docs/recruiting/v4) · [ref 2](https://doc.workday.com/admin-guide/en-us/human-capital-management/recruiting/job-postings/ayo1575554886570.html) · [ref 3](https://ag.wd3.myworkdayjobs.com/en-US/Airbus/job/Taufkirchen--Ottobrunn/AI-Foundations-Engineer--m-f-_JR10459549) · [ref 4](https://doc.workday.com/workday-education/en-us/course-manuals/creating-and-securing-integrations/workday-integrations-overview.html)
- **Route** · Recruiting services, anonymous vacancy read unknown. Feed unknown. API or HTML. Authentication tenant approval required.
- **Controls** · Paging unknown. Limit unknown. Use named workplace on external employer page.
- **Permission** · No general harvesting or archive grant identified. Use employer export if supplied. Do not model private site calls.
- **Observed host clues** · [Airbus Defence and Space](https://ag.wd3.myworkdayjobs.com/en-US/Airbus/job/Taufkirchen--Ottobrunn/AI-Foundations-Engineer--m-f-_JR10459549)

### SAP SuccessFactors Recruiting

- **Evidence** · [SAP SuccessFactors Recruiting](https://help.sap.com/docs/successfactors-platform/sap-successfactors-api-reference-guide-odata-v2/jobrequisition?locale=ja-JP) · [ref 2](https://help.sap.com/docs/SAP_SUCCESSFACTORS_PLATFORM/d599f15995d348a1b45ba5603e2aba9b/5511f05d636f414084a22909bc35f509.html) · [ref 3](https://help.sap.com/docs/successfactors-recruiting/setting-up-and-maintaining-sap-successfactors-recruiting/job-requisition-element-field-permission?locale=en-US)
- **Route** · OData recruiting. Feed unknown. OData. Authentication tenant permission.
- **Controls** · Paging unknown. Limit unknown. Confirm location of external posting.
- **Permission** · Customer integration only in this plan. No third-party archive rights. Ask owner for public-only subset, excluding applicant fields.
- **Observed host clues** · No tenant attributed in this seed set.

### Workable

- **Evidence** · [Workable](https://help.workable.com/hc/en-us/articles/4420464031767-Utilizing-the-XML-job-feed)
- **Route** · unknown. Feed Jobs by Workable XML. XML. Authentication unknown.
- **Controls** · Paging snapshot. Limit at most once per hour for XML. Require scoped employer list before retrieval.
- **Permission** · Partner feed guidance does not establish personal retention rights. Avoid cross-tenant ingestion. Ask for narrow owner feed. No all-customer feed download.
- **Observed host clues** · No tenant attributed in this seed set.

### Pinpoint

- **Evidence** · [Pinpoint](https://help.pinpoint.support/en/articles/5878344-how-to-list-pinpoint-jobs-on-any-website)
- **Route** · postings.json documented. Feed public RSS. JSON or RSS. Authentication public routes described.
- **Controls** · Paging unknown. Limit unknown. Check workplace on underlying vacancy.
- **Permission** · Public site examples do not grant redistribution or retention. Ask owner about permitted JSON versus RSS usage.
- **Observed host clues** · No tenant attributed in this seed set.

### JOIN

- **Evidence** · [JOIN](https://join.com/en/product-updates/real-time-job-board-sync)
- **Route** · partner sync documented, public read unknown. Feed unknown. unknown. Authentication unknown.
- **Controls** · Paging unknown. Limit unknown. Filter employer page by workplace.
- **Permission** · Publisher sync is not an approved read channel. Personal use and storage unknown. Ask JOIN about an explicit outbound license before design.
- **Observed host clues** · No tenant attributed in this seed set.

## What can be shared

Share the authorized transport and parsing rules for one version of an
interface. Keep credentials, region, board ID, allowed fields, terms, quota,
language, storage duration and deletion obligations separate per tenant.
Whitelisting a vendor domain is insufficient. Verify redirects and stop on
unexpected authentication, CAPTCHA, access denial or a change in permitted use.

- Match vacancies by vendor, region, tenant and native posting ID. Different
  locale URLs can identify the same vacancy. Distinguish reposts and preserve
  separate internship intakes when permitted.
- Track duplicate routes across employer pages, UVC, HTGF and aggregators.
  A role appearing three times represents one opportunity. Prefer the
  employer's canonical application URL. Operator redirection or attribution
  obligations still apply when presenting results from a licensed provider.
- Reconcile withdrawals only after a completed authorized snapshot. Do not
  treat a page error or a truncated feed as deletion. Remove closed roles from
  active results and purge stored materials when the grant expires.
- Proposed first evaluation measures are unique verified local student roles,
  time to validate one workplace, duplicate ratio, stale results and calls
  per useful lead. No vendor was benchmarked in this milestone.
