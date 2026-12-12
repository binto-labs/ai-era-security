# Layer 2: Patterns

*For architects and tech leads. One page per rule: the design, the decisions you have to make, and how it usually goes wrong.*

Up: [Layer 1 principles](../1-principles.md) · Down: [Layer 3 controls](../3-controls.md)

| # | Pattern | Rule | Controls |
|---|---|---|---|
| 01 | [Inventory and attack surface](01-inventory-and-attack-surface.md) | Know what you have | `AS-` |
| 02 | [Identity for people, workloads and agents](02-identity.md) | Own identity for everything | `ID-` |
| 03 | [Delegated authority for agents](03-delegated-authority.md) | Explicit, narrow, revocable permission | `AG-` |
| 04 | [Theft-resistant credentials](04-credentials.md) | Make stolen keys useless | `CR-` |
| 05 | [Containment and egress control](05-containment.md) | Compartments | `CT-` |
| 06 | [Remediation at machine speed](06-remediation-speed.md) | Fix fast | `VR-` |
| 07 | [Cryptographic agility](07-crypto-agility.md) | Swappable cryptography | `CY-` |
| 08 | [Ecosystem trust and revocation](08-ecosystem-trust.md) | Cut anyone off | `EC-` |
| 09 | [Resilience and recovery](09-resilience.md) | Keep working | `RS-` |
| 10 | [Accountability and independent enforcement](10-accountability.md) | Tamper-resistant records | `AC-` |
| 11 | [Deception-resistant processes](11-deception-resistant-processes.md) | One fooled person can't cause serious harm | `HD-` |
| 12 | [Protecting AI systems](12-protecting-ai-systems.md) | Protect the AI itself | `MS-` |
| 13 | [Detection and response](13-detection-and-response.md) | Watch for trouble, rehearse your response | `DR-` |
| 14 | [Data protection](14-data-protection.md) | Keep less data, guard what you keep | `DP-` |

## Page template

Every pattern page has the same sections, so you can skim:

- **In one line**: the rule restated for designers.
- **The problem**: what breaks without it.
- **The design**: the shape of the answer.
- **Decisions you have to make**: where judgement is needed.
- **How it goes wrong**: common failure modes.
- **Standards to reach for**: existing work to use rather than invent.

Standards marked *(emerging)* are still moving. Check their current status before you depend on them.
