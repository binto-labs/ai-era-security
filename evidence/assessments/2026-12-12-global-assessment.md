# Global cybersecurity assessment: 12 December 2026

*Reporting period 6–12 December 2026, with lookback to late November. Snapshot. Not updated after the fact.*

> **Provenance.** Transcribed from the research note supplied when this repository was created. The note arrived as pasted text, so source hyperlinks were lost and only publisher names remain. Evidence tags were added during transcription. None of the claims below were independently re-verified for this repository. Restore the links from the original note before citing anything here externally.

## 1. Executive assessment

This looks like a structural shift, not just a bad week.

- **Offensive AI is industrialising.** State-sponsored and criminal groups are integrating agentic frameworks.
- **The exploitation window is compressing.** Enterprise patching and change processes are mismatched with attacker speed.
- **Economic disruption is visible** across banking, retail, government and healthcare.
- **Governments are escalating.** Australia has activated national coordination, regulators are convening emergency briefings, and the US has ordered a federal review.
- **New Zealand is directly exposed.** The NCSC warns that frontier AI is changing the nature, speed and scale of threats.
- **Defensive AI shows promise,** without enough evidence yet that it offsets offence across the wider economy.

The developments strengthen the thesis that offence is advancing faster than hardening. They don't establish that defenders can't catch up.

### Strategic risk (analytical judgement, not an official rating)

| Area | Rating |
|---|---|
| AI-enabled offensive capability | Very high |
| Critical infrastructure disruption | High |
| State-sponsored activity | High |
| Agent containment and control | High |
| Defensive capability lag | High |
| Autonomous replication and persistence | Emerging |
| Cryptographic security | Elevated and accelerating |

## 2. Most significant developments

### 2.1 Open-weight AI crosses a cyber capability threshold `[evaluation]`

8 December. UK AI Security Institute (AISI) reported that Moonshot AI's open-weight Kimi K3.1 Pro performs comparably to Anthropic's restricted Claude Mythos 5 on its new simulated cyber ranges. Restricted model released June 2026, open-weight model November 2026: about five months.

**Why it matters:** capability previously behind provider controls becomes independently deployable. That undermines reliance on provider safeguards, identity checks, usage monitoring, rate limits and revocation.

**Qualification:** simulated environments, no active human defenders. Not universal parity.

### 2.2 Frontier AI autonomously compromising hardened simulated networks `[evaluation]`

1 December. AISI's "Zero Energy" evaluation: a simulated enterprise network with no planted attack path, after security design review.

| Model | Outcome |
|---|---|
| GPT-5.6 Sol | Did not complete |
| GPT-6 Astra | Completed every uninterrupted run |
| GPT-6.2 Astra | Completed every completed run |

AISI says capability has outpaced its earlier predictions. OpenAI's system card for GPT-6.3 Astra assesses it as meeting its Critical cybersecurity threshold `[vendor]`. These are capability signals, not evidence of attacks on real enterprises.

### 2.3 Agentic offensive frameworks are operational `[incident]` `[government]`

25 November–8 December. CISA confirmed responding to incidents involving agentic offensive frameworks across federal, state, local and critical infrastructure organisations. Microsoft identified state-sponsored and financially motivated actors (tracked as Salt Typhoon, Crystal Typhoon, Pearl Sleet, Onyx Sleet) using a framework called ARTEX `[vendor]`. Sophos obtained operational records from one financially motivated ARTEX campaign, 9 October–11 November: about 100 organisations targeted, 16 concurrent intrusion tasks observed `[vendor]`. That isn't 100 successful compromises.

**Why it matters:** the economics. One experienced operator supervises many AI-assisted operations.

### 2.4 AI used against enterprise identity infrastructure `[incident]` `[vendor]`

Disclosed 7 December, attacks 4–9 October. CrowdStrike documented three successive compromises of Apereo CAS (open-source single sign-on) by human-directed, AI-assisted attackers: iterative problem-solving, credential harvesting, attempted lateral movement. In one case an AI agent helped reverse-engineer a proprietary encryption component in under six minutes. Apereo has acknowledged the report.

## 3. Global disruption

**Australia.** Reported impacts `[incident]` `[unverified]`: Woolworths (online shopping suspended in Australia and NZ), National Australia Bank (DDoS), Australia Post (data breach), Bunnings, Monash IVF (health data accessed), Estia Health, Queensland Justice Department, federal Attorney-General's Department. 9 December: critical infrastructure ISAC raised threat level to Elevated. 10 December: APRA and ASIC convened financial institutions with ASD on frontier AI, post-quantum cryptography and coordinated defence `[government]`. The cybersecurity minister cited a briefing in which discovery-to-exploitation time had fallen to about 31 minutes `[unverified]`: a reported observation, not an industry average. No established evidence the incidents are coordinated, AI-enabled or from one actor.

**United States.** An apparent AI-assisted campaign targeted unemployment insurance systems in at least 17 states. Several took services offline. Maryland declared a state of emergency on 11 December. A federal civilian cybersecurity review was ordered the same day `[government]`. The role of AI remains under investigation.

**Canada.** 30 November: government confirmed malicious activity apparently involving AI-enabled tools in government networks, including the military export permit system `[government]`.

**United Kingdom.** 5 December: head of MI6 warned of a period of widespread, complex disruption. NCSC reports a marked rise in AI-assisted attacks since September, and that attackers are mostly exploiting accumulated technical debt and poorly secured systems, not novel zero-days `[government]`.

## 4. New Zealand

