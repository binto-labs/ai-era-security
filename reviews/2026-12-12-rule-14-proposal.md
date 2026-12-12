# Proposal: rule 14, "Keep less data. Guard what you keep."

*Proposal from the research agent, 12 December 2026. Not merged. Nothing in `manual/0-start-here.md`, `manual/1-principles.md` or `manual/3-controls.md` has been changed.*

Evidence: [evidence/research/data-protection.md](../evidence/research/data-protection.md). Pattern: [manual/patterns/14-data-protection.md](../manual/patterns/14-data-protection.md). Merge text for Layers 0, 1 and 3 is in `drafts/rule-14-layer0.md`, `drafts/rule-14-layer1.md` and `drafts/rule-14-layer3.md`.

**Before merging, note four things.**

1. **The link checker will fail until the drafts are merged.** The pattern page links to `#p14-keep-less-data-guard-what-you-keep` and `#dp-data-protection`, which don't exist yet. The draft files hold the exact text for the destination files, so their relative links and in-page anchors resolve from `manual/`, not from `drafts/`. Merge, then delete or move the drafts.
2. **The number.** This is written as rule 14 on the assumption that detection and response takes 13 (a draft `manual/patterns/13-detection-and-response.md` is already in the repository). If that rule isn't adopted, renumber before merging, in all four layers and in the pattern file name.
3. **How far sources were checked.** Thirteen primary documents were opened and read in the relevant sections. Four arXiv papers were read as abstracts only. Regulator pages, legislation and vendor reports were seen only as search extracts. The brief marks each finding F, P or S.
4. **Tagging differs slightly from CLAUDE.md invariant 8.** The brief keeps the source-type tag for a publisher's own page seen through search (marked **P**), and adds `[unverified]` only for secondary coverage (**S**). That's the convention the earlier briefs used. Under the strict reading, every **P** row is also `[unverified]`.

---

## Rule or fold?

**Recommendation: its own rule.** With one condition: the principle has to be honest that the "guard" half leans on rules 2, 3, 5 and 12, and that the new idea is the "keep less" half plus treating data, and every copy of it, as the thing being protected.

The four tests from the evolve-manual skill:

| Test | Result | Reasoning |
|---|---|---|
| 1. Distinct design idea, or a detail of an existing rule? | **Passes, narrowly** | Rule 1 is about systems you've forgotten. Rule 5 is about network paths. Rule 12 is about AI assets. None says "the safest data is data you don't hold", none covers retention or deletion, and none treats copies (backups, test, logs, embeddings) as the same asset. The manual says so itself under "What these principles don't solve". The "guard" half is less distinct: access by need is rule 2 and 3 territory, and encryption is close to rules 4 and 7. |
| 2. Evidence from more than one independent source? | **Passes** | Read in full or in the relevant section: UK NCSC bulk-data measures 1, 2 and 15. NIST Privacy Framework 1.1. NIST SP 800-53 SI-12. NCSC NZ Cyber Threat Report 2026. Through search: the NZ Privacy Commissioner's Manage My Health findings, OAIC actions, Latitude's own disclosure. Agencies, regulators and incidents in four countries point the same way. |
| 3. One plain sentence a non-technical reader would act on? | **Passes** | "Keep less data. Guard what you keep." An office manager can act on the first half this afternoon. |
| 4. Would the manual be wrong without it, or just less complete? | **Wrong, by omission** | An organisation could meet every control in the catalogue and still hold fifteen years of driver licence scans in a shared drive that its new AI assistant can search. That's the commonest serious harm in the NZ and Australian record, and the one the law most directly addresses. |

**The case for folding, stated fairly.** Rule 1 could become "know what you have, including data, and remove what you don't need". Rule 5 could gain data-level controls. Rule 12 already has MS-04, MS-08 and MS-09. That would keep the rule count down, which matters: the review already says 90 controls is too many. Against it: retention, deletion, field protection, supplier data and breach readiness would be scattered across three families with no pattern page to hold the design together, and the Layer 0 reader would never see the sentence "keep less". The legal duties (gap 7) would have nowhere to live. Folding hides the idea that most needs saying.

