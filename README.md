# AI-Era Security Design Manual

A layered manual for designing systems that stay safe when attackers use AI and when your own software includes AI agents.

Read as far down as you need. Each layer says the same thing in more detail.

| Layer | File | Who it's for | Reading time |
|---|---|---|---|
| **0. Start here** | [manual/0-start-here.md](manual/0-start-here.md) | Anyone. No technical background needed. | 5 min |
| **1. Principles** | [manual/1-principles.md](manual/1-principles.md) | Leaders, product owners, risk owners | 20 min |
| **2. Patterns** | [manual/patterns/](manual/patterns/README.md) | Architects and tech leads | 10 min each |
| **3. Controls** | [manual/3-controls.md](manual/3-controls.md) | Engineers, auditors, assessors | Reference |
| **Small organisations** | [manual/editions/small-organisations.md](manual/editions/small-organisations.md) | Owners, office managers and their IT providers | 20 min |
| **Evidence** | [evidence/](evidence/README.md) | Anyone asking "why do you believe that?" | Reference |

Unfamiliar term? See the [glossary](GLOSSARY.md).

## How the layers connect

There are fourteen rules. Each rule keeps the same number at every layer.

```mermaid
flowchart LR
    R["Layer 0<br/>Rule 4<br/><i>Make stolen keys useless</i>"] --> P["Layer 1<br/>Principle P4<br/><i>why, trade-offs</i>"]
    P --> D["Layer 2<br/>Pattern 04<br/><i>design, failure modes</i>"]
    D --> C["Layer 3<br/>Controls CR-01..08<br/><i>what to build, how to check</i>"]
    E["Evidence<br/>theses, incidents"] -.supports.-> P
```

So if rule 4 matters to you, go to P4, then pattern 04, then the `CR-` controls. Nothing at a lower layer should surprise someone who read the layer above.

## The fourteen rules

1. Know what you have. Remove what you don't need.
2. Give every person, machine and agent its own identity.
3. Agents act only with explicit, narrow, revocable permission.
4. Make stolen keys useless.
5. Build in compartments. Control what leaves.
6. Fix flaws at machine speed.
7. Keep cryptography swappable.
8. Be able to cut anyone off, fast.
9. Keep working while under attack.
10. Keep records nobody can quietly change.
11. Design so one fooled person can't cause serious harm.
12. Protect the AI itself.
13. Watch for trouble. Rehearse your response.
14. Keep less data. Guard what you keep.

## What this manual is, and isn't

- **It is** design guidance: decisions you make when building or buying systems.
- **It isn't** a threat feed. News goes in [evidence/](evidence/README.md), dated and tagged. The rules should change far more slowly than the news.
- **It isn't** a compliance framework. It points at standards (NZISM, ASD Essential Eight, NIST, FAPI) rather than replacing them.
- **It isn't** finished. See [MAINTAINING.md](MAINTAINING.md) for how it changes.

## Two goals, one design

The manual serves two goals that are usually run as separate programmes and shouldn't be:

1. **Let legitimate agents work safely.** Identity, delegated authority, narrow permissions, accountability, revocation.
2. **Make infrastructure hostile to unauthorised agents.** Hardening, isolation, detection, attestation, resilience.

The same building blocks do both jobs. Rules 2, 3, 4, 8 and 10 lean towards the first goal. Rules 1, 5, 6, 7 and 9 lean towards the second. Rules 11 to 14 serve both: they protect the people in the loop, the AI in it, the watch kept over it, and the data underneath it.

## Status

Version 0.3, December 2026.

- **Untested.** No control has been tried against a real system. Time targets and amounts are proposals.
- **Sources partly read.** Every research finding is marked as opened at source, seen through search, or secondary only. Two agency sites (ASD and CISA) and all statute text remain unread. See [evidence/README.md](evidence/README.md#how-far-sources-were-checked).
- **Reviewed once.** An adversarial review of v0.1 is in [reviews/](reviews/2026-12-12-v0.1.md). Its factual fixes and top two gaps are done. Its rewrites of weak controls are open.

See [CHANGELOG.md](CHANGELOG.md).
