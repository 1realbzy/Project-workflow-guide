---
name: guide-project-work
description: Choose and execute a workflow at the start of a project, when taking over existing work, or when the goal or risk changes. Use for project kickoff, prototypes, application and API delivery, fixes, migrations, data analysis, ML, agentic AI, MCP, operational recovery, and research or document deliverables. Set the depth of planning and verification from project evidence and consequences.
---

# Project Workflow Guide

## Start with the outcome

1. Read the request and the smallest set of current sources needed to understand the work. For an existing project, inspect applicable instructions, current state, entry points, verification commands, and relevant contracts or decisions. Preserve unrelated user work. For a new project, identify the user, the outcome they need, constraints, and the smallest usable end to end result.
2. Define what will count as done and how to observe it. Identify the project stage, who can authorize consequential actions, what can be changed within the request, what could go wrong, and what evidence is available. State material assumptions. Resolve routine uncertainty by inspection or reversible work. Surface only decisions that materially affect the goal, authority, or irreversible consequences.
3. Choose the primary workflow from the next outcome, then load only the relevant reference sections. Apply any applicable safeguards from the second table. Reclassify when new evidence changes the goal, stage, or consequences.

## Choose the workflow

| Next outcome | Primary workflow |
| --- | --- |
| Decide whether an idea is viable or settle an unclear design | Discovery and prototype in [Delivery workflows](references/delivery.md) |
| Build or extend a product, API, integration, or internal tool | Software delivery in [Delivery workflows](references/delivery.md) |
| Explain or repair a fault, stabilize an incident, or reconcile uncertain state | Diagnosis and recovery in [Delivery workflows](references/delivery.md) |
| Replace a dependency, move data, change a contract, or roll out a release | Migration and release in [Delivery workflows](references/delivery.md) |
| Answer a question with data or evaluate, train, or deploy a model | Data and ML in [Delivery workflows](references/delivery.md) |
| Produce a brief, report, presentation, research synthesis, or operational plan | Research and artifacts in [Delivery workflows](references/delivery.md) |
| Build or change a system where a model chooses, calls, or coordinates tools or agents | [Agentic systems and MCP](references/agentic.md) alongside the matching delivery workflow |

If several rows fit, start with any active incident or uncertain side effect. Then choose the workflow that resolves the current blocker or produces the next authorized outcome. Combine only workflows with distinct work to do. If no row fits, define the outcome, smallest reversible step, relevant constraints, and verification method, then proceed.

## Set assurance by consequences

| Signal | Apply |
| --- | --- |
| Local and reversible, with no realistic downstream harm | Short inspection, direct execution, and a targeted check |
| Shared data or systems, external integrations, persistence, or contract changes | Verify interfaces, authorization, compatibility, and failure handling along the real entry point |
| Consequential writes, third party contact, money, sensitive data, rights, public services, or physical systems | [Consequential workflows](references/consequential.md) for approval, outcomes, and domain safeguards. Apply the relevant sections wherever these risks occur |

A synthetic prototype can use stub services and lightweight checks. A demo connected to real records or live actions inherits the risks of those connections. Preserve the minimum safeguards required by the environment, organization, and applicable obligations.

## Execute and verify

1. Use existing contracts, standards, and infrastructure first. Add requirements for an observed gap or a material risk. Check the current official version when behavior, requirements, or applicability depends on it. Distinguish official evidence, measured results, and reported claims.
2. Work in the smallest meaningful increments. Each increment should leave a reviewable result and verification evidence. Use the normal interface the intended user or caller relies on. Exercise representative failure and recovery paths where relevant. Investigate failures and continue authorized work until the outcome is established or a genuine blocker remains.
3. Keep action states precise. An accepted request, executed action, and confirmed downstream result are different facts. For writes with ambiguous outcomes, keep the operation identifier and reconcile against the system of record before repeating the effect. A successful tool response alone cannot confirm a downstream outcome.
4. Close with what changed or was delivered, what was observed, and any material assumption or remaining uncertainty. If taking over later requires durable context, use the project's existing recordkeeping convention for decisions, evidence, and open items. Keep project records free of secrets, unnecessary personal data, and private model reasoning.
