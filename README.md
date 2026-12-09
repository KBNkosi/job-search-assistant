# Job Search and Application Assistant

**Project status:** Feasibility investigation — job discovery complete; matching investigation next.

## Overview

A proposed low-cost job search and application assistant for early-career South African technology professionals. The aim is to discover relevant paid opportunities, assess eligibility and suitability, and reduce the manual work involved in searching, tracking and preparing applications.

The initial audience is graduates and candidates with approximately 0–2 years of experience, particularly in data analytics, software development, IT support and related technology roles.

## Project objectives

- Discover vacancies across general job boards, startups and selected specialist employers.
- Identify new opportunities and remove duplicate listings.
- Assess mandatory eligibility separately from skills and experience suitability.
- Deliver relevant job alerts, deadline reminders and follow-ups through WhatsApp.
- Allow candidates to upload a master CV once and request factual, role-specific tailoring when needed.
- Track applications, required documents, deadlines and follow-up dates.
- Keep operating costs low and avoid automatic paid upgrades.

These are proposed capabilities, not implemented features.

## Investigation approach

Validate external services, data quality, matching accuracy and operating costs before building the production application. The current Python project is an experimental sandbox, not a production service. Raw responses are retained locally for analysis and should not be committed.

## Investigation progress

| Investigation | Status |
| --- | --- |
| General job discovery: JSearch and SerpApi | Complete |
| Dedicated LinkedIn and Indeed APIs | Complete |
| Email alerts and supplementary sources | Investigated; deferred |
| Adzuna | Excluded |
| Startup.jobs | Complete |
| Direct employer ATS endpoints | Complete |
| Provisional source selection | Complete |
| Job matching accuracy | Next |
| WhatsApp notification feasibility | Pending |
| CV tailoring feasibility | Pending |
| Multi-user privacy and data licensing | Pending |
| Infrastructure and operating costs | Pending |
| Final feasibility assessment | Pending |
| Production application development | Not started |

## Phase 1 — Job discovery

### Provider experiments

| Source | Experiment | Main finding | Decision |
| --- | --- | --- | --- |
| JSearch | Gauteng junior data analyst search; 10 records | Broad publisher coverage and detailed descriptions; structured salary and experience data limited | Retain provisionally |
| SerpApi (Google Jobs) | Similar search; 10 records | Additional listings and overlapping results with JSearch; substantial employer concentration | Retain provisionally |
| Real-Time LinkedIn Data | Same target role and region; 10 records | Promising graduate and early-career results; seniority metadata often uninformative | Prioritise provisionally |
| Real-Time Indeed Data | Same target role and region; 10 records | Direct employer recruitment links and detailed requirements; stale listings and misleading junior titles | Retain provisionally |
| Startup.jobs | Broad South Africa search and remote data analyst search | Detailed HTML descriptions, company metadata and startup discovery; remote roles often restricted by country | Supplementary source |
| Lever | Mama Money board | Public JSON retrieval works; requirements may be stored in separate lists | Retain for employer monitoring |
| Ashby | Ozow board | Public JSON retrieval works; hybrid and remote indicators can overlap | Retain for employer monitoring |
| Greenhouse | Luno board | Public JSON retrieval works; publication and update dates available; descriptions need HTML decoding | Retain for employer monitoring |
| Adzuna | Account allowance reviewed; no retrieval test | Only 25 trial calls available to this account before subscription | Exclude from initial scope |
| Email alerts | Reviewed LinkedIn, Indeed and Pnet alerts | Incomplete descriptions, duplicates and personalised tracking links | Defer |
| Graduates24 / Prosple | Access options investigated | No suitable permitted public retrieval integration established | Defer |

Eight retrieval integrations have been technically demonstrated: five discovery APIs and three ATS systems. Retention is provisional, subject to licensing, sustainable quotas, reliability and incremental coverage.

### Important findings

- A junior title does not establish junior eligibility. One Indeed result explicitly required 3–4 years of experience despite its junior title.
- Remote status does not establish permission to work from South Africa. A remote Canadian co-op listing was restricted to British Columbia.
- Hybrid roles may also have a true remote Boolean; workplace type and geographical eligibility must be assessed separately.
- Posting age is not proof of closure. Aggregated results may be stale, while direct boards may retain older live or evergreen listings.
- Different IDs can represent the same vacancy. Compare employer, role, location, requisition identifiers and canonical links before merging records.
- Talent pools, commission-only opportunities and actual paid vacancies must be distinguished.
- Salary, deadlines, applicant counts and seniority are not consistently available. Missing values must remain unknown rather than being invented.
- Full descriptions may be HTML, escaped HTML, plain text or split across fields. Preserve requirements when normalising.
- The experiments were conducted on different dates with different search parameters and page sizes. They do not establish a definitive source ranking or total market coverage.

