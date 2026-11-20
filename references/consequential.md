# Consequential workflows

Use with the [Consequential checklist](checklists.md#consequential). For worked examples involving money and tool-driven refunds, see [Diagnosis and recovery](examples.md#diagnosis-and-recovery) and [Agentic systems and MCP](examples.md#agentic-systems-and-mcp).

## Authority and approval

1. Establish the verified actor, task purpose, permitted action, resource and tenant, and expiry. Treat authentication, consent, role or delegation, and human approval as separate decisions. A record match, phone number, PIN, or OTP can establish only the fact that the relevant verification mechanism actually checks. Require authorization independently of the supplied identifier.
2. Represent consequential work as a proposed operation. Bind any required human approval to the exact payload, resource, revision, approver, purpose, policy and relevant source versions, with expiry and single use. Present the actual effect and scope for review. A material change invalidates the approval.
3. Recheck live authority, approval, and resource revision at execution. Consume the approval and claim the operation atomically where the storage boundary allows. Where multiple systems are involved, persist an intent and track the state of each external effect. Maintain human inspection, stop, correction, escalation, and contest mechanisms appropriate to the effect.

## Effects, retries, and evidence

- Give each operation a durable identity. Reuse the idempotency key only for the same logical operation and payload. Retry an authorized operation through its existing execution claim after establishing the permitted retry condition. Recheck live authority and applicable constraints. Never use approval again to create a second operation. A different payload requires its own validated intent. Track proposed, accepted or pending, executed, and confirmed states where they differ. Record definitive failure separately from unknown.
- A timeout or ambiguous response leaves the effect unknown. Retain the authoritative lookup handle, display the last known state with its timestamp where useful, and reconcile with the system of record before retrying, compensating, or reporting success. A queued response establishes acceptance only. Handle split outcomes explicitly.
- Store only sufficient evidence for verification. Capture the necessary actor, purpose, scoped action, input and policy versions, approval, timestamps, correlation identifiers, execution evidence, and authoritative result. Protect access, retention, and deletion according to the system's purpose and applicable rules. Past decisions provide evidence and context. Recheck present authority and policy.
- Verify approval bypass resistance and execution behavior under stale state, changed payloads, duplicate submissions, concurrent attempts, timeouts, and partial failure. Use systems and data within the authorization granted for the task.

## Conditions that change the design

| Condition | Apply |
| --- | --- |
| Payments and settlement | Use a payment intent. Bind authority to payee or merchant, amount, currency, rail, expiry, and intent revision. Keep PINs and raw credentials outside model context. Reconcile with authoritative payment and settlement records before retries, refunds, or completion claims. |
| Sensitive data, public services, and crisis support | Verify applicable authority, jurisdiction, retention, and access rules with current official sources. Limit records by user and purpose. Verify referral sources. Protect shared device sessions and provide understandable disclosure, correction, human escalation, and redress. |
| Low connectivity, shared phones, and voice | Persist workflow state. Offer an accessible fallback such as SMS, USSD, or assisted support where it serves the actual users. Read back sensitive identifiers and amounts in the user's language and support correction before execution. Cache data with source, version, retrieval time, and expiry. Revalidate authority online when required. |
| Physical or edge systems | Preserve deterministic local control and safe fallback for critical operations. Define permitted offline scope and expiry. Verify device identity and authorization outside model inputs. Revalidate policy, device authorization, and current state on reconnect. |
| External communications or advice | Preserve required review, bind approval to the content and destination, and use the intended channel with supported authorization. Track provider acceptance, delivery, and audience outcome as separate facts. |
| Interoperability and regulated workflows | Verify current protocol versions, implementation profiles, terminology, mapping, legal scope, and contractual obligations. Treat taxonomies and case studies as inputs to an assessment. Require observed evidence for compatibility and operational claims. |
