# Verification checklists

Pick the checklist that matches the highest-consequence part of the work. A task can need different levels for different parts. Tick only what you actually did; write "n/a" with a reason instead of skipping an item silently.

## Local and reversible

Use for changes that stay in your workspace or a disposable environment and are easy to undo.

- [ ] I read the code or content I changed and the code that calls it.
- [ ] I ran the narrowest relevant check (a unit test, linter, type check, or a run of the script) and it passed.
- [ ] I looked at the actual output (rendered page, file, command output), not just the exit code.
- [ ] The diff contains only intended changes: no stray debug code, secrets, or unrelated edits.
- [ ] I can undo the change with one step (revert the commit, delete the branch or file).

## Shared, integrations or contracts

Use when the change touches shared data or systems, external APIs, persistence, schemas, or a public contract. Do everything in the local checklist first.

- [ ] I traced the real entry point (route, CLI, UI, queue consumer) and tested through it.
- [ ] Existing callers still work: compatibility is kept, or a migration path is written and tested.
- [ ] Authorization is checked on the trusted side for every new or changed operation.
- [ ] Failure paths were exercised: invalid input, timeout, dependency down, duplicate request.
- [ ] Schema or data changes were tried on a copy, and I know how to roll them back.
- [ ] Integration, contract, or end-to-end tests cover the new behavior, and CI is green.
- [ ] Dependency, static analysis (SAST), and secret scans ran and no finding was suppressed without an owner's sign-off.
- [ ] Logs and metrics show the new path working, with no secrets or unneeded personal data in them.
- [ ] Docs, changelog, or an ADR are updated where people depend on this behavior.

## Consequential

Use for writes that move money, contact third parties, touch sensitive data or rights, affect public services, or control physical systems. Do everything in both checklists above, then follow [Consequential workflows](consequential.md).

- [ ] I know who may authorize this action, and I have that authority in writing for this exact task.
- [ ] The operation is a proposal first. Approval is tied to the exact payload, resource, revision, approver, and expiry, and is single use.
- [ ] Authority, approval, and resource state are rechecked at execution time.
- [ ] Each operation has a durable ID and an idempotency key. A retry cannot cause a second effect.
- [ ] Proposed, accepted, executed, confirmed, failed, and unknown states are tracked separately.
- [ ] Timeouts are treated as "unknown" and reconciled against the system of record before any retry or success claim.
- [ ] Bypass attempts were tested: stale approval, changed payload, duplicate submit, concurrent attempts, partial failure.
- [ ] People can inspect, stop, correct, and escalate the action.
- [ ] The evidence kept is enough to audit the action, with access and retention limited to its purpose.
- [ ] Domain safeguards from the conditions table (payments, sensitive data, low connectivity, physical systems, external communications, regulated workflows) were applied where relevant.
