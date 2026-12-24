
# Job Search Assistant — Feasibility Investigation

**Status:** Feasibility investigation completed  
**Investigation period:** November–December 2026  
**Last updated:** 23 December 2026  
**Next phase:** MVP development

## 1. Overview

This project documents the feasibility investigation for a low-cost job search and application assistant aimed at early-career South African technology professionals.

The initial target audience consists of graduates and candidates with approximately 0–2 years of professional experience, particularly in:

- Data analytics
- Software development
- IT support
- Related technology roles

The primary differentiator is accurate, candidate-specific job matching rather than simply aggregating vacancies.

The application is intended to reduce the manual effort involved in discovering suitable opportunities, evaluating eligibility, preparing application documents and tracking applications.

This directory contains experimental implementations and investigation evidence. It is not the production application.

## 2. Project objectives

- Discover vacancies across general job boards, startups and employer career pages.
- Improve visibility of opportunities at smaller and specialist employers.
- Identify new opportunities and remove duplicate listings.
- Assess mandatory eligibility separately from skills and experience suitability.
- Deliver personalised email notifications when relevant new opportunities become available.
- Support optional web push notifications during MVP development.
- Maintain editable, persistent candidate context.
- Generate factual, role-specific CVs from a master CV and confirmed candidate context.
- Track applications, required documents, closing dates and follow-up dates.
- Support multiple independent users.
- Maintain low operating costs and prevent uncontrolled API consumption.

These objectives describe the intended product, not implemented production features.

## 3. Investigation progress

| Investigation | Status |
|---|---|
| General discovery APIs: JSearch and SerpApi | Complete |
| Dedicated LinkedIn and Indeed APIs | Complete |
| Job publisher-specific searches | Complete |
| Adzuna | Excluded |
| Startup.jobs | Complete |
| Email alerts as discovery sources | Investigated; deferred |
| Direct employer ATS integrations | Complete |
| Headcount Labs | Complete |
| Provisional source selection | Complete |
| Candidate benchmark preparation | Complete |
| Rule-based matching experiment | Discontinued as a standalone matching engine |
| AI-assisted matching | Complete — initial feasibility demonstrated |
| WhatsApp notification feasibility | Complete — deferred |
| Email notification delivery | Successfully validated |
| Web push notifications | Selected for MVP; not yet implemented |
| AI-assisted CV tailoring | Complete — initial feasibility demonstrated |
| Candidate context management | Requirements established |
| Multi-user privacy and data governance | Requirements established; implementation verification pending |
| Infrastructure and operating costs | Estimated; deployment verification pending |
| MVP requirements specification | Approved |
| Repository consolidation | Completed |
| Production application development | Not started |

## 4. Phase 1 — Job discovery

### 4.1 Provider experiments

| Source | Experiment | Main finding | Decision |
|---|---|---|---|
| JSearch | Gauteng junior data analyst search; 10 records | Broad publisher coverage and detailed descriptions; limited structured salary and experience information | Supplementary fallback |
| SerpApi (Google Jobs) | Similar search; 10 records | Additional vacancies, overlapping results and employer concentration | Optional fallback |
| Real-Time LinkedIn Data | Targeted role and regional search; 10 records | Promising graduate and early-career opportunities; seniority metadata can be unreliable | Provisional primary source |
| Real-Time Indeed Data | Targeted role and regional search; 10 records | Detailed requirements and employer links; some misleading junior titles and older postings | Provisional primary source |
| Startup.jobs | South African and remote data analyst searches | Startup coverage, company information and detailed descriptions; geographically restricted remote roles | Supplementary source |
| Lever | Mama Money career board | Direct public retrieval; requirements may appear across separate fields | Targeted employer monitoring |
| Ashby | Ozow career board | Direct public retrieval; overlapping workplace classifications possible | Targeted employer monitoring |
| Greenhouse | Luno career board | Direct retrieval, publication and update information; HTML descriptions | Targeted employer monitoring |
| Headcount Labs | Employer-specific, broad early-career and targeted South African job searches | Employer career-page discovery, structured metadata and useful specialised coverage | Provisional primary source |
| Adzuna | Account allowance reviewed | Only 25 trial requests available to the tested account | Excluded from initial scope |
| Email job alerts | LinkedIn, Indeed and Pnet alerts reviewed | Incomplete descriptions, duplicates and personalised tracking links | Deferred |
| Graduates24 / Prosple | Access options reviewed | Suitable permitted retrieval integration not established | Deferred |

