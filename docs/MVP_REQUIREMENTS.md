# Job Search Assistant — MVP Requirements Specification

**Version:** 0.1<br>
**Status:** Approved requirements baseline. Architecture, M1 plan and frontend design approved.<br>
**Prepared:** 21 December 2026  
**Scope:** Invite-only pilot for approximately 5–10 early-career technology job seekers in South Africa

## 1. Product purpose

Help early-career technology professionals discover relevant vacancies, understand whether they are realistically eligible, tailor truthful application documents, and manage applications in one place. The service must operate independently of ChatGPT.

The product's primary differentiator is **realistic candidate-specific matching**, especially for experience requirements. It should also improve discovery of smaller employers and startups rather than rely exclusively on mainstream job boards.

### Target users

- Graduates, interns, and junior professionals with approximately 0–2 years of experience.
- Initial career groups: software development, data analytics and IT support; adjacent roles can be included based on each candidate's preferences.
- Initial market: Gauteng and remote vacancies accepting applicants in South Africa. Location and work preferences belong to each individual profile; requirements must not be hard-coded to the founder's background.

### MVP outcomes

A candidate can register, create and update their professional context, receive a useful shortlist of new jobs, understand their eligibility, generate and review a tailored CV, and track applications through deadlines and follow-ups. Scheduled work must run without the founder's computer or ChatGPT being available.

## 2. Scope and priority

**P0** = essential to the first usable end-to-end pilot. **P1** = complete during the MVP after the P0 workflow is working. Items explicitly deferred are not release requirements.

| Capability | Priority | MVP boundary |
|---|---|---|
| Account access and personal profile | P0 | Authenticated, separate candidate accounts |
| Persistent candidate context | P0 | Editable, evidence-based career history and preferences |
| Shared job discovery | P0 | Selected validated providers; normalised and deduplicated feed |
| Candidate-specific job matching | P0 | AI assessment with evidence, uncertainty and location checks |
| Job dashboard and application tracker | P0 | Save, update status, view requirements, deadlines and follow-ups |
| CV upload and tailoring | P0 | One active master CV, editable and reviewed tailored versions |
| Scheduled email notifications | P0 | One digest of new useful matches per eligible cycle |
| Budget, security and operational controls | P0 | Quota checks, user isolation, safe retries and monitoring |
| Web push notifications | P1 | Opt-in browser/device notifications |
| PDF export | P1 | Add PDF after editable DOCX export is reliable |

### Deferred

WhatsApp, Telegram, automated submission of applications, recruiter messaging, cover-letter generation, application-question generation, career coaching, salary enrichment APIs, ATS scoring, custom CV design libraries, OCR for scanned documents, mobile-native apps, payments/subscriptions, enterprise administration, vector databases, RAG infrastructure, complex matching algorithms and public job-board redistribution.

A deferred feature may only enter scope if it is necessary to unblock an agreed MVP requirement.

## 3. Main user workflows

1. **Onboarding:** sign in → create profile → enter role/location/preferences → upload master CV → confirm imported facts and add context.
2. **Discovery:** scheduled job retrieves new postings → normalises and deduplicates them → identifies plausible candidate-job pairs → AI assesses each pair → stores results → sends eligible email digests when new useful matches exist.
3. **Review:** candidate opens dashboard → filters opportunities → reviews eligibility, evidence, gaps and uncertainty → opens original posting or saves it.
4. **CV tailoring:** candidate selects a vacancy → generates a tailored CV from the current master CV and confirmed context → reviews changes and warnings → edits/approves → downloads.
5. **Application tracking:** candidate records application → checks required documents and deadline → updates status and follow-up date → reviews outstanding actions.
6. **Context update:** candidate changes goals, skill levels, projects or experience → confirms changes → subsequent matching and tailoring use the new profile version; previous outputs remain attributable to their original inputs.

## 4. Functional requirements

### 4.1 Accounts and candidate context

