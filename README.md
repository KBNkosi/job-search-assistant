
# Job Search Assistant

Finding a job shouldn't feel like having a second job.

Job Search Assistant is an application I'm building to make job searching and applying for positions less time-consuming and more manageable, particularly for graduates and early-career technology professionals in South Africa.

The aim is to bring job discovery, personalised matching, CV tailoring and application tracking together in one place, so applicants can spend less time searching and organising and more time pursuing opportunities that are genuinely suitable for them.

**Project status:** In development — feasibility investigation completed, architecture, M1 plan and frontend design approved. M1 development environment setup is complete.

The Python experiments and investigation findings are available in this repository. The web application has not yet been implemented.

## Why I'm building this

As an early-career technology professional myself, I've experienced how cumbersome the job search process can become.

Finding opportunities often means repeatedly checking LinkedIn, Indeed, graduate recruitment platforms, company career pages and other job boards. Once you find a vacancy, you still need to read through its requirements, determine whether you qualify, tailor your CV, remember the closing date and keep track of your application.

Repeating this process across multiple platforms and applications takes considerable time.

Another frustration is the relevance of existing job alerts. A position advertised as junior may require three or more years of professional experience. A remote position may not accept applicants based in South Africa. Conventional recommendations can match your keywords without adequately considering whether you actually qualify.

This is particularly frustrating for graduates and candidates with limited commercial experience.

I also wanted to explore how applicants could discover opportunities at smaller companies and startups that might not be as visible on mainstream job boards.

Rather than building another job board, I want to build an assistant that helps applicants navigate the entire process more intelligently.

## What I'm building

The planned application will help users:

- **Discover opportunities:** Automatically collect relevant vacancies from multiple job platforms, employer career pages and specialist sources.
- **Receive personalised alerts:** Get notified when new suitable opportunities become available, instead of manually checking multiple websites every day.
- **Understand their eligibility:** Identify mandatory requirements, experience expectations, skill gaps and geographic restrictions.
- **Manage their professional profile:** Maintain an editable record of their skills, experiences, projects, achievements and career goals.
- **Tailor their CV:** Upload a master CV and generate role-specific drafts using verified candidate information.
- **Track applications:** Keep track of application statuses, closing dates, required documents and follow-up dates.

The application is not intended to apply for jobs automatically or invent qualifications on behalf of candidates.

The goal is to reduce repetitive work while keeping applicants in control of important decisions.

## What I've done so far

Before building the application, I completed a feasibility investigation to understand whether the proposed features could be implemented reliably and affordably.

This involved testing external APIs, exploring vacancy data, evaluating AI-generated matching decisions, experimenting with CV tailoring and validating email delivery.

### Job discovery

I tested nine retrieval integrations across mainstream job platforms, startup-focused sources and employer recruitment systems.

| Source | What I discovered |
| --- | --- |
| Headcount Labs | Useful for discovering vacancies directly from employer career pages and recruitment platforms |
| LinkedIn and Indeed APIs | Access to targeted graduate, junior and regional opportunities |
| Startup.jobs | Additional startup opportunities and company information |
| Lever, Ashby and Greenhouse | Direct access to selected employer career boards |
| JSearch and SerpApi | Broader searches across multiple publishers |

The experiments highlighted several challenges:

- Different sources can return the same vacancy.
- A junior job title does not necessarily mean the position is suitable for a junior candidate.
- Remote work does not automatically mean South African applicants are eligible.
- Salaries, closing dates and experience requirements are not always available in structured fields.
- Some listings may be outdated or geographically restricted.

These findings informed the decision to combine multiple sources, normalise vacancy information and remove duplicates before assessing jobs against individual candidate profiles.

Headcount Labs was particularly interesting because of its ability to discover opportunities beyond conventional job boards.

Provider selection remains provisional, subject to usage permissions, operating costs and retrieval quality.

### AI-assisted job matching

One of the main challenges is determining whether a candidate is genuinely eligible for a position, rather than simply matching keywords between a CV and a job description.

I explored rule-based filtering before testing an AI-assisted approach using Groq's API and the `openai/gpt-oss-120b` model.

I prepared a benchmark using previously retrieved vacancies, a candidate profile and manually reviewed reference labels.

The initial experiment evaluated 12 vacancies:

| Assessment | Agreement with reference labels |
| --- | ---: |
| Eligibility | 10/12 — 83.3% |
| Location compatibility | 11/12 — 91.7% |
| Application recommendation | 8/12 — 66.7% |
| Overall suitability | 3/12 — 25.0% |

All 12 requests returned structured responses, and all four known ineligible cases received a recommendation to skip.

However, the results also revealed weaknesses. The model sometimes rejected opportunities where eligibility was uncertain, and its suitability assessments were inconsistent.

This was an important finding. An assistant that is too conservative could cause applicants to miss opportunities, while one that is too generous could waste their time.

The planned approach combines simple filtering with AI-assisted contextual assessment, supported by explanations and visible uncertainties.