**If the editor wants a smaller change:** adopt the rule with only DP-01 to DP-08 (the Baseline set) and hold DP-09 to DP-14 as proposals in this file. That gives the rule and the small-organisation content without adding 14 controls at once.

## The weakest parts of the case

Ranked, worst first.

1. **Nobody has measured it.** No study was found showing that organisations which hold less data lose less, or pay less, after a breach. The argument is close to a tautology (you can't lose what you don't hold) backed by agency guidance and by a few incidents where old data made things worse. It's the same weakness as rule 11: known gap 12 should be widened to cover this.
2. **The marquee cases are undecided.** Optus and Medibank have no judgment. The Latitude joint investigation has published no finding. The retention story in those three comes from the companies' own disclosures and from what regulators said they'd look at. The one confirmed retention finding against a breached NZ organisation (Manage My Health, rule 9) was seen second-hand only. If the manual cites these, it must say "alleged" and "reported".
3. **The AI part is thinner than the non-AI part.** Extortion-without-encryption figures are vendor and insurer numbers that range from 15% to 65% and measure different things. The one detailed account of an AI agent choosing what to steal is a provider describing abuse of its own product. Oversharing statistics come from companies that sell the fix. What's solid: an agency warning (NCSC NZ), the assistant vendor's own documentation, and laboratory results on embeddings, memorisation and assistant exploits. The rule holds without the AI trend. Say so, as P11 does.
4. **It's two ideas under one heading.** "Keep less" is new to the manual. "Guard what you keep" overlaps rules 2, 3, 4, 5 and 12. A sceptic could say the rule is half restatement. The defence is that the object changes: from systems and paths to data and its copies.
5. **Classification is unsupported.** NIST retired its own draft on data classification in December 2025. NCSC NZ puts classification above its minimum level. No evidence was found that labelling reduces loss. DP-02 is in Baseline because retention, sharing and AI-tool rules need at least a "top label" to hang on, not because labelling is proven. It may deserve to be folded into DP-01.
6. **Data loss prevention is weakly evidenced** and the pattern says so. An auditor used to seeing it as a required control may object. NCSC NZ does list it as basic, so the pattern keeps it as a tripwire under DP-12 and doesn't make it a control of its own.
7. **It conflicts with other rules, and the conflicts are real.** Rule 10 says keep records. Rule 9 says keep backups nobody can alter. Rule 12 and most AI projects want more data. DP-03 and DP-13 try to square this with stated periods and fixed backup life. The 90-day backup figure is a guess.
8. **The legal content will date quickly and wasn't read at source.** Statute text wasn't opened. Section and principle numbers come from search extracts of official pages. NZ penalty reform is being argued for, with no bill found. Australia's second tranche is a draft. Have someone with legal training check the "Standards to reach for" list before adoption.
9. **Deletion from trained models is unsolved.** The pattern says "assume it can't be made to forget". That's honest and not much help.
10. **Cost is unknown.** No source put a cost on retention and deletion work. For an organisation with twenty years of unmanaged file shares, DP-01 and DP-03 are a project, not an afternoon. Only the check takes an afternoon.

## Should any existing control move?

No moves. Control IDs are permanent, and each of these still fits the pattern it's under. But three need attention if rule 14 is adopted:

| Control | Suggestion |
|---|---|
| AC-09 | Keep the ID. Rewrite the check, which is "documented decision" and passes on paper. Suggested: "For agent and audit records, show the retention setting and the oldest record held. It's inside the period." Add a cross-reference to DP-03. |
| MS-04 | Keep under MS. Add a cross-reference to DP-03 and DP-13 so AI stores sit visibly inside the general schedule. |
| MS-09 | Keep under MS. DP-06 covers bought assistants and DP-09 covers agents, so the three should cross-reference each other. |
| CT-02, AG-07, RS-02, MS-01 to MS-03 | No change. RS-02 gains a note that immutable backups need a fixed life (DP-13). |