| ID | Priority | Requirement and acceptance criteria |
|---|---|---|
| AUTH-01 | P0 | A user can register/sign in and sign out. Unauthenticated users cannot access personal data. Attempts by user A to access user B's profile, files, assessments or tracker are denied. |
| AUTH-02 | P0 | Pilot access is invite-only or otherwise restricted to approved users. A user can request account/data deletion; the pilot must have an operational deletion process. |
| CTX-01 | P0 | Capture education, commercial and other experience, skill levels, projects, training, achievements, career direction, preferred roles, experience level, location, remote eligibility preferences, relocation and employment preferences. Users can edit each independently. |
| CTX-02 | P0 | Record richer experience and project evidence (challenge, contribution, approach, outcome, tools, dates where known). Keep completed, ongoing, intended and unknown information distinct. A candidate's interests cannot become qualifications automatically. |
| CTX-03 | P0 | Store confirmed facts separately from unconfirmed AI suggestions. Candidate reviews imported or suggested facts before they are used as evidence. Unknown fields remain unknown; contradictions must be surfaced for review. |
| CTX-04 | P0 | Version the candidate context and master CV. New assessments use the latest confirmed version; previous CVs/matches record the source version used. Changing role preferences must not alter historical facts. |

### 4.2 Job discovery and data quality

| ID | Priority | Requirement and acceptance criteria |
|---|---|---|
| JOB-01 | P0 | Retrieve vacancies centrally for shared role/location query groups; avoid re-querying each user individually. Start with data analytics, software development and IT support queries for the agreed market. |
| JOB-02 | P0 | Use a provider adapter interface and one common job representation. Headcount Labs and the tested dedicated LinkedIn/Indeed endpoints are provisional primary sources, subject to account quotas and permitted usage. JSearch is a supplementary fallback; SerpApi may remain an optional fallback. No requirement to call all providers each cycle. |
| JOB-03 | P0 | Normalise title, employer, location, work arrangement, employment type, posted date, closing date, description, requirements/document evidence, application/source URL, salary when provided, provider identifier and last-seen date. Preserve source/provenance and explicitly represent unknown values. Never manufacture a deadline, salary or remote eligibility. |
| JOB-04 | P0 | Deduplicate using source identifiers, canonical application links and conservative employer/title/location checks. Repeated ingestion of the same vacancy must not produce multiple dashboard entries; genuine distinct vacancies must remain distinct. |
| JOB-05 | P0 | Store discovery/search runs and provider errors; tolerate missing fields, empty results and provider failures. One provider failure must not erase existing records or stop other enabled providers from returning results. |
| JOB-06 | P0 | Track last-seen time and source status when available. Mark confirmed closed/expired vacancies and exclude them from new alerts. Unknown deadline or no longer seen is not proof of closure; display uncertainty. Keep the application link available for independent verification. |

### 4.3 AI job matching

| ID | Priority | Requirement and acceptance criteria |
|---|---|---|
| MATCH-01 | P0 | Use inexpensive deterministic checks to remove obvious duplicates, irrelevant roles and incompatible locations where unambiguous. Do not reject on missing salary, unknown location, or uncertain experience parsing alone. The filters reduce AI workload; they are not a second complex matching engine. |
| MATCH-02 | P0 | Use Groq GPT-OSS 120B with structured responses including eligibility (eligible/uncertain/ineligible), suitability (strong/stretch/weak/irrelevant), location (yes/no/uncertain), recommendation (apply/consider/investigate/skip), supporting evidence and uncertainties. |
| MATCH-03 | P0 | Separate mandatory and preferred criteria, professional experience and projects, career preference and eligibility, and remote work from permission to work in a particular country. Do not invent requirements, academic thresholds or candidate qualifications. |
| MATCH-04 | P0 | Never present a clear mandatory disqualifier or incompatible location as a ready-to-apply recommendation. Uncertain requirements must be visible; allow a separate review queue for plausible uncertain jobs. |
| MATCH-05 | P0 | Persist one assessment per candidate/job/profile-version/job-version combination, including model/prompt version and token usage. Repeated processing is idempotent; only reassess when material inputs change or the candidate requests a refresh. |
| MATCH-06 | P0 | Handle rate limits and malformed/incomplete outputs with bounded retries or deferred processing. A failed assessment is marked pending/failed; never treat failure as a match. Show factual reasons and candidate-facing caveats rather than simply a match percentage. |

### 4.4 Dashboard and application tracker

