# Worked examples

Each example shows the scenario, the workflow chosen, the key steps, and how the result was verified. They are illustrations, not templates to copy word for word.

## Discovery and prototype

- **Scenario:** A cooperative wants farmers to ask crop questions over WhatsApp. Nobody knows whether farmers will type questions or send voice notes.
- **Workflow:** [Discovery and prototype](delivery.md#discovery-and-prototype). Assurance: local and reversible.
- **Steps:** Collect 20 real past questions from extension officers. Set the criterion up front: "at least 70% of questions can be answered from the existing guides." Build a throwaway script that answers them from synthetic copies of the guides. Compare with the simplest option: an officer replying by hand.
- **Verify:** An officer grades each answer as correct, partly correct, or wrong. Record the score, the sample size, and that the data was synthetic. Do not connect to a live WhatsApp number until authority and safeguards are reassessed.

## Software delivery

- **Scenario:** Add a "reset password" endpoint to an existing FastAPI app.
- **Workflow:** [Software delivery](delivery.md#software-delivery). Assurance: shared, because it touches user records and email.
- **Steps:** Trace the login route, user model, and email service. Reuse the existing token helper. Make tokens single use, short lived, and stored hashed. Return the same response whether or not the email exists. Work on a feature branch with small commits and open a PR ([Engineering practice](engineering.md)).
- **Verify:** Unit tests for token expiry and reuse. An integration test through the real HTTP route with a test mail sink. Confirm that an unknown email gets the same response and timing. CI and the secret scan pass.

## Diagnosis and recovery

- **Scenario:** Mobile money payouts show "pending" for two hours after a provider outage.
- **Workflow:** [Diagnosis and recovery](delivery.md#diagnosis-and-recovery), with [Consequential workflows](consequential.md) because money moved.
- **Steps:** Pause the retry job to stop possible double payments (containment). List the competing explanations: provider never received the request, provider paid but the callback was lost, or our callback handler crashed. Query the provider's status API by operation ID for each pending payout. Fix the handler bug the logs point to.
- **Verify:** Every pending payout is reconciled against the provider record as paid, failed, or still unknown. Only confirmed failures are retried, reusing their original idempotency keys. The original symptom no longer appears for new payouts.

## Migration and release

- **Scenario:** Move the `orders` table from SQLite to Postgres with no lost orders.
- **Workflow:** [Migration and release](delivery.md#migration-and-release). Assurance: shared, close to consequential.
- **Steps:** Confirm who may approve the cutover; permission to prepare is not permission to deploy. Write a resumable copy script that records checkpoints. Rehearse on a copy of production data. Test the restore from backup. Agree on stop conditions, for example "row counts differ" or "error rate above the current baseline."
- **Verify:** Row counts and order total sums match before and after. A sample of orders compares field by field. One real order flows end to end on the new database. The rollback has been rehearsed and its steps are written down.

## Data and ML

- **Scenario:** Predict which farmers will miss a loan repayment.
- **Workflow:** [Data and ML](delivery.md#data-and-ml).
- **Steps:** Define the decision the model supports and the cost of each error type. Check where the data came from, how much is missing, and whether a column leaks the outcome (for example "days overdue"). Start with a baseline: last season's repayment status. Split train and test by time, not at random. Report results by region and by gender.
- **Verify:** The model beats the baseline on the held-out later season. Results reproduce from pinned data and configuration. One surprising finding is checked against the source records. Write down the monitoring plan and the fallback if accuracy drifts.

## Research and artifacts

- **Scenario:** A two-page brief for a grant panel on drone spraying rules in Ghana.
- **Workflow:** [Research and artifacts](delivery.md#research-and-artifacts).
- **Steps:** Identify the audience (panel reviewers) and the decision (fund or not). Use primary sources such as the regulator's current rules, and note each source's date. Separate pilot results from production evidence. Put the requirements in a table.
- **Verify:** Open the final PDF and read it in its real format. Check every figure against its source, check that every link works, and confirm each requested section is present.

## Agentic systems and MCP

- **Scenario:** Give a support agent an MCP tool that issues refunds.
- **Workflow:** [Agentic systems and MCP](agentic.md) plus [Software delivery](delivery.md#software-delivery), with [Consequential workflows](consequential.md).
- **Steps:** Split the tools into `lookup_order` (read only) and `propose_refund` (creates a proposal only). A human approves the exact order, amount, and currency. The backend executes the refund with an idempotency key and checks the approver's authority itself; it does not trust IDs or flags sent by the model. Treat order notes and tool results as untrusted text.
- **Verify:** Tests cover a prompt injection in an order note, a refund for another tenant's order, a changed amount after approval, a duplicate submit, and a provider timeout. Each one is blocked or reconciled, never paid twice. Logs carry correlation IDs and contain no card data or raw prompts.
