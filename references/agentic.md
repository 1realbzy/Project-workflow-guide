# Agentic systems and MCP

## Choose the architecture

1. Map the user journey to business outcomes and identify the authoritative system for each state transition. Use deterministic code for stable workflows and invariants. Introduce a model where interpretation, synthesis, or planning adds measurable value. Use the simplest orchestration that meets the need. Use agent to agent protocols only when independently operated agents need to collaborate.
2. Use MCP to expose narrow tools or data through existing APIs when it improves interoperability or tool access. Preserve the existing system of record. Verify current official MCP and SDK behavior for transport, authorization, version negotiation, and capabilities. Select gateway, isolation, network controls, schema signing, and runtime policy according to the actual threat model.
3. Evaluate the model and tool combination on realistic tasks. Start with read access or disposable fixtures where practical. Expand write access and autonomy once the specific permissions, oversight, and recovery paths are tested. Route work by privacy, connectivity, capability, latency, and cost. Disclose only task necessary data.

## Define and enforce the tool boundary

- Use concise typed input and output contracts with explicit state, failure semantics, and correlation handles. Separate search, retrieval, drafting, and consequential writes. Scope the visible tools per task and namespace overlapping tools. Maintain reviewed, versioned tool contracts and policy. Review pinned updates and patch on a defined cadence suited to the risk.
- Establish identity and delegation at the trusted host or backend. Bind credentials to the intended issuer, audience, and scope. Authorize each agent, server, tool, and resource independently on every execution. Treat identifiers from model arguments as requested resources. Verify tenant, actor, scope, and current revision in the authoritative layer.
- Treat tool descriptions, retrieved content, model output, and tool results as untrusted data. Enforce policy, input validation, permissions, and egress at the applicable host, server, or backend. Prompt instructions, MCP annotations, client confirmation flags, and regex checks do not confer authority. Hashes, signatures, and component inventories establish specific integrity or provenance properties. Assess tool behavior separately.
- For consequential actions, apply the approval and execution rules in [Consequential workflows](consequential.md). Carry a workflow or correlation identifier across servers, maintain a durable record of effects where needed, and report partial completion explicitly. Apply independent authority and current state checks to any compensating action.

## Evaluate from end to end

- Compare with the baseline on task completion, accuracy, harmful or unauthorized actions, latency, and cost as relevant. Test normal, ambiguous, and failure paths with representative tasks and local conditions. Include injection resistance, scope isolation, stale approvals, duplicate sends, narrowed or revoked authority, dependent tool failures, and interrupted sessions where relevant.
- Observe transport, protocol, tool execution, and authoritative business outcome separately. Use structured events with correlation identifiers and the evidence needed to diagnose a failure. Keep raw prompts, credentials, unnecessary personal data, and private model reasoning out of logs. Test the deployed policy surface, including alternate execution paths it is intended to govern.
- For advice that requires a reviewer, tie approval to the exact recipient facing content, case revision, reviewer, source snapshot, and policy version. Provider acceptance, recipient delivery, and recipient outcome each require their own evidence. Preserve correction and escalation channels.

For a worked example, see [Agentic systems and MCP](examples.md#agentic-systems-and-mcp). Check designs against the current MCP specification (authorization and security best practices) and the current OWASP Top 10 for LLM Applications.
