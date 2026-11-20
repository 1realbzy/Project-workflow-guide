# Engineering practice

Follow the project's own conventions first (CONTRIBUTING, CI config, existing scripts). Use this file to fill gaps, not to override a working team process.

## Branches and commits

- Create a feature branch from the default branch for every change. Name it for the work, for example `fix/payout-callback`.
- Make small commits that each do one thing and leave the build passing. Write the message as what the commit does: "Reject reused reset tokens".
- Never force-push a shared branch, rewrite published history, or merge directly into a protected branch (`main`, `develop`, release branches) unless the owner explicitly authorized that exact action.
- Never commit secrets, tokens, `.env` files, or real personal data. If one slips in, stop, tell the owner, and rotate the secret. Deleting it in a later commit does not remove it from history.

## Pull requests and review

- Keep PRs small enough to review in one sitting. Split refactors from behavior changes.
- Write a PR description that covers:
  - **What and why:** the change and the problem it solves, with a link to the issue.
  - **How verified:** commands run, tests added, screenshots or logs.
  - **Risk and rollback:** what could break and how to undo it.
  - **Out of scope:** what this PR deliberately does not do.
- Review for correctness, security, tests, and readability, in that order. Respond to every comment by changing the code or explaining why not.
- Open a PR only when asked or when the project's workflow expects it. Merging is the owner's or reviewer's decision.

## CI/CD gates

- Every PR should run, at minimum: build, lint or type check, tests, and security scans. Treat a red check as a blocker, not noise.
- Fix the cause of a failing check. Do not skip, disable, or mark it optional to get green.
- Deploy through the pipeline, not by hand. Promote the same build artifact from staging to production.
- Gate production deploys on approval where the project requires it, and use staged rollouts (canary or percentage) with a known rollback step.

## Testing levels

| Level | What it proves | When to add |
| --- | --- | --- |
| Unit | A function or class behaves correctly in isolation | Any logic with branches, edge cases, or calculations |
| Integration | Your code works with a real database, queue, or file system | Persistence, queries, transactions, serialization |
| Contract | Producer and consumer agree on an API or event shape | Services owned by different teams, public APIs, mobile clients on old versions |
| End-to-end | A real user path works through the deployed stack | The few critical journeys: sign-in, checkout, core workflow |

- Write a failing test that reproduces a bug before you fix it.
- Keep most tests fast unit tests and a few slow end-to-end tests.
- Test failure paths, not only the happy path.
- Do not delete or weaken a test to make it pass. If the test is wrong, say why in the commit.

## Security scanning

- Run dependency scanning (software composition analysis), static analysis (SAST), and secret scanning in CI, using the tools the project already has.
- Fix findings by upgrading, patching, or changing code. Do not suppress, ignore, or downgrade a finding to pass a gate. If a finding is a true false positive, document why and get the owner's sign-off.
- Pin dependency versions with a lock file. Review what a dependency update changes before merging it.
- For LLM and agent features, check the risks in the current OWASP Top 10 for LLM Applications, such as prompt injection, sensitive data disclosure, and excessive agency.

## Observability

- **Logs:** structured (JSON), with a request or correlation ID, the event, and the outcome. Never log secrets, tokens, full card numbers, raw prompts, or unneeded personal data.
- **Metrics:** for each service track request rate, errors, and latency (the RED method), plus saturation for resources.
- **Tracing:** propagate trace and correlation IDs across services and queues so one request can be followed end to end.
- **SLOs:** define service level objectives for what users feel, for example "99.5% of payout requests confirmed within 60 seconds over 30 days." Use the error budget to decide when to slow releases, following Google SRE practice.
- **Alerting:** page a human on symptoms users feel (SLO burn, failed payments), not on every cause. Each alert needs an owner and a runbook link.

## Docs and decisions

- Update the README when setup, commands, or configuration change.
- Record significant decisions in an Architecture Decision Record (ADR): context, decision, alternatives considered, consequences. Store ADRs in the repo, for example `docs/adr/0007-use-postgres.md`.
- Write a runbook for anything an on-call person may need to do at 2 a.m.
- Keep a changelog for user-visible changes.

## Accessibility

- Follow WCAG guidance for web UIs. At minimum: semantic HTML, labels on every input, alt text on meaningful images, visible focus, full keyboard use, and sufficient colour contrast.
- Do not rely on colour alone to convey meaning.
- Check with an automated tool (for example axe or Lighthouse) and with a quick keyboard-only and screen-reader pass. Automated tools miss many issues.
- Write plain-language text. Support the languages your users actually read.

## Frontend and mobile

- **Responsive design:** test at small phone, tablet, and desktop widths. Design for the low-end Android phones many users actually have, not only flagship devices.
- **Slow and offline networks:** throttle the network in testing. Show loading and error states. Queue user actions offline and sync with idempotency keys so a retry never duplicates an effect. Cache read data with an expiry and show when it was last updated.
- **Performance:** keep bundle and image sizes small. Measure on a real mid-range device.
- **Release channels:** ship mobile builds through internal testing, then beta (TestFlight, Play internal or closed testing), then a staged production rollout. Follow each app store's current review rules.
- **Old app versions:** mobile users update slowly. Keep APIs backward compatible or force-update deliberately, and use contract tests to protect old clients.
- **Device testing:** test on real devices or a device farm across OS versions and screen sizes, including at least one low-memory Android device.
- **Secrets:** never ship API keys or secrets in a client app; anyone can extract them. Call your backend instead.
