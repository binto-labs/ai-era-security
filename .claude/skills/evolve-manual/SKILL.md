---
name: evolve-manual
description: Change the security manual's rules, principles, patterns or controls while keeping the layers aligned. Use when adding or changing a rule, pattern or control, when a thesis has moved, or when the user says "update the manual", "add a rule", "add a control", "integrate this research".
---

# Evolve the manual

Carry one change through the layers. Read `CLAUDE.md` invariants and `MAINTAINING.md` first.

## Decide the size of the change

| Change | Touch |
|---|---|
| Fix or sharpen a control | `manual/3-controls.md`. Check the pattern above still agrees. |
| New control under an existing rule | Controls, and the pattern if it introduces a design idea |
| New failure mode or standard | Pattern page |
| Trade-off or reasoning changes | Principle, then pattern and controls below it |
| New rule | Everything (see below) |

Before adding a rule, test it:

1. Is it a distinct design idea, or a detail of an existing rule? Prefer extending.
2. Does evidence in `evidence/` support it from more than one independent source?
3. Can it be said in one plain sentence a non-technical reader would act on?
4. Would the manual be wrong without it, or just less complete?

If it fails 1 or 2, add controls or a pattern section under an existing rule.

## Adding a rule (number N, prefix XX)

All of these, in one commit:

- [ ] `manual/0-start-here.md`: rule N, plain English, 2 to 3 sentences. Update "If you only do three things" if relevant.
- [ ] `manual/1-principles.md`: section `## PN. <same wording as the rule>` with Why, What it means, Trade-off, You're doing it when, links. Update "How the principles interact".
- [ ] `manual/patterns/NN-<slug>.md`: full template (In one line, The problem, The design, Decisions you have to make, How it goes wrong, Standards to reach for).
- [ ] `manual/patterns/README.md`: index row.
- [ ] `manual/3-controls.md`: section `## XX: <name>` with a table of ID, Control, Tier, Check. Update "Suggested sequence".
- [ ] `README.md`: the numbered rule list, and the rule count wherever it's stated.
- [ ] `manual/editions/*`: add the rule where the audience needs it.
- [ ] `evidence/theses.md`: which thesis the new principle depends on.
- [ ] `GLOSSARY.md`: new terms.
- [ ] `CHANGELOG.md`.

## Writing controls

- One testable statement. "X is Y", not "consider X".
- A tier: B (everyone), E (sensitive data, builds software, deploys agents), C (essential services, ecosystems).
- A check someone could run in an afternoon and get a yes or no.
- Mark proposed numbers as proposals.
- New IDs take the next free number. Retired IDs stay in the table, struck through, with the reason.

## Finish

1. Read the changed rule top to bottom, Layer 0 to Layer 3. Does anything appear lower down that the layer above didn't hint at?
2. `python3 tools/check_links.py`
3. Commit with the layers touched in the message.
