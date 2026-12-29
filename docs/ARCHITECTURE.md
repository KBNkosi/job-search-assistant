# Job Search Assistant technical architecture v0.1

**Approved by Kenny** with the [session and CV version decisions](decisions/ADR-001-sessions-and-cv-versions.md). The [M1 plan](M1_PLAN.md) is approved. Frontend design, implementation start and release remain separate decisions. Later entities describe future responsibilities.

## One application, two Python entry points

| Component | Responsibility and boundary |
|---|---|
| React + TypeScript on Render Static Site | Accessible forms, navigation, session state and editable drafts. Talk directly to Supabase Auth for identity and to FastAPI for product operations. Never hold provider secrets or decide ownership. |
| FastAPI on Render | Validate requests and responses, enforce admission, coordinate business rules and access Supabase as the requesting user. Handle interactive CV requests separately from scheduled work. |
| Supabase | Auth owns credentials. PostgreSQL enforces access, relationships and uniqueness. Private Storage holds versioned source files. No durable state on Render disks. |
| Render Cron Job | Run a bounded Python command importing the same application services as the API. Process due work even when the web service sleeps. No scheduler inside a web process. |
| External adapters | Translate permitted vacancy sources into a common representation, send limited structured requests to Groq and deliver opted-in notifications via Resend. Only adapters know provider-specific formats and failure codes. |

Sharing a Python package keeps validation and quota rules consistent. Separate processes allow independent schedules and credentials. A database queue avoids another paid service but requires careful locking and recovery. Reconsider only if measured backlog exceeds the pilot's processing window despite available quotas.

### Development environment

[ADR-002](decisions/ADR-002-hosted-development.md) designates a separate hosted Supabase Free project for development. The browser and API still run on loopback. Both require the exact development origin from an independently approved project reference. Production must use a separate environment. Keep tests synthetic and migrations in source control. See the [setup guide](LOCAL_DEVELOPMENT.md).

### Repository layout

| Path | Contents |
|---|---|
| `frontend/src/` | App shell, auth session, typed API client and feature screens with colocated component tests |
| `backend/app/` | FastAPI entry point and settings, request authentication and small feature modules. Add provider adapters and a worker entry point when needed. |
| `backend/tests/` | Unit, API and hosted development integration tests with synthetic fixtures |
| `supabase/` | CLI configuration, ordered SQL migrations, access policies and synthetic fixture instructions |
| `docs/`, `TASKS.md` | Proposals, approved decisions, verification evidence, operating procedures and status |

Keep the independent feasibility project under `experiments/` separate from the application. Do not import prototype data or credentials. Start with one API client and explicit schemas. Add code generation only if contract drift becomes a recurring issue.

## Identity and data access

**AUTH-01/02, NFR-03/04.** The owner admits specific Auth UUIDs. Disable public registration, anonymous access and unused identity providers. Use pre-created synthetic password accounts in the dedicated development project. Before peer access, verify an owner-issued invitation and password setup/recovery flow with exact redirect allowlists, expiring links and no shared passwords. A valid identity alone grants no profile access.

1. The browser signs in with Supabase Auth using a publishable key. During local M1 only, keep sessions in memory and disable persistent storage and URL session detection. Reload requires sign-in. Before onboarding any pilot user, design, review and verify secure persistent sessions, including expiry, sign-out, revocation and account switching. This reduces shared-device exposure but scripts running in the page can still read live tokens. Render text as text, restrict script sources and avoid third-party scripts.
2. FastAPI sends the bearer token to Supabase Auth's user endpoint for validation on each protected request. Use the verified user ID only. Query active membership with that same bearer token. Fail closed if verification or lookup fails. This adds network latency but avoids managing signing keys or trusting decoded claims.
3. Use request-local authorization headers and a publishable key for PostgREST. Never share mutable user sessions across requests. Row-level security (RLS) applies even when callers bypass FastAPI and call Supabase directly. Therefore database constraints and policies must enforce all security-critical rules. Protect privileged workflows behind restricted database functions or unexposed tables.
4. On sign-out invalidate refresh access, clear local state even on failure and discard late responses. An already issued access token may outlive sign-out until expiry. Use a short tested lifetime and disable membership for immediate denial of subsequent protected data requests. Recheck membership at each data operation. Keep private responses out of caches.

