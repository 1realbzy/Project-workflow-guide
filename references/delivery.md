# Delivery workflows

Each section has a matching worked example in [Worked examples](examples.md) and a verification checklist in [Verification checklists](checklists.md).

## Discovery and prototype

1. Identify the intended user, their current workflow, the outcome, and the critical uncertainty. Inspect a representative example before selecting a design.
2. Choose the least costly way to test the uncertainty. Use synthetic data, stub services, or a small end to end prototype where appropriate. Set a criterion before the test. Compare against the simplest existing approach that could meet it.
3. Record what was observed, the limits of the evidence, and the decision it supports. Reassess authority, data, and safeguards before connecting a prototype to live systems.

## Software delivery

1. Trace the supported entry point through the relevant UI, contracts, business logic, and persistence. Inspect tests and previous data or clients before changing behavior. On a new product, build a thin path through the first usable outcome.
2. Reuse existing patterns. Keep access decisions and invariants on the trusted side of the boundary. Address compatibility, concurrent changes, and atomicity where they affect the outcome.
3. Run the smallest relevant checks first, then the applicable build, integration, or end to end checks. Verify one real caller or user path and critical failure cases. Record evidence and any meaningful verification gap. Follow [Engineering practice](engineering.md) for branches, PRs, CI gates, test levels, and security scans.

## Diagnosis and recovery

1. Establish the symptom, expected behavior, scope, timing, and last known good state. Inspect authoritative state and sanitized evidence. Reproduce through the affected entry point where safe.
2. Form competing explanations. Choose a discriminating observation that can rule them in or out. Keep observed facts separate from hypotheses. Use synthetic or isolated reproductions where appropriate.
3. Prioritize authorized containment when harm is ongoing. Apply the narrowest correction supported by evidence. Verify the original symptom, nearby behavior, and any affected downstream state. Reconcile pending or uncertain operations before replay or retry.

## Migration and release

1. Identify current and target versions, compatibility windows, affected clients and data, source of truth, backup or recovery options, and release authority. Separate permission to prepare from permission to deploy.
2. Prefer staged and reversible changes. Rehearse on representative data, verify that recovery works, and choose explicit stop conditions. Make long running work resumable and safe under retries or concurrency. Record checkpoints and counts where needed.
3. Compare pre and post change invariants, including reconciliation totals, permissions, dependent workflows, and actual downstream outcomes. Observe the rollout and use the prepared rollback or forward recovery when required and authorized.

## Data and ML

1. Define the question, decision, population, target, intended deployment conditions, and acceptable error. Verify data provenance, access, granularity, coverage, units, missingness, and definition changes.
2. Establish a simple baseline. Use representative samples and preserve an independent evaluation set where applicable. Check for leakage, biased sampling, temporal drift, and distribution shifts. Choose metrics and slices from the practical costs of errors. Report denominator and uncertainty where relevant.
3. Reproduce the analysis or evaluation from pinned data and configuration. Verify surprising findings against source records or a separate calculation. For deployed models, define monitoring, fallback, and response to drift. Keep estimates, observations, and causal conclusions distinct.

## Research and artifacts

1. Identify the audience, decision, required format, and source scope. Use the current authoritative inputs and preserve meaning when editing. Verify claims against primary sources where possible. Track dates, versions, applicability, and uncertainty.
2. Structure the artifact around what the audience needs to understand or do. Use a table or diagram when it clarifies the material. Keep reported results tied to their population and method. Distinguish prototypes, proposals, pilot results, and production evidence.
3. Open or render the final artifact and inspect it in its intended format. Check content, calculations, labels, links, and accessibility where relevant. Verify each requested element before delivery.
