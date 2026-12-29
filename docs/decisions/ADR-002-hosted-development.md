# ADR-002 — Dedicated Supabase development project

- Accepted by Kenny on 2026-12-29 for M1 development.
- Requirements: NFR-01, NFR-03, NFR-09, AUTH-01 and AUTH-02.

## Decision

Run the frontend and backend locally. Use one dedicated hosted Supabase project in a Free organisation for development Auth and PostgreSQL. Docker would exceed the practical resources of the development machine. This replaces the local database dependency without changing the [architecture](../ARCHITECTURE.md), the memory-only development session policy or production release controls.

## Boundaries

- Keep the owner-confirmed project reference separate from application environment variables. Both validators require its exact HTTPS origin. Do not repurpose the development project for production. Provision a separate project and review its configuration before any release.
- Use synthetic data only. Keep credentials out of source, command output and logs. Only the publishable key may reach the browser. Keep public registration closed before account tests.
- Version ordered SQL files in `supabase/migrations/` beginning in Step 2. Confirm the CLI target independently before any remote operation. Application validation cannot protect an unrelated CLI command. No automatic migrations, resets or fixture writes.
- Development now depends on network availability and shared Free quotas. Keep routine tests offline. Stop if capacity is unavailable or an upgrade is requested. Revisit before pilot onboarding or any change of development target.
