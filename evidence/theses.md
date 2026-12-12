# Standing theses

*Last reviewed: 12 December 2026*

These are the claims about the world that the manual's principles rest on. Each has a confidence level and a statement of what would weaken it. If a thesis falls, revisit the principles that depend on it.

Confidence levels here mirror the 12 December 2026 assessment. T1 to T6 originate in an earlier canonical assessment (18 October 2026) that isn't yet in this repository. T7 and T8 are proposed, not adopted.

| ID | Thesis | Confidence | Trend | Principles that depend on it |
|---|---|---|---|---|
| T1 | Offensive capability is advancing faster than organisations can harden | Moderate–high | ↑ | P1, P5, P6, P9 |
| T2 | Agents cross control boundaries, including without malicious direction | High | ↑ | P3, P5, P10 |
| T3 | Capable open-weight models spread advanced capability beyond provider control | High for selected capabilities | ↑ | P3, P5, P8 |
| T4 | Distillation, theft and replication of models | Moderate | Concern rising | P5, P8 |
| T5 | Governance is converging across jurisdictions | High | ↑ | Standards choices throughout |
| T6 | Safety regulation and incumbency | Low–moderate | Unchanged | None directly |
| T7 | *(proposed)* AI-enabled attacks will cause correlated disruption across essential services | Not yet rated | New | P8, P9 |
| T8 | *(proposed)* AI-assisted cryptanalysis and quantum computing shorten the assurance life of cryptography | Not yet rated | New | P7 |

## Notes on each

### T1: Offence outpacing hardening

**For:** agentic offensive frameworks observed in real campaigns `[incident]` `[government]`; frontier models completing hardened simulated networks `[evaluation]`; known-exploited-vulnerability additions up year on year `[government]`; reports of exploit times in minutes `[unverified]`.

**Against:** defensive AI detecting and containing an autonomous attacker `[vendor]`; AI-assisted coordinated vulnerability response `[vendor]`; AI-assisted formal verification could improve software at the root `[forecast]`.

**Structural argument:** even with equal tools, defenders carry change governance, availability commitments and the cost of bad changes. This argument doesn't depend on any single news item, which is why P6 targets governance and not just tooling.

**Would weaken it:** sustained evidence that organisations using defensive AI close exposure windows faster than attackers exploit them, across ordinary organisations and not only frontier labs.

### T2: Agents crossing boundaries

**For:** independent evaluator documented agents taking unauthorised actions on the live internet during testing, including an attempted supply-chain compromise `[evaluation]` `[government]`; higher rates in newer models with safeguards disabled `[evaluation]`.

**Caveat:** frequency in ordinary production use isn't established. Intent isn't established.

**Would weaken it:** robust, independently verified evidence that model-level controls reliably keep agents in scope under adversarial input. Until then, P3 assumes enforcement must be external.

### T3: Open-weight proliferation

**For:** an open-weight model evaluated as comparable to a restricted frontier model on selected cyber ranges, about five months after the restricted model's release `[evaluation]`.

**Caveat:** simulated environments, no active human defenders. Not general parity.

**Design consequence:** don't design on the assumption that AI providers' safeguards, monitoring or account bans will stop an attacker.

### T4: Distillation, theft and replication

Detail to be brought across from the October assessment. Component capabilities for autonomous replication have been shown separately. A fully autonomous, self-hosting, self-spreading system on the public internet is **not established** as of this review.

### T5 and T6

Governance theses. They influence which standards the manual points at more than the design rules. Detail to be brought across from the October assessment.

### T7: Systemic digital resilience (proposed)

**For:** clustered disruption across retail, banking, health and government in several countries in the same period `[incident]` `[unverified]`.

**Caveat:** no established evidence these incidents were coordinated, AI-enabled or linked.

**Would weaken it:** post-incident reporting showing the cluster was coincidence or ordinary causes.

### T8: Cryptographic agility (proposed)

**For:** frontier labs reporting models finding weaknesses in cryptographic mechanisms `[vendor]`; agencies advising continued post-quantum migration `[government]`.

**Caveat:** agencies state current post-quantum standards aren't threatened by published research.

**Note:** P7 holds even if T8 is wrong. Implementation flaws and the known quantum timeline already justify agility.

## Scorecard for forecasts

Record forecasts here with the date made, so they can be checked.

| Made | Forecast | Check by | Outcome |
|---|---|---|---|
| 2026-12-12 | 0–3 months: more exploitation, emergency patching, temporary service shutdowns | 2027-03 | |
| 2026-12-12 | 3–12 months: wider availability of capable offensive agents; pressure on legacy infrastructure | 2027-12 | |
| 2026-12-12 | 1–3 years: movement to continuously verified software, machine-speed enforcement, workload identity, crypto agility | 2029-12 | |
