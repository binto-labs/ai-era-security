# AI-Era Security Design Manual: working instructions

A layered security design manual. Plain English on top, engineering detail underneath, evidence kept separate. Markdown only. No build step.

## Layout

| Path | Layer | Changes |
|---|---|---|
| `manual/0-start-here.md` | 0. Rules, plain English | Rarely |
| `manual/1-principles.md` | 1. Why, trade-offs | Twice a year |
| `manual/patterns/NN-*.md` | 2. Design patterns | Quarterly |
| `manual/3-controls.md` | 3. Control catalogue | As needed |
| `manual/editions/` | Audience-specific cuts of the same rules | As needed |
| `evidence/theses.md` | Standing claims with confidence | Each sweep |
| `evidence/assessments/` | Dated sweeps. Frozen once written. | Add only |
| `evidence/research/` | Topic briefs with sources | Add, revise |
| `reviews/` | Dated adversarial reviews and rule proposals | Add only |

`MAINTAINING.md` is the authority on process. Read it before structural changes.

## Invariants (the checker enforces some, you enforce the rest)

1. **One number, every layer.** Rule N = principle PN = pattern NN = one control prefix. Adding a rule means adding all four, plus the README list and patterns index.
2. **Control IDs are permanent.** Retire, never renumber or reuse.
3. **Layer 0 is plain.** No acronyms, product names or standards. A twelve-year-old should follow it.
4. **No surprises going down.** Lower layers add detail, not new ideas.
5. **Evidence before rules.** News goes to `evidence/` first, tagged. A rule never rests on one `[vendor]`, `[forecast]` or `[unverified]` item.
6. **Assessments are frozen.** Never edit a dated assessment's claims. Correct via a new file or a note in `theses.md`.
7. **Say what's unproven.** Proposed numbers and untested controls are labelled.
8. **Sources are real.** Every external claim in `evidence/` has a URL you actually retrieved, the publisher, the date, and a tag. If you couldn't open the primary source, tag `[unverified]`. Never invent a citation, RFC number or statistic.

## Dates and model knowledge

Events in this repository may post-date the model's training. Don't "correct" them from memory and don't vouch for them from memory. Check by search, or leave them tagged as they are.

## Writing style

- Short sentences. Lead with the point. No hype.
- Contractions are fine. NZ/British spelling (organisation, authorisation).
- State how far each source was checked: read in full, publisher's page seen through search, or secondary only.
- No em dashes. Use a full stop, colon or comma.
- Tables for comparisons and controls. Mermaid for flows.
- Pattern pages keep the template in `manual/patterns/README.md`.
- State trade-offs and failure modes. A control without a check isn't a control.

## Commands

```bash
python3 tools/check_links.py   # must pass before every commit
```

## Skills

- `/research-sweep <topic or source>`: gather evidence, tag it, update theses.
- `/evolve-manual <change>`: carry a change through the layers without breaking invariants.
- `/review-manual [scope]`: adversarial review and fact-check.

## Git

Commit small, with a message that says which layer changed and why. Update `CHANGELOG.md` for anything a reader would notice.