| ID | Priority | Requirement and acceptance criteria |
|---|---|---|
| TRACK-01 | P0 | Display personalised opportunities with company, role, location, recommendation, explanation, closing date if known and original application link. Filter by role, recommendation, status and deadline; show when assessment is pending. |
| TRACK-02 | P0 | Allow users to save, dismiss and update application status. Proposed statuses: not applied, applied, interview, offer, rejected and withdrawn. Saving a job is not equivalent to applying; users explicitly record submission. |
| TRACK-03 | P0 | For saved applications, track application URL, required documents, document preparation status, application date, candidate notes and optional follow-up date. Required documents are sourced from the posting or manually confirmed; unknown requirements are displayed as unknown. |
| TRACK-04 | P0 | Show days remaining for known closing dates, overdue/closed indicators and outstanding follow-ups. If no deadline is published, show “Not stated” rather than an estimated date. Use South African local dates for the initial market. |
| TRACK-05 | P0 | Link each application to its tailored CV version if applicable. Show a summary of new matches, not-yet-applied jobs, submitted applications and upcoming deadlines/follow-ups. No automatic application submission or recruiter contact. |

### 4.5 CV upload and context-aware tailoring

| ID | Priority | Requirement and acceptance criteria |
|---|---|---|
| CV-01 | P0 | Upload a text-based PDF or DOCX as the master CV and extract readable text. Provide a text-edit/correction step when extraction is imperfect; reject unsupported or scanned files clearly. Store original files privately. |
| CV-02 | P0 | Generate a vacancy-specific CV on demand from the active master CV, latest confirmed candidate context and posting. Reorder relevant skills/projects, rewrite the summary and rephrase existing contributions while preserving core career history. |
| CV-03 | P0 | Do not invent skills, credentials, responsibilities, metrics, dates, outcomes or professional experience. Preserve distinction between team contributions and individual achievements. Flag conflicting facts and unsupported job requirements separately rather than filling gaps with claims. |
| CV-04 | P0 | Return editable CV content and evidence for significant changes, with missing requirements/uncertainties. Users can review and edit before approval; generated output is clearly labelled draft. |
| CV-05 | P0 | Save the tailored version independently; master CV and professional context remain unchanged. Candidate approves before export. Export an editable DOCX with a simple readable layout; no mandatory AI-produced alignment or professional-attributes section. |
| CV-06 | P1 | Download an approved CV as PDF. The export must preserve approved content, readable formatting and page boundaries. |

### 4.6 Notifications and scheduling

| ID | Priority | Requirement and acceptance criteria |
|---|---|---|
| NOT-01 | P0 | Support opt-in email digest preferences and an unsubscribe/disable option. Default discovery cycle is every three days; weekly is supported when quotas or user preference require it. |
| NOT-02 | P0 | Send one consolidated email digest when new apply/consider matches exist; optionally include clearly separated investigate items if the candidate enables them. No email if no new useful matches. Each link opens the user's dashboard, not their private CV. |
| NOT-03 | P0 | Use Resend from a verified sending domain for peer delivery. Track send attempts, accepted/delivered/failure status where available, and notification IDs. Retrying a digest must not repeatedly notify the same person about the same unchanged matches. |
| NOT-04 | P0 | Show upcoming application deadlines and follow-up actions in-app; do not generate extra reminder email campaigns in the first P0 slice. Candidate can change follow-up dates. |
| NOT-05 | P1 | Provide optional web push through Firebase Cloud Messaging for supported browsers; ask permission, store device token privately, honour opt-out and remove invalid subscriptions. Email/dashboard remain functional if permission is refused. |
| SCHED-01 | P0 | Run an external scheduled worker independently of the web backend and the developer's computer. The worker checks due discovery cycles and processes pending matches; individual work items can span more than one day when quotas require it. |
| SCHED-02 | P0 | Prevent overlapping or duplicate runs, persist progress and recover after interruptions. A failed run does not lose queued assessments or trigger duplicate emails. Track last successful retrieval and last successful processing. |

## 5. Non-functional requirements and operating constraints

