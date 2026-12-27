# Munich Opportunity Finder · master source inventory

**B01.1 · 27 December 2026** · 218 candidate channels, including 102
employer careers channels and 14 recruitment interfaces. There are 132
employer candidates. The counts overlap and do not represent verified
internships. No automation was approved by a score.

| Research question | File |
| --- | --- |
| What should I inspect first? | [30 priority reviews](priority_sources.md) |
| What can we access and store? | [Access matrix](acquisition_matrix.md) |
| What fields and evidence exist for each source? | [JSON registry](source_registry.json) |
| What could share a future adapter? | [ATS and adapter plan](ats_strategy.md) |
| What counts as a local workplace? | [Geographic proposal](geography.md) |
| Which employers have supporting evidence? | [UTF-8 seed CSV](employer_seeds.csv) |
| How do we verify and deduplicate them? | [Employer methodology](employer_verification.md) |
| What was tested via live HTTP in B01? | [Original seven-source investigation](../source_inventory.md) |

## Start with the student’s search

For immediate discovery, use TUM's personal alerts and the official
careers pages below. For technical internships the seed CSV identifies 21
promising examples. Check exact dates and application status individually.
For local employer discovery, pursue Munich Startup and Key to Bavaria through
the operators. For identity verification, use a limited GLEIF lookup. For a
future noncommercial job preview, first review Arbeitnow and Adzuna. Historical
vacancy storage is unresolved.

