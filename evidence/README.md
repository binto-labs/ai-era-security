# Evidence

The manual's rules should be stable. The evidence behind them isn't. This folder keeps the two apart.

| File | What it is |
|---|---|
| [theses.md](theses.md) | The standing claims the manual rests on, with confidence levels and what would change them |
| [assessments/](assessments/) | Dated research sweeps. Snapshots, not updated after the fact. |
| [research/human-deception.md](research/human-deception.md) | Topic brief behind rule 11 |
| [research/securing-ai-systems.md](research/securing-ai-systems.md) | Topic brief behind rule 12 and thesis T4 |
| [research/small-organisations.md](research/small-organisations.md) | Topic brief behind the small-organisation edition |
| [research/detection-and-response.md](research/detection-and-response.md) | Topic brief behind rule 13 and thesis T10 |
| [research/data-protection.md](research/data-protection.md) | Topic brief behind rule 14 and thesis T11 |

## Evidence tags

Every claim taken from research carries one tag. They aren't equal.

| Tag | Meaning | Weight |
|---|---|---|
| `[incident]` | Something that happened to a real organisation, reported by the victim, a responder or a government | Strong, if forensic detail is published |
| `[evaluation]` | A capability test in a controlled or simulated setting | Shows what's possible, not what's common |
| `[government]` | A statement or advisory from a national agency | Usually reliable. Methods often not published. |
| `[vendor]` | A claim by a company about its own product or its own incident | Check for independent confirmation |
| `[forecast]` | A prediction | Opinion. Record it so it can be scored later. |
| `[unverified]` | Reported second-hand, or the source couldn't be read in full | Don't build on it alone |

## Rule for using evidence

A design rule shouldn't depend on a single item tagged `[vendor]`, `[forecast]` or `[unverified]`. If removing one news story would remove the rule, the rule isn't ready.

## How far sources were checked

Every finding in a research brief carries a marker:

| Marker | Meaning |
|---|---|
| **F** | The primary was opened and the cited section read |
| **P** | The publisher's own page was seen only as a search extract |
| **S** | Secondary coverage only. Always also tagged `[unverified]`. |

Position as of 12 December 2026:

| Material | How it was checked |
|---|---|
| 12 December assessment | Not checked. Transcribed from a note whose links were lost. |
| Human deception brief | 17 of 25 in-scope findings opened at source, 7 of those corrected. The pooled deepfake-detection study and the larger phishing-training study are on sites that couldn't be reached. |
| Securing AI systems brief | 22 of 27 items opened, 7 corrected. The RAND weights report, ENISA and MITRE ATLAS couldn't be opened. |
| Small organisations brief | 21 of 36 findings opened, 5 corrected. Nothing from ASD could be opened. |
| Detection and response, data protection briefs | Written with access to primaries. Each lists what was opened. Statute text and regulator sites were not reachable. |
| Standards cited in patterns 01 to 10 | Number, title and status confirmed by search. A subset opened in full during benchmarking. |

Two sites refuse automated readers and so remain unread throughout: ASD (cyber.gov.au) and CISA (cisa.gov). Anything attributed to them is at best **P**. A person with a browser can close that gap quickly. It's the first item in [known gaps](../MAINTAINING.md#known-gaps).