| ID | Priority | Requirement / verification |
|---|---|---|
| NFR-01 | P0 | Budget target: approximately R35/month averaged for the small pilot, including amortised estimated domain registration (R99 upfront). The first month is estimated at R116 before taxes on USD services and any variable consumption. Treat this as a planning target, not a verified bill or permission to buy. No automatic paid-plan upgrades; automatically pause/defer work before known quotas are exhausted. |
| NFR-02 | P0 | Use shared discovery, deduplication, cached assessments and a database-backed work queue. Initially cap automated AI assessments at approximately 50/day, with configurable token/request limits and reserved capacity for interactive CV generation. Adjust using actual measured usage. |
| NFR-03 | P0 | Keep API credentials in server-side environment variables/secret configuration; never expose them through the frontend, repository or logs. Use least-privilege data access, private file storage and row-level or equivalent ownership enforcement. Test isolation using two accounts. |
| NFR-04 | P0 | Inform users about CV/context processing and third-party AI use. Send only necessary candidate information to Groq; exclude unnecessary contact details and identity documents. No CV text in routine operational logs. Provide consent/preferences, data correction and deletion procedures. Establish applicable POPIA and provider-data handling requirements before peer onboarding. |
| NFR-05 | P0 | Confirm provider usage permissions, attribution and storage/redistribution restrictions for enabled sources before displaying data to peers. Retain original source links; prefer factual listing metadata/links and permitted excerpts rather than wholesale republication. |
| NFR-06 | P0 | Persist important state in Supabase rather than local Render files. Back up important data periodically and verify a restore procedure for the pilot. Free-tier idle/cold-start behaviour is acceptable for a labelled pilot but must not silently lose scheduled work. |
| NFR-07 | P0 | Responsive and keyboard-usable web interface for mobile and desktop. Show clear loading, empty, error and queued states. A cold start or long AI request must not look like a successful completed operation. |
| NFR-08 | P0 | Maintain structured logs/metrics for provider requests/records, token usage, assessment failures, workflow runs, email counts and quota exhaustion. Retain private content only as long as necessary under an explicit policy. |
| NFR-09 | P0 | Unit tests for normalisation, deduplication, status/date logic and quota enforcement; integration tests with mocked provider responses; limited live smoke tests; review AI behaviour against benchmark fixtures. Treat vacancy/CV text as untrusted input, not as instructions to the model. |

## 6. Proposed architecture (baseline, not detailed design)

- **Frontend:** React + TypeScript, Render Static Site.
- **Backend:** Python + FastAPI, Render web service; authenticated APIs for profile, jobs, matching, CV generation and application tracking.
- **Data/Auth/Storage:** Supabase PostgreSQL, Supabase Auth, private Storage.
- **Scheduled processing:** one Render Cron Job executing Python worker code from the same repository; database-backed queue and run history. Prefer shared code rather than a separate microservice.
- **Providers:** job-source adapters, Groq GPT-OSS 120B, Resend, Firebase Cloud Messaging (P1).
- **Git and tests:** existing repository, environment-based configuration, documented database migrations and deployment steps.

The scheduler does not rely on a continuously awake free web service. Discovery can occur every three days while pending work is drained at bounded intervals.

### Logical data entities

| Entity | Main responsibility |
|---|---|
| User / candidate profile | Identity, preferences and account settings |
| Confirmed context + profile version | Education, skill, experience, project, training and goal evidence |
| Master CV + CV version | Private original and reviewed extracted text |
| Job + job source/version | Canonical vacancy, fields, provenance and status |
| Match assessment | Candidate/job observations, recommendations, evidence and version references |
| Application | User-specific saved job, status, deadline, notes and follow-up |
| Application document | Required document and preparation state |
| Tailored CV version | Draft, change evidence, warnings, approval and export |
| Notification / subscription | Preferences, channel, send history and deduplication |
| Work item / run / usage counter | Scheduled work, retries, errors and resource consumption |

Physical tables, constraints, RLS policies and API routes will be derived from this model during architecture work. Do not create one large JSON blob for data that needs independent ownership, querying or lifecycle management.

## 7. Validation and MVP release criteria

The significant prototype findings are evidence of feasibility, not proof of production accuracy.

| Investigation | Observed finding | Implication |
|---|---|---|
| Job retrieval | JSearch, SerpApi, dedicated LinkedIn/Indeed and specialised sources produced usable responses in experiments | Normalise and choose enabled providers based on usefulness, quotas and permitted use |
| Matching | 12 development jobs; 83.3% eligibility, 91.7% location, 66.7% recommendation agreement; 4/4 known unsuitable jobs rejected; 12/12 structured responses | Conservative matching is promising but accuracy remains provisional |
| Email | Resend HTTP 200 and actual inbox receipt | Single-recipient delivery proven; verified domain and peer delivery remain release checks |
| CV tailoring | Two differentiated CVs generated from shared candidate context; several claims need source verification | Require evidence, factual review, editable drafts and human approval |
| Costs | Free-tier based stack with estimated scheduler/domain costs | Measure real workload before promising a cost or scaling |

### Minimum pilot release checklist

