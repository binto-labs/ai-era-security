---
name: research-sweep
description: Research a security topic or ingest a new source for the manual. Produces a tagged, sourced evidence file and updates the standing theses. Use when the user says "research", "sweep", "what's new on", "ingest this report", or supplies new threat or standards information.
---

# Research sweep

Turn new information into evidence the manual can lean on. This skill stops at evidence and theses. It doesn't edit the manual layers. Use `evolve-manual` for that.

## Input

A topic ("AI voice-cloning fraud"), a question ("is model-level injection defence reliable yet?"), or a source (URL, pasted report).

## Steps

1. **Frame it.** Write the question in one sentence. List which theses (`evidence/theses.md`) and which principles it could move. If none, say so and ask whether it belongs in this repository.

2. **Search wide, then go to primary sources.** Prefer, in order:
   - Government and standards bodies: NCSC NZ, ASD/ACSC, UK NCSC, CISA, NIST, ENISA, IETF, OpenID Foundation, OWASP, MITRE.
   - Independent evaluators and academic work.
   - Incident reports with forensic detail.
   - Vendor reports. Useful, but look for someone independent saying the same thing.
   Open the primary document. A news article about a report isn't the report.

3. **Look for the other side.** For every claim that supports a thesis, search for evidence against it. Record both. A sweep with no counter-evidence section is incomplete.

4. **Tag every claim** using `evidence/README.md`: `[incident]`, `[evaluation]`, `[government]`, `[vendor]`, `[forecast]`, `[unverified]`. If you couldn't open the primary source, it's `[unverified]` whatever the publisher.

5. **Write the file.**
   - Dated sweep across many topics: `evidence/assessments/YYYY-MM-DD-<slug>.md`. Frozen after commit.
   - Single-topic brief: `evidence/research/<slug>.md`. May be revised. Keep a "Last reviewed" date.
   Use this structure:

   ```markdown
   # <Title>
   *Last reviewed: YYYY-MM-DD*

   ## Question
   ## Short answer            (5 lines, plain English)
   ## Findings                (each: claim, tag, source link, date, caveat)
   ## Counter-evidence and open questions
   ## What this means for the manual   (theses moved, principles/patterns/controls affected. Proposals only.)
   ## Sources                 (title, publisher, date, URL, retrieved date)
   ```

6. **Update `evidence/theses.md`.** Adjust confidence only if the reasoning changed. Add to "For", "Against" or "Would weaken it". Add any forecasts to the scorecard with a check-by date.

7. **Hand off.** List proposed manual changes by layer. Don't make them here.

8. **Check and commit.** `python3 tools/check_links.py`.

## Rules

- Never invent a source, quote, number, CVE or RFC. If a search returns nothing, write "not found".
- Give numbers their denominator and method where known. "Up 45%" needs "of what, measured how".
- Separate capability (what a test showed is possible) from prevalence (how often it happens).
- Events may post-date your training. Don't confirm or deny them from memory.
- Don't put the user's name, employer or project details into search queries.