### Direct employer tracking

The proposed approach is to maintain a curated employer watchlist, identify public recruitment endpoints and periodically retrieve published jobs. Track additions, changes and removals only after successful retrieval; a failed request must not be interpreted as vacancy closure.

The initial three employers are Mama Money (Lever), Ozow (Ashby) and Luno (Greenhouse). These are established technology businesses, not a representative sample of small startups. No lower-competition advantage has yet been demonstrated.

| ATS | Public retrieval endpoint used |
| --- | --- |
| Lever | `https://api.lever.co/v0/postings/mamamoney?mode=json` |
| Ashby | `https://api.ashbyhq.com/posting-api/job-board/ozow?includeCompensation=true` |
| Greenhouse | `https://boards-api.greenhouse.io/v1/boards/luno/jobs?content=true` |

## Proposed application workflow

```mermaid
flowchart TD
    A[General job APIs] --> D[Shared vacancy collection]
    B[Startup jobs] --> D
    C[Curated employer boards] --> D
    D --> E[Normalise and deduplicate]
    E --> F[Eligibility assessment]
    F --> G[Individual suitability assessment]
    G --> H[Relevant job alerts]
    H --> I[Application tracker]
    I --> J[On-demand CV tailoring and reminders]
```

This is a conceptual workflow, not a committed architecture or a description of implemented functionality. Shared collection is conditional on provider permissions.

## Phase 2 — Job matching accuracy (next)

Compare three approaches using a small manually labelled sample from existing API responses and an initial candidate profile:

1. Rule-based matching: deterministic checks for explicit mandatory requirements.
2. AI-based matching: interpret contextual requirements and transferable skills.
3. Hybrid matching: combine inexpensive deterministic checks with contextual reasoning.

Evaluate false positives, missed suitable opportunities, evidence quality, uncertainty handling and estimated processing costs. Distinguish mandatory eligibility from preferred skills and overall suitability. Do not treat missing information as automatic eligibility or ineligibility.

Potential suitability labels: strong fit, stretch fit, uncertain and unsuitable. Eligibility should be recorded independently as eligible, ineligible or unknown.

## Running the experiments

Prerequisites: Python, uv, requests and python-dotenv. From the existing project directory:

```bash
uv sync
uv run python main.py
```

If the current `main.py` is the latest ATS experiment, it will request the three public boards and save their raw JSON responses locally. Earlier experiments may require switching to their respective scripts or Git revisions; there is not yet a unified experiment runner.

For authenticated experiments, configure `.env` locally:

```dotenv
OPENWEBNINJA_API_KEY=your_key
SERPAPI_API_KEY=your_key
STARTUP_JOBS_API_KEY=your_key
```

The three OpenWeb Ninja APIs use the same account key in the tested setup. Verify account-specific allowances before scheduling requests. Never commit credentials or raw responses.

## Documentation and references

- [OpenWeb Ninja](https://www.openwebninja.com/)
- [SerpApi Google Jobs API](https://serpapi.com/google-jobs-api)
- [Startup.jobs API](https://startup.jobs/api/)
- [Lever Postings API](https://github.com/lever/postings-api)
- [Ashby Public Job Posting API](https://developers.ashbyhq.com/docs/public-job-posting-api)
- [Greenhouse Job Board API](https://developers.greenhouse.io/job-board.html)

## Outstanding feasibility questions

- What sustainable request allowances and usage rights apply to each provider?
- How much genuinely unique and suitable coverage does each source add?
- How accurately and affordably can candidate matching be performed?
- What are the WhatsApp opt-in, messaging template and pricing requirements?
- How should CV data be stored, protected, retained and deleted?
- Can shared discovery and individual matching operate within an affordable multi-user budget?

No production launch or paid subscription is assumed until these questions are addressed.

## Decision and progress log

| Date | Decision / milestone |
| --- | --- |
| 2026-12-01 | JSearch connectivity and sample retrieval validated. |
| 2026-12-05 | SerpApi Google Jobs sample retrieval validated. |
| 2026-12-07 | Dedicated LinkedIn and Indeed retrieval confirmed; shared OpenWeb Ninja key confirmed. |
| 2026-12-07 | Adzuna excluded because the available allowance is trial-only. |
| 2026-12-07 | Startup.jobs local and remote searches tested. |
| 2026-12-07 | Lever, Ashby and Greenhouse public board retrieval tested. |
| 2026-12-07 | Job discovery investigation concluded provisionally; matching accuracy selected as next investigation. |

Update this log, the investigation status table and relevant findings after each completed experiment. Record evidence, limitations and decisions rather than just marking tasks complete.