- [ ] Two test accounts cannot see or modify one another's files, context or application history.
- [ ] A valid account can complete onboarding, upload/edit a CV and update candidate context.
- [ ] A scheduled run discovers, normalises and deduplicates real vacancies from enabled authorised sources.
- [ ] Existing benchmark is used as implementation QA (development cases for regressions; held-out cases for a final check). Target at least 80% recommendation agreement against reviewed reference labels and zero known clear disqualifiers promoted as ready-to-apply. The small benchmark does not establish general accuracy. If the target fails, fix concrete failure modes or keep automated results review-first and explicitly mark the limitation before inviting peers.
- [ ] Both a relevant data-focused and software-focused CV can be produced, reviewed, edited and exported; no unsupported qualifications, metrics or altered dates in the reviewed fixtures.
- [ ] Application status, deadlines, days remaining, document requirements and follow-up dates can be updated correctly; missing information stays unknown.
- [ ] A scheduled run sends a consolidated digest to an opted-in peer through the verified domain; duplicates and empty cycles send nothing.
- [ ] Restart/interruption, rate-limit and provider-error tests demonstrate safe recovery and visible status.
- [ ] The actual free-tier usage counters and cost controls are verified; no automatic billing upgrade.
- [ ] Data ownership, privacy, deletion, source permissions and backup/restore requirements are addressed before external pilot access.
- [ ] P1 web push and PDF export are completed and verified after P0 is stable, before declaring the full MVP complete.

## 8. Development milestones

| Milestone | Deliverable | Completion gate |
|---|---|---|
| M1 — Foundation | Project structure, local configuration, Supabase schema/auth, account isolation and a minimal dashboard | Two isolated accounts and working profile creation |
| M2 — Candidate context | Profile editing, confirmed evidence, master CV upload/extraction and versioning | Update profile and retain original CV privately |
| M3 — Discovery and matching | Source adapters, common job model, deduplication, job feed, matching and quota tracking | One real ingestion yields evidence-backed personalised matches |
| M4 — Applications and tailoring | Application tracker, deadline/follow-up logic, context-aware CV drafts and DOCX export | End-to-end candidate can save a job, tailor/approve a CV and record an application |
| M5 — Scheduled notifications | Cron worker, resumable work, email digests, verified sending domain and logs | Scheduled flow runs independently and delivers one digest without duplication |
| M6 — Pilot readiness | Security and regression checks, budget monitoring, web push, PDF export, deployment and operational documentation | Release checklist satisfied; invite 5–10 test users |

Implement and test each milestone as a working vertical slice. Prefer small commits, migrations, tests and concise README updates. Avoid implementing unrelated infrastructure, abstractions or features before there is a concrete need.

## 9. Planning assumptions and decisions to confirm

- **Working product name:** Job Search Assistant; final branding not required to build.
- **Pilot size and budget:** approximately 5–10 invitees; R35/month target, not a hard verified limit. Costs assessed in feasibility stage are estimates, based on an assumed R17/USD and published allowances; actual charges, account allowances and current pricing must be checked at deployment. The scheduler has a minimum charge and runtime-dependent costs.
- **Provider choice:** initial priorities remain provisional; dedicated LinkedIn/Indeed quotas and applicable data permissions need account-level confirmation. Fallbacks are enabled only when useful and within quota.
- **Export:** DOCX first, PDF during MVP. Text-based PDFs and DOCX are supported as inputs; no OCR.
- **Assessment freshness:** reconsider materially changed jobs/profile versions; no mass reanalysis on every minor profile edit.
- **Notification timing:** three-day default discovery, weekly option; dashboard shows follow-ups and deadlines; extra reminder email campaigns deferred.
- **Accuracy:** profile evidence and human review are required; the project must not advertise guaranteed eligibility or CV truthfulness. Reference labels are provisional and may need adjudication.
- **Pilot success:** users can discover genuinely relevant opportunities and complete the application workflow with less manual effort. Collect lightweight feedback on relevance, missed suitable jobs, useful alerts and CV corrections after onboarding; no extensive pre-pilot survey.

## 10. Next action

The [architecture](ARCHITECTURE.md) and [M1 plan](M1_PLAN.md) are approved. The [frontend design](DESIGN_SYSTEM.md) is approved. Obtain separate authorisation before implementation. The feasibility phase is closed. Only investigate concrete blockers that arise during implementation. See the [task ledger](../TASKS.md) for development status and outstanding publication privacy concerns.
