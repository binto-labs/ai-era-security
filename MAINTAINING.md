# Maintaining this manual

The field moves weekly. The manual shouldn't. This page sets out what changes when, and who decides.

## Rate of change by layer

| Layer | Expected change | Trigger |
|---|---|---|
| 0. Rules | Rarely. Yearly at most. | A thesis falls, or a whole class of risk is missing |
| 1. Principles | Twice a year | Thesis confidence shifts, or trade-offs change |
| 2. Patterns | Quarterly | New standards mature, new failure modes observed |
| 3. Controls | Monthly, as needed | Implementation experience, standards updates, test results |
| Evidence | Every research sweep | New assessment |

If you find yourself editing Layer 0 because of this week's news, stop. Put it in evidence first.

## Flow of a change

1. **New information arrives.** Add a dated file under `evidence/assessments/`. Tag every claim ([tags](evidence/README.md#evidence-tags)).
2. **Check the theses.** Does it move confidence in any thesis in `evidence/theses.md`? Update the table and the notes. Record what you changed and why.
3. **Check downstream.** For each thesis that moved, read the principles that depend on it. Change them only if the reasoning, not just the mood, has changed.
4. **Work down.** A principle change means a pattern review. A pattern change means a control review.
5. **Record it.** Add a line to `CHANGELOG.md`.

Changes that start from implementation experience go the other way: fix the control, then check whether the pattern above it was wrong.

## Rules for content

- **Keep the numbering.** Rule N, principle PN, pattern N and its control prefix stay aligned. Adding an eleventh rule means adding all four layers.
- **Control IDs are permanent.** Retire an ID, don't reuse it.
- **Layer 0 stays plain.** No acronyms, no product names, no standards. If a twelve-year-old couldn't follow it, rewrite it.
- **No surprises going down.** A lower layer adds detail. It doesn't add new ideas the layer above didn't hint at.
- **No rule rests on one story.** See the [evidence rule](evidence/README.md#rule-for-using-evidence).
- **Mark what's unproven.** Proposed numbers and untested controls say so.
- **Emerging standards are labelled** *(emerging)* and rechecked each quarter.
- **Date reviews.** Update "Last reviewed" on any file you check, even if nothing changes.

## Review cadence

| When | What |
|---|---|
| Each research sweep | Evidence, theses |
| Quarterly | Patterns and controls. Recheck *(emerging)* standards. Score any forecasts that have come due. |
| Twice a year | Principles. Read Layer 0 aloud to someone non-technical. |
| After any real incident or exercise | Controls that were tested by it |

## Checks

Run before committing:

```bash
python3 tools/check_links.py
```

It checks that every relative link and heading anchor in the repository resolves, and that every control prefix referenced in the principles exists in the catalogue. The same check runs in CI.

## Known gaps

Open items for future versions, roughly in priority order:

1. Bring the 18 October assessment into `evidence/` so T1–T6 have their source.
2. Restore source links in the 12 December assessment.
3. Test the control catalogue against one real system and record what didn't survive.
4. Map controls to NZISM, ASD Essential Eight, NIST CSF 2.0 and FAPI 2.0.
5. A small-organisation edition of Layer 3: what to ask a provider, in plain language.
6. Human-factor defences (AI-enabled phishing, voice cloning, deepfakes), currently only touched on in ID-02.
7. Securing the AI systems themselves: model supply chain, training data, model theft (links to T4).
8. Worked example: one agent deployment designed end to end against rules 2, 3, 4, 5 and 10.
