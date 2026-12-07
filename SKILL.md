---
name: guide-project-work
description: Choose and run the right workflow at the start of a project, when taking over existing work, or when the goal or risk changes. Use for project kickoff, prototypes, application and API delivery, bug fixes, incidents, migrations and releases, data analysis, ML, agentic AI and MCP systems, and research or document deliverables. Scales planning and verification to the consequences, adds approval and idempotency rules for money, sensitive data, external messages and other consequential actions, and ends with a definition-of-done handoff report. Do not use for trivial one-line edits, formatting-only changes, quick factual questions, or single commands with no lasting effect; just do those directly.
---

# Project Workflow Guide

## When not to use this skill

Skip this guide for a one-line edit, a typo or formatting fix, a quick factual question, or a single read-only command. Do the task directly and report the result. Come back to this guide if the small task turns out to touch shared systems, money, sensitive data, or anything outside the local workspace.

## Start with the outcome

1. Read the request and the smallest set of current sources you need to understand the work.
   - Existing project: read the project's instructions (README, CONTRIBUTING, agent files), current state, entry points, test and build commands, and relevant contracts or decisions. Do not disturb unrelated user work.
   - New project: name the user, the outcome they need, the constraints, and the smallest usable end-to-end result.
2. Write down what "done" means and how you will observe it. Note:
   - the project stage and who can approve consequential actions;
   - what you may change within this request, and what you may not;
   - what could go wrong, and what evidence you can collect.

   State material assumptions. Settle routine uncertainty yourself by reading code or doing reversible work. Ask the user only about decisions that change the goal, the authority, or an irreversible effect.
3. Pick the primary workflow from the next outcome (table below), then load only the reference sections you need. Apply any safeguards from the assurance table. Re-pick when new evidence changes the goal, stage, or consequences.

## Choose the workflow

| Next outcome | Primary workflow |
| --- | --- |
| Decide whether an idea is viable or settle an unclear design | [Discovery and prototype](references/delivery.md#discovery-and-prototype) |
| Build or extend a product, API, integration, or internal tool | [Software delivery](references/delivery.md#software-delivery) |
| Explain or repair a fault, stabilize an incident, or reconcile uncertain state | [Diagnosis and recovery](references/delivery.md#diagnosis-and-recovery) |
| Replace a dependency, move data, change a contract, or roll out a release | [Migration and release](references/delivery.md#migration-and-release) |
| Answer a question with data or evaluate, train, or deploy a model | [Data and ML](references/delivery.md#data-and-ml) |
| Produce a brief, report, presentation, research synthesis, or operational plan | [Research and artifacts](references/delivery.md#research-and-artifacts) |
| Build or change a system where a model chooses, calls, or coordinates tools or agents | [Agentic systems and MCP](references/agentic.md) alongside the matching delivery workflow |

If several rows fit, deal first with any active incident or any side effect whose outcome is unknown. Then choose the workflow that removes the current blocker or produces the next authorized outcome. Combine workflows only when each has distinct work to do. If no row fits, define the outcome, the smallest reversible step, the constraints, and how you will verify it, then proceed.

For a short worked example of each workflow, see [Worked examples](references/examples.md).

## Set assurance by consequences

| Signal | Apply | Checklist |
| --- | --- | --- |
| Local and reversible, with no realistic downstream harm | Short inspection, direct execution, and a targeted check | [Local](references/checklists.md#local-and-reversible) |
| Shared data or systems, external integrations, persistence, or contract changes | Verify interfaces, authorization, compatibility, and failure handling through the real entry point | [Shared](references/checklists.md#shared-integrations-or-contracts) |
| Consequential writes, third-party contact, money, sensitive data, rights, public services, or physical systems | Follow [Consequential workflows](references/consequential.md) for approval, outcomes, and domain safeguards wherever these risks occur | [Consequential](references/checklists.md#consequential) |

A synthetic prototype can use stub services and light checks. A demo connected to real records or live actions takes on the risks of those connections. Always keep the minimum safeguards that the environment, the organization, and the law require.

## Select the execution harness

For nontrivial work, apply [Adaptive execution harness](references/harness.md). Choose direct, sequential or task graph execution based on dependencies, available tools and consequences. Record a contract, bounded verification and recovery, and persistent checkpoints where useful. Parallelize only independent, isolated work. Treat unavailable enforcement as a limitation, not a successful control. The original assurance and consequential rules always apply.

## Execute and verify

1. Use existing contracts, standards, and infrastructure first. Add a requirement only for an observed gap or a material risk. When behavior or requirements depend on a version, check the current official source. Keep official evidence, your own measurements, and reported claims apart. Follow [Engineering practice](references/engineering.md) for branches, commits, PRs, CI gates, tests, security scans, observability, docs, accessibility, and frontend or mobile work.
2. Work in small increments. Each increment should leave a reviewable result plus evidence that it works. Test through the interface the real user or caller uses. Exercise representative failure and recovery paths where relevant. When something fails, investigate and follow the bounded correction and recovery rules in [Adaptive execution harness](references/harness.md).
3. Keep action states precise. An accepted request, an executed action, and a confirmed downstream result are three different facts. For a write with an unclear outcome, keep the operation ID and check the system of record before repeating it. A successful tool response alone does not confirm a downstream outcome.
4. Close with a [handoff report](references/handoff.md): what changed, how you verified it (with evidence), the state of each action, assumptions, open risks, and next steps. If someone will take over later, also record decisions, evidence, and open items in the project's existing place for them. Keep secrets, unneeded personal data, and private model reasoning out of all records.
