# M1 development setup

[Step 1](M1_PLAN.md) keeps React and FastAPI local and uses one dedicated hosted Supabase **Free** project. [ADR-002](decisions/ADR-002-hosted-development.md) explains why. No Docker, local database, paid add-on or hosted branch is required. The app, schema and test accounts come later.

## Install dependencies and run offline tests

Use PowerShell from the sanitised repository root. Tested with uv 0.12.3, Python 3.13.5, Node 22.18.0 and npm 10.9.3. Use Python 3.13 and Node 22.18 or newer within 22.x. Installation may need package registry access. Tests need no service credentials or network access.

```powershell
Set-Location backend
uv sync --locked
uv run --no-sync python -m pytest -q
Set-Location ../frontend
npm.cmd ci --no-audit --no-fund
npm.cmd run check
npm.cmd test
npm.cmd run supabase -- --version
Set-Location ..
```

The [backend manifest](../backend/pyproject.toml) pins the Python dependencies. The [frontend manifest](../frontend/package.json) includes the project-local Supabase CLI. The tests substitute synthetic project IDs and keys. They do not prove database isolation.

## Select the development project once

1. Confirm the project name and reference with the owner in the [Supabase dashboard](https://supabase.com/dashboard). Check the organisation is on Free and review its usage. If capacity runs out, pause. Never select a production project, accept a paid prompt or reuse a development project for production.
2. In **Connect**, find the project URL. Copy only its 20-character reference (the part between `https://` and `.supabase.co`) to `supabase/.dev-project-ref` as a single line. This Git-ignored file is an independent check against accidentally copying a different environment. Change it only after separate owner confirmation.
3. Create missing files from the templates. Keep existing local values.

```powershell
if (!(Test-Path backend/.env)) { Copy-Item backend/.env.example backend/.env }
if (!(Test-Path frontend/.env.local)) { Copy-Item frontend/.env.example frontend/.env.local }
git check-ignore backend/.env frontend/.env.local supabase/.dev-project-ref
```

All three paths should be ignored. Use a local editor for the following settings.

| Value | Backend | Frontend |
| --- | --- | --- |
| Exact project URL from Connect, HTTPS with no trailing slash | `SUPABASE_URL` | `VITE_SUPABASE_URL` |
| Same development publishable key from Connect or Settings → API Keys | `SUPABASE_PUBLISHABLE_KEY` | `VITE_SUPABASE_PUBLISHABLE_KEY` |

Keep the remaining defaults. Vite listens on `http://127.0.0.1:5173` and expects FastAPI at `http://127.0.0.1:8000`. Backend timeouts must be positive and at most 60 seconds.

The [publishable key](https://supabase.com/docs/guides/getting-started/api-keys) identifies the application. It is visible to browser users and cannot replace sign-in or database access policies. Never put a secret key, service-role key, database password or management token in browser settings. None is required for Step 1. Do not reuse experimental credentials, CVs, vacancy records or personal data.

## Verify settings

```powershell
Set-Location backend
uv run --no-sync python -m app.settings
Set-Location ../frontend
node --input-type=module -e "import {resolveConfig} from 'vite'; await resolveConfig({}, 'serve'); console.log('Vite settings OK')"
Set-Location ..
```

Both commands validate configuration without starting servers. Both reject other projects, HTTP, loopback Supabase, extra paths, credentials in URLs and missing or invalid keys. Key format alone does not prove the key belongs to the project. Check for shell overrides, missing files and trailing slashes if validation fails. Restart processes after local changes. Avoid printing keys or dumping the environment.

A separately authorised live smoke check sends a single HTTPS GET to `/auth/v1/settings` on the validated development origin, with the publishable key in the `apikey` header and redirects disabled. Report only status and the signup flag. HTTP 200 verifies reachability and key acceptance. It does not prove that public signup is disabled, that users can sign in or that database rows are isolated. No automatic live test runs during install, startup or unit tests.

## Database changes and safety

- Keep all ordered, timestamped SQL migrations in [supabase/migrations](../supabase/migrations/). Step 1 adds no schema. Do not make undocumented dashboard schema edits.
- The [CLI configuration](../supabase/config.toml) is a workspace label. It does not configure hosted Auth or pin the CLI to a project. Before any later authorised migration, verify the dashboard project and CLI target both match the approved reference. Stop on an absent or different target. Review the migration and dry run before separately approved application. Never reset a shared project.
- For later CLI access, a personal access token authenticates the CLI to the account. Generate one only when needed in [Account access tokens](https://supabase.com/dashboard/account/tokens). The database password chosen during project creation authenticates direct database access. Use a separate ignored local administration environment if needed, outside both application settings. Do not pass credentials in command arguments or commit them.
- Before account tests, disable public signup and anonymous access, check enabled providers and verify denial directly. Use only synthetic accounts and data. Future fixtures must validate their actual destination before any write and reject other URLs and redirects.

## Debug and stop

If Windows denies access to the pytest temporary folder, run `uv run --no-sync python -m pytest -q --basetemp=".pytest_cache/run-$([guid]::NewGuid())"` from `backend/` after sync. Always use a new directory because pytest clears its base directory.

Run `uv run --no-sync python -m pytest -x -v` from `backend/` or `npm.cmd test -- --reporter=verbose` from `frontend/`. If a hosted check fails, verify the project is active and the key belongs to it. Do not fall back to another project. Tests exit automatically. Use Ctrl+C for any foreground development process. No container teardown is needed. Stopping a local process leaves the Free project online.
