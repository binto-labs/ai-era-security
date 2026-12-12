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

- **Keep the numbering.** Rule N, principle PN, pattern N and its control prefix stay aligned. Adding a rule means adding all four layers.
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

It checks that every relative link and heading anchor in the repository resolves, and that every control prefix referenced in the principles exists in the catalogue, and that the rule count is the same in every layer. The same check runs in CI.

## Known gaps

Open items, roughly in priority order. Items 3 to 8 come from the [December 2026 review](reviews/2026-12-12-v0.1.md), which has the detail.

1. **Read what the machines couldn't.** ASD (cyber.gov.au) and CISA (cisa.gov) refuse automated readers. Privacy Commissioner, OAIC, legislation and NZISM sites weren't reachable. A person should open the items marked **P** or **S** in `evidence/research/` from those publishers, starting with Essential Eight patch timeframes, the pooled deepfake-detection study, and the Privacy Act wording behind rule 14.
2. **Bring in the 18 October assessment** so T1 to T6 have their source, and restore links in the 12 December assessment.
3. **Detection and incident response.** Closed in v0.3 by rule 13.
4. **Data protection and minimisation.** Closed in v0.3 by rule 14. Legal duties are covered only as far as search extracts allowed.
5. **Weak controls.** The review lists about twenty controls whose check can be passed on paper, with a suggested rewrite for each. Not yet applied: they're judgement calls.
7. **Legal duties and framework mapping.** Privacy Act breach notification, Customer and Product Data Act duties, NCSC NZ Minimum Cyber Security Standards, NZISM, ASD Essential Eight, NIST CSF 2.0, FAPI 2.0.
8. **Cloud and SaaS control plane.** Account structure, root admin, tenant configuration, third-party app consent.
9. **Finish benchmarking the time targets.** Done against UK NCSC, NCSC NZ and Cyber Essentials (see `reviews/2026-12-12-benchmarks.md`). Still to compare: ASD Essential Eight and CISA directives, whose sites refused automated access. CR-01, AS-01, EC-02 and VR-01 have no comparable requirement in anything opened.
10. **Test the catalogue against one real system** and record what didn't survive.
11. **Worked example:** one agent deployment designed end to end against rules 2, 3, 4, 5, 10 and 12.
12. **Rule count.** Fourteen rules is a lot for a one-page guide. Before adding a fifteenth, consider grouping Layer 0 into three or four headings.
13. **Evidence that process controls work.** No controlled study was found showing callbacks, dual approval or cooling-off periods reduce losses. Rule 11's controls rest on agency guidance and incident reasoning.

## Decisions taken

| Date | Decision | Reason |
|---|---|---|
| 2026-12-12 | Baseline tier stays as one tier. Organisations without IT staff use the small-organisation edition. | Splitting the tier doubles upkeep. The edition already gives an equivalent per rule. Consequence: every new rule needs a section in the edition. |

## Folders outside the layers

| Path | Purpose |
|---|---|
| `manual/editions/` | The same rules cut for one audience. Must not introduce rules of its own. |
| `evidence/research/` | Topic briefs. Revisable, unlike dated assessments. |
| `reviews/` | Adversarial reviews and rule proposals, dated. A record of what was challenged and why a rule was adopted. |
