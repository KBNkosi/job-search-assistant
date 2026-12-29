# Agent-assisted engineering workflow

This is a human-led workflow. The seven project-local Codex roles are reusable; the primary session coordinates them. They are not separate applications or subscriptions and do not automatically run in sequence merely because TOML files exist. Use a short task request and explicit approval checkpoints.

## Stages

| Stage | Owner | Expected output |
|---|---|---|
| 1. Plan | Architect; Designer for UI | Requirement-linked plan, file boundaries, alternatives, tests and risks |
| 2. Approve | Human | Explicit implementation approval or requested changes |
| 3. Build | Developer (one writer) | Focused diff, tests and initial walkthrough |
| 4. Review | Code reviewer | Concrete defects/risks and verdict |
| 5. Fix and verify | Developer, reviewer, QA | Targeted fixes; actual regression and behavior test evidence |
| 6. Security | Security auditor when relevant | Ownership/auth/privacy/secrets/AI risks; blocking findings addressed |
| 7. Accept | Human | Final explanation, manual verification, acceptance |
| 8. Release | Deployment engineer when relevant | Approved CI/deploy plan, verified deployment/rollback only after separate authorization |

Review can challenge an architectural decision but cannot approve a change. Record material decisions in an ADR after approval. Do not run reviewers concurrently with implementation in the same files. Do not send all seven roles on each task. A second independent check is useful when it finds concrete problems, not when it repeats the first agent's report.

## Task sizing

- Small correction: short plan, limited implementation, relevant checks.
- Feature: plan and approval; code review, QA; security/design as applicable.
- Cross-cutting or sensitive feature: architecture and appropriate security review before implementation; independent review and release gate.

## Learning checkpoints

Before code: what problem is solved, where it fits, files affected, important dependencies and why, relevant trade-offs, acceptance tests.
After code: explain execution/data flow, important functions/classes and imports, error handling, test and debug commands. Show useful snippets and file references, not a dump of every file. Offer a manual verification step the owner can perform. If asked to teach a concept, do not continue coding without answering it.

## Definition of done

- Approved task and requirements satisfied; no unrelated changes.
- Tests actually executed where possible, results captured honestly; unresolved/unverified items identified.
- Blocking review/security issues fixed or escalated; no weakening of controls.
- Code walkthrough delivered and owner accepts.
- Task ledger and changed decisions/docs updated; suggested small commit.
- Committing, pushing, deploying, provisioning, paying, and sending actual notifications remain separately authorized actions.

## Context and progress

Use `docs/MVP_REQUIREMENTS.md` as the approved-scope baseline once reviewed by owner. Create `docs/ARCHITECTURE.md` during architecture planning, and `docs/DESIGN_SYSTEM.md` after the owner accepts the frontend design. Do not assume missing documents are approved. `TASKS.md` tracks current milestone; use `docs/TASK_TEMPLATE.md` for material work items. Avoid duplicating details across documents. Store only approved decisions and concise evidence, never secrets or real CV contents.

## Security configuration caveat

Custom agents inherit the parent Codex permissions. Role instructions such as "do not edit" are behavioral constraints, not independent sandboxes. Use a read-only parent permission mode for planning/review-only sessions where appropriate; use restricted workspace-write mode for approved local edits. Keep approval prompts for external or sensitive operations. Do not use unrestricted execution for convenience. No hooks or automatic deployment are configured in the starter.