Nine retrieval integrations were technically demonstrated across discovery APIs and direct employer ATS systems.

Successful retrieval does not establish unrestricted redistribution rights, sustainable quotas or complete market coverage.

### 4.2 Publisher-specific search experiment

Attempts were made to restrict general search results to LinkedIn and Indeed publishers.

The tested publisher-specific queries returned zero results.

This supported evaluating dedicated LinkedIn and Indeed APIs instead of relying exclusively on publisher restrictions within a general discovery API.

### 4.3 Headcount Labs investigation

Headcount Labs was investigated as an additional discovery source focused on vacancies published through employer career pages and recruitment platforms.

The objective was to improve visibility beyond conventional job boards, including smaller and specialist employers.

#### Experiments conducted

| Experiment | Result |
|---|---|
| Luno employer search | Vacancy records retrieved |
| Mama Money employer search | Vacancy records retrieved |
| Ozow employer search | Vacancy records retrieved |
| Initial junior data analyst search | Zero results under the original filters |
| Broad early-career technology search | Vacancy records retrieved, with additional results available through pagination |
| Revised South African junior data analyst search | Relevant vacancy records retrieved |

#### Important findings

- Search filters materially affect vacancy retrieval.
- An initial empty response does not necessarily indicate a lack of relevant vacancies.
- Broader searches followed by targeted filtering improved discovery.
- Structured fields distinguish known from unavailable information.
- Work arrangement, location, employer information and description metadata are available in the tested responses.
- Currentness and stale indicators provide additional evidence about listing status.
- Pagination cursors and snapshot watermarks are available.
- Total result counts are not always returned.
- Geographic eligibility still requires interpretation of the vacancy requirements.
- Senior or unrelated roles may be returned alongside early-career opportunities.

A relevant example retrieved during testing was a remote junior data analyst role at Hire Hangar, which required basic Excel knowledge and an interest in SQL and business intelligence tools.

Headcount Labs demonstrated useful discovery capabilities beyond mainstream job-board searches.

However, the experiments do not establish that its vacancies have fewer applicants or that its market coverage is comprehensive.

#### Decision

Retain Headcount Labs as a provisional primary discovery source alongside the dedicated LinkedIn and Indeed APIs.

Final scheduling and provider enablement remain conditional on account-specific quotas, permitted usage and observed retrieval quality.

### 4.4 Direct employer tracking

Public recruitment endpoints were tested for three employers:

| Employer | ATS | Endpoint |
|---|---|---|
| Mama Money | Lever | https://api.lever.co/v0/postings/mamamoney?mode=json |
| Ozow | Ashby | https://api.ashbyhq.com/posting-api/job-board/ozow?includeCompensation=true |
| Luno | Greenhouse | https://boards-api.greenhouse.io/v1/boards/luno/jobs?content=true |

Direct employer monitoring remains a useful supplementary approach for targeted companies.

A failed retrieval must not be interpreted as evidence that a vacancy has closed.

### 4.5 General data quality findings

- A junior job title does not establish junior eligibility.
- Some junior positions explicitly require several years of professional experience.
- Remote work does not automatically mean applicants from South Africa are eligible.
- Hybrid and remote Boolean indicators can overlap.
- Posting age alone does not establish whether a vacancy is closed.
- Different provider identifiers can refer to the same vacancy.
- Talent pools and evergreen listings must be distinguished from actual vacancies.
- Salary, closing dates, applicant counts and seniority are not consistently available.
- Missing information must remain unknown rather than being invented.
- Descriptions may contain HTML, escaped HTML, plain text or requirements distributed across multiple fields.

The experiments used different dates, parameters and page sizes. They do not support a definitive ranking of provider coverage.

### 4.6 Provisional source strategy

