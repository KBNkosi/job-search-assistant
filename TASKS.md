# MVP task ledger

Kenny approved the [MVP requirements](docs/MVP_REQUIREMENTS.md) version 0.1 as the baseline. Kenny also approved the technical architecture and M1 plan with [two clarifications](docs/decisions/ADR-001-sessions-and-cv-versions.md). No implementation milestone is marked complete. Prototype investigations preceded this ledger.

| Milestone | State | Completion gate |
|---|---|---|
| M1 — Foundation | Step 1 approved. Step 2 pending approval | Local app, migration/auth and two isolated test accounts with a minimal profile |
| M2 — Candidate context | Not started | Editable confirmed evidence, private master CV, versioning |
| M3 — Discovery and matching | Not started | One real authorised ingestion, deduplication and evidence-based personalised matching |
| M4 — Applications and tailoring | Not started | Save job, review/edit/export tailored CV, track application and dates |
| M5 — Scheduled notifications | Not started | Independent scheduled run, resumable work and non-duplicate opted-in email |
| M6 — Pilot readiness | Not started | Security/QA, budget controls, web push, PDF export and approved deployment |

## Current development status

Feasibility is complete. The [architecture](docs/ARCHITECTURE.md) and [M1 plan](docs/M1_PLAN.md) are approved. Kenny completed the [frontend design checkpoint](docs/M1_PLAN.md#frontend-design-approval-checkpoint) by approving Option 1 with the dashboard styling from Option 3. The [design system](docs/DESIGN_SYSTEM.md) records the decision. M1 remains limited to sign-in, profile setup and a minimal dashboard with an editable display name and sign-out. Kenny authorised Step 1 only. Stop for review before Step 2.

### M1 Step 1 — Local environment

- [Setup and verification](docs/LOCAL_DEVELOPMENT.md) uses local app processes and a dedicated, owner-confirmed Supabase Free project under [ADR-002](docs/decisions/ADR-002-hosted-development.md). Only synthetic test data is allowed (NFR-03, NFR-09).
- Passed 21 backend and 15 frontend tests, TypeScript checking and Vite configuration verification. Both validators enforce the same approved project. Independent review found no blocking issues.
- A read-only Auth settings check returned HTTP 200. Public signup was enabled. Disable it and verify denial in Step 2 before creating test accounts. No hosted settings changed. Migrations, sign-in and isolation remain unverified.

During M1, verify database policies with synthetic accounts independently of FastAPI. Cover direct Data API access, revoked membership and residual access-token lifetime.

## Completed repository preparation

- The owner accepted the migration and privacy remediation. The sanitised repository is the primary workspace. A fresh GitHub clone at `341af04` verified all 15 development commits and 33 tracked files. The five historical datasets and personal email were absent from the rewritten branch.
- The original history and experimental evidence remain in private recovery storage. The primary workspace excludes all 24 local evidence files and the experimental `.env` from Git.
- The independent Python 3.13.5 environment was rebuilt with `uv sync --locked --offline`. Imports passed, all seven Python files compiled and the dependency lock remained unchanged.
- The [feasibility report](experiments/job-source-validation/README.md) records the completed investigation. The [root README](README.md) summarises the findings and distinguishes experiments from the proposed application.

## Outstanding publication privacy concern

The repository remains private. During the portfolio review, GitHub still resolved pre-rewrite commit identifiers through authenticated requests for a harmless file. The check did not establish anonymous access or retrieve the historical candidate data. Kenny acknowledged this residual risk. Application development may proceed through the normal approval process while publication review remains open.

- Before a public visibility decision, request GitHub Support review of retained references and cached objects, then recheck historical access and document the outcome. Keep private data out of the request.
- Keep provider payloads and candidate information private. Verify provider usage permissions before integrating sources and redact response logging before reusing the matching and email scripts (NFR-03, NFR-04, NFR-05, NFR-09).
