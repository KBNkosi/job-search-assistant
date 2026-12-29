# M1 — Local foundation and account isolation v0.1

**Plan approved by Kenny** with the [architecture clarifications](decisions/ADR-001-sessions-and-cv-versions.md). Step 1 is complete and approved. Step 2 awaits approval. See the [local setup guide](LOCAL_DEVELOPMENT.md). Kenny approved the [frontend design system](DESIGN_SYSTEM.md) separately.

**Goal.** Two admitted synthetic users can sign in, create and edit their own display name, return to a minimal dashboard and sign out without exposing each other's data. Covers AUTH-01 for M1 resources, admission under AUTH-02, NFR-03/07 and relevant NFR-04/09 checks. A display name exercises persistence without collecting career history. CTX-01–04, actual peer invitations and deletion operations, CVs, jobs, worker, provider calls and deployment remain outside M1. AUTH-02 stays open until deletion is operational.

## Frontend design approval checkpoint

Kenny approved the sign-in, profile setup and minimal dashboard direction (AUTH-01/02, NFR-07). The following criteria apply during implementation and verification.

- Review the layout on narrow and wide screens, keyboard focus, visible sign-out, readable contrast and how loading, empty, error and confirmed success states work.
- Keep setup to one display name. Show it only after confirming access and an absent profile. Use the dashboard to view or edit the name. Future opportunities, deadlines and AI explanations are illustrative only.
- Follow the [approved design system](DESIGN_SYSTEM.md) linked from the [task ledger](../TASKS.md). Obtain implementation authorisation before building.

## Implementation order

### 1. Confirm workspace and establish a local environment

- Verify the actual application repository, branch, working changes, manifests, experiments and existing tests before writing. Resolve destination conflicts with Kenny. Never initialise a replacement repository silently.
- Pin Python dependencies with uv and React/TypeScript, Vite and the Supabase CLI with npm. Confirm local prerequisites and ports. Use the owner-approved dedicated Supabase Free development project for Auth and PostgreSQL under [ADR-002](decisions/ADR-002-hosted-development.md). No Docker required.
- Maintain ignored settings, safe templates, CLI configuration and a setup guide. Validate settings before use. Allow only the exact HTTPS project URL matching the independent development reference. Keep API and frontend origins on loopback, enforce backend timeouts and expose only API origin, Supabase URL and publishable key to the browser. Verify offline with synthetic fixtures and separately confirm hosted Auth settings read-only with owner approval.

### 2. Enforce admission and isolation in PostgreSQL

Create `supabase/migrations/<timestamp>_foundation.sql`. Use the exposed schema with RLS enabled in the same migration. Revoke default access for public, anonymous and authenticated clients, then grant only the following. No application service-role key.

| Table | Columns and constraints | Authenticated access |
|---|---|---|
| `pilot_memberships` | `user_id` UUID primary key referencing Auth user, `active` boolean required, default false | SELECT only own active row. No client writes. Owner manages records locally through trusted administrative tooling. |
| `profiles` | `user_id` UUID primary key defaulting to `auth.uid()`, references membership. Required trimmed display name of 1–80 characters with database checks. | SELECT own row, INSERT and UPDATE only display name. No owner edits or DELETE. |

For profiles require both `user_id = auth.uid()` and existence of the caller's active membership for SELECT, INSERT checks and UPDATE old/new checks. Membership's own policy uses only identity and active flag, avoiding recursion. Keep membership revocation independent of profile deletion. Decline unauthenticated access even through direct REST. No automatically created profile on signup.

Disable public signup, anonymous sign-ins and unused providers. Before any writes, independently verify the development target for migrations, fixtures and integration tests. Reject other projects and redirects. Document a repeatable synthetic fixture procedure using trusted local tooling, generated credentials kept out of source and logs, two active accounts A/B and one authenticated unadmitted C. No real email. Verify direct sign-up denial and policy tests before adding UI.

### 3. Add the smallest protected API