**Overlap with the rule 13 proposal.** A draft pattern 13 (detection and response) appeared in the repository while this was being written, and it covers who must be notified after a breach. DP-08 is meant as the data side only: being able to list whose data was in a store. If rule 13's controls include notification, cross-reference DP-08 to it, or fold DP-08 into that control and retire the ID before first publication. DP-12's alerts likewise need whoever rule 13 assigns to watch them.

AS-01 could also say that the data register in DP-01 is part of the inventory.

## Suggested lines for "How the principles interact"

```markdown
- **P14 is P1 applied to data, plus one new idea.** The register extends the inventory from systems to what they hold. The new idea is that the cheapest protection is not holding the data at all.
- **P14 makes P5 and P9 matter less when they fail.** Containment limits where an intruder can go. Holding less limits what's there when they arrive. A backup restores service. It doesn't undo a theft.
- **P14 narrows what P3 has to defend.** An agent that can read less can leak less, whatever it's tricked into doing.
- **P14 pulls against P10 and P12.** Records and AI systems both want data kept. Resolve it with stated purposes and keep-until dates, not by exempting them.
- **P7 gives P14 a deadline.** Encrypted data captured today may be readable later. For data that must stay secret for decades, holding less is the only protection that doesn't depend on the mathematics.
```

And replace the "Data itself" bullet under "What these principles don't solve" with:

```markdown
- **Data in trained models.** P14 covers data you can find and delete. Once personal data has been used to train a model, there's no reliable way to remove it.
```

Suggested row for "If you only do three things" in Layer 0, only if the editor wants one:

```markdown
| Holding customer or patient information | Rule 14 (stop keeping what you don't need, starting with copies of identity documents), rule 4, rule 9 |
```

Suggested line for "Suggested sequence" in Layer 3:

```markdown
- **First 30 days, alongside the rest:** DP-04, DP-05 and DP-06, which are cheap. **Next quarter:** DP-01, DP-03, DP-07, DP-08. **Before any AI assistant is switched on:** DP-06 again. **Before any agent goes to production:** DP-09.
```

## Proposed thesis

The wording for T11 is in the brief under "What this means for the manual". It's proposed, not adopted. P14 would depend on it. P14 would also hold without the AI sentence in T11.

## Suggested sub-section for the small-organisation edition

For `manual/editions/small-organisations.md`, after rule 12 (or 13). Fenced so its links resolve from the destination.

```markdown
### 14. Keep less data. Guard what you keep.

You probably hold more than you think: old customer files, staff records, copies of driver licences, years of email. If someone breaks in, all of it goes with them, and you have to tell everyone in it. The Privacy Act already says not to keep personal information longer than you need it. At this size the rule means: keep less, know where it is, and check who can see it. Do this before you switch on any AI assistant, because the assistant will find whatever your sharing settings allow.

**Do this yourself**

- Write one page: what personal information you hold, where it lives (including email, laptops and each online service), and who can get at it. Add it to your list from rule 1.
- Stop keeping copies of identity documents. Check the licence or passport, note that you checked and the date, and delete the scan. Keep it only if a law says you must.
- Choose a keep-until rule for each kind of record and do a clear-out once a year. Ask your accountant which records the law makes you keep, and for how long.
- Close accounts and delete files for customers and staff who left long ago, once nothing requires you to keep them.
- Look at what's shared with "anyone with the link" or "everyone in the organisation" and turn off what shouldn't be.
- Before turning on an AI assistant, sign in as an ordinary staff member and search for "salary", "password" and a colleague's name. Fix what turns up first.
- Make sure you could list who to tell, and who would do the telling, if customer information were stolen.

**Ask your IT provider or supplier**

| Question | A good answer sounds like |
|---|---|
| "Is every laptop and phone encrypted, and can you show me?" | A report listing each device with encryption on. |
| "What can a brand-new staff account open on day one?" | A short list, and a test they've actually run. |
| "Can you give me a report of everything shared publicly or with the whole organisation?" | A report, and an offer to run it every quarter. |
| "How long do our backups keep things we've deleted?" | A number of days, and the same number every time you ask. |
| "When we leave a service, how is our data deleted, and will you confirm it in writing?" | A process and a written confirmation. |
| "Which countries is our customer information stored in?" | A list by service, not "the cloud". |

**Related controls:** [DP-01](../3-controls.md#dp-data-protection) to [DP-08](../3-controls.md#dp-data-protection). DP-09 onward is for organisations that deploy agents, build software or hold large sensitive data sets. For AI tools see also rule 12.
```