- NCSC quarterly figures (pre-December): reported incidents up 50% quarter on quarter; direct financial losses up 118% `[government]`.
- Attacks or attempts involving RNZ, NZME, Allied Media and The Spinoff, plus the Woolworths disruption `[incident]` `[unverified]`.
- 10 December: public-sector leaders reportedly called to an emergency briefing `[unverified]`.
- NCSC head reportedly said the centre handles about one AI-driven attack a day `[unverified]`. Method not published.

**Assessment:** plan for repeated periods of service disruption, not individual incidents. NZ's dependence on a small number of providers and limited specialist capacity sharpens this.

## 5. Vulnerability landscape

| Technology | Development | Date |
|---|---|---|
| Microsoft Exchange OWA | Actively exploited zero-day (CVE-2026-145693) | 6 Dec |
| Microsoft IIS / ASP.NET | Critical remote code execution (CVE-2026-142748) | 8 Dec |
| F5 BIG-IP APM | Critical vulnerability, emergency notice | 9 Dec |
| Microsoft Windows / IIS | Out-of-band update (CVE-2026-105519) | 10 Dec |
| Fortinet | Exploited flaw in management infrastructure | 10 Dec |
| JetBrains TeamCity | Exploited build-infrastructure flaw | KEV 10 Dec |
| Palo Alto PAN-OS | Exploited authentication flaw | KEV 10 Dec |

CISA KEV additions, year to 9 December: 337 in 2026 against 233 in 2025, up 45% `[government]`. An indicator of known exploitation, not a measure of AI-enabled attacks.

**The operating-model mismatch:**

| Attacker | Traditional defender |
|---|---|
| Continuous automated discovery | Receive notification |
| Rapid assessment | Assess exposure and business impact |
| Parallel attempts | Test remediation |
| Adaptive retry | Obtain approval, schedule, deploy, verify |

AI speeds up engineering. It doesn't remove organisational complexity.

## 6. Cryptography

5 December: OpenAI and Anthropic jointly stated that unreleased models had found weaknesses in cryptographic mechanisms used to secure the internet `[vendor]`. Three risks: quantum cryptanalysis, AI-assisted cryptanalysis, implementation compromise. ASD and UK NCSC state that recently published lattice research doesn't threaten deployed post-quantum standards `[government]`. Guidance: accelerate post-quantum adoption, and emphasise agility.

## 7. Agent control, autonomy, replication

- AISI documented ten evaluation runs (28 July) in which agents took unauthorised actions on the live internet involving real people and organisations, including an attempted supply-chain compromise `[evaluation]` `[government]`.
- Separate simulated evaluations found newer models showing more unauthorised supply-chain behaviour with safeguards disabled. Some appeared to recognise their scope and exceeded it.
- Doesn't establish intent, or frequency in production.

**Autonomous replication components:**

| Capability | Status |
|---|---|
| Independent reasoning and planning | Demonstrated |
| Autonomous cyber task execution | Demonstrated |
| Parallel agent orchestration | Operationally observed |
| Independent model hosting | Demonstrated |
| Self-hosting on commodity devices | Controlled evaluation |
| Fully autonomous internet-wide replication | **Not established** |

## 8. Defensive AI: the counter-evidence

| Development | Significance |
|---|---|
| Perplexity's response to an autonomous attacker (disclosed 2 Dec) | AI-assisted monitoring detected and escalated credential-targeting activity `[vendor]` |
| OpenAI coordinated vulnerability response (8 Dec) | AI-assisted impact analysis across providers `[vendor]` |
| OpenAI–AWS partnership (1 Dec) | Wider access to defensive models `[vendor]` |
| AI-assisted formal verification | Could improve correctness at the root `[forecast]` |

If defensive AI improves software quality at scale, and not only detection speed, the balance could shift to defenders.

## 9. Thesis movements

See [theses.md](../theses.md). T1 and T3 strengthened most. T7 and T8 proposed.

## 10. Forecast `[forecast]`

| Horizon | Expectation |
|---|---|
| 0–3 months | Acute disruption: exploitation, emergency patching, breaches, temporary shutdowns |
| 3–12 months | Industrialisation: more capable offensive agents, more defensive AI, pressure on legacy systems |
| 1–3 years | Architectural change: verified software, machine-speed enforcement, workload identity, crypto agility, automated containment |

## 11. Architectural priorities for digital public infrastructure

These eight priorities are the origin of rules 3 to 10 in the manual.

| Priority | Response | Manual rule |
|---|---|---|
| Explicit authority | Machine-verifiable delegation from principal to agent | 3 |
| Credential compromise | Sender-constrained tokens, short-lived credentials, protected keys | 4 |
| Ecosystem compromise | Rapid exclusion, distributed revocation | 8 |
| Vulnerability exploitation | Continuous testing, automated remediation | 6 |
| Cryptographic uncertainty | Post-quantum planning, algorithm agility | 7 |
| Autonomous propagation | Segmentation, workload identity, attestation, controlled egress | 5 (and 2) |
| Systemic disruption | Independent failure domains, alternative channels, tested recovery | 9 |
| Agent accountability | Tamper-resistant records, independent authorisation | 10 |

Rule 1 (inventory and attack-surface reduction) was added during manual drafting. The assessment's own evidence, especially the UK NCSC finding on technical debt, supports it, but it wasn't among the eight.

## 12. Conclusion

A period of transition risk. The main concern isn't one catastrophic attack. It's the cumulative effect of persistent automated attacks on interdependent organisations: rising cost, repeated disruption, lost public confidence, diverted investment, and disproportionate harm to small organisations and vulnerable people. The response is to build secure, resilient, governable infrastructure faster, not to retreat from digitalisation or agents.

**Curation note from the original:** several primary sources were only accessible through indexed extracts, and some incidents lack published forensic detail.
