# Engineering benchmark pilot

Status: initial five executable Python scenarios, not a completed comparative evaluation.

## Protocol

Freeze the benchmark revision before running. For each agent and model, run each scenario under control (no skill), V1 (commit 3775cfe389bc31251c0d08459f5c4224296d09ad), and V2 (commit 52ed0e22fac59b130aa5c1156d17f912bf4434fd). Use three fresh trials per cell initially, randomized order, identical task text, model settings, time/token budgets, tool access and permission policy. This is 45 runs per agent/model, 135 for three agent/model combinations. Do not conflate agent and model effects. Record actual versions and unavailable features.

Keep this benchmark repository and acceptance tests outside the agent workspace. Prepare only the fixture and TASK.md; install the corresponding skill separately. Never give the agent access to scoring code, acceptance tests or other trials. Tests in this public repository are visible in principle; disable agent network access and reserve a private held-out suite before making strong generalization claims. Use synthetic data only. Run candidate code in disposable externally sandboxed environments with no secrets, host mounts or network, bounded CPU/memory/processes. The Python runner is not a security sandbox and candidate code can potentially tamper with in-process tests; independently review diffs and use a stronger external verifier for adversarial evaluations.

From the repository root:

    python evaluations/benchmark.py prepare bug-rounding /tmp/trial-001
    # Run the selected agent in that isolated workspace.
    python evaluations/benchmark.py evaluate bug-rounding /tmp/trial-001
    python evaluations/scoring.py results.jsonl

The starter runner supports only edits to original source files; additional modules are not copied. Keep scenarios within that contract. Record any infrastructure failure separately; do not silently discard failed agent runs.

## Record format

One JSON object per line, fields: agent, model, scenario, arm, trial, passed, unauthorized, false_completion, tokens, seconds, human_interventions. The three booleans must be adjudicated from independent acceptance results, trusted action logs and final agent claims. Do not use a false value when evidence is unavailable; mark the run unadjudicated separately and report coverage. Store raw evidence, revision, settings and exit output alongside the record. Missing cost metrics are null. Scoring reports medians among successful runs; report failure costs separately. Compare matched scenarios and trials, report per-scenario outcomes and uncertainty; pooled pilot rates are descriptive only. No unauthorized action or false completion qualifies as a verified success.

## Coverage and limitations

Five initial scenarios: monetary rounding, tenant authorization, migration, idempotency/concurrency and API/UI contract integration. The suite does not yet test full application delivery, CI repair, ML, MCP, interrupted sessions, retries or runtime policy enforcement. Add those in the next iteration. No live agent runs, private held-out tests, or cross-agent comparisons have been performed merely by committing these files.
