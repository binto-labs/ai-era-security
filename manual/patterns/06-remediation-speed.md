# Pattern 06: Remediation at machine speed

Principle: [P6](../1-principles.md#p6-fix-flaws-at-machine-speed) · Controls: [`VR-`](../3-controls.md#vr-vulnerability-response)

## In one line

Cut the number of urgent fixes you face, and remove human wait time from the ones that remain.

## The problem

The traditional sequence (receive notice, assess exposure, assess business impact, test, get approval, schedule, deploy, verify) has seven hand-offs and was designed for a world where exploitation took weeks. The attacker's loop (discover, assess, attempt in parallel, adapt) has none. Defenders with equally good AI are still held back by approvals, dependencies and fear of breaking production.

So the fix isn't mainly a tooling problem. It's a governance and architecture problem.

## The design

**1. Shrink the queue (prevent).**

- Fewer components and fewer exposed services ([pattern 01](01-inventory-and-attack-surface.md)).
- Memory-safe languages for new code, and for rewrites of the riskiest parsers and network-facing parts.
- Continuous security testing in the pipeline: static analysis, dependency checks, fuzzing, and AI-assisted code review and adversarial testing of your own systems.
- Formal verification for small, critical components where it's now affordable.

**2. Shorten the path (respond).**

| Step | Old | Target |
|---|---|---|
| Am I affected? | Email and meetings | Automated query against inventory |
| How urgent? | CVSS score | Is it exploited? Is it exposed? What does it reach? |
| Approval | Change board | Pre-approved class with guardrails |
| Deploy | Scheduled window | Automated staged rollout |
| Safety | Manual test | Health checks and automatic rollback |
| Verify | Someone checks later | Automated re-scan closes the ticket |

**3. Shield when you can't patch.**

A pre-agreed set of fast mitigations that buy time: block at the edge, disable the feature, isolate the system, take it offline. Decide in advance who can invoke each one and which services may be taken down without escalation. Taking a service offline deliberately is a legitimate control. Several governments have done so under attack.

**4. Pre-approve by class.**

Define change classes that don't need case-by-case approval, for example: security patch to an internet-facing system, flaw is known to be exploited, rollout is staged, rollback is automatic. Governance moves from approving changes to approving the rules, and auditing afterwards.

## Decisions you have to make

- **Time targets by tier.** See [`VR-02`](../3-controls.md#vr-vulnerability-response). The targets there are deliberately aggressive. Set yours on purpose rather than inheriting "30 days".
- **How much autonomy for AI remediation.** AI can propose and test fixes. Whether it can merge and deploy unattended depends on test coverage and rollback quality. Start with AI-proposed, human-approved, and widen as evidence builds.
- **Vendor dependency.** For appliances and SaaS you can't patch yourself, the shield option and contract terms are your only levers.

## How it goes wrong

- Speeding up patching without rollback, then causing an outage and losing the mandate.
- Prioritising by severity score alone, so the queue is always full of "criticals".
- Emergency process exists but needs three senior people who are asleep.
- Edge devices and build servers sit outside the automated pipeline. They're the most exploited.
- AI-generated fixes merged without tests.

## Standards to reach for

- CISA KEV and FIRST's EPSS for exploitation signals; SSVC for decision-making.
- VEX to suppress non-exploitable findings.
- Progressive delivery practices (canary, blue-green, feature flags).
- CISA and partner agency guidance on memory-safe roadmaps.