Suggested row for "The short version" table in that edition, if the editor adds one:

```markdown
| 9 | **Keep less.** Stop storing copies of identity documents, do a yearly clear-out, and check what's shared with everyone before you turn on an AI assistant. | 2 hours, then 1 hour each year | 14 |
```

## Proposed glossary terms

```markdown
| **Aggregation risk** | Pieces of information that are harmless alone but sensitive when combined |
| **Confidential computing** | Hardware features that keep data protected while it's being processed, even from whoever runs the machine. Has known limits against someone with physical access. |
| **Cryptographic erase** | Making data unreadable by destroying the key it was encrypted with, in place of wiping every copy |
| **Data loss prevention (DLP)** | Tools that look for sensitive data leaving by email, upload or copy, and block it or raise an alert |
| **Data minimisation** | Collecting and keeping only the data a stated purpose needs |
| **Data register** | A list of the data an organisation holds: what, why, where, who owns it and when it's deleted |
| **De-identification** | Removing or changing details so data no longer points to a person. Often reversible if done by removing names alone. |
| **Differential privacy** | A mathematical way to limit how much any published result can reveal about one person, by adding controlled noise |
| **Encryption at rest** | Scrambling stored data so a stolen disk or device can't be read. Doesn't protect against someone who is signed in with access. |
| **Field-level encryption** | Encrypting individual sensitive fields inside the application, so the database and its administrators see only scrambled values |
| **Harvest now, decrypt later** | Capturing encrypted data today in the hope of decrypting it when cryptography weakens |
| **Notifiable privacy breach** | Under the NZ Privacy Act 2020, a breach likely to cause serious harm, which must be reported to the Privacy Commissioner and those affected |
| **Oversharing** | Files or folders open to far more people than need them. An AI assistant makes these easy to find. |
| **Pseudonymisation** | Replacing identifiers with codes, with the key kept separately. The data is still personal data. |
| **Read scope** | The set of data an agent or AI system is able to read. Narrower is safer. |
| **Re-identification** | Working out who a "de-identified" record belongs to, usually by matching it with other data |
| **Retention period** | How long a kind of data is kept before it's deleted |
| **Synthetic data** | Made-up data with the same shape as real data, used for testing or training so real records aren't needed |
| **Tokenisation** | Swapping a sensitive value for a meaningless stand-in, with the real value held in a separate, tightly guarded store |
```

## What I couldn't verify

- Any final finding or judgment in the Latitude, Optus or Medibank matters.
- The text of the Privacy Commissioner's Manage My Health reports, including the rule 9 finding.
- Statute text for the Privacy Act 2020, Privacy Amendment Act 2025, Customer and Product Data Act 2025 and the Australian Privacy Act. Deletion duties under the Customer and Product Data Act weren't found. A fixed hour limit for NZ breach notification wasn't confirmed.
- Whether Australia's automated-decision transparency rule started on 10 December 2026 as scheduled.
- ASD, CISA and NZISM data guidance. The first two hosts refused or timed out. The third wasn't reachable.
- Any independent measurement of AI-assistant oversharing, of data loss prevention effectiveness, or of synthetic data's resistance to re-identification.
- Specific NZ statutory retention periods.
