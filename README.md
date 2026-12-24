# Job Search Assistant

Job Search Assistant is an application under active development for early-career technology professionals in South Africa. It aims to help applicants decide which vacancies are worth pursuing, tailor a CV using verified experience and track applications.

**Current stage · Feasibility complete · MVP planning underway**

The Python experiments are available for review. Requirements v0.1 are approved. The architecture and first milestone await approval, and web application implementation has not started.

## The problem

A vacancy labelled “junior” can require several years of commercial experience. A remote job can exclude applicants based in South Africa. A keyword match alone gives an applicant little help with either decision.

The project separates two questions. **Am I eligible?** checks mandatory requirements and location restrictions. **How well do I fit?** considers skills, experience and preferences. An applicant should be able to see which evidence supports a recommendation and which requirements remain unclear.

## What the experiments demonstrated

### Finding vacancies beyond a single job board

The [discovery investigation](experiments/job-source-validation/README.md) tested complementary sources. Each exposed different gaps in the available data.

| Source tested | What it added | What needs care |
| --- | --- | --- |
| Headcount Labs | Employer career pages and specialised vacancies beyond mainstream searches | Coverage varied with the employer and query |
| Dedicated LinkedIn and Indeed APIs | Targeted regional searches, graduate roles and detailed job requirements | Seniority labels could mislead and some listings were old |
| Startup.jobs | Startup vacancies and company context | Some remote roles had geographic restrictions |
| Direct employer applicant tracking systems (ATS) | Career board retrieval through Lever, Ashby and Greenhouse | Requirements could span fields or appear in HTML |
| JSearch and SerpApi | Broader searches across publishers | Results overlapped and structured experience data was often incomplete |

These findings informed the proposal to normalise results, retain source links and deduplicate vacancies before matching. Provider selection remains provisional. The tests did not establish comprehensive coverage, lower competition or permission to redistribute listings.

### Evaluating matching decisions

The [matching experiment](experiments/job-source-validation/src/job_source_validation/experiments/job_matching/run_ai_matching.py) used Groq’s API with `openai/gpt-oss-120b`. The initial development evaluation compared structured assessments for one candidate profile against manually reviewed labels on **12 vacancies**.

| Measure | Cases | Percentage |
| --- | ---: | ---: |
| Eligibility agreement | 10/12 | 83.3% |
| Suitability agreement | 3/12 | 25.0% |
| Location compatibility agreement | 11/12 | 91.7% |
| Application recommendation agreement | 8/12 | 66.7% |
| Known ineligible cases recommended to skip | 4/4 | 100% |
| Structured responses returned | 12/12 | 100% |

The model returned structured output every time, but agreed on suitability in only three cases. It sometimes treated uncertain eligibility as ineligibility and gave overly conservative recommendations. Recommendation agreement fell below the **80% pilot target**.

These results describe a small development sample. They do not establish general accuracy or performance on unseen applicants. The proposed design uses simple checks for clear conflicts, keeps uncertainty visible and presents supporting evidence for review.

### Tailoring CVs and testing email delivery

The [CV experiment](experiments/job-source-validation/src/job_source_validation/experiments/cv_tailoring/run_cv_tailoring.py) produced two drafts from one candidate background, one for a frontend internship and one for a graduate analytics role. The drafts emphasised different experience, but generated text could introduce unsupported claims. The proposed review step requires the applicant to verify those claims before export.

The [email experiment](experiments/job-source-validation/src/job_source_validation/experiments/notifications/resend_email.py) confirmed receipt of a Resend test message. Scheduled digests, retries and duplicate prevention remain planned work.

## Proposed architecture

The [architecture proposal](docs/ARCHITECTURE.md) describes a modular monolith. A FastAPI service and a scheduled worker would share Python application logic so vacancy processing can run independently of the browser.

| Component | Planned responsibility |
| --- | --- |
| React and TypeScript | Profile editing, vacancy review and application tracking |
| FastAPI and Python | Validate requests, coordinate matching and enforce access rules |
| Supabase | Authentication, PostgreSQL row-level security and private CV storage |
| Render | Host the frontend and API and schedule background processing |
| Groq and Resend | Generate structured assessments and deliver opt-in email digests |

## Development status

The next proposed milestone is [M1 — Foundation](docs/M1_PLAN.md). Its first acceptance test will use two synthetic accounts to verify profile creation and account isolation. Candidate profiles, discovery and matching, application tracking, CV tailoring, scheduled notifications and pilot readiness follow in later milestones.

| Where to look | Contents |
| --- | --- |
| [Feasibility report](experiments/job-source-validation/README.md) | Methods, findings, limitations and decision log |
| [Python experiments](experiments/job-source-validation/src/job_source_validation/) | Discovery, matching, CV and notification scripts |
| [MVP requirements](docs/MVP_REQUIREMENTS.md) | Approved scope and acceptance criteria |
| [Task ledger](TASKS.md) and [development workflow](docs/DEVELOPMENT_WORKFLOW.md) | Milestones, verification evidence and review process |
| [Backend](backend/), [frontend](frontend/) and [Supabase](supabase/) | Placeholders for application development |

## Check the experimental environment

From the repository root in PowerShell, use Python 3.13 and uv. The following commands install the locked dependencies and verify imports. They require no API credentials and run no live experiments.

```powershell
Set-Location .\experiments\job-source-validation
uv sync --locked
uv run --no-sync python -c "import requests, dotenv, job_source_validation; print('Imports OK')"
```

## Privacy and reproducibility

The current branch excludes credentials, personal profiles, CVs, raw provider responses and generated assessments. The report includes aggregate results. Reproducing the original benchmark requires private inputs that are omitted from a fresh clone.

Some scripts can consume API quotas, send email, print provider responses or overwrite local results. Review each script before running it and keep experiment credentials in the local `.env` file.
