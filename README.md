# Project Workflow Guide (`guide-project-work`)

Give an AI agent one starting point for choosing a project workflow and verifying the result. The guide covers discovery, software delivery, incident recovery, migrations, data and ML, research, and agentic systems with MCP. It scales verification to the consequences of the work and ends every task with a definition-of-done handoff report.

## V2: adaptive execution harness

The original workflow selection remains intact. The harness adds task contracts, dependency graphs, isolated parallel execution, independent checks, bounded retries, durable state and reviewed learning. It scales to the task and does not itself install runtime controls.

## Install

The skill follows the [Agent Skills](https://agentskills.io) format. The folder name must stay `guide-project-work` to match the `name` in `SKILL.md`. Copy the whole folder into your agent's skills directory, then invoke it with `$guide-project-work` or let the agent pick it up from the description.

For agents that load instructions from files, start with [SKILL.md](SKILL.md) and keep the [references](references) directory alongside it.

> Use the Project Workflow Guide. Inspect the current project, choose the workflow for the next outcome, and carry the authorized work through verification.

## Contents

| File | Purpose |
| --- | --- |
| [SKILL.md](SKILL.md) | Entry point: when to use, workflow and assurance tables, execute and verify steps |
| [references/harness.md](references/harness.md) | Adaptive execution, verification, recovery and runtime enforcement |
| [references/delivery.md](references/delivery.md) | The six delivery workflows |
| [references/agentic.md](references/agentic.md) | Agentic systems and MCP: architecture, tool boundary, evaluation |
| [references/consequential.md](references/consequential.md) | Approval, idempotency, action states, and domain conditions |
| [references/examples.md](references/examples.md) | One short worked example per workflow |
| [references/checklists.md](references/checklists.md) | Verification checklist for each assurance level |
| [references/engineering.md](references/engineering.md) | Git, PRs, CI/CD, testing, security scans, observability, docs, accessibility, frontend and mobile |
| [references/handoff.md](references/handoff.md) | Definition of done and handoff report template with a filled example |
| [agents/openai.yaml](agents/openai.yaml) | Display metadata for Codex and ChatGPT |

## Validate

```bash
skills-ref validate ./guide-project-work
```
