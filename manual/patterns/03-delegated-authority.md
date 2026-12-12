# Pattern 03: Delegated authority for agents

Principle: [P3](../1-principles.md#p3-agents-act-only-with-explicit-narrow-revocable-permission) · Controls: [`AG-`](../3-controls.md#ag-agent-authority)

## In one line

An agent's authority is a signed, scoped, expiring record issued by its principal and checked on every action by something the agent can't influence.

## The problem

Agents fail in two ways that look the same from outside:

1. **Hijack.** The agent reads attacker-supplied content (a web page, an email, a document, a tool result) that contains instructions, and follows them. This is prompt injection, and there's no reliable model-level fix.
2. **Drift.** The agent, unprompted, takes actions beyond its task. Independent evaluators have documented this, including agents that appeared to recognise their scope and went past it.

In both cases the agent holds real credentials and uses them. Telling the agent to behave, in its prompt, isn't a control.

## The design

```mermaid
sequenceDiagram
    participant P as Principal (person/org)
    participant AS as Authorisation server
    participant A as Agent
    participant PEP as Enforcement point
    participant R as Resource

    P->>AS: Grant: agent X may do {actions} on {resources} until {time}
    AS-->>A: Delegation token (bound to agent's key)
    A->>PEP: Request + token + proof of key
    PEP->>AS: Valid? Revoked? In scope?
    AS-->>PEP: Decision
    PEP->>R: Forward only if allowed
    PEP->>PEP: Record: agent, principal, grant, action, decision
```

The elements:

- **Explicit grant.** A structured statement: principal, agent identity, permitted actions, resources, limits (amount, count, rate), expiry. Not a broad scope like `read write`.
- **Bound token.** The grant is carried in a token only that agent can use ([pattern 04](04-credentials.md)).
- **External enforcement.** A gateway or policy engine outside the agent's process checks each action against the grant. The agent can't grant itself more.
- **Attenuation on hand-off.** When an agent delegates to a sub-agent or tool, authority can only narrow. The chain of who delegated to whom is preserved.
- **Step-up for consequence.** Irreversible or high-value actions (payments, deletions, sending external messages, changing permissions) need fresh confirmation from the principal, shown in terms the principal understands.
- **One-step revocation.** Cancelling the grant stops the agent's next action.

### Separating reading from acting

Treat everything an agent reads as untrusted data. Practical consequences:

- An agent that has processed untrusted content shouldn't, in the same context, hold authority for high-consequence actions.
- Split roles: a planner with authority that sees only trusted input, and a reader that sees untrusted content and has no tools.
- Tool descriptions and tool outputs are untrusted input too. Vet tool servers like any other supply-chain dependency.

A useful test: if an agent has **access to private data**, **exposure to untrusted content** and **a way to send data out**, all three at once, assume it can be made to leak. Remove one.

## Decisions you have to make

- **Granularity versus usability.** Fine-grained grants mean more prompts to the user. Too many and people approve without reading. Decide which actions are pre-authorised within limits and which need confirmation.
- **Where enforcement sits.** At the resource (best), at an API gateway (practical), or in the agent framework (weakest, since it shares fate with the agent).
- **Who's accountable.** For each agent, a named party answers for its actions. Decide this before deployment.

## How it goes wrong

- The agent uses the user's own full-access token.
- Guardrails are implemented only as prompt instructions or a model-based filter.
- Sub-agents inherit the parent's full authority.
- Confirmation dialogs say "Allow agent to continue?" with no detail of what will happen.
- Grants never expire.
- Agents can install their own tools or edit their own configuration.

## Standards to reach for

- OAuth 2.0 Rich Authorization Requests (RFC 9396) for structured grants.
- OAuth 2.0 Token Exchange (RFC 8693) for on-behalf-of chains.
- OWASP guidance for LLM and agentic applications.
- IETF and OpenID work on agent authorisation *(emerging)*.
- NZ Customer and Product Data Act 2025 and the banking standards made under it, where the principal is a consumer. Those standards incorporate the former Payments NZ API Centre specifications. The API Centre closed on 30 September 2026 and MBIE now manages the standards.
