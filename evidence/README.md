# Evidence

The manual's rules should be stable. The evidence behind them isn't. This folder keeps the two apart.

| File | What it is |
|---|---|
| [theses.md](theses.md) | The standing claims the manual rests on, with confidence levels and what would change them |
| [assessments/](assessments/) | Dated research sweeps. Snapshots, not updated after the fact. |
| [research/human-deception.md](research/human-deception.md) | Topic brief behind rule 11 |
| [research/securing-ai-systems.md](research/securing-ai-systems.md) | Topic brief behind rule 12 and thesis T4 |
| [research/small-organisations.md](research/small-organisations.md) | Topic brief behind the small-organisation edition |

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

Be clear-eyed about this. As of December 2026:

| Material | How it was checked |
|---|---|
| 12 December assessment | Not checked. Transcribed from a note whose links were lost. |
| The three research briefs | Web search only. The research environment couldn't open publishers' sites, so no primary document was read in full. Each brief says which findings came from the publisher's own page (as quoted by search) and which from secondary coverage. |
| Standards cited in the manual | Number, title and status confirmed by search against publishers' listings. Full texts not opened. |

So the strictest reading of the `[unverified]` tag applies widely. The direction of the findings is supported by several independent sources each. The specific numbers are leads to confirm. Re-reading the primaries is the first item in [known gaps](../MAINTAINING.md#known-gaps).
