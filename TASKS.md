# MVP task ledger

Kenny approved `docs/MVP_REQUIREMENTS.md` version 0.1 as the requirements baseline in this session. This approval covers requirements only. No implementation milestone is marked complete. Prototype investigations preceded this ledger.

| Milestone | State | Completion gate |
|---|---|---|
| M1 — Foundation | Architecture and plan proposed, awaiting Kenny's approval | Local app, migration/auth and two isolated test accounts with a minimal profile |
| M2 — Candidate context | Not started | Editable confirmed evidence, private master CV, versioning |
| M3 — Discovery and matching | Not started | One real authorised ingestion, deduplication and evidence-based personalised matching |
| M4 — Applications and tailoring | Not started | Save job, review/edit/export tailored CV, track application and dates |
| M5 — Scheduled notifications | Not started | Independent scheduled run, resumable work and non-duplicate opted-in email |
| M6 — Pilot readiness | Not started | Security/QA, budget controls, web push, PDF export and approved deployment |

## Current task

Review [the architecture proposal](docs/ARCHITECTURE.md) and [the M1 implementation plan](docs/M1_PLAN.md). Neither is approved. No implementation has started.

The security auditor identified direct Data API access, revoked membership and residual access-token lifetime as design risks. Verify database policies with synthetic accounts independently of FastAPI during M1. No M1 runtime checks have been performed. The starter is now integrated into the existing repository on main. The workspace observations in the original proposals predate integration.

## Repository preparation before M1

Local migration completed for owner review on the existing main branch at `d75ebc6` (14 commits). The root README describes the current workspace. The approved requirements and proposed architecture and plan are unchanged.

- Preserved the independent uv project and verified the eight relocated files against HEAD. A private backup outside Git was checksum-verified before changes.
- Rebuilt the environment offline using `uv sync --locked --offline` with Python 3.13.5. The lockfile is unchanged. Imports passed and all seven Python source files compiled.
- QA passed 34 ignore checks. Only 11 intended experimental files were visible. Review found historical matching data and scripts that can print responses. Review history before sharing and redact logging before reuse (NFR-03, NFR-04, NFR-05, NFR-09).
- No external experiments, M1 tests, staging or release actions were performed.