| Employer channel | Municipality | Observed opportunity or program |
| --- | --- | --- |
| [BMW Group](https://www.bmwgroup.jobs/en/jobfinder/job-description-copy.202753.html) | München | Software and AI internship based at Munich site. |
| [Allianz Technology](https://careers.allianz.com/de/de/job/111282) | Unterföhring | Allianz Technology AI Factory internship names this work location. |
| [Munich Re](https://careers.munichre.com/en/job/munich/ai-engineer-operations-and-process-intern-m-f-d/3342/47393532480) | München | On-site AI engineering intern role in operations. |
| [Rohde & Schwarz](https://www.rohde-schwarz.com/in/career/jobs/intern-emc-software-development-m-f-d_251563-1723712.html) | München | EMC software development internship explicitly joins Munich team. |
| [Apple](https://jobs.apple.com/en-us/search?location=munich-MUN&team=internships-STDNT-INTRN) | München | Student search returned a generative AI research internship with Munich location. |
| [Google](https://www.google.com/about/careers/applications/jobs/results/142747733357142726-software-engineering-site-reliability-engineering-bsms-intern-2027?page=3&q=data+Intern) | München | Software engineering internship lists Munich among multiple office choices. |
| [Amazon](https://www.amazon.jobs/en/jobs/10554701/2027-software-dev-engineer-intern-germany) | München | Software development internship explicitly includes Munich and Berlin. |
| [Sixt](https://www.sixt.jobs/be/jobs/bd4fa4da-533f-46bc-a147-c5ae133e2351) | Pullach im Isartal | Applied AI engineering internship at Pullach. |
| [Bosch](https://jobs.smartrecruiters.com/BoschGroup/744000167179938) | München | Bosch Building Technologies IoT and GenAI internship in Munich. |
| [msg](https://jobs.msg.group/de/jobs/118/werkstudentpraktikant-software-engineering-banking-all-genders) | Ismaning | Banking software placement offers internship or working student track in Ismaning. |
| [TNG Technology Consulting](https://tngtech.jobs.personio.de/job/98585?language=de) | München | Robotics and AI internship lists Munich or remote. Also office in Unterföhring. |
| [Celonis](https://careers.celonis.com/join-us/open-positions/job-detail?jobId=8042925003) | München | Data and AI technology consultant intern role states Munich. |
| [The Exploration Company](https://jobs.ashbyhq.com/the-exploration-company/f2896f11-11f5-4e70-95bf-ec991672bd66/) | München | GNC internship location is Munich. Recruiting privacy address in Planegg is separate. |
| [Quantum Systems](https://career.quantum-systems.com/o/intern-machine-learning-12-months-mfd?lang=en) | Gilching | Machine learning internship listed at Gilching. |
| [Magazino](https://www.magazino.eu/en/students-at-magazino/) | München | Student program describes internship relocation to Munich. |
| [Dassault Systèmes](https://www.3ds.com/careers/jobs/intern-m-f-d-ai-development-engineer-550622) | München | AI development engineering internship based in Munich. |
| [Renesas](https://jobs.renesas.com/job/ai-model-development-intern-f-m-d-in-munich-germany-jid-783) | München | AI model development internship names Munich. |
| [Proxima Fusion](https://www.proximafusion.com/careers/open-position/intern-working-student-alpha-engineering-design-team-9fd42d90) | München | Alpha engineering placement offers internship or student work in Munich. |
| [TACTILIA robotics](https://jobs.ashbyhq.com/tactiliarobotics/cc2a8ec0-17c7-4a5c-863f-6ce0001831c2) | München | On-site R&D intern role includes software. AI simulation role corroborates team. |
| [TRUSTEQ](https://trusteq-gmbh.jobs.personio.de/job/2938589?display=de&language=de) | München | AI engineering internship or student track in Munich. |
| [Clera](https://jobs.ashbyhq.com/clera/8ac1ca93-b14d-4005-b7ae-a530a328a0b7) | München | On-site AI engineering intern role. Validate contracting entity and student eligibility. |

## How to read the registry

One row represents a distinct research channel. An employer vacancy or
program page can be its representative URL. A second posting from the same
employer does not add another careers channel. Some employers also publish
press releases. Shared hosts can serve separate tenants. The 20 employer
profiles outside careers support workplace research. Excluding those and the
14 interface records still leaves 184 discovery channels. Availability and
city coverage are not guaranteed.

The IHK München [address service](https://www.ihk-muenchen.de/service-beratung/weitere-services/firmenadressen/) closed
on 18 December 2025. Only its separate digital initiative supporter page
counts here. One shared Getro interface covers the UVC and HTGF protocol,
not their access grants. Munich Insights may overlap Dealroom. Avoid treating
syndicated roles, parent groups or investment news as separate job evidence.

**Evidence standard.** Official webpages, institutional sources, vendor
documentation and indexed employer postings were reviewed using public web
search and targeted policy reads. Indexed snippets can be incomplete or
historical. The review date is not a last-live timestamp. URLs identify the
basis for each entry, not 218 successful HTTP tests. No automated site
enumeration, credential use or extraction was performed in B01.1. The seven
B01 records retain earlier observations. A priority review examines evidence,
rights, possible routes and next actions. An evidence screen establishes a
candidate for follow-up. Neither is vendor approval. Unknown means unverified,
including absent or inconclusive evidence. Geographic screens are proposed
checks, not a guarantee of query parameters.

**Scoring.** Inputs are ordered 1–5 ratings for geographic relevance (25%),
technical role fit (25%), potential breadth (20%), integration feasibility
(15%), update frequency (10%) and low maintenance cost (5%). Multiply by
5, 5, 4, 3, 2 and 1 respectively and sum. For example, Arbeitnow 4/4/5/5/5/4
gives 89. Rank descending with original research order for ties. Ranks 29–30
share a score with three technical boards. The paired Getro review allows
a comparison of the same provider across two portfolios. P1 ≥ 70, P2 55–69,
P3 below 55. The 30 selected reviews are a subset of P1.

| Dimension | 1 | 3 | 5 |
| --- | --- | --- | --- |
| Geography | Remote or uncertain | Requires independent regional match | Local site or strongly local source |
| Role fit | General | Adjacent or mixed | Direct software or applied research fit |
| Breadth | Single clue | Several teams or cohort | Broad directory or market |
| Feasibility | Blocked or undocumented | Conditional structured path | Documented, low technical friction |
| Cadence | Static | Periodic | Active job search |
| Low maintenance | Fragile or constrained | Review needed | Stable standard |

Intermediate ratings express judgment. These scores are hypotheses, including
cadence, with no measured throughput, precision or employer count. Effort uses
feasibility and risk uses low maintenance (4–5 low, 3 medium, 1–2 high).
**Integration requires separate access approval** for the operation proposed.
An unknown storage condition blocks retention irrespective of score.

**Maintenance.** Append a stable ID and cited record to the JSON, preserve
unknowns, link the seed by ID, and recalculate scores and ranks on review.
Revisit an expired job via the corporate careers site. Recheck permissions
before use. For TUM portal addresses see plain-text evidence in the
[priority file](priority_sources.md).

## Category index

| Category | Candidates |
| --- | ---: |
| [Regional directories](#cat-1) | 1 |
| [Regional development](#cat-2) | 4 |
| [Startup databases](#cat-3) | 3 |
| [Incubators and accelerators](#cat-4) | 7 |
| [Technology parks](#cat-5) | 3 |
| [Venture portfolios](#cat-6) | 7 |
| [General job boards](#cat-7) | 7 |
| [Technical job boards](#cat-8) | 5 |
| [Startup job boards](#cat-9) | 2 |
| [Student and internship platforms](#cat-10) | 3 |
| [University careers](#cat-11) | 4 |
| [Research institutions](#cat-12) | 6 |
| [Industrial clusters](#cat-13) | 4 |
| [Professional associations](#cat-14) | 4 |
| [Open data](#cat-15) | 4 |
| [Company registers](#cat-16) | 2 |
| [Recruitment interfaces](#cat-17) | 14 |
| [Trade fairs](#cat-18) | 4 |
| [Career fairs](#cat-19) | 3 |
| [Funding news](#cat-20) | 2 |
| [Corporate press](#cat-21) | 4 |
| [Public search](#cat-22) | 2 |
| [Employer careers](#cat-23) | 102 |
| [Feeds and licensed exports](#cat-24) | 1 |
| [Employer location and company profiles](#cat-25) | 20 |
| **Total** | **218** |

## Full inventory

Gate abbreviations are defined in the [matrix](acquisition_matrix.md).
Select a source name to see representative evidence.

<a id="cat-1"></a>

### 1. Regional directories

| Source ID | Evidence | Geographic focus | Fields or signal | Score | Gate |
| --- | --- | --- | --- | ---: | --- |
| keybay | [Bayern International · Key to Bavaria](https://www.keytobavaria.de/) | Bavaria | company, address, website, sector, competence, size band | 80 | P |

<a id="cat-2"></a>

### 2. Regional development

| Source ID | Evidence | Geographic focus | Fields or signal | Score | Gate |
| --- | --- | --- | --- | ---: | --- |
| munbiz | [Munich Business · ICT](https://www.munich-business.eu/en/business-location/industries/information-communications-ict.html) | Munich | ICT sector, company examples, location context | 72 | M |
| utum | [UnternehmerTUM](https://www.unternehmertum.de/en/) | Munich region | programs, partner companies, news | 69 | M |
| invest | [Invest in Bavaria](https://www.invest-in-bavaria.com/en/industries/range-of-sectors/communications-technology) | Bavaria | ICT clusters, examples and investment reports | 66 | M |
| county | [Landkreis München economic development](https://www.landkreis-muenchen.de/themen/wirtschaft-wissenschaft/) | Landkreis München | district business and research initiatives | 64 | M |

<a id="cat-3"></a>

### 3. Startup databases

| Source ID | Evidence | Geographic focus | Fields or signal | Score | Gate |
| --- | --- | --- | --- | ---: | --- |
| startup | [Munich Startup](https://www.munich-startup.de/en/startups-and-ecosystem) | Munich region | startup, description, industry, stage, team size | 85 | P |
| deal | [Dealroom](https://dealroom.co/) | Global | companies, funding, sectors, locations | 82 | L |
| yc | [Y Combinator](https://www.ycombinator.com/companies) | Global | companies, locations, open roles | 73 | B |

<a id="cat-4"></a>

### 4. Incubators and accelerators

| Source ID | Evidence | Geographic focus | Fields or signal | Score | Gate |
| --- | --- | --- | --- | ---: | --- |
| vlabs | [TUM Venture Labs](https://www.tum-venture-labs.de/labs/) | Munich and other sites | research teams, products, sectors | 81 | M |
| werk | [WERK1](https://www.werk1.com/community/startups-and-alumni/) | Munich | digital startups, residents and alumni | 81 | P |
| accel | [UnternehmerTUM Accelerator](https://accelerator.unternehmertum.de/portfolio/) | Munich program, international teams | portfolio, sector, program cohort | 76 | P |
| incub | [UnternehmerTUM Incubator](https://incubator.unternehmertum.de/portfolio/) | Munich ecosystem | startup portfolio, descriptions | 72 | P |
| iec | [LMU Innovation and Entrepreneurship Center](https://www.iec.lmu.de/en/our-center/startup-teams/) | Munich ecosystem | startup teams, projects, technology focus | 72 | M |
| sce | [Strascheg Center for Entrepreneurship](https://www.sce.de/start-ups.html) | Munich ecosystem | supported ventures and alumni | 72 | M |
| baystartup | [BayStartUP](https://www.baystartup.de/baystartup) | Bavaria | founder network, competition cohorts, financing | 71 | M |

<a id="cat-5"></a>

### 5. Technology parks

| Source ID | Evidence | Geographic focus | Fields or signal | Score | Gate |
| --- | --- | --- | --- | ---: | --- |
| gate | [gate Garching](https://en.gategarching.com/startups-at-the-gate/) | Garching bei München | resident startups, field, description | 77 | P |
| mtz | [Münchner Technologiezentrum](https://mtz.de/das-mtz/der-technologiecampus/) | Munich | technology campus, resident examples | 70 | M |
| izb | [IZB](https://www.izb-online.de/en/hotspot-for-life-sciences/start-ups-at-izb/) | Martinsried and Weihenstephan | biotech companies, research focus | 67 | P |

<a id="cat-6"></a>

### 6. Venture portfolios

| Source ID | Evidence | Geographic focus | Fields or signal | Score | Gate |
| --- | --- | --- | --- | ---: | --- |
| uvc | [UVC Partners portfolio](https://talent.uvcpartners.com/companies) | Europe including Munich | portfolio, sectors, funding stage, linked jobs | 78 | P |
| bkap | [Bayern Kapital](https://bayernkapital.de/en/portfolio) | Bavaria | high-tech portfolio, funding news | 76 | P |
| hv | [HV Capital](https://hvcapital.com/portfolio) | Europe | portfolio company, business description | 71 | M |
| early | [Earlybird](https://earlybird.com/companies) | Europe | portfolio companies and sectors | 71 | M |
| fortytwo | [42CAP](https://42cap.com/portfolio) | Europe | company and product portfolio | 71 | M |
| vsq | [Vsquared Ventures](https://vsquared.vc/portfolio) | Europe | deep-tech portfolio and vertical | 71 | M |
| picus | [Picus Capital](https://www.picuscap.com/portfolio) | Global | portfolio, sector, company | 66 | M |

<a id="cat-7"></a>

### 7. General job boards

| Source ID | Evidence | Geographic focus | Fields or signal | Score | Gate |
| --- | --- | --- | --- | ---: | --- |
| ar | [Arbeitnow](https://www.arbeitnow.com/blog/job-board-api) | Germany and Europe | company_name, title, location, remote, tags, URL | 89 | R |
| adzuna | [Adzuna API](https://developer.adzuna.com/docs/search) | Germany and other markets | job ID, company, location, title, redirect link | 86 | K |
| linkedin | [LinkedIn Jobs](https://www.linkedin.com/jobs/) | Global | company, title, location | 79 | B |
| jooble | [Jooble REST API](https://help.jooble.org/en/support/solutions/articles/60001448238-rest-api-documentation) | country-specific including Germany | title, company, link, location, snippet | 76 | K |
| step | [StepStone Germany](https://www.stepstone.de/jobs/praktikum-software-engineering/in-m%C3%BCnchen) | Germany | title, employer, work location | 75 | M |
| indeed | [Indeed Germany](https://de.indeed.com/) | Germany | employer, title, city | 74 | B |
| glass | [Glassdoor](https://www.glassdoor.com/) | Global | employer, job, city | 63 | B |

<a id="cat-8"></a>

### 8. Technical job boards

| Source ID | Evidence | Geographic focus | Fields or signal | Score | Gate |
| --- | --- | --- | --- | ---: | --- |
| gtech | [GermanTechJobs](https://germantechjobs.de/) | Germany | stack, employer, title, city | 78 | M |
| getit | [get in IT](https://www.get-in-it.de/) | Germany | IT entry roles, employer, city | 78 | M |
| jobvec | [jobvector](https://www.jobvector.de/jobs/softwareentwickler/m%C3%BCnchen/) | Germany | technical roles, employer, location | 78 | M |
| remote | [Remotive](https://remotive.com/remote-jobs/api) | remote worldwide | jobs, region, title, employer | 67 | M |
| instaffo | [Instaffo](https://www.instaffo.com/) | Germany | role, company, job description | 60 | M |

<a id="cat-9"></a>

### 9. Startup job boards

| Source ID | Evidence | Geographic focus | Fields or signal | Score | Gate |
| --- | --- | --- | --- | ---: | --- |
| htgf | [HTGF Portfolio Jobs](https://startupjobs.htgf.de/jobs) | multi-region | job title, employer, location, posting age | 78 | P |
| well | [Wellfound](https://wellfound.com/location/munich) | Global | startup, job, location | 71 | M |

<a id="cat-10"></a>

### 10. Student and internship platforms

| Source ID | Evidence | Geographic focus | Fields or signal | Score | Gate |
| --- | --- | --- | --- | ---: | --- |
| jv | [Praktikum.info](https://www.praktikum.info/) | Germany | placement, discipline, city | 70 | M |
| ww | [Workwise](https://www.workwise.io/) | Germany | job type, company, IT roles | 70 | M |
| student | [StudentJob Germany](https://www.studentjob.de/) | Germany | student role, location, employer | 66 | M |

<a id="cat-11"></a>

### 11. University careers

| Source ID | Evidence | Geographic focus | Fields or signal | Score | Gate |
| --- | --- | --- | --- | ---: | --- |
| tum | TUM Job Portal | Munich and beyond | employer, role, city, job type, language | 84 | A |
| tuj | [TUM institutional positions](https://jobs.tum.de/) | TUM sites | role, unit, skills | 77 | M |
| lmu | [LMU Career Service](https://www.lmu.de/de/workspace-fuer-studierende/career-service/jobboerse/index.html) | Munich and international | internship, employer, student work | 75 | M |
| hm | [Hochschule München Hochschuljobbörse](https://jobs.hm.edu/) | Munich and wider network | internships, theses, working student jobs | 75 | M |

<a id="cat-12"></a>

### 12. Research institutions

| Source ID | Evidence | Geographic focus | Fields or signal | Score | Gate |
| --- | --- | --- | --- | ---: | --- |
| fraun | [Fraunhofer](https://jobs.fraunhofer.de/) | Germany incl. Garching and Munich | institute, title, workplace, student track | 83 | M |
| dlr | [DLR](https://www.dlr.de/en/careers/jobs) | Germany incl. Oberpfaffenhofen | student openings, workplace, research area | 83 | M |
| mpg | [Max Planck Society](https://www.mpg.de/jobboard) | Germany incl. Garching | institute, discipline, openings | 81 | M |
| helm | [Helmholtz Munich](https://www.helmholtz-munich.de/en/career/jobs) | Neuherberg and other sites | position, research area, career level, location | 79 | M |
| fortiss | [fortiss](https://recruitment.fortiss.org/eng) | Munich | software and AI research positions | 79 | M |
| applied | [appliedAI](https://www.appliedai.de/en/company/career/) | Munich and Heilbronn | AI team, engineering and architecture roles, locations | 79 | M |

<a id="cat-13"></a>

### 13. Industrial clusters

| Source ID | Evidence | Geographic focus | Fields or signal | Score | Gate |
| --- | --- | --- | --- | ---: | --- |
| quantum | [Munich Quantum Valley](https://www.munich-quantum-valley.de/service/jobs) | Bavaria | partner opportunities, research jobs | 77 | M |
| innov | [Bayern Innovativ AI Network](https://www.bayern-innovativ.de/de/seite/ai-network/) | Bavaria | network partners and AI initiatives | 71 | M |
| bavairia | [bavAIRia](https://www.bavairia.net/ueber-uns/mitglieder/) | Bavaria | aerospace member organizations | 67 | M |
| biom | [BioM](https://www.bio-m.org/en/our-cluster/company-database/our-companies) | Bavaria | biotech profiles and job board | 66 | M |

<a id="cat-14"></a>

### 14. Professional associations

| Source ID | Evidence | Geographic focus | Fields or signal | Score | Gate |
| --- | --- | --- | --- | ---: | --- |
| bitkom | [Bitkom](https://www.bitkom.org/Bitkom/Mitgliedschaft/Mitgliederliste) | Germany | members, company names | 70 | M |
| ki | [KI Bundesverband](https://ki-verband.de/ki-landschaft/) | Germany | AI network and member landscape | 70 | M |
| ihk | [IHK München · digital initiative supporters](https://www.ihk-muenchen.de/initiativen/pack-mas-digital/unterstuetzer/) | Upper Bavaria | supporting firms, digital expertise | 65 | M |
| vdma | [VDMA Power Systems manufacturer directory](https://www.vdma.org/documents/34570/15233942/VDMA_PS_Herstellerverzeichnis_2024__September2024.pdf/46ba32df-32d6-3ad1-a709-d736006ccf6d?t=1725450489463#page=2) | Germany | equipment manufacturers and product areas | 54 | M |

<a id="cat-15"></a>

### 15. Open data

| Source ID | Evidence | Geographic focus | Fields or signal | Score | Gate |
| --- | --- | --- | --- | ---: | --- |
| gleif | [GLEIF LEI reference data](https://www.gleif.org/en/lei-data/gleif-api/) | Global | LEI, legal name, headquarters, entity status | 83 | O |
| wiki | [Wikidata](https://www.wikidata.org/wiki/Wikidata%3AData_access/en) | Global | entity ID, labels, location statements, official URLs | 80 | O |
| osm | [OpenStreetMap via Geofabrik](https://download.geofabrik.de/europe/germany/bayern/oberbayern/) | Oberbayern | office tags, coordinates, names where mapped | 77 | D |
| opendata | [Munich Open Data Portal](https://opendata.muenchen.de/) | Munich city | catalog, spatial reference resources | 64 | D |

<a id="cat-16"></a>

### 16. Company registers

| Source ID | Evidence | Geographic focus | Fields or signal | Score | Gate |
| --- | --- | --- | --- | ---: | --- |
| trade | [German Commercial Register](https://www.handelsregister.de/rp_web/welcome.xhtml) | Germany | registered name, court, registry number | 61 | M |
| ureg | [Unternehmensregister](https://www.unternehmensregister.de/) | Germany | entity identity and filings | 60 | M |

<a id="cat-17"></a>

### 17. Recruitment interfaces

| Source ID | Evidence | Geographic focus | Fields or signal | Score | Gate |
| --- | --- | --- | --- | ---: | --- |
| greenhouse | [Greenhouse Job Board API](https://docs.greenhouse.io/job-board.html) | per employer | post ID, title, location, updated time, URL | 79 | T |
| lever | [Lever Postings](https://github.com/lever/postings-api) | per employer | posting ID, text, categories, hosted URL | 79 | T |
| ashby | [Ashby Job Postings](https://developers.ashbyhq.com/docs/public-job-posting-api) | per employer | title, job URL, location, isListed | 79 | T |
| personio | [Personio career feed](https://support.personio.de/hc/en-us/articles/207576365-Integrate-jobs-from-Personio-into-your-website-via-XML) | per employer | position ID, title, office, department | 79 | T |
| smart | [SmartRecruiters Posting API](https://developers.smartrecruiters.com/docs/posting-api) | per employer | public posting, title, location, ID | 76 | T |
| getro | [Getro](https://developers.getro.com/) | per portfolio | companies, jobs, network IDs | 76 | T |
| team | [Teamtailor](https://docs.teamtailor.com/) | per employer | jobs, locations, public career fields | 71 | T |
| recruitee | [Tellent Recruitee](https://docs.recruitee.com/reference/offers) | per employer | published offers, description, location | 71 | T |
| softgarden | [softgarden](https://dev.softgarden.de/career-websites-api/jobs-api/jobboard-api/) | per employer | board channel and job board metadata | 71 | T |
| workday | [Workday Recruiting](https://developer.workday.com/rest-api-explorer/docs/recruiting/v4) | per employer | tenant-managed postings and career sites | 69 | T |
| success | [SAP SuccessFactors Recruiting](https://help.sap.com/docs/successfactors-platform/sap-successfactors-api-reference-guide-odata-v2/jobrequisition?locale=ja-JP) | per employer | requisition and posting metadata | 69 | T |
| workable | [Workable](https://help.workable.com/hc/en-us/articles/4420464031767-Utilizing-the-XML-job-feed) | cross-tenant or employer | published jobs, employer, title, location | 67 | T |
| pinpoint | [Pinpoint](https://help.pinpoint.support/en/articles/5878344-how-to-list-pinpoint-jobs-on-any-website) | per employer | published jobs and links | 67 | T |
| join | [JOIN](https://join.com/en/product-updates/real-time-job-board-sync) | partner distribution | job syndication to boards | 64 | T |

<a id="cat-18"></a>

### 18. Trade fairs

| Source ID | Evidence | Geographic focus | Fields or signal | Score | Gate |
| --- | --- | --- | --- | ---: | --- |
| auto | [automatica](https://automatica-munich.com/en/trade-fair/exhibitor-directory/) | Munich event | robotics exhibitors and products | 73 | M |
| elec | [electronica](https://exhibitors.electronica.de/exhibitor-portal/2026/) | Munich event | electronics companies and products | 68 | M |
| bits | [Bits & Pretzels](https://www.bitsandpretzels.com/startups) | Munich event | startup exhibitors, pitch participation | 64 | M |
| laser | [LASER World of PHOTONICS](https://world-of-photonics.com/en/trade-fair/exhibitor-directory/) | Munich event | photonics exhibitors and products | 64 | M |

<a id="cat-19"></a>

### 19. Career fairs

| Source ID | Evidence | Geographic focus | Fields or signal | Score | Gate |
| --- | --- | --- | --- | ---: | --- |
| ikom | [IKOM TUM](https://ikom-tum.de/ikom) | Garching and TUM campuses | exhibitors, event, recruiting presence | 79 | M |
| hoko | [HOKO Hochschulkontaktmesse](https://hochschulkontaktmesse.com/) | Munich | career fair, exhibitor leads | 74 | M |
| jobfair | [jobmesse münchen](https://jobmessen.de/de/aussteller/muenchen) | Munich event | recruiters, exhibitor organizations | 70 | M |

<a id="cat-20"></a>

### 20. Funding news

| Source ID | Evidence | Geographic focus | Fields or signal | Score | Gate |
| --- | --- | --- | --- | ---: | --- |
| newseu | [EU-Startups](https://www.eu-startups.com/) | Europe | funding round, firm, announcement date | 65 | M |
| newsde | [deutsche-startups.de](https://www.deutsche-startups.de/) | Germany | investment activity, startup names | 59 | M |

<a id="cat-21"></a>

### 21. Corporate press

| Source ID | Evidence | Geographic focus | Fields or signal | Score | Gate |
| --- | --- | --- | --- | ---: | --- |
| sipress | [Siemens Press](https://press.siemens.com/) | Global, Garching | research campus, opening announcement | 72 | M |
| bmwpress | [BMW Group PressClub](https://www.press.bmwgroup.com/) | Global, Munich campus | campus and investment announcements | 67 | M |
| co-franka-robotics | [Franka Robotics · newsroom](https://franka.de/news/franka-robotics-expands-with-new-munich-office) | München | firm, announcement, site reference | 63 | M |
| co-ororatech | [OroraTech · newsroom](https://ororatech.com/resources/news-blog/ororatech-raises-25-million-in-series-b-funding-round-for-predictive-ai-global-expansion) | München | firm, announcement, site reference | 43 | M |

<a id="cat-22"></a>

### 22. Public search

| Source ID | Evidence | Geographic focus | Fields or signal | Score | Gate |
| --- | --- | --- | --- | ---: | --- |
| ba | [Bundesagentur für Arbeit Jobsuche](https://www.arbeitsagentur.de/jobsuche/) | Germany | title, employer, location, internship | 81 | M |
| brave | [Brave Search API](https://brave.com/search/api/) | Global | URLs, titles, snippets | 74 | K |

<a id="cat-23"></a>

### 23. Employer careers

| Source ID | Evidence | Geographic focus | Fields or signal | Score | Gate |
| --- | --- | --- | --- | ---: | --- |
| co-bmw-group | [BMW Group · careers](https://www.bmwgroup.jobs/de/en/jobs.html) | Munich region | internship or program, employer, site | 79 | M |
| co-allianz-technology | [Allianz Technology · careers](https://careers.allianz.com/de/de/job/111282) | Unterföhring | internship or program, employer, site | 79 | M |
| co-rohde-schwarz | [Rohde & Schwarz · careers](https://www.rohde-schwarz.com/in/career/jobs/intern-emc-software-development-m-f-d_251563-1723712.html) | München | internship or program, employer, site | 79 | M |
| co-apple | [Apple · careers](https://jobs.apple.com/en-us/search?location=munich-MUN&team=internships-STDNT-INTRN) | München | internship or program, employer, site | 79 | B |
| co-amazon | [Amazon · careers](https://www.amazon.jobs/en/jobs/10554701/2027-software-dev-engineer-intern-germany) | München | internship or program, employer, site | 79 | M |
| co-munich-re | [Munich Re · careers](https://careers.munichre.com/en/job/munich/ai-engineer-operations-and-process-intern-m-f-d/3342/47393532480) | München | internship or program, employer, site | 75 | M |
| co-google | [Google · careers](https://www.google.com/about/careers/applications/jobs/results/142747733357142726-software-engineering-site-reliability-engineering-bsms-intern-2027?page=3&q=data+Intern) | München | internship or program, employer, site | 75 | M |
| co-sixt | [Sixt · careers](https://www.sixt.jobs/be/jobs/bd4fa4da-533f-46bc-a147-c5ae133e2351) | Pullach im Isartal | internship or program, employer, site | 75 | M |
| co-bosch | [Bosch · careers](https://jobs.smartrecruiters.com/BoschGroup/744000167179938) | München | internship or program, employer, site | 75 | M |
| co-msg | [msg · careers](https://jobs.msg.group/de/jobs/118/werkstudentpraktikant-software-engineering-banking-all-genders) | Ismaning | internship or program, employer, site | 75 | M |
| co-tng-technology-consulting | [TNG Technology Consulting · careers](https://tngtech.jobs.personio.de/job/98585?language=de) | München | internship or program, employer, site | 75 | M |
| co-celonis | [Celonis · careers](https://careers.celonis.com/join-us/open-positions/job-detail?jobId=8042925003) | München | internship or program, employer, site | 75 | M |
| co-the-exploration-company | [The Exploration Company · careers](https://jobs.ashbyhq.com/the-exploration-company/f2896f11-11f5-4e70-95bf-ec991672bd66/) | München | internship or program, employer, site | 75 | M |
| co-quantum-systems | [Quantum Systems · careers](https://career.quantum-systems.com/o/intern-machine-learning-12-months-mfd?lang=en) | Gilching | internship or program, employer, site | 75 | M |
| co-magazino | [Magazino · careers](https://www.magazino.eu/en/students-at-magazino/) | München | internship or program, employer, site | 75 | M |
| co-dassault-systemes | [Dassault Systèmes · careers](https://www.3ds.com/careers/jobs/intern-m-f-d-ai-development-engineer-550622) | München | internship or program, employer, site | 75 | M |
| co-renesas | [Renesas · careers](https://jobs.renesas.com/job/ai-model-development-intern-f-m-d-in-munich-germany-jid-783) | München | internship or program, employer, site | 75 | M |
| co-proxima-fusion | [Proxima Fusion · careers](https://www.proximafusion.com/careers/open-position/intern-working-student-alpha-engineering-design-team-9fd42d90) | München | internship or program, employer, site | 75 | M |
| co-tactilia-robotics | [TACTILIA robotics · careers](https://jobs.ashbyhq.com/tactiliarobotics/cc2a8ec0-17c7-4a5c-863f-6ce0001831c2) | München | internship or program, employer, site | 75 | M |
| co-trusteq | [TRUSTEQ · careers](https://trusteq-gmbh.jobs.personio.de/job/2938589?display=de&language=de) | München | internship or program, employer, site | 75 | M |
| co-clera | [Clera · careers](https://jobs.ashbyhq.com/clera/8ac1ca93-b14d-4005-b7ae-a530a328a0b7) | München | internship or program, employer, site | 75 | M |
| co-man-truck-bus | [MAN Truck & Bus · careers](https://jobs.man.eu/job/M%C3%83%C2%BCnchen-Werkstudent-Softwaretest-im-Bereich-Cab-Chassis-%28wmd%29-80995/7077-de_DE/) | München | role, workplace, employer | 68 | M |
| co-hensoldt | [HENSOLDT · careers](https://jobs.hensoldt.net/job/Taufkirchen-Software-Entwickler-mit-Schwerpunkt-Cyber-Security-%28mwd%29-82024/1348270755) | Taufkirchen | role, workplace, employer | 68 | M |
| co-huawei | [Huawei · careers](https://career.huawei.com/reccampportal/euportal/portal/social-recruitment-detail.html?dataSource=1&jobId=9419) | München | role, workplace, employer | 68 | M |
| co-sap | [SAP · careers](https://jobs.sap.com/job/Garching-bei-M%C3%BCnchen-%28Munich%29-Working-Student-%28fmd%29-AI-Software-Engineer-85748/1437976633/) | Garching bei München | role, workplace, employer | 68 | M |
| co-brainlab | [Brainlab · careers](https://www.brainlab.com/career/jobs/working-student-software-quality-assurance-munich-by-de-744000164575992/) | München | role, workplace, employer | 68 | M |
| co-accenture | [Accenture · careers](https://www.accenture.com/de-de/careers/jobdetails?id=R00383004_de) | München | role, workplace, employer | 68 | M |
| co-deloitte | [Deloitte · careers](https://job.deloitte.com/ai-jobs) | München | role, workplace, employer | 68 | M |
| co-sopra-steria-group | [Sopra Steria group · careers](https://careers.soprasteria.de/job/electrical-and-functional-ait-engineer-d-f-m-26155-in-ottobrunn-germany-jid-9568) | München | role, workplace, employer | 68 | M |
| co-personio | [Personio · careers](https://www.personio.com/careers/5a4d9bca-8c1c-4fd1-98fd-658bf1d16105/) | München | role, workplace, employer | 68 | M |
| co-holidu | [Holidu · careers](https://www.holidu.com/careers/list?location=Munich%2C+Germany) | München | role, workplace, employer | 68 | M |
| co-tacto | [Tacto · careers](https://www.tacto.ai/en/career) | München | role, workplace, employer | 68 | M |
| co-helsing | [Helsing · careers](https://helsing.ai/de/jobs/4737931101?gh_jid=4737931101) | München | role, workplace, employer | 68 | M |
| co-isar-aerospace | [Isar Aerospace · careers](https://isaraerospace.com/career) | Parsdorf | role, workplace, employer | 68 | M |
| co-arx-robotics | [ARX Robotics · careers](https://www.arx-robotics.com/careers) | München | role, workplace, employer | 68 | M |
| co-konux | [KONUX · careers](https://konux.com/careers-page/) | München | role, workplace, employer | 68 | M |
| co-navvis | [NavVis · careers](https://www.navvis.com/company/careers) | München | role, workplace, employer | 68 | M |
| co-applied-intuition | [Applied Intuition · careers](https://www.appliedintuition.com/careers) | München | role, workplace, employer | 68 | M |
| co-tuv-sud | [TÜV SÜD · careers](https://www.tuvsud.com/en-gb/careers/fields-of-expertise/digital-it-it-security-safety/join-digital) | München | role, workplace, employer | 68 | M |
| co-servicenow | [ServiceNow · careers](https://careers.servicenow.com/jobs/?country=Germany&location=Frankfurt&location=Munich&origin=global&region=&search=) | München | role, workplace, employer | 68 | M |
| co-autodesk | [Autodesk · careers](https://jobs.autodesk.com/careers/apply?pid=1443154941869) | München | role, workplace, employer | 68 | M |
| co-suss-microtec | [SUSS MicroTec · careers](https://career.suss.com/de/p/azubi/jobs/831/werkstudent-softwareentwicklung-mfd) | Garching bei München | role, workplace, employer | 68 | M |
| co-twaice | [TWAICE · careers](https://www.twaice.com/careers) | München | role, workplace, employer | 68 | M |
| co-marvel-fusion | [Marvel Fusion · careers](https://www.marvelfusion.com/careers) | München | role, workplace, employer | 68 | M |
| co-insempra | [Insempra · careers](https://insempra-gmbh.jobs.personio.de/job/2942568) | Planegg | role, workplace, employer | 68 | M |
| co-dyemansion | [DyeMansion · careers](https://dyemansion-gmbh.jobs.personio.de/job/2938763?language=en) | Planegg | role, workplace, employer | 68 | M |
| co-revel8 | [revel8 · careers](https://revel8.jobs.personio.de/job/2493203) | München | role, workplace, employer | 68 | M |
| co-infineon | [Infineon · careers](https://www.infineon.com/careers/students-graduates/dual-study-programs) | Neubiberg | organization and career context | 63 | M |
| co-mtu-aero-engines | [MTU Aero Engines · careers](https://www.mtu.de/careers/students/internship/) | München | organization and career context | 63 | M |
| co-airbus-defence-and-space | [Airbus Defence and Space · careers](https://www.airbus.com/de/careers/students-and-graduates/apprentices/apprenticeships-in-germany) | Ottobrunn | organization and career context | 63 | M |
| co-microsoft | [Microsoft · careers](https://careers.microsoft.com/v2/global/en/locations/munich.html) | München | organization and career context | 63 | M |
| co-texas-instruments | [Texas Instruments · careers](https://careers.ti.com/de/sites/CX/job/25008344) | Freising | internship or program, employer, site | 63 | M |
| co-amadeus | [Amadeus · careers](https://amadeus.com/en/careers/locations/erding) | Erding | organization and career context | 63 | M |
| co-vodafone | [Vodafone · careers](https://opportunities.vodafone.com/job/Praktikant-%28mwd%29-im-Bereich-Entertainment-%26-Video-on-Demand-in-M%C3%BCnchenUnterf%C3%B6hring-%282022%29/749860401/) | Unterföhring | internship or program, employer, site | 63 | M |
| co-prosiebensat-1 | [ProSiebenSat.1 · careers](https://karriere.prosiebensat1.com/prosiebensat1-tech-services) | Unterföhring | organization and career context | 63 | M |
| co-sky-deutschland | [Sky Deutschland · careers](https://karriere.sky.de/de/de/locations) | Unterföhring | organization and career context | 63 | M |
| co-hubert-burda-media | [Hubert Burda Media · careers](https://www.burda.com/en/careers/jobs-applications/working-at-burda/burda-in-munich) | München | organization and career context | 63 | M |
| co-zeiss | [ZEISS · careers](https://www.zeiss.com/career/en/locations/germany.html) | München | organization and career context | 63 | M |
| co-lufthansa | [Lufthansa · careers](https://apply.lufthansagroup.careers/index.php?ac=jobad&id=136476&language=2) | München | internship or program, employer, site | 63 | M |
| co-knorr-bremse | [Knorr-Bremse · careers](https://careers.knorr-bremse.com/job/M%C3%BCnchen-Mandatory-Internship-Global-HR-Team-%28mfd%29-80809/1457013233) | München | internship or program, employer, site | 63 | M |
| co-bertrandt | [Bertrandt · careers](https://www.bertrandt.com/en/career/career-opportunities/students/internships) | München | organization and career context | 63 | M |
| co-edag | [EDAG · careers](https://careers.edag.com/job/M%C3%BCnchen-Werkstudent-Entwicklung-Leichtbau-%28mwd%29-BY-81371/1226032501/) | München | organization and career context | 63 | M |
| co-fev-consulting | [FEV Consulting · careers](https://career.fev.com/en/p/en/jobs/67854/intern-in-consulting-mfd) | München | internship or program, employer, site | 63 | M |
| co-capgemini | [Capgemini · careers](https://www.capgemini.com/careers/meet-our-people/karoline-g/) | München | organization and career context | 63 | M |
| co-pwc | [PwC · careers](https://www.pwc.de/en/offices/munich.html) | München | organization and career context | 63 | M |
| co-maibornwolff | [MaibornWolff · careers](https://karriere.maibornwolff.de/en/locations/munich-th13/) | München | organization and career context | 63 | M |
| co-inovex | [inovex · careers](https://www.inovex.de/en/offices/munich/) | München | organization and career context | 63 | M |
| co-capmo | [Capmo · careers](https://www.capmo.com/jobs) | München | organization and career context | 63 | M |
| co-flix | [Flix · careers](https://flix.careers/locations/munich/) | München | organization and career context | 63 | M |
| co-westwing | [Westwing · careers](https://www.westwing.com/careers/position/?job=2932501) | München | internship or program, employer, site | 63 | M |
| co-scalable-capital | [Scalable Capital · careers](https://jobs.smartrecruiters.com/scalablegmbh/744000167934709) | München | employer, internship, local team evidence | 63 | M |
| co-finn | [FINN · careers](https://jobs.lever.co/finn/f1303629-1f66-4df7-bc68-52e056aac899) | München | employer, internship, local team evidence | 63 | M |
| co-egym | [EGYM · careers](https://uk.egym.com/en-gb/careers/software-engineering) | München | organization and career context | 63 | M |
| co-freeletics | [Freeletics · careers](https://www.freeletics.com/en/corporate/) | München | organization and career context | 63 | M |
| co-neura-robotics | [NEURA Robotics · careers](https://jobs.neura-robotics.com/offer/data-operator-intern-teleopshuman/86f02cac-fdc3-49a3-9859-ca7f98a7bb63) | Freising | internship or program, employer, site | 63 | M |
| co-agile-robots | [Agile Robots · careers](https://www.agile-robots.com/en/career/) | München | organization and career context | 63 | M |
| co-mvtec | [MVTec · careers](https://www.mvtec.com/career) | München | organization and career context | 63 | M |
| co-giesecke-devrient | [Giesecke+Devrient · careers](https://www.gi-de.com/en/careers/jobs/jobs-detail-view/28133-en-US) | München | internship or program, employer, site | 63 | M |
| co-deutsche-bank | [Deutsche Bank · careers](https://careers.db.com/explore-the-bank/business-overview/private-bank?language_id=1) | München | organization and career context | 63 | M |
| co-harman | [HARMAN · careers](https://jobs.harman.com/careerstories/harman-car-lab) | Garching bei München | organization and career context | 63 | M |
| co-euro-log | [EURO-LOG · careers](https://eurolog.de/unternehmen/karriere/) | Hallbergmoos | organization and career context | 63 | M |
| co-ingram-micro-germany | [Ingram Micro Germany · careers](https://de-corp.ingrammicro.com/careers/uber-uns) | Aschheim | organization and career context | 63 | M |
| co-molabo | [MOLABO · careers](https://molabo-gmbh.jobs.personio.de/job/841125) | Ottobrunn | internship or program, employer, site | 63 | M |
| co-traton | [TRATON · careers](https://traton.com/en/career/students.html) | München | internship or program, employer, site | 63 | M |
| co-cisco | [Cisco · careers](https://careers.cisco.com/global/en/search-results?category=Internships&from=1360&s=1) | Garching bei München | organization and career context | 43 | M |
| co-flughafen-munchen | [Flughafen München · careers](https://www.munich-airport.de/studierende-94672) | Munich Airport | organization and career context | 43 | M |
| co-webasto | [Webasto · careers](https://www.webasto.com/de-de/karriere/schueler-innen/praktikum-schueler-innen.html) | Gauting | organization and career context | 43 | M |
| co-autoscout24 | [AutoScout24 · careers](https://www.autoscout24.com/company/technology/) | München | organization and career context | 43 | M |
| co-scout24 | [Scout24 · careers](https://www.scout24.com/en/career/jobs/engineering/senior-project-manager-economist-m-w-d-8138604) | München | organization and career context | 43 | M |
| co-zooplus | [zooplus · careers](https://jobs.smartrecruiters.com/ZooplusSE/744000152202489-data-scientist-linear-optimization-all-genders-) | München | organization and career context | 43 | M |
| co-munich-electrification | [Munich Electrification · careers](https://www.munichelectrification.com/career) | München | organization and career context | 43 | M |
| co-rheinmetall | [Rheinmetall · careers](https://www.rheinmetall.com/en/career/inside-rheinmetall-careers/people-projects/digital-systems) | München | organization and career context | 43 | M |
| co-allplan | [Allplan · careers](https://www.allplan.com/jobs-careers) | München | organization and career context | 43 | M |
| co-unicredit-hypovereinsbank | [UniCredit / HypoVereinsbank · careers](https://www.hypovereinsbank.de/hvb/ueber-uns/jobs-career-en/university-students-graduates) | München | organization and career context | 43 | M |
| co-telekom | [Telekom · careers](https://careers.telekom.com/en/jobs/career-orientation-internship-computer-science-expert-data-and-process-analysis-m-f-d-321490) | München | organization and career context | 43 | M |
| co-atoss | [Atoss · careers](https://www.atoss.com/en/company/career/jobs/5025208101-technical-documentation-engineer-ai-f-m-d?gh_jid=5025208101) | München | organization and career context | 43 | M |
| co-salesforce | [Salesforce · careers](https://www.salesforce.com/company/careers/?bc=OTH&r=EMEA) | München | organization and career context | 43 | M |
| co-palo-alto-networks | [Palo Alto Networks · careers](https://jobs.paloaltonetworks.com/EN/search-jobs) | München | organization and career context | 43 | M |
| co-lauterbach | [Lauterbach · careers](https://career.lauterbach.com/jobs/13881717/Software-Entwicklungs-Ingenieur-m-w-d-/) | Höhenkirchen-Siegertsbrunn | organization and career context | 43 | M |
| co-dspace | [dSPACE · careers](https://www.dspace.com/en/inc/home/career/jobfinder/stellen.cfm) | München | organization and career context | 43 | M |
| co-blickfeld | [Blickfeld · careers](https://www.blickfeld.com/careers) | München | organization and career context | 43 | M |
| co-iqm | [IQM · careers](https://iqm.tech/careers/join-us/) | München | organization and career context | 43 | M |

<a id="cat-24"></a>

### 24. Feeds and licensed exports

| Source ID | Evidence | Geographic focus | Fields or signal | Score | Gate |
| --- | --- | --- | --- | ---: | --- |
| sd | [startupdetector licensed dataset](https://www.startupdetector.de/pricing/) | Germany | registrations, funding, company location | 76 | L |

<a id="cat-25"></a>

### 25. Employer location and company profiles

| Source ID | Evidence | Geographic focus | Fields or signal | Score | Gate |
| --- | --- | --- | --- | ---: | --- |
| co-nvidia | [NVIDIA · location evidence](https://www.nvidia.com/en-gb/contact/?section=locations) | München | organization, location clues | 63 | M |
| co-ey | [EY · location evidence](https://www.ey.com/en_lu/locations/germany) | München | organization, location clues | 63 | M |
| co-adesso | [adesso · location evidence](https://www.adesso.de/en/unternehmen/standorte/index-2.jsp) | München | organization, location clues | 63 | M |
| co-ntt-data | [NTT DATA · location evidence](https://www.nttdata.com/en-gb/ai-factory) | München | organization, location clues | 63 | M |
| co-deepdrive | [DeepDrive · location evidence](https://www.deepdrive.tech/about/) | München | organization, location clues | 63 | M |
| co-bechtle | [Bechtle · location evidence](https://www.bechtle.com/de-en/about-bechtle/company/locations/bechtle-it-system-house-munich) | München | organization, location clues | 63 | M |
| co-red-hat | [Red Hat · location evidence](https://www.redhat.com/en/about/office-locations?tab=emea) | Grasbrunn | organization, location clues | 63 | M |
| co-nxp-semiconductors | [NXP Semiconductors · location evidence](https://www.nxp.com/company/about-nxp/worldwide-locations/germany%3AGERMANY) | München | organization, location clues | 63 | M |
| co-qualcomm-rf360 | [Qualcomm RF360 · location evidence](https://www.qualcomm.com/modems/rf-solutions/rffe-filter-products/about) | München | organization, location clues | 43 | M |
| co-ibm | [IBM · location evidence](https://www.ibm.com/internet-of-things/common/pdf/directions_watson_iot_center_muc.pdf#page=1) | München | organization, location clues | 43 | M |
| co-telefonica-germany | [Telefónica Germany · location evidence](https://www.telefonica.de/company/strategy/facts-figures.html) | München | organization, location clues | 43 | M |
| co-bayerischer-rundfunk | [Bayerischer Rundfunk · location evidence](https://www.br.de/unternehmen/inhalt/organisation/faktencheck-bayerischer-rundfunk-aktuelles-100.html) | München | organization, location clues | 43 | M |
| co-iav | [IAV · location evidence](https://www.iav.com/about-us/locations/) | München | organization, location clues | 43 | M |
| co-bayernlb | [BayernLB · location evidence](https://www.bayernlb.de/internet/media/en/ir/downloads_1/verantwortung_1/governance/Internal_Governance_Grundsaetze_der_BayernLB-Gruppe.pdf#page=11) | München | organization, location clues | 43 | M |
| co-cancom | [CANCOM · location evidence](https://www.cancom.de/en/company/cancom-se/standorte/) | München | organization, location clues | 43 | M |
| co-computacenter | [Computacenter · location evidence](https://investors.computacenter.com/static-files/5962b636-88d0-4861-a7c2-15b1e94e7f12#page=4) | München | organization, location clues | 43 | M |
| co-mathworks | [MathWorks · location evidence](https://www.mathworks.com/content/dam/mathworks/tag-team/Objects/c/company-fact-sheet-8282v18.pdf#page=2) | Ismaning | organization, location clues | 43 | M |
| co-vector-informatik | [Vector Informatik · location evidence](https://www.vector.com/en/company/about-vector/) | München | organization, location clues | 43 | M |
| co-mynaric | [Mynaric · location evidence](https://mynaric.com/imprint/) | Gilching | organization, location clues | 43 | M |
| co-stadt-munchen-it-m | [Stadt München IT@M · location evidence](https://stadt.muenchen.de/infos/itm-eigenbetrieb-im-it-referat.html) | München | organization, location clues | 43 | M |