Use `backend/app/main.py` for FastAPI setup, `settings.py` for validated environment settings, `auth.py` for request-scoped identity and admission, and `profiles.py` for profile schemas, routes and PostgREST calls. FastAPI provides routing and dependency injection, Pydantic validates strict payloads, HTTPX handles bounded HTTPS requests to Auth and PostgREST without a mutable global login. Use Uvicorn locally. No ORM or second migration system.

| Interface | Contract |
|---|---|
| `GET /health` | Public process liveness only. No dependency details or secrets. |
| `GET /me/profile` | 200 with profile containing only display name, or explicit null when admitted and no profile exists. |
| `POST /me/profile` | Accept display name only, derive owner from token via database default. Return persisted profile with 201. Duplicate creation returns 409, reload before retry. |
| `PATCH /me/profile` | Update caller's existing name only. Return persisted profile with 200. Missing row returns 404. Last successful edit wins for this single field. |

Use the [identity flow](ARCHITECTURE.md#identity-and-data-access) for every protected route. Restrict CORS to the configured origin. Return 401 for invalid/expired credentials, 403 for denied admission, 422 for invalid fields and 503 for unavailable dependencies. Reject extra fields, including owner IDs. Never expose raw validation inputs or upstream details. Disable private response caching. Treat timeouts and ambiguous writes as unconfirmed. Re-read before retrying. No success on a zero-row write.

Membership can change between admission and a profile query. Recheck admission before mapping an empty read to null or an empty update to 404. If revoked, return 403 and clear private UI state. Test a previously issued token through FastAPI as well as directly through Supabase, including simulated revocation between the two requests.

### 4. Connect the dashboard

- `frontend/src/App.tsx` controls auth/loading/error/dashboard states. `auth.ts` uses Supabase JS for password sign-in, local M1 memory-only token refresh and sign-out. `api.ts` attaches the current access token and maps safe responses. `ProfileForm.tsx` handles the single labelled field. Add minimal responsive CSS. No router or global state library required.
- Show invite-only access instructions and a generic sign-in failure without disclosing account existence. Resolve admission before private content. Show an account indicator and visible sign-out. Offer creation only after confirmed absence. Preserve edits for same-session recoverable failures, prevent double submission and announce persisted success.
- On session loss, admission denial or account change clear profile, drafts and pending requests. Ignore late responses from a previous session. Distinguish temporary service errors from a new account. During local M1, require sign-in after refresh, then retrieve the saved profile. Secure persistent sessions must be reviewed and tested before pilot onboarding. Verify keyboard navigation, focus, linked errors and announced status at 320px and desktop.

## Evidence required for acceptance

| Check | Expected evidence |
|---|---|
| Development migration and direct Supabase tests | After separate approval, apply the reviewed migration to the dedicated development database. Anonymous, public registration and C denied. A cannot read or alter B, forge ownership, delete rows or grant membership. Verify B remains unchanged even if denied requests return empty results. Disable A while retaining its issued token and retest direct reads and writes. |
| `backend/tests/` with pytest and HTTPX mocks plus development project integration | Missing, invalid and expired tokens, Auth outage, admission failure, duplicate creation, empty or oversized name, owner injection, concurrent A/B requests and failed writes. Inspect responses and captured logs for synthetic canaries including rejected inputs. |
| Colocated frontend tests with Vitest and Testing Library | Exercise component states and delayed A response after switching to B. Verify no false success or leaked fields. Inspect browser storage and build output for persistent credentials and secrets. |
| Owner walkthrough | Sign in as A, create a name, edit it, reload and sign in again. Sign out and use Back. Sign in as B in the same browser, verify a blank profile and create a different name. Return to A and confirm its original saved value. Repeat with keyboard and narrow viewport. |

Mock tests cannot prove RLS. Require real development project Auth and direct Data API checks, independent code review, QA and security review. Fix blocking issues, rerun affected checks, document actual commands and results, and explain request flow to Kenny before acceptance. Track outstanding risks including access-token lifetime, differences between development and future production settings and future resource isolation. No paid resources, commits or deployment are included. Remote migrations require independent CLI target verification, a dry run and explicit owner approval.

Suggested future commit after review and separate authorization — `feat: add invite-only local profiles with account isolation`.
