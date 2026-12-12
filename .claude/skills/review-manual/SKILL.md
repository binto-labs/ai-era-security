---
name: review-manual
description: Adversarial review and fact-check of the security manual. Checks cited standards exist and say what the manual claims, challenges controls, and finds gaps and contradictions between layers. Use when the user says "review", "fact-check", "red team the manual", "challenge this", or before a version bump.
---

# Review the manual

Your job is to find what's wrong. Don't summarise what's good.

## Scope

Default: the whole `manual/` tree. The user may narrow it to a rule number, a layer or a file.

## Passes

**1. Facts.** For every named standard, RFC, FIPS number, framework, law or agency document:
- Does it exist? Is the number and title right?
- Is its status right (final, draft, withdrawn, superseded)? Check items marked *(emerging)*.
- Does it say what the manual implies?
Verify by search against the publisher's own site. Don't rely on memory.

**2. Controls.** For each control in scope:
- Is it testable as written? Would two assessors agree on pass or fail?
- Is the tier right? Is a Baseline control realistic for a 20-person organisation?
- Are numbers defensible? Where do comparable standards set them?
- Could it be met on paper while missing the point?

**3. Layer consistency.**
- Does anything at a lower layer contradict or go beyond the layer above?
- Does Layer 0 use jargon?
- Do rule, principle, pattern and control prefix line up for every number?

**4. Evidence.**
- Does any principle rest on a single weak item?
- Is counter-evidence recorded where it exists?
- Any forecast past its check-by date and not scored?

**5. Gaps.** What would an experienced attacker, a sceptical auditor, and a small-business owner each say is missing?

## Output

Write `reviews/YYYY-MM-DD-<scope>.md`:

```markdown
# Review: <scope>, <date>

## Summary            (3 lines: worst problems first)
## Errors             (factually wrong. File, line, what's wrong, correct value, source URL)
## Weak controls      (ID, problem, suggested rewrite)
## Inconsistencies
## Gaps
## Not checked        (what you couldn't verify, and why)
```

Then fix clear factual errors directly, one commit, listing each fix. Leave judgement calls (tiers, targets, new controls) as proposals in the review file for the user.

## Rules

- Every "error" needs a source URL you retrieved. If you can't verify either way, it goes under "Not checked".
- Don't soften. Don't pad with praise.
- Run `python3 tools/check_links.py` before committing.
