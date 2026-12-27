# Access and acquisition matrix

**27 December 2026.** A method describes a possible route. Production use
requires permission for the specific host, purpose, fields, quota, retention
period, redistribution and deletion process. A public GET, robots allowance
or API key alone cannot clear those checks. No new employer API was called,
no credential obtained and no export licensed for this review.

| Gate | Count | Route | Project decision |
| --- | ---: | --- | --- |
| O | 2 | official open-data route within terms | Only the named open reference data |
| D | 2 | licensed offline extract after obligations review | Hold until dataset license and intended use checked |
| R | 1 | documented personal lookup only, no archive | Temporary noncommercial preview, no archive |
| K | 3 | register with provider and verify plan before use | Hold until key, plan and scope verified |
| P | 10 | request owner-approved export or tenant grant | Hold until owner specifies import rights |
| M | 178 | human review, no automated import | Individual review. Import only independently authorized facts |
| B | 5 | native search only, no scraping or copying | Native UI only. Skip automated extraction |
| A | 1 | native alert or personal subscription only | Native subscription only, no database |
| T | 14 | documented tenant integration subject to explicit approval | Hold until each tenant approves use and retention |
| L | 2 | license or written scope before any import | Obtain license before use |

## Personal use and storage

- **Reference data.** GLEIF covers legal entities with LEIs. Wikidata CC0
  covers structured statements. Keep source, identifier and verification date.
  The GLEIF service terms still apply. Use Wikidata dumps rather than crawling
  pages. OpenStreetMap is a separate ODbL layer requiring license review.
- **Vacancy previews.** Arbeitnow offers developer access without a key.
  Its website terms describe transient personal viewing. Use only a temporary
  preview and confirm API-specific permission before caching. Adzuna permits
  personal search subject to its account terms. Keep secrets out of URLs in
  logs, observe attribution, remove closed jobs and honor termination rules.
  Jooble requires a German key and its own reuse review. No historical archive
  is approved for these three channels.
- **Manual research.** Use native searches and alert subscriptions. For
  employer pages, find the current role on the official careers site and
  review it personally. Avoid downloads of third-party lists, contact data,
  CVs and applicant information. A manual import still needs rights.
- **Conditional files.** Prefer a dated, authorized company-only CSV from
  Munich Startup, Key to Bavaria, a local incubator or portfolio manager.
  Agree permitted columns, scope, deletion date, refresh cadence and attribution
  in writing. Dealroom and startupdetector require license review. No operator
  has been contacted.
- **Before enabling a route.** Record evidence URL, applicable terms version,
  authorized user, host, tenant, method, fields, transformations, TTL, purge
  rule, publication constraints, rate limit and reviewer. Unknown or revoked
  rights block the relevant operation. Check robots for the exact destination
  before any web request. Stop on access challenges. Retire revoked material.
  Recheck when policies or hosts change.
- **Unconfirmed robots rules.** Web policy lookup did not return usable files
  for Arbeitnow, api.adzuna.com, Key to Bavaria, WERK1, jobs.fraunhofer.de
  and jobs.dlr.de. Other unknown records may be unexamined. Recheck these
  directly before automation. B01 observations are carried forward with their
  original scope. No guessed crawler policy was substituted.

## Per-source decisions

Each ID joins to [the machine registry](source_registry.json) for the full
evidence list and restrictions. The two estimates are integration effort and
maintenance risk. Gate M never authorizes ingestion, even for an employer site.

