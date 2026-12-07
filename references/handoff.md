# Handoff and definition-of-done report

Close every non-trivial task with this report. Keep it short. Show evidence, not adjectives: a command and its result, a test name, a link, a screenshot path.

## Definition of done

Work is done when all of these are true:

- The agreed outcome is observable through the real entry point.
- The checklist for the assurance level ([checklists](checklists.md)) is complete or each gap is listed.
- Every action has a known state. Anything still "unknown" is listed with its lookup handle.
- The next person can continue from this report without asking you.

For graph execution, include the contract revision, node statuses and attempts, combined revision and integration evidence, budget or stop conditions reached, and any unavailable independent checks or enforcement. Unknown effects and unmet required gates prevent declaring the affected outcome complete.

## Template

```markdown
## Summary
<One or two sentences: what was delivered and whether the outcome is met.>

## What changed
- <file, system, or artifact>: <change>

## How verified
- <check>: <command, test, or observation> -> <result and where the evidence is>

## Action states
| Action | State (proposed / accepted / executed / confirmed / failed / unknown) | Evidence or lookup ID |
| --- | --- | --- |

## Assumptions
- <assumption you relied on and did not confirm>

## Open risks and gaps
- <risk or unverified area>, <impact>, <suggested mitigation>

## Next steps
- <action>, <owner: you / user / team>, <needs approval? yes/no>
```

## Filled example

```markdown
## Summary
Added a password reset endpoint to the API. The outcome is met in staging; production deploy is waiting for approval.

## What changed
- `app/routes/auth.py`: new `POST /auth/reset` and `POST /auth/reset/confirm` routes.
- `app/models/reset_token.py`: hashed, single-use tokens with a 30-minute expiry.
- `tests/test_reset.py`: 9 new tests.
- `docs/adr/0012-password-reset-tokens.md`: why tokens are stored hashed.

## How verified
- Unit and integration tests: `pytest tests/test_reset.py` -> 9 passed (CI run linked on the PR).
- Real route in staging: requested a reset for a test user, received the email in the mail sink, reset worked, and a second use of the same link returned 400.
- Unknown email returns the same 202 response as a known one (checked with curl).
- Secret scan and dependency scan: no new findings.

## Action states
| Action | State | Evidence or lookup ID |
| --- | --- | --- |
| PR opened | confirmed | PR link |
| Staging deploy | confirmed | pipeline run link |
| Production deploy | proposed | waiting for owner approval |

## Assumptions
- The 30-minute token expiry is acceptable; product has not confirmed it.

## Open risks and gaps
- No rate limit on `/auth/reset` yet, so the endpoint could be used to flood mailboxes. Suggest a per-IP and per-email limit before production.

## Next steps
- Approve the production deploy (owner, needs approval: yes).
- Add rate limiting (next PR, needs approval: no).
```
