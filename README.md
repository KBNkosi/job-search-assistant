# Job Search Assistant

Job Search Assistant is a planned invite-only web application for early-career technology job seekers in South Africa. The MVP will help people find vacancies, assess eligibility against their experience, review tailored CVs and track applications.

## Completed feasibility work

The feasibility phase is closed. The [original investigation README](experiments/job-source-validation/README.md) records job-source research. The Python subproject also contains matching, CV tailoring and email experiments. Its progress notes and commands describe the investigation at the time. Later experiments are preserved alongside them.

The scripts are research evidence. Some can contact external services, send email or overwrite results. Raw responses, benchmark files, candidate profiles, CVs and generated outputs stay local pending privacy and permissions review. The current checkout excludes these inputs. Earlier Git commits contain matching data, including a candidate profile. Review history before sharing the repository.

## Upcoming MVP work

Kenny approved the [requirements v0.1](docs/MVP_REQUIREMENTS.md). The [architecture](docs/ARCHITECTURE.md) and [M1 plan](docs/M1_PLAN.md) await approval. M1 has not started. The original workspace descriptions in those proposals refer to the starter before integration.

| Location | Purpose |
| --- | --- |
| [experiments/job-source-validation](experiments/job-source-validation/) | Independent Python project with its own package, dependencies and lockfile |
| [backend](backend/), [frontend](frontend/), [supabase](supabase/) | Empty placeholders for future development |
| [TASKS.md](TASKS.md) | Milestone status and verification evidence |
| [Development workflow](docs/DEVELOPMENT_WORKFLOW.md) and [AGENTS.md](AGENTS.md) | Approval, review and testing process |

## Check the experimental environment

From the repository root in PowerShell, use Python 3.13 and uv. These commands install locked dependencies and check imports without running an investigation. Installation may need package downloads.

```powershell
Set-Location .\experiments\job-source-validation
uv sync --locked
uv run --no-sync python -c "import requests, dotenv, job_source_validation; print('Imports OK')"
```

Keep credentials in the experiment's local `.env`. No credentials are needed for the import check. The matching and email scripts can print provider responses. Review their logging before reuse. The package entry point is `job_source_validation.main:main`. It writes responses relative to the working directory. The matching and tailoring scripts locate their private inputs beside the scripts or in the sibling matching directory.
