# Evidence

The manual's rules should be stable. The evidence behind them isn't. This folder keeps the two apart.

| File | What it is |
|---|---|
| [theses.md](theses.md) | The standing claims the manual rests on, with confidence levels and what would change them |
| [assessments/](assessments/) | Dated research sweeps. Snapshots, not updated after the fact. |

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
