# Install the project-local Codex workflow

This starter contains seven custom subagent definitions and project instructions, not application code. Extract into a temporary directory, then copy contents into the root of your **existing** Git repository, including the hidden `.codex` directory. Keep any existing files; merge overlapping `AGENTS.md` guidance and `[agents]` settings instead of overwriting them. Place your existing MVP_REQUIREMENTS.md in docs/ if it is not there. Keep experiments unchanged.

1. Open the repository root in the Codex IDE extension or CLI (on Windows, open the existing VS Code project and use its Codex extension, or run `codex` from the project root).
2. Start a fresh session after adding instructions, check the project's trusted configuration and keep restricted permission settings. For the planning session use read-only mode if possible. No API secrets or production credentials are needed.
3. Ask: "Read AGENTS.md and docs/MVP_REQUIREMENTS.md. List the custom agent names and the project's approval rules. Do not modify files." Verify the seven names; if custom definitions are not available, check the installed client version and configuration before continuing.
4. First real prompt: "Use the architect subagent to plan the technical architecture and M1 against docs/MVP_REQUIREMENTS.md. Ask the security_auditor to identify relevant authentication and data isolation risks. Present a bounded plan, with the decisions I must approve and a code-learning walkthrough plan. Do not implement anything. Stop for my approval."
5. When satisfied: "I approve the M1 plan [identify plan/version]. Implement only the first approved task, follow AGENTS.md, and run the code review and QA checks. Explain the code and stop for my acceptance."
6. After acceptance, ask for the specific Git action or next task. Do not enable automatic release/deployment yet.

The parent session orchestrates the sequence based on instructions; this is not a deterministic workflow engine. Agents can consume additional model usage. This setup deliberately limits concurrently open subagents to two and does not pin any model, so the selected model/defaults are inherited (subject to your client/workspace configuration).

Current documentation:
- https://developers.openai.com/codex/subagents
- https://developers.openai.com/codex/guides/agents-md
- https://developers.openai.com/codex/config-reference