The results come from a small development sample and should not be interpreted as general matching accuracy. Improving recommendation quality remains an important part of MVP development.

[View the matching experiment](experiments/job-source-validation/src/job_source_validation/experiments/job_matching/run_ai_matching.py)

### AI-assisted CV tailoring

I tested whether AI could adapt the same candidate background for two different opportunities:

- Frontend Developer Intern
- Analytics Graduate Analyst

Both experiments produced CV drafts that emphasised different skills, projects and experiences relevant to the respective positions.

However, the experiments also highlighted the risk of AI introducing unsupported claims.

This led to the idea of maintaining persistent candidate context alongside a master CV. Instead of relying entirely on the information contained in one document, the application will maintain additional context about the candidate's actual contributions, experiences, achievements and career direction.

Users will be able to update this information as their experience and goals evolve.

Generated CVs will remain editable and require user approval before export.

[View the CV tailoring experiment](experiments/job-source-validation/src/job_source_validation/experiments/cv_tailoring/run_cv_tailoring.py)

### Notifications and affordability

I initially considered WhatsApp notifications but decided to prioritise email delivery and optional web push notifications to keep operating costs manageable.

A Resend API integration successfully delivered a test email.

The planned application will periodically check for new vacancies and only notify users when relevant new opportunities are available.

The discovery frequency will be adjustable according to provider quotas and operating costs.

[View the email notification experiment](experiments/job-source-validation/src/job_source_validation/experiments/notifications/resend_email.py)

## Technology stack

The investigation was implemented in Python. The following stack is planned under the approved MVP architecture.

| Technology | Purpose |
| --- | --- |
| Python | Data processing and application logic |
| FastAPI | Backend API |
| React and TypeScript | Web application |
| Supabase / PostgreSQL | Authentication, database and private document storage |
| Groq | AI-assisted matching and CV tailoring |
| Resend | Email notifications |
| Render | Application hosting and scheduled processing |
| Firebase Cloud Messaging | Optional browser push notifications |

The approved architecture is designed to keep infrastructure costs low while supporting multiple users and protecting their private information.

[Read the approved architecture](docs/ARCHITECTURE.md)

## Development approach

I'm developing this project using an AI-assisted engineering workflow with defined responsibilities for planning, implementation, design, code review, testing, security and deployment.

The aim is not simply to generate working code, but to understand the technical decisions, evaluate AI-generated implementations and maintain control over the development process.

Features will be developed incrementally, with independent review and testing before acceptance.

## Development roadmap

| Milestone | Status |
| --- | --- |
| Feasibility investigation | Complete |
| MVP requirements | Approved |
| Technical architecture | Approved |
| Application foundation and authentication | Development environment ready. Authentication pending |
| Candidate profiles and master CV management | Planned |
| Automated job discovery and matching | Planned |
| Application tracking and CV tailoring | Planned |
| Scheduled processing and notifications | Planned |
| Pilot testing and deployment | Planned |

The initial pilot is intended for approximately 5–10 early-career technology professionals.

## Repository structure

```text
job-search-assistant/
├── experiments/
│   └── job-source-validation/  # Feasibility experiments
├── docs/                      # Requirements and technical planning
├── backend/                   # Planned FastAPI backend
├── frontend/                  # Planned React application
└── supabase/                  # Planned database configuration
```

## Local development

Follow the [M1 setup guide](docs/LOCAL_DEVELOPMENT.md) to install locked dependencies and run offline configuration tests. React and FastAPI run locally during development, with a dedicated Supabase Free project for Auth and PostgreSQL. The web application and authentication are not implemented yet.

## Running the experiments

The experimental project uses Python 3.13 and `uv`.

From the repository root:

```powershell
Set-Location .\experiments\job-source-validation
uv sync --locked
```

Verify the environment:

```powershell
uv run --no-sync python -c "import requests, dotenv, job_source_validation; print('Imports OK')"
```

These commands verify the experimental environment without executing live API requests.

Individual experiments may require API credentials and private input files. Review the relevant scripts before running them.

Personal candidate information, CVs, API credentials, raw provider responses and private benchmark data are excluded from the current repository history. Aggregate findings are included for technical review, but reproducing the original benchmark requires private inputs.

## Project documentation

- [Detailed feasibility investigation](experiments/job-source-validation/README.md)
- [Experimental Python source code](experiments/job-source-validation/src/job_source_validation)
- [MVP requirements](docs/MVP_REQUIREMENTS.md)
- [Approved technical architecture](docs/ARCHITECTURE.md)
- [Foundation implementation plan](docs/M1_PLAN.md)
- [Development workflow](docs/DEVELOPMENT_WORKFLOW.md)
- [Development progress](TASKS.md)

---

This is an ongoing project driven by a problem I've experienced personally. My goal is to build something that is not only technically interesting, but genuinely useful to people navigating the challenges of finding their first or next career opportunity.