| Priority | Sources |
|---|---|
| Primary | Headcount Labs, dedicated LinkedIn and Indeed APIs |
| Fallback | JSearch, SerpApi |
| Specialist discovery | Startup.jobs and targeted employer ATS integrations |
| Deferred or excluded | Adzuna, email-alert ingestion, Graduates24 and Prosple |

The production application should use shared discovery across compatible candidate search groups rather than executing identical API searches separately for every user.

Not every source needs to be queried during every discovery cycle.

## 5. Phase 2 — Job matching accuracy

### 5.1 Problem definition

Conventional job alerts frequently recommend positions that appear relevant based on their title but are unsuitable because of:

- Mandatory experience requirements.
- Missing qualifications.
- Required technical skills.
- Incompatible location or work authorisation.
- Misleading seniority classifications.
- Differences between commercial experience and personal projects.

The matching system must distinguish mandatory eligibility from overall suitability.

### 5.2 Benchmark preparation

A benchmark dataset was assembled using previously retrieved vacancies and a manually reviewed candidate profile.

Reference labels were prepared for:

- Eligibility
- Suitability
- Location compatibility
- Application recommendation

Candidate experience, technical skills, qualifications and career preferences were recorded separately.

The original benchmark contains candidate-specific information and third-party vacancy content and is retained privately.

### 5.3 Rule-based matching

An initial rule-based experiment was conducted to examine deterministic requirements and location filtering.

The investigation was discontinued as a standalone matching-engine development exercise because increasingly complex rules would increase implementation effort without adequately addressing contextual interpretation.

Simple deterministic checks remain useful for:

- Duplicate detection.
- Clearly irrelevant roles.
- Unambiguous location conflicts.
- Reducing unnecessary AI processing.

The MVP will not implement an unnecessarily complex secondary rule-based matching engine.

### 5.4 AI-assisted matching

The Groq API was evaluated using:

- Model: `openai/gpt-oss-120b`
- Structured candidate context.
- Vacancy descriptions.
- Manually reviewed benchmark labels.
- Structured JSON assessments.

#### Initial development benchmark

| Metric | Agreement | Percentage |
|---|---:|---:|
| Eligibility | 10/12 | 83.3% |
| Suitability | 3/12 | 25.0% |
| Location compatibility | 11/12 | 91.7% |
| Application recommendation | 8/12 | 66.7% |
| Known ineligible cases recommended to skip | 4/4 | 100% |
| Structured responses returned | 12/12 | 100% |

#### Findings

- The model successfully produced structured assessments with supporting evidence and uncertainties.
- All four reference-ineligible cases were recommended to be skipped.
- The model sometimes classified uncertain eligibility as ineligible.
- Some suitable opportunities received overly conservative recommendations.
- Suitability classifications showed substantial disagreement with the reference labels.
- Remote eligibility requires careful differentiation between candidate preferences and employer geographic restrictions.

These results demonstrate technical feasibility, not production-level matching accuracy.

#### Decision

Use AI-assisted contextual matching with lightweight deterministic pre-filtering.

During MVP implementation:

- Preserve structured assessment outputs.
- Record supporting evidence and uncertainty.
- Cache assessments using candidate and vacancy versions.
- Apply conservative safeguards for explicit mandatory disqualifiers.
- Improve concrete failure modes using the existing benchmark.
- Target at least 80% recommendation agreement against reviewed reference labels before pilot release.

The small benchmark must not be presented as proof of generalisable matching accuracy.

## 6. Phase 3 — Notification feasibility

### 6.1 WhatsApp

WhatsApp was initially considered the primary notification channel.

Its cost implications, account requirements and messaging constraints were investigated.

Decision: defer WhatsApp integration for the initial MVP.

### 6.2 Telegram

Telegram was considered as an alternative messaging channel.

Although potentially affordable, limited adoption among intended pilot users reduced its suitability.

Decision: defer Telegram.

### 6.3 Email notifications

Resend was selected for initial email delivery validation.

The experimental request returned HTTP status `200`, and the test email was successfully received.

This confirms basic email delivery feasibility.

Multi-recipient production delivery, verified sending-domain configuration and reliable digest scheduling remain implementation requirements.

### 6.4 Web push notifications