Review the Supabase guidance on [Data API security](https://supabase.com/docs/guides/api/securing-your-api) and [session lifetimes](https://supabase.com/docs/guides/auth/sessions) when validating the development configuration.

### Logical data model

Use UUID primary keys, foreign keys and database constraints. Use UTC timestamps for events and South African local calendar dates for date-only deadlines. Preserve unknowns as null with evidence where available. Use JSON only for bounded structured details such as an immutable evidence snapshot, keeping ownership, searchable fields and lifecycle state relational.

| Relationships | Invariants and requirement links |
|---|---|
| Auth user → zero or one pilot membership and zero or one profile | M1 only. User ID is each row's primary key. Owner controls admission. Profile starts with a display name. |
| Profile → many context entries, profile versions and master CV versions | CTX-01–04, CV-01. Keep skills, education, experience, projects and preferences independently editable. Separate unconfirmed suggestions. Snapshot confirmed evidence on material changes. One active master per owner. |
| Job → many source records and job versions | JOB-01–06. Shared authorised metadata only. Unique provider plus source ID where known. Canonical links and conservative matching avoid false merges. Preserve provenance, last seen and explicit closure. |
| Profile version × job version → assessment | MATCH-01–06. Unique owner, job and version combination. Store model, prompt revision, evidence, uncertainties, status and usage. Explicit refresh updates the same assessment with attempt history. |
| Owner + job → application → required documents and optional tailored CV reference | TRACK-01–05. One tracker record per pair. Separate saved state from application status. Store notes, deadline and follow-up independently. |
| Owner → tailored versions → master, context and job versions | CV-02–06. Each tailored CV version must reference the exact master CV, candidate context and job posting versions used to generate it. Preserve those links when newer inputs arrive. Preserve draft, evidence, warnings and explicit approval. Edits invalidate approval. Generate DOCX from the approved version, add PDF in P1. |
| Owner → preferences, subscriptions and digest deliveries | NOT-01–05. Track attempts, delivery IDs and unique digest items per owner, channel and unchanged assessment. |
| Run → work items and attempts, usage counters by provider and window | SCHED-01/02, NFR-01/02/08. Persist leases, due times, retries and quota reservations. Keep operational tables private. |

For user-owned children, use composite foreign keys including owner ID so an otherwise valid reference cannot point into another account. Apply active membership and owner checks to both old and new rows. Shared jobs never contain private notes. Restrict writes to ingestion. Keep credentials, raw provider responses and operational tables outside client access.

## Processing and privacy

- **Discovery and matching.** On each worker invocation, claim due work atomically with short transactions and expiring leases. Use unique cycle keys, bounded batches and lease checks on completion. Do network calls outside locks. Default discovery every three days with weekly support. Drain pending work independently. Start with one authorised useful source from JOB-02 after account checks. Add fallbacks only within quota. Isolate provider errors. Filter only clear incompatibilities before Groq GPT-OSS 120B. Validate structured results, reject unsupported claims and keep failed assessments pending or failed.
- **Worker authority.** Use a dedicated restricted database role with execute access only to narrowly scoped claim, input and completion functions. Bind operations to a valid lease and owner, recheck admission and consent, restrict returned fields and deny general table access. For elevated functions fix the search path, qualify objects, revoke public execution and use a least-privileged owner. Verify hosted connectivity and grants before introducing the worker. A compromised worker could still read assigned inputs.
- **Cost and delivery.** Reserve request and token capacity atomically before calls, including interactive use. Start near 50 automated assessments/day with interactive headroom. Defer on insufficient or unknown capacity. Back off on rate limits and cap retries. Recheck opt-in and eligibility before sending one nonempty digest through a verified domain. Persist a stable delivery key before sending. Reconcile ambiguous sends before retrying. Add optional FCM device subscriptions in P1.
- **CV handling.** Limit size and validate type and content. Parse text PDFs and DOCX under resource limits, reject scans and allow correction. Use private owner-prefixed random paths, active-owner Storage policies and authenticated downloads. Prevent overwrites and cross-owner listing. Treat vacancy and CV text as untrusted data. Send only necessary evidence after disclosure and consent, omit contact and identity details, validate output and require human review before export.
- **Operations.** Record counts, timing, opaque correlation IDs and safe error categories only. Exclude tokens, bodies, CVs, private URLs and contact details from application and infrastructure logs. Before peers, document retention, provider terms, POPIA review and a verified deletion process. Verify requester identity, disable access, revoke sessions, cancel work, remove private objects and dependent records, then remove identity. Track provider deletion limits and prevent restoration of deleted data from backups. Test database and object recovery separately.

## Dependencies beyond M1

Evaluate pypdf for text extraction and python-docx for reading and generating editable documents against synthetic layouts in M2/M4. Select a PDF renderer only after the DOCX layout is reliable. Consider Psycopg 3 for restricted worker transactions and database functions, keeping database credentials out of the web process. Reuse HTTPX for small provider adapters unless an official SDK materially simplifies authentication or delivery. Defer installation until each capability has tests and an approved scope to limit maintenance and exposure.

## Verification and release boundaries

Follow [M1 checks](M1_PLAN.md) first. For later slices use unit tests for deduplication, unknown dates, status transitions and quota races. Mock adapters for outages, malformed results and ambiguous delivery. Exercise concurrent claims, expired leases, restart recovery, two-user isolation for every new table and Storage operation, and keyboard/mobile journeys. Use synthetic or redacted fixtures. Live checks need separate authorization and quota.

Before release apply [the full checklist](MVP_REQUIREMENTS.md#7-validation-and-mvp-release-criteria), including held-out matching evaluation (target ≥80% recommendation agreement and zero clear disqualifiers promoted), truthful reviewed CV exports, verified peer delivery, recovery, cost and security review. If matching falls short, correct the failure modes or explicitly limit results to review-first use. R35/month is an estimate. Confirm pricing, permissions and quotas before provisioning. Web push and PDF follow stable P0 and precede full MVP completion.
