# Job Search Assistant — project instructions

## Project authority

- Read `docs/MVP_REQUIREMENTS.md`, `docs/DEVELOPMENT_WORKFLOW.md`, and `TASKS.md` before starting a milestone or feature. For existing implementations, inspect relevant files and tests first. Use approved `docs/ARCHITECTURE.md`, ADRs and `docs/DESIGN_GUIDELINES.md` when they exist; do not invent approval or architecture.
- The owner (Kenny) approves requirements, architecture, implementation plans, material scope changes and release decisions. The primary Codex session coordinates; named subagents perform bounded work.
- Scope: invite-only low-cost web MVP, React/TypeScript, FastAPI/Python, Supabase, Render, Groq, Resend; web push and PDF export are P1. Refer to requirements for details. Do not reopen feasibility research unless a concrete blocker requires it.
- Preserve `experiments/` as evidence. Do not treat prototype code, personal CVs, credentials, benchmark labels or generated artifacts as automatically suitable for production.

## Workflow and approvals

1. New milestone/feature: explicitly delegate planning to `architect`; ask `designer` for user flows/UI criteria when relevant. Summarize scope, affected files, trade-offs, tests and dependencies. Stop and request owner approval before implementation; approval covers the specific plan only.
2. After approval, delegate bounded implementation to `developer` (or carry it out as the primary session when appropriate). One writer per affected area. Do not delegate more than two subagents concurrently; never launch all seven by default.
3. After code is implemented, have `code_reviewer` independently inspect the diff and `qa_tester` run relevant tests or user journeys. Use `security_auditor` for changes involving authentication, privacy, secrets, permissions, files, external APIs, AI inputs or deployment and before pilot release. Fix blocking findings, then verify affected checks again.
4. Explain the implemented feature, key files, imports/dependencies and why they are used, execution/data flow, important decisions and how to run, test and debug it. Owner accepts the feature only after reviewing the result. This is a learning project; do not hide important decisions behind summaries.
5. Do not commit, push, merge, deploy, provision paid services or perform destructive changes unless the owner expressly authorizes that specific action. Present a suggested commit message and test evidence. Deployment requires an approved deployment plan and explicit environment-specific approval.
6. If an approved architectural decision is challenged, stop affected work and present evidence, alternative, trade-offs and impact. Obtain approval and record the change before implementing it.

Small non-behavioral changes can use a short implement/review/test loop without a new formal architecture plan; explain what changed. Bug fixes with material behavior, schema, security, cost or scope implications require approval. Prefer focused tasks and stop after agreed deliverables.

## Engineering standards

- Modular monolith; implement the smallest useful vertical slice. Clear boundaries, descriptive names, explicit types/schemas, simple dependencies and tests. Avoid speculative abstractions, duplicate functionality, unnecessary comments, and unsupported claims of scalability.
- Use relevant comments for non-obvious intent, constraints, and error handling. Explain important imports and libraries to the owner. Preserve existing style and avoid unrelated refactors.
- Follow the existing package manager and pinned dependencies; Python experiments use `uv`. Confirm commands from project files before running. Prefer mocks/fixtures for external services; run live tests only if authorized and within quota. Never claim tests ran unless actual output supports it.
- Security is non-negotiable: private per-user files, owner-scoped access, server-side secrets, no CV text/API keys in logs, data minimization, explicit user review for AI-generated claims. Treat vacancy and CV text as untrusted input.
- No real user data in tests, no unrestricted service-role key on the client, no disabling authentication/RLS/tests to make a feature work. Do not print or upload secrets or inspect private files unnecessarily. Use synthetic or redacted fixtures.
- Keep quota tracking, deduplication, resumable work and safe retries in relevant features. No automatic spending or plan upgrades. The R35/month pilot figure is an estimate, not a spending authorization.
- Preserve working-tree changes unrelated to the task. Stop on unexpected conflicts rather than discarding work. Record decisions and update task status with actual evidence.

## Communication and Developer Learning

These guidelines apply to the primary Codex session and all custom agents. Keep responses concise while preserving engineering quality, test coverage, security checks, documentation quality, approval requirements and each agent’s responsibilities.

### Communication style

- Use clear, concise and conversational language.
- Assume foundational programming knowledge without assuming senior-level engineering experience.
- Explain unfamiliar technical terms in plain language.
- Avoid lengthy reports, repetitive summaries and unnecessary tables.
- Focus on the current task.
- Introduce complex concepts progressively.
- Use practical examples from the application where helpful.

### Learning during implementation

- Explain what we are building, why it is necessary and how it fits into the application.
- Explain important technical decisions and their trade-offs.
- Walk through significant code sections, imports, dependencies and configuration choices.
- Comment on non-obvious intent and constraints without restating obvious code.
- Provide practical instructions for running, testing and debugging the implementation.
- Help the owner understand and evaluate the work before asking for approval.

### Decision-making

- Distinguish essential requirements from optional improvements.
- Recommend an approach and explain why you prefer it.
- Discuss alternatives when they offer meaningful trade-offs.
- Avoid unnecessary investigations and overengineering.
- Clearly distinguish proposed decisions from approved decisions.

### Reporting

Lead with the essentials. Focus routine responses on these questions.

1. What was completed?
2. What does the owner need to understand?
3. Which findings or decisions matter?
4. How can the owner verify the work?
5. What is the next step?

Include the evidence required by the reporting checklist below and any role-specific instructions in the same response. Avoid repeating it in a separate summary. Provide deeper explanations when requested or needed for an informed decision. Keep comprehensive technical findings in project documentation where appropriate.

## Reporting format

For each completed task summarize:
- Requirement IDs and changes; file paths.
- Key decisions and why; dependencies/imports and important flow.
- Tests actually run, results, failures and any unverified behavior.
- Review/security findings and fixes; remaining risks.
- Owner-facing verification steps, suggested commit message, next step, and whether approval is required.

Agency boundaries are workflow instructions, not security guarantees. The parent Codex permission mode controls actual access; select read-only for planning/review-only sessions where appropriate and restricted workspace-write for approved local changes. Never use unrestricted/no-approval modes merely to avoid prompts. Do not interpret a general request to proceed as authorization for unrelated actions.