| ID | Source | Gate | Effort / risk | Storage or blocking issue |
| --- | --- | --- | --- | --- |
| ar | Arbeitnow | R | low / low | API offered for side projects. Site terms limit material to personal temporary viewing. No persistent mirror. Commercial use needs agreement. |
| adzuna | Adzuna API | K | low / low | Personal search permitted under terms. Plan limits, attribution and removal apply. Full text or published derived figures need license. Delete on termination. |
| startup | Munich Startup | P | high / medium | Current reuse unknown. Former map terms lead to login. No database copying. |
| tum | TUM Job Portal | A | high / medium | Sections 3–4 restrict downloading, copying, distribution and linking. Native feed subscription only, no archive. |
| fraun | Fraunhofer | M | high / medium | No approved job feed or archive rights confirmed. |
| dlr | DLR | M | high / medium | No programmatic listing reuse confirmed. |
| gleif | GLEIF LEI reference data | O | low / low | CC0 reference data via offered service. Respect service terms, no implied endorsement. |
| deal | Dealroom | L | high / medium | Extraction and sharing require explicit plan rights. Verify retention, downstream use and expiry. |
| vlabs | TUM Venture Labs | M | high / medium | Legal notice gives no verified reuse permission. |
| werk | WERK1 | P | high / medium | No operator-approved local data copy identified. |
| ba | Bundesagentur für Arbeit Jobsuche | M | high / medium | No authorized public search-data interface verified. |
| mpg | Max Planck Society | M | high / medium | Institute-specific recruitment rights unknown. |
| keybay | Bayern International · Key to Bavaria | P | high / medium | Terms protect database rights and prohibit impermissible advertising. No extraction or retention grant identified. |
| wiki | Wikidata | O | low / low | Structured statements CC0 only. Excludes media and linked pages. Respect access policies. |
| linkedin | LinkedIn Jobs | B | high / high | No scraping under user agreement. Do not copy profiles. |
| helm | Helmholtz Munich | M | high / medium | No storage or API rights established. |
| fortiss | fortiss | M | high / medium | Imprint gives no job reuse license. |
| applied | appliedAI | M | high / medium | Employer listings for manual review only. Archive rights unknown. |
| ikom | IKOM TUM | M | high / medium | Fair participation is a signal only. No copying rights assumed. |
| greenhouse | Greenhouse Job Board API | T | low / medium | Public GET documented. Third-party personal aggregation and retention unknown. |
| lever | Lever Postings | T | low / medium | Published company postings. Personal reuse and retention unknown. |
| ashby | Ashby Job Postings | T | low / medium | Public board docs cover organization display. Archive rights unknown. |
| personio | Personio career feed | T | low / medium | Corporate site integration documented. Third-party collection and retention unknown. |
| co-bmw-group | BMW Group · careers | M | high / medium | Unknown. No storage grant. |
| co-allianz-technology | Allianz Technology · careers | M | high / medium | Unknown. No storage grant. |
| co-rohde-schwarz | Rohde & Schwarz · careers | M | high / medium | Regional terms protect site materials. German careers-specific reuse unconfirmed. |
| co-apple | Apple · careers | B | high / medium | General website terms restrict automated monitoring. Confirm jobs-site scope. No storage. |
| co-amazon | Amazon · careers | M | high / medium | Unknown. No storage grant. |
| uvc | UVC Partners portfolio | P | high / medium | Private-use restrictions. No UVC export grant. Getro account scope required. |
| htgf | HTGF Portfolio Jobs | P | high / medium | No board reuse grant established. API access requires own network scope. |
| gtech | GermanTechJobs | M | high / medium | Customer license to platform does not grant readers a database license. |
| getit | get in IT | M | high / medium | No automated retention grant found. |
| jobvec | jobvector | M | high / medium | Data export and retention unknown. |
| gate | gate Garching | P | high / medium | No resident-list import grant found. |
| tuj | TUM institutional positions | M | high / medium | Reuse unknown. |
| quantum | Munich Quantum Valley | M | high / medium | Partner listings may have independent terms. |
| osm | OpenStreetMap via Geofabrik | D | medium / low | ODbL attribution and applicable share-alike requirements. Keep original layer separate pending license review. |
| accel | UnternehmerTUM Accelerator | P | high / medium | Separate host. Program participation does not grant data rights. |
| bkap | Bayern Kapital | P | high / medium | No reuse rights confirmed. Obtain export scope first. |
| jooble | Jooble REST API | K | medium / medium | Personal project retention and syndication unknown. |
| sd | startupdetector licensed dataset | L | medium / medium | Check retention, seats, fields and post-contract deletion in offer. |
| smart | SmartRecruiters Posting API | T | medium / medium | Restrict to approved external postings. No internal credentials or storage rights assumed. |
| getro | Getro | T | medium / medium | Network administrator approval required. No cross-network reuse or applicant data. |
| step | StepStone Germany | M | high / high | No extraction or history rights confirmed. |
| lmu | LMU Career Service | M | high / medium | No archive permission confirmed. |
| hm | Hochschule München Hochschuljobbörse | M | high / medium | No licensed export verified. Never ingest applicant profiles. |
| co-munich-re | Munich Re · careers | M | high / medium | Unknown. No storage grant. |
| co-google | Google · careers | M | high / medium | Unknown. No storage grant. |
| co-sixt | Sixt · careers | M | high / medium | Unknown. No storage grant. |
| co-bosch | Bosch · careers | M | high / medium | Unknown. No storage grant. |
| co-msg | msg · careers | M | high / medium | Unknown. No storage grant. |
| co-tng-technology-consulting | TNG Technology Consulting · careers | M | high / medium | Unknown. No storage grant. |
| co-celonis | Celonis · careers | M | high / medium | Unknown. No storage grant. |
| co-the-exploration-company | The Exploration Company · careers | M | high / medium | Unknown. No storage grant. |
| co-quantum-systems | Quantum Systems · careers | M | high / medium | Unknown. No storage grant. |
| co-magazino | Magazino · careers | M | high / medium | Unknown. No storage grant. |
| co-dassault-systemes | Dassault Systèmes · careers | M | high / medium | Unknown. No storage grant. |
| co-renesas | Renesas · careers | M | high / medium | Unknown. No storage grant. |
| co-proxima-fusion | Proxima Fusion · careers | M | high / medium | Unknown. No storage grant. |
| co-tactilia-robotics | TACTILIA robotics · careers | M | high / medium | Unknown. No storage grant. |
| co-trusteq | TRUSTEQ · careers | M | high / medium | Unknown. No storage grant. |
| co-clera | Clera · careers | M | high / medium | Unknown. No storage grant. |
| indeed | Indeed Germany | B | high / high | Terms restrict automation without express permission except conditional robots allowance. No archive. |
| hoko | HOKO Hochschulkontaktmesse | M | high / medium | No roster reuse grant. |
| brave | Brave Search API | K | medium / high | Storage and derivative rights need plan review. Linked sites separately governed. |
| yc | Y Combinator | B | high / high | Site scraping and copying restricted absent explicit authorization. |
| auto | automatica | M | high / high | Check organizer terms before any reuse. |
| munbiz | Munich Business · ICT | M | high / medium | Editorial use only in this plan. No copying grant found. |
| incub | UnternehmerTUM Incubator | P | high / medium | Separate host. No machine use or retention grant found. |
| iec | LMU Innovation and Entrepreneurship Center | M | high / medium | Public team descriptions only. Data license unknown. |
| sce | Strascheg Center for Entrepreneurship | M | high / medium | No bulk permission identified. |
| sipress | Siemens Press | M | high / medium | No release republication assumed. |
| baystartup | BayStartUP | M | high / medium | Winner announcements are leads. Storage unknown. |
| innov | Bayern Innovativ AI Network | M | high / high | Network membership does not imply reuse permission. |
| hv | HV Capital | M | high / medium | No bulk reuse established. |
| early | Earlybird | M | high / medium | No portfolio import license established. |
| fortytwo | 42CAP | M | high / medium | No import rights established. |
| vsq | Vsquared Ventures | M | high / medium | Portfolio data rights unknown. |
| well | Wellfound | M | high / high | Personal discovery only in this plan. No history grant verified. |
| team | Teamtailor | T | medium / medium | No authorization for personal mirroring or retention established. |
| recruitee | Tellent Recruitee | T | medium / medium | Personal reuse and retention unknown. Separate XML conditions. |
| softgarden | softgarden | T | medium / medium | No reuse or employer permission confirmed. |
| mtz | Münchner Technologiezentrum | M | high / medium | No reusable tenant export identified. |
| jv | Praktikum.info | M | high / high | No copying license established. |
| ww | Workwise | M | high / high | Profile and listing rights unknown. |
| bitkom | Bitkom | M | high / high | No extraction license confirmed. |
| ki | KI Bundesverband | M | high / high | No broad reuse rights confirmed. |
| jobfair | jobmesse münchen | M | high / medium | No permission to store catalog confirmed. |
| utum | UnternehmerTUM | M | high / high | Private noncommercial copies subject to imprint. No dataset permission established. |
| workday | Workday Recruiting | T | high / high | No general harvesting or archive grant identified. |
| success | SAP SuccessFactors Recruiting | T | high / high | Customer integration only in this plan. No third-party archive rights. |
| elec | electronica | M | high / high | Directory storage unknown. |
| co-man-truck-bus | MAN Truck & Bus · careers | M | high / medium | Unknown. No storage grant. |
| co-hensoldt | HENSOLDT · careers | M | high / medium | Unknown. No storage grant. |
| co-huawei | Huawei · careers | M | high / medium | Unknown. No storage grant. |
| co-sap | SAP · careers | M | high / medium | Unknown. No storage grant. |
| co-brainlab | Brainlab · careers | M | high / medium | Unknown. No storage grant. |
| co-accenture | Accenture · careers | M | high / medium | Unknown. No storage grant. |
| co-deloitte | Deloitte · careers | M | high / medium | Unknown. No storage grant. |
| co-sopra-steria-group | Sopra Steria group · careers | M | high / medium | Unknown. No storage grant. |
| co-personio | Personio · careers | M | high / medium | Unknown. No storage grant. |
| co-holidu | Holidu · careers | M | high / medium | Unknown. No storage grant. |
| co-tacto | Tacto · careers | M | high / medium | Unknown. No storage grant. |
| co-helsing | Helsing · careers | M | high / medium | Unknown. No storage grant. |
| co-isar-aerospace | Isar Aerospace · careers | M | high / medium | Unknown. No storage grant. |
| co-arx-robotics | ARX Robotics · careers | M | high / medium | Unknown. No storage grant. |
| co-konux | KONUX · careers | M | high / medium | Unknown. No storage grant. |
| co-navvis | NavVis · careers | M | high / medium | Unknown. No storage grant. |
| co-applied-intuition | Applied Intuition · careers | M | high / medium | Unknown. No storage grant. |
| co-tuv-sud | TÜV SÜD · careers | M | high / medium | Unknown. No storage grant. |
| co-servicenow | ServiceNow · careers | M | high / medium | Unknown. No storage grant. |
| co-autodesk | Autodesk · careers | M | high / medium | Unknown. No storage grant. |
| co-suss-microtec | SUSS MicroTec · careers | M | high / medium | Unknown. No storage grant. |
| co-twaice | TWAICE · careers | M | high / medium | Unknown. No storage grant. |
| co-marvel-fusion | Marvel Fusion · careers | M | high / medium | Unknown. No storage grant. |
| co-insempra | Insempra · careers | M | high / medium | Unknown. No storage grant. |
| co-dyemansion | DyeMansion · careers | M | high / medium | Unknown. No storage grant. |
| co-revel8 | revel8 · careers | M | high / medium | Unknown. No storage grant. |
| izb | IZB | P | high / medium | No license to archive tenant profiles established. |
| remote | Remotive | M | medium / medium | Attribution and redistribution limits apply. |
| bavairia | bavAIRia | M | high / medium | No membership data import grant. |
| bmwpress | BMW Group PressClub | M | high / medium | No press text or media reuse assumed. |
| workable | Workable | T | high / high | Partner feed guidance does not establish personal retention rights. Avoid cross-tenant ingestion. |
| pinpoint | Pinpoint | T | medium / medium | Public site examples do not grant redistribution or retention. |
| invest | Invest in Bavaria | M | high / medium | Legal notice does not establish a directory license. |
| picus | Picus Capital | M | high / medium | Reuse unknown. |
| student | StudentJob Germany | M | high / high | No aggregation permission verified. |
| biom | BioM | M | high / medium | No bulk listing rights established. Directory and job permissions may differ. |
| newseu | EU-Startups | M | high / high | No article copying. |
| ihk | IHK München · digital initiative supporters | M | high / medium | No member dataset permission established. IHK address service ended 18 December 2025. |
| county | Landkreis München economic development | M | high / high | No import grant established. |
| opendata | Munich Open Data Portal | D | low / medium | Check each dataset license and update date before use. |
| bits | Bits & Pretzels | M | high / high | No list rights identified. |
| laser | LASER World of PHOTONICS | M | high / high | No license confirmed. |
| join | JOIN | T | high / high | Publisher sync is not an approved read channel. Personal use and storage unknown. |
| glass | Glassdoor | B | high / high | Written permission required for automated mining. |
| co-infineon | Infineon · careers | M | high / high | Unknown. No storage grant. |
| co-mtu-aero-engines | MTU Aero Engines · careers | M | high / high | Unknown. No storage grant. |
| co-airbus-defence-and-space | Airbus Defence and Space · careers | M | high / high | Unknown. No storage grant. |
| co-microsoft | Microsoft · careers | M | high / high | Unknown. No storage grant. |
| co-nvidia | NVIDIA · location evidence | M | high / high | Unknown. No storage grant. |
| co-texas-instruments | Texas Instruments · careers | M | high / medium | Unknown. No storage grant. |
| co-amadeus | Amadeus · careers | M | high / high | Unknown. No storage grant. |
| co-vodafone | Vodafone · careers | M | high / medium | Unknown. No storage grant. |
| co-prosiebensat-1 | ProSiebenSat.1 · careers | M | high / high | Unknown. No storage grant. |
| co-sky-deutschland | Sky Deutschland · careers | M | high / high | Unknown. No storage grant. |
| co-hubert-burda-media | Hubert Burda Media · careers | M | high / high | Unknown. No storage grant. |
| co-zeiss | ZEISS · careers | M | high / high | Unknown. No storage grant. |
| co-lufthansa | Lufthansa · careers | M | high / medium | Unknown. No storage grant. |
| co-knorr-bremse | Knorr-Bremse · careers | M | high / medium | Unknown. No storage grant. |
| co-bertrandt | Bertrandt · careers | M | high / high | Unknown. No storage grant. |
| co-edag | EDAG · careers | M | high / high | Unknown. No storage grant. |
| co-fev-consulting | FEV Consulting · careers | M | high / medium | Unknown. No storage grant. |
| co-capgemini | Capgemini · careers | M | high / high | Unknown. No storage grant. |
| co-pwc | PwC · careers | M | high / high | Unknown. No storage grant. |
| co-ey | EY · location evidence | M | high / high | Unknown. No storage grant. |
| co-adesso | adesso · location evidence | M | high / high | Unknown. No storage grant. |
| co-ntt-data | NTT DATA · location evidence | M | high / high | Unknown. No storage grant. |
| co-maibornwolff | MaibornWolff · careers | M | high / high | Unknown. No storage grant. |
| co-inovex | inovex · careers | M | high / high | Unknown. No storage grant. |
| co-capmo | Capmo · careers | M | high / high | Unknown. No storage grant. |
| co-flix | Flix · careers | M | high / high | Unknown. No storage grant. |
| co-westwing | Westwing · careers | M | high / medium | Unknown. No storage grant. |
| co-scalable-capital | Scalable Capital · careers | M | high / high | Unknown. No storage grant. |
| co-finn | FINN · careers | M | high / high | Unknown. No storage grant. |
| co-egym | EGYM · careers | M | high / high | Unknown. No storage grant. |
| co-freeletics | Freeletics · careers | M | high / high | Unknown. No storage grant. |
| co-neura-robotics | NEURA Robotics · careers | M | high / medium | Unknown. No storage grant. |
| co-agile-robots | Agile Robots · careers | M | high / high | Unknown. No storage grant. |
| co-franka-robotics | Franka Robotics · newsroom | M | high / high | Unknown. No storage grant. |
| co-mvtec | MVTec · careers | M | high / high | Unknown. No storage grant. |
| co-deepdrive | DeepDrive · location evidence | M | high / high | Unknown. No storage grant. |
| co-giesecke-devrient | Giesecke+Devrient · careers | M | high / medium | Unknown. No storage grant. |
| co-deutsche-bank | Deutsche Bank · careers | M | high / high | Unknown. No storage grant. |
| co-bechtle | Bechtle · location evidence | M | high / high | Unknown. No storage grant. |
| co-red-hat | Red Hat · location evidence | M | high / high | Unknown. No storage grant. |
| co-harman | HARMAN · careers | M | high / high | Unknown. No storage grant. |
| co-euro-log | EURO-LOG · careers | M | high / high | Unknown. No storage grant. |
| co-ingram-micro-germany | Ingram Micro Germany · careers | M | high / high | Unknown. No storage grant. |
| co-molabo | MOLABO · careers | M | high / medium | Unknown. No storage grant. |
| co-nxp-semiconductors | NXP Semiconductors · location evidence | M | high / high | Unknown. No storage grant. |
| co-traton | TRATON · careers | M | high / medium | Unknown. No storage grant. |
| trade | German Commercial Register | M | high / medium | No bulk retention clearance. Avoid personal register documents. |
| instaffo | Instaffo | M | high / high | Reuse unknown. Avoid profile-based data. |
| ureg | Unternehmensregister | M | high / high | Check document-level restrictions, access and fees first. |
| newsde | deutsche-startups.de | M | high / high | Do not reproduce articles. |
| vdma | VDMA Power Systems manufacturer directory | M | high / high | Older edition. No copying grant established. |
| co-qualcomm-rf360 | Qualcomm RF360 · location evidence | M | high / high | Unknown. No storage grant. |
| co-ibm | IBM · location evidence | M | high / high | Unknown. No storage grant. |
| co-cisco | Cisco · careers | M | high / high | Unknown. No storage grant. |
| co-telefonica-germany | Telefónica Germany · location evidence | M | high / high | Unknown. No storage grant. |
| co-bayerischer-rundfunk | Bayerischer Rundfunk · location evidence | M | high / high | Unknown. No storage grant. |
| co-flughafen-munchen | Flughafen München · careers | M | high / high | Unknown. No storage grant. |
| co-webasto | Webasto · careers | M | high / high | Unknown. No storage grant. |
| co-iav | IAV · location evidence | M | high / high | Unknown. No storage grant. |
| co-autoscout24 | AutoScout24 · careers | M | high / high | Unknown. No storage grant. |
| co-scout24 | Scout24 · careers | M | high / high | Unknown. No storage grant. |
| co-zooplus | zooplus · careers | M | high / high | Unknown. No storage grant. |
| co-munich-electrification | Munich Electrification · careers | M | high / high | Unknown. No storage grant. |
| co-rheinmetall | Rheinmetall · careers | M | high / high | Unknown. No storage grant. |
| co-allplan | Allplan · careers | M | high / high | Unknown. No storage grant. |
| co-bayernlb | BayernLB · location evidence | M | high / high | Unknown. No storage grant. |
| co-unicredit-hypovereinsbank | UniCredit / HypoVereinsbank · careers | M | high / high | Unknown. No storage grant. |
| co-telekom | Telekom · careers | M | high / high | Unknown. No storage grant. |
| co-atoss | Atoss · careers | M | high / high | Unknown. No storage grant. |
| co-cancom | CANCOM · location evidence | M | high / high | Unknown. No storage grant. |
| co-computacenter | Computacenter · location evidence | M | high / high | Unknown. No storage grant. |
| co-salesforce | Salesforce · careers | M | high / high | Unknown. No storage grant. |
| co-mathworks | MathWorks · location evidence | M | high / high | Unknown. No storage grant. |
| co-palo-alto-networks | Palo Alto Networks · careers | M | high / high | Unknown. No storage grant. |
| co-lauterbach | Lauterbach · careers | M | high / high | Unknown. No storage grant. |
| co-vector-informatik | Vector Informatik · location evidence | M | high / high | Unknown. No storage grant. |
| co-dspace | dSPACE · careers | M | high / high | Unknown. No storage grant. |
| co-blickfeld | Blickfeld · careers | M | high / high | Unknown. No storage grant. |
| co-ororatech | OroraTech · newsroom | M | high / high | Unknown. No storage grant. |
| co-iqm | IQM · careers | M | high / high | Unknown. No storage grant. |
| co-mynaric | Mynaric · location evidence | M | high / high | Unknown. No storage grant. |
| co-stadt-munchen-it-m | Stadt München IT@M · location evidence | M | high / high | Unknown. No storage grant. |