Firebase Cloud Messaging was selected provisionally for optional browser-based push notifications.

Web push will be implemented during MVP development rather than through an additional standalone feasibility experiment.

### 6.5 Notification strategy

- Email digests as the primary MVP notification channel.
- Notifications only when new useful matches exist.
- Default discovery cycle of approximately three days.
- Weekly discovery when quotas or candidate preferences require it.
- Optional web push following the initial email workflow.
- No automatic paid-plan upgrades.

## 7. Phase 4 — AI-assisted CV tailoring

### 7.1 Investigation approach

The Groq API was tested for generating role-specific CV content using a master CV, candidate information and vacancy requirements.

Two contrasting CVs were generated:

- Frontend Developer Intern.
- Analytics Graduate Analyst.

The outputs demonstrated that the same candidate background could be presented differently for different career opportunities.

### 7.2 Findings

- Relevant skills, projects and experience can be reordered based on the vacancy.
- Professional summaries can be adapted to different roles.
- Transferable skills can be highlighted without requiring separate master CVs.
- AI-generated content can overstate or introduce unsupported claims.
- Candidate information requires factual verification and human review.
- CV generation does not establish that a document satisfies every employer requirement.

### 7.3 Candidate context management

A master CV alone provides insufficient context for consistent and accurate tailoring.

The MVP will maintain editable structured candidate context containing:

- Career direction and preferences.
- Education and qualifications.
- Professional and non-commercial experience.
- Skill levels.
- Projects and individual contributions.
- Challenges, approaches and outcomes.
- Certifications and training.
- Achievements.
- Location and relocation preferences.

Confirmed facts must remain distinct from AI suggestions and unknown information.

Candidate context and master CV versions must be retained so generated assessments and tailored CVs remain attributable to the inputs used.

### 7.4 Decision

Implement context-aware CV tailoring using:

- One active master CV.
- Latest confirmed candidate context.
- Target vacancy information.
- Editable AI-generated drafts.
- Evidence-based changes.
- Human review and approval before export.
- DOCX export first, followed by PDF export during the MVP.

A tailored CV must never automatically modify the master CV or confirmed candidate facts.

## 8. Phase 5 — Infrastructure and operating costs

### 8.1 Proposed technology stack

| Component | Proposed service or technology |
|---|---|
| Frontend | React and TypeScript |
| Backend | Python and FastAPI |
| Database | Supabase PostgreSQL |
| Authentication | Supabase Auth |
| Private document storage | Supabase Storage |
| Application hosting | Render |
| Scheduled processing | Render Cron |
| AI matching and tailoring | Groq GPT-OSS 120B |
| Email delivery | Resend |
| Optional web push | Firebase Cloud Messaging |

This architecture was proposed for MVP development. Feasibility completion does not imply that the production infrastructure has been deployed.

### 8.2 Operating cost assumptions

| Item | Planning assumption |
|---|---|
| Initial pilot | Approximately 5–10 users |
| Monthly operating budget | Approximately R35 |
| Estimated domain registration | Approximately R99 upfront |
| Estimated first-month cost | Approximately R116 before applicable taxes and variable charges |
| Automated AI assessment allowance | Initially approximately 50 assessments per day |

These are historical planning estimates, not verified invoices, guaranteed prices or spending authorisation.

Actual account allowances and service costs must be checked before deployment.

### 8.3 Cost-control decisions

- Share vacancy discovery across compatible candidate profiles.
- Avoid duplicate provider requests.
- Deduplicate vacancies before assessment.
- Cache completed AI assessments.
- Reassess only when material inputs change.
- Use a persistent database-backed processing queue.
- Restrict automated AI consumption.
- Reserve capacity for interactive CV tailoring.
- Defer work when quotas are exhausted.
- Extend discovery intervals when required.
- Prevent automatic subscription upgrades.

## 9. Privacy, security and multi-user considerations

The initial pilot is intended for approximately 5–10 invited users.

Production requirements include:

- Independent authenticated user accounts.
- Candidate-specific data isolation.
- Private CV storage.
- Server-side API credentials.
- Minimum necessary information sent to third-party AI services.
- Explicit review of provider usage and redistribution permissions.
- Candidate data correction and deletion procedures.
- Appropriate privacy disclosures.
- Applicable POPIA compliance assessment.
- Backup and restoration procedures.

The feasibility experiments did not establish production security or legal compliance.

Implementation and pilot release require verification of these controls.

## 10. Repository structure

The original experimental Python package has been preserved as an independent subproject inside the consolidated application repository.

The experimental project retains its existing:

- Python package structure.
- Dependency configuration.
- Dependency lockfile.
- Provider integrations.
- Matching and CV tailoring scripts.
- Notification experiment.
- Local investigation evidence.

Production code belongs in the separate backend, frontend and Supabase directories at the application repository root.

### Running the experimental environment

From the application repository root:

```powershell
Set-Location .\experiments\job-source-validation
uv sync --locked
```

Verify the environment without executing live requests:

```powershell
uv run --no-sync python --version
uv run --no-sync python -c "import requests, dotenv, job_source_validation; print('Imports OK')"
```

The repository migration successfully verified the relocated Python package and its dependencies.

Individual provider, matching, tailoring and notification experiments may consume API quotas when executed.

Refer to the relevant experimental script and its configuration before running it.

### Private local configuration

API credentials must remain in the experimental project's local `.env` file.

Never commit credentials, personal candidate profiles, master CVs, private generated CVs or unreviewed raw provider responses.

Original benchmark datasets and provider responses are preserved locally. Sanitised fixtures should be prepared when required for production regression testing.

## 11. Final feasibility assessment

| Capability | Conclusion |
|---|---|
| Job discovery | Technically feasible across several complementary sources |
| Smaller-employer discovery | Supported through Headcount Labs and employer ATS integrations; lower competition remains unproven |
| AI-assisted matching | Promising, but accuracy requires improvement and safeguards |
| Email notifications | Basic email delivery successfully validated |
| Web push | Selected for MVP implementation |
| CV tailoring | Technically feasible with factual review and persistent candidate context |
| Multi-user operation | Architecturally feasible; isolation and privacy require implementation testing |
| Low-cost operation | Plausible under the proposed constraints; actual costs remain unverified |

Sufficient evidence has been collected to proceed with MVP development.

Remaining uncertainties should be addressed through implementation testing and concrete technical blockers, rather than extending the standalone feasibility phase.

## 12. Decision and progress log

| Date | Decision or milestone |
|---|---|
| 2026-12-01 | JSearch connectivity and sample retrieval validated |
| 2026-12-05 | SerpApi Google Jobs retrieval validated |
| 2026-12-07 | Dedicated LinkedIn and Indeed APIs confirmed |
| 2026-12-07 | Adzuna excluded because of trial-only allowance |
| 2026-12-07 | Startup.jobs local and remote searches tested |
| 2026-12-07 | Lever, Ashby and Greenhouse retrieval tested |
| 2026-12-09 | Headcount Labs employer-specific and targeted discovery experiments completed |
| December 2026 | Candidate benchmark and reference labels prepared |
| December 2026 | Standalone rule-based matching investigation discontinued |
| 2026-12-16 | Groq AI matching results generated and evaluated |
| December 2026 | WhatsApp and Telegram deferred; email and web push selected |
| December 2026 | Resend test email successfully delivered |
| December 2026 | AI-assisted CV tailoring feasibility demonstrated |
| December 2026 | Persistent candidate context requirements established |
| December 2026 | Infrastructure and operating cost estimates prepared |
| 2026-12-21 | MVP requirements specification prepared |
| December 2026 | Agentic development governance and custom agents established |
| December 2026 | Feasibility phase closed |
| December 2026 | Experimental project consolidated into application repository |

## 13. Application development documentation

For current production requirements, proposed architecture, implementation plans and development progress, refer to the application repository root:

- `README.md`
- `AGENTS.md`
- `TASKS.md`
- `docs/MVP_REQUIREMENTS.md`
- `docs/ARCHITECTURE.md`
- `docs/M1_PLAN.md`
- `docs/DEVELOPMENT_WORKFLOW.md`

This experimental README is retained as the historical foundation of the application.
