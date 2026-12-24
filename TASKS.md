# MVP task ledger

Kenny approved the [MVP requirements](docs/MVP_REQUIREMENTS.md) version 0.1 as the baseline. This approval covers requirements only. No implementation milestone is marked complete. Prototype investigations preceded this ledger.

| Milestone | State | Completion gate |
|---|---|---|
| M1 — Foundation | Architecture and plan proposed, awaiting Kenny's approval | Local app, migration/auth and two isolated test accounts with a minimal profile |
| M2 — Candidate context | Not started | Editable confirmed evidence, private master CV, versioning |
| M3 — Discovery and matching | Not started | One real authorised ingestion, deduplication and evidence-based personalised matching |
| M4 — Applications and tailoring | Not started | Save job, review/edit/export tailored CV, track application and dates |
| M5 — Scheduled notifications | Not started | Independent scheduled run, resumable work and non-duplicate opted-in email |
| M6 — Pilot readiness | Not started | Security/QA, budget controls, web push, PDF export and approved deployment |

## Current development status

Feasibility is complete. The application is in active development at the planning stage. Review [the architecture proposal](docs/ARCHITECTURE.md) and [M1 implementation plan](docs/M1_PLAN.md) before implementation. Both await Kenny's approval. No M1 code or runtime checks have been completed.

During M1, verify database policies with synthetic accounts independently of FastAPI. Cover direct Data API access, revoked membership and residual access-token lifetime. The workspace observations in the proposals predate repository integration.

## Completed repository preparation

- The owner accepted the migration and privacy remediation. The sanitised repository is the primary workspace. A fresh GitHub clone at `341af04` verified all 15 development commits and 33 tracked files. The five historical datasets and personal email were absent from the rewritten branch.
- The original history and experimental evidence remain in private recovery storage. The primary workspace excludes all 24 local evidence files and the experimental `.env` from Git.
- The independent Python 3.13.5 environment was rebuilt with `uv sync --locked --offline`. Imports passed, all seven Python files compiled and the dependency lock remained unchanged.
- The [feasibility report](experiments/job-source-validation/README.md) records the completed investigation. The [root README](README.md) summarises the findings and distinguishes experiments from the proposed application.

## Outstanding publication privacy concern

The repository remains private. During the portfolio review, GitHub still resolved pre-rewrite commit identifiers through authenticated requests for a harmless file. The check did not establish anonymous access or retrieve the historical candidate data. Kenny acknowledged this residual risk. Application development may proceed through the normal approval process while publication review remains open.

- Before a public visibility decision, request GitHub Support review of retained references and cached objects, then recheck historical access and document the outcome. Keep private data out of the request.
- Keep provider payloads and candidate information private. Verify provider usage permissions before integrating sources and redact response logging before reusing the matching and email scripts (NFR-03, NFR-04, NFR-05, NFR-09).
