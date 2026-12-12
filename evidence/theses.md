# Standing theses

*Last reviewed: 12 December 2026*

These are the claims about the world that the manual's principles rest on. Each has a confidence level and a statement of what would weaken it. If a thesis falls, revisit the principles that depend on it.

Confidence levels here mirror the 12 December 2026 assessment. T1 to T6 originate in an earlier canonical assessment (18 October 2026) that isn't yet in this repository. T7 to T11 are proposed, not adopted.

| ID | Thesis | Confidence | Trend | Principles that depend on it |
|---|---|---|---|---|
| T1 | Offensive capability is advancing faster than organisations can harden | Moderate–high | ↑ | P1, P5, P6, P9 |
| T2 | Agents cross control boundaries, including without malicious direction | High | ↑ | P3, P5, P10 |
| T3 | Capable open-weight models spread advanced capability beyond provider control | High for selected capabilities | ↑ | P3, P5, P8 |
| T4 | Distillation, theft and replication of models | Moderate | Concern rising | P5, P8, P12 |
| T5 | Governance is converging across jurisdictions | High | ↑ | Standards choices throughout |
| T6 | Safety regulation and incumbency | Low–moderate | Unchanged | None directly |
| T7 | *(proposed)* AI-enabled attacks will cause correlated disruption across essential services | Not yet rated | New | P8, P9 |
| T8 | *(proposed)* AI-assisted cryptanalysis and quantum computing shorten the assurance life of cryptography | Not yet rated | New | P7 |
| T9 | *(proposed)* People can't reliably tell real from synthetic voice, video or text, and training doesn't close the gap. Deceiving one person stays a cheap route to serious harm. | Moderate–high for detection and training. Moderate for the AI trend. | New | P11 |
| T10 | *(proposed)* Some intrusions get past prevention at every organisation. They're found in days and move in minutes to hours. Whether someone is watching, with authority to act and a rehearsed plan, decides how large the loss is. | Not yet rated | New | P13 |
| T11 | *(proposed)* Data an organisation holds is a standing liability. Theft and exposure of data, more than loss of access, is now the usual lever for extortion and regulatory action. AI lowers the cost of using stolen data and widens what can reach over-shared data. | Moderate–high for the first two sentences. Moderate for the AI trend. | New | P14 |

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

T4 bundles three strands. They have different evidence and matter to different people. Detail is in [research/securing-ai-systems.md](research/securing-ai-systems.md).

**Distillation and extraction through APIs.** Two frontier providers independently reported large-scale campaigns to copy their models through ordinary queries in February 2026, one citing millions of exchanges through thousands of fraudulent accounts `[vendor]`. A government statement to the same effect was reported second-hand `[unverified]`. Confidence that this is happening at scale: moderate to high. Confidence in attribution: low.

**Theft of weights and know-how.** Insider theft of AI trade secrets has been proven in court `[government]` `[incident]`. A published threat model judges some attack routes feasible for state actors and not for others `[evaluation]` `[unverified]` (report not opened). No confirmed public theft of frontier model weights was found as of this review.

**Autonomous replication.** Component capabilities have been shown separately. A fully autonomous, self-hosting, self-spreading system on the public internet is **not established** as of this review.

**Caveat:** provider reports describe abuse of their own services and can't be independently checked. One provider states extraction is mainly a risk to model developers, not to ordinary users.

**Design consequence:** for most organisations T4 isn't about protecting their own weights. It means capability leaves provider control faster than expected (reinforcing T3), and it means the AI providers they depend on are high-value targets holding their data. P12 depends on it for organisations that train or offer models.

**Would weaken it:** evidence that providers detect and stop extraction before useful capability transfers, or independent audits showing weight security at frontier developers meets the higher published security levels.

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

### T9: Human deception (proposed)

Detail and sources in [research/human-deception.md](research/human-deception.md).

**For:** a pooled study puts human deepfake detection near chance `[evaluation]` `[unverified]` (primary not opened); an opened study found listeners labelled AI voices correctly about 60% of the time and took a clone for the real speaker about 80% of the time `[evaluation]`; one opened field study found voluntary embedded phishing training made staff more susceptible, and a larger one, not opened, found little effect from annual training `[evaluation]`; documented losses where one deceived, legitimately signed-in person was enough `[incident]`; national agencies report payment redirection as a leading cause of reported loss `[government]`.

**Against:** in the one official dataset found, losses tagged as AI-related were a small share of the total `[government]`. That figure is a floor, since it relies on victims knowing AI was used. No controlled study was found showing callbacks, dual approval or cooling-off periods reduce losses.

**Note:** P11 holds without the AI trend. Deception worked before AI. AI lowers its cost.

**Would weaken it:** a replicated field study showing trained staff reliably resist AI-generated lures, or a deployed way to authenticate live voice and video across organisations.

### T10: Detection and response (proposed)

Detail and sources in [research/detection-and-response.md](research/detection-and-response.md).

**For:** every framework read separates detection and response from records and recovery `[government]`; two government red-team reports attribute missed intrusions to people and process, not tools `[government]` `[incident]` `[unverified]`; vendor case data put median discovery at 3 to 14 days and average breakout at 29 minutes `[vendor]`; NCSC NZ says attacks now outpace detection and response `[government]`.

**Against:** the time data are vendors' own cases; no independent time-to-detect dataset was found; the fastest attacks outrun any human response, so containment may matter more; no study shows exercises improve outcomes; defensive automation has caused large outages `[incident]`.

**Would weaken it:** independent data showing that organisations with prevention and containment alone, and no monitoring, lose no more than those with it. Or evidence that automatic response needs no human owner.

### T11: Data as a standing liability (proposed)

Detail and sources in [research/data-protection.md](research/data-protection.md).

**For:** national agency reporting that data theft for extortion is the growing focus `[government]`; agency guidance that puts "keep only essential data" ahead of network measures `[government]`; breach detail showing much of what was taken was old `[incident]` `[vendor]`.

**Against:** no controlled study shows that holding less reduces loss. The headline court and regulator cases on over-retention are undecided. The AI-specific part rests on one provider's incident report, laboratory work and vendor data.

**Note:** P14 holds without the AI sentence.

**Would weaken it:** decided cases or regulator findings showing retention played no part in the scale of the large breaches; independent data showing extortion-by-theft falling back; evidence that workplace assistants rarely surface over-shared data in practice.

### Principles with no thesis

P2 (identity) and P4 (credentials) don't depend on any thesis above. They rest on long-standing practice and on incident reporting in the assessments. That's a gap in the argument, not in the rules. A thesis on credential theft as the leading entry route would close it.

## Scorecard for forecasts

Record forecasts here with the date made, so they can be checked.

| Made | Forecast | Check by | Outcome |
|---|---|---|---|
| 2026-12-12 | 0–3 months: more exploitation, emergency patching, temporary service shutdowns | 2027-03 | |
| 2026-12-12 | 3–12 months: wider availability of capable offensive agents; pressure on legacy infrastructure | 2027-12 | |
| 2026-12-12 | 1–3 years: movement to continuously verified software, machine-speed enforcement, workload identity, crypto agility | 2029-12 | |
