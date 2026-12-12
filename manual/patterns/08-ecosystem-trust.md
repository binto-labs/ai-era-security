# Pattern 08: Ecosystem trust and revocation

Principle: [P8](../1-principles.md#p8-be-able-to-cut-anyone-off-fast) · Controls: [`EC-`](../3-controls.md#ec-ecosystem-trust)

## In one line

Trust between organisations is a live signal that can be withdrawn, and withdrawal has to propagate faster than an attacker can use it.

## The problem

In a shared ecosystem (open banking, consumer data sharing, a supplier network, an agent marketplace) each participant trusts credentials issued to the others. When one participant is compromised, the attacker holds valid credentials for everyone. If exclusion relies on a daily list refresh, an emailed notice or a certificate expiring, the attacker has hours or days at machine speed.

The same applies to your software supply chain: a compromised dependency, build tool, model or tool server is a trusted participant gone bad.

## The design

**For participant ecosystems:**

- **A registry as the source of truth** for who's a participant, their keys and their permitted roles.
- **Short-lived trust.** Participants' credentials and metadata are refreshed frequently, so stale trust expires on its own.
- **Push revocation.** A revocation event is published and relying parties act on it within minutes. Don't depend on polling alone.
- **Enforcement at every relying party.** Each one checks status at the point of use. Central revocation that isn't checked locally does nothing.
- **Graduated responses.** Suspend, restrict to read-only, or exclude. Not every doubt deserves the full switch.
- **Governance.** Who may trigger, on what evidence, with what notice, and how reinstatement works. An abusable kill switch is a denial-of-service tool.

**For software and AI supply chain:**

- Pin and verify what you consume: signed artefacts, known provenance, version pinning with automated updates through your pipeline.
- Treat models, prompts, agent skills and tool servers as supply-chain items with the same checks.
- New or changed dependencies and tools go through an automated gate before agents or builds can use them.
- Be able to answer "where do we use this?" and block it estate-wide in one action.

**For suppliers:**

- Supplier access uses your identity and containment patterns ([02](02-identity.md), [05](05-containment.md)), not a standing VPN.
- Contracts include notification times measured in hours and the right to suspend access immediately.

## Decisions you have to make

- **Fail open or closed** when the registry or status service is unreachable. High-value actions fail closed. That makes the registry critical infrastructure with its own resilience needs ([pattern 09](09-resilience.md)).
- **Target propagation time.** Pick a number, then test against it.
- **Concentration.** If everyone depends on the same few providers, exclusion of one may not be practical. Know which of your dependencies are too big to cut off, and plan for degraded operation instead.

## How it goes wrong

- Revocation lists cached for 24 hours.
- Long-lived tokens that outlive the participant's exclusion.
- Nobody has authority to exclude a large participant at 2am.
- Supply-chain checks on code, none on models or agent tools.
- Agents permitted to add tool servers or packages on their own initiative.

## Standards to reach for

- OpenID Federation for trust chains and participant metadata.
- OpenID Shared Signals Framework for pushing events between organisations, with the CAEP and RISC event profiles. Those profiles cover sessions, credentials and accounts. A participant-level exclusion event is something the ecosystem has to define.
- SLSA, Sigstore and in-toto for software provenance.
- IETF SCITT for transparent supply-chain statements. The architecture is RFC 9943 (June 2026). It's new, so check tooling maturity before you depend on it.
