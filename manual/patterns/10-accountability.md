# Pattern 10: Accountability and independent enforcement

Principle: [P10](../1-principles.md#p10-keep-records-nobody-can-quietly-change) · Controls: [`AC-`](../3-controls.md#ac-accountability)

## In one line

Every consequential action leaves a record the actor couldn't have altered, and every permission check is made by something the actor doesn't control.

## The problem

Agents act quickly, in volume, across systems. When something goes wrong you need to know which agent, for which principal, under which grant, did what, and why it was allowed. If the agent writes its own logs, or enforcement lives inside the agent, a hijacked or drifting agent can act and then tidy up. Human intruders do the same.

Detection has the same weakness. Automated intrusions look like bursts of fast, methodical, legitimate-looking activity. You can't spot that without good records of normal behaviour.

## The design

**What to record, per action:**

| Field | Example |
|---|---|
| Actor identity | Agent deployment ID, workload identity |
| On behalf of | Principal (person or organisation) |
| Authority | Grant or delegation ID, and the chain if sub-delegated |
| Action and target | API call, resource, parameters (redacted where needed) |
| Decision | Allowed or denied, by which policy version |
| Context | Time, origin, task or session ID |
| Agent specifics | Model and version, tools available, hash or pointer to inputs that led to the action |

**Where records go:**

- Written by the enforcement point, not the actor.
- Shipped immediately to a store the actor has no write or delete access to.
- Append-only, with integrity protection (hash chaining or a transparency log), so gaps and edits are detectable.
- Separate administration from the systems being recorded.

**Independent enforcement:**

- The policy decision is made outside the agent's process and outside the application's own code where possible.
- Policy is versioned and reviewed like code.
- Changes to policy, grants and logging configuration are themselves recorded, and alert.

**Use the records** (who watches and who acts is [pattern 13](13-detection-and-response.md)):

- Baseline normal behaviour per identity. Alert on deviation: new destinations, unusual volume, access outside the grant's usual pattern, activity at machine tempo from a human account.
- Automated first response for clear signals: suspend the grant, isolate the workload. Humans review after. Defensive AI is useful here for triage and correlation, with people deciding on anything irreversible.

## Decisions you have to make

- **Privacy.** Agent records can include personal data and the content of what the agent read. Decide what's stored in full, what's hashed, and retention periods. Involve your privacy lead early.
- **How much reasoning to keep.** Model reasoning traces help investigations but are large, sensitive and not always faithful to what the model actually did. Keep inputs, tool calls and outputs as the primary record.
- **Automated response authority.** Which signals can trigger suspension without a human. Start narrow and widen as false-positive rates are known.

## How it goes wrong

- Logs stored on the host that generated them.
- Agent actions logged under the user's identity, so they can't be told apart.
- Security team can't query the logs fast enough for them to matter.
- Logging disabled by the same admin role an intruder would obtain.
- Records kept, never read.
- Model-based monitoring as the only control. A monitor can be fooled by the same content that fooled the agent.

## Standards to reach for

- Transparency-log designs (Certificate Transparency. RFC 9162 is version 2.0 and Experimental; it obsoletes RFC 6962) as a model for tamper-evidence.
- OpenTelemetry for consistent trace and event structure, including GenAI semantic conventions *(emerging)*.
- NIST SP 800-92 for log management. The final version dates from 2006. Revision 1 was issued as a draft in October 2023.
- Privacy Act 2020 (NZ) for handling personal data in records.
