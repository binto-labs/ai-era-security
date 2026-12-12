# Proposal: rule 13, "Watch for trouble. Rehearse your response."

*12 December 2026. A proposal from the research agent. Adopted in v0.3: the layer drafts were merged and AC-07 and AC-08 retired as recommended. Kept for the reasoning.*

Evidence: [evidence/research/detection-and-response.md](../evidence/research/detection-and-response.md). Drafts for each layer:

| Layer | Draft |
|---|---|
| 0 | merged (was drafts/rule-13-layer0.md) |
| 1 | merged (was drafts/rule-13-layer1.md) |
| 2 | [manual/patterns/13-detection-and-response.md](../manual/patterns/13-detection-and-response.md) |
| 3 | merged (was drafts/rule-13-layer3.md) |

The pattern page links to a P13 anchor and a `DR-` section that don't exist until the drafts are inserted. The link checker will fail on it until then.

## Recommendation

**Adopt it as its own rule. This is a clearer call than rule 12 was.**

The manual says "assume something will get in". It then keeps records and recovers. Nothing between those two assigns anyone to notice, decide or act. Folding detection into rule 10 and response into rule 9 would leave that true, spread over two pages.

### The four tests

| Test | Result | Reason |
|---|---|---|
| 1. Distinct design idea, or a detail of an existing rule? | Distinct | Rule 10 is about what is recorded and whether it can be trusted. Rule 9 is about restoring service. Rule 13 is about a person: who receives the signal, what they may do without asking, and whether they've practised. Each of the three can be done well while the others are absent. Every framework read keeps them apart: NIST CSF 2.0 has Detect and Respond as separate functions from Recover, and NCSC NZ's ten minimum standards list "Detect Unusual Behaviour" and "Response Planning" separately from "Data Recovery". |
| 2. More than one independent source? | Pass | Read in the original this time: NIST SP 800-61r3, NIST CSF 2.0, the joint Five Eyes and partners logging guidance, NCSC NZ's minimum standards and its November 2026 AI guidance, and UK NCSC's incident, operations-centre and exercise guidance. Two CISA red-team reports support it from the incident side, though only through press coverage. Vendor time data agree in direction. The rule doesn't rest on any single vendor, forecast or unverified item. |
| 3. One plain sentence a non-technical reader would act on? | Pass | "Make sure someone is watching and allowed to act, decide now who does what, and practise." It's a fire drill. People already understand fire drills. |
| 4. Would the manual be wrong without it? | Wrong, not just incomplete | The v0.1 review put it bluntly: an attacker reads the manual as "nobody is looking". Layer 1 admits it under "What these principles don't solve". Pattern 10 says automated response exists and names no owner. AC-08 automates containment with no limit on what it may do. Those aren't omissions of detail. A reader who followed all twelve rules could have perfect logs and no one reading them. |

### The case for folding, stated fairly

- **Rule count.** Thirteen is one more thing to remember, and Layer 0 is meant to change yearly at most. This would be the third rule added in one cycle.
- **Detection needs records. Response ends in recovery.** The content has natural neighbours.
- **Detection isn't a design property.** The manual's thesis is that structure beats vigilance. A rule that says "watch" could read as a step back towards the old model.

Why I still recommend a rule: the third point is the strongest and it has an answer. Rule 13 as drafted is about design. It asks for named owners, decision rights fixed in advance, limits on automation and tests that the alert reaches a person. It doesn't ask anyone to be more alert.

### If the editor folds it anyway

| Content | Goes to | Problem |
|---|---|---|
| What to detect, testing detections, routing alerts to an owner, AI in triage | Rule 10, new AC- controls | "Keep records nobody can quietly change" doesn't hint at any of it. Breaks "no surprises going down". |
| Pre-authorised first moves, limits on automatic containment | Rule 6 (VR-04) or rule 10 (AC-08) | VR-04 is about flaws, not live intrusions. |
| Plan, roles, decision rights, rehearsal | Rule 9, new RS- controls | Fits best of the three. Rule 9's text already says "practise recovering". |
| Legal notification, evidence, working with agencies | No good home | Would need a section in pattern 09 that the rule above doesn't mention. |

## Weakest parts of the case

1. **The speed numbers are from vendors.** Dwell time (3 days in one report, 14 in another) and breakout time (29 minutes) come from companies that sell detection, from their own cases, with denominators only partly visible. They were seen as search extracts, not read in full. No independent or government dataset of time-to-detect was found. The rule shouldn't quote them as fact. The drafts say "published case data" and keep the caveat.
2. **No evidence that rehearsal works.** Every agency recommends exercises. No study was found showing organisations that rehearse detect or contain faster. This is the same weakness rule 11 has, and it should be added to known gap 12.
3. **Detection may matter less than containment at machine speed.** A 27-second breakout can't be answered by a person. For the fastest attacks, rules 4 and 5 do the work and rule 13 only sizes the clean-up. The honest claim is narrower than "detection stops attacks": it limits how far and how long.
4. **The two red-team reports were not opened.** CISA's site refused every request. The findings that carry the "people and process, not tools" argument are tagged `[unverified]`.
5. **Baseline realism is asserted, not tested.** DR-01 to DR-07 were written for a 20-person organisation with a provider. Nobody has tried them on one. DR-02's out-of-hours test and DR-06's lawyer-checked table are the two most likely to be skipped.
6. **Managed detection for small organisations rests on one vendor-commissioned claims study.** The advice to buy it is reasonable and unproven.
7. **AI-in-the-SOC findings are preprints and vendor trials.** The 40% miss rate and the log-injection results come from arXiv abstracts. They justify caution (DR-12), not a firm number.
8. **The automation limit in DR-11 is invented.** "10 devices or 5% in an hour" has no source. No guidance read gives a figure. It's labelled a proposal and should be the first number challenged.
9. **Legal content will date quickly.** New Zealand's critical infrastructure reporting and the UK's ransomware rules are proposals. The pattern says so, and it will need a recheck each quarter.
10. **Wording clash in Layer 0.** "What changed" says the old approach was "build a wall, watch for trouble, fix things on a schedule" and that it's too slow. Rule 13 is titled "Watch for trouble". Suggested fix, in that paragraph: change the old approach to "build a wall, wait for an alarm, fix things on a schedule", and add to the new approach: "and make sure someone is ready to act when it does." Alternatively rename the rule "Know when you're under attack. Rehearse your response." I prefer fixing the paragraph: the brief's title is plainer.

## What should happen to existing controls

Control IDs are permanent, so "move" means retire with a pointer.

| Control | Recommendation | Why |
|---|---|---|
| AC-07 (behaviour baselines and alerts) | **Retire into DR-08.** Strike through in the AC table with "superseded by DR-08". | It's a detection control under a records rule. Its check ("Detection test") was on the review's weak list. DR-08 names the detections and requires a person to triage in a set time. |
| AC-08 (automated containment, tier C) | **Retire into DR-11**, with the 24/7 element in DR-14. | It's a response control. As written it has no owner, no limit and no undo, which review gap 12 flagged. DR-11 also lowers it from C to E. That's a judgement: automatic lockout and isolation now ship in common products, so the limits are needed below the Critical tier. |
| VR-04 (shield actions) | Keep. Cross-referenced from DR-04. | It's about flaws you can't yet patch. DR-04 is about a live intrusion. Same idea, different trigger. One day they may merge. Not now. |
| RS-03, RS-04 | Keep. | Restore testing and off-system runbooks are recovery. DR-03 asks for the incident plan on paper and relies on RS-04 for the rest. |
| RS-08 (exercise scenarios, tier C) | Keep. | It sets which failures to exercise. DR-05 and DR-14 set that the response is exercised and timed. |
| HD-06 (report in one step, bank fraud line) | Keep. | It's the staff reporting route. DR-01 covers machine alerts. Consider widening HD-06's wording from "suspected deception" to "anything suspicious" when HD is next edited. |
| CR-08, CT-02, CT-04, CT-10, AC-06, MS-12 | Keep. No edits needed. | Each ends at "an alert fires". DR-10 gives all of them a receiver and a time. That fixes six paper checks with one control. |
| AC-09 (retention agreed with privacy) | Keep. Add "and monitoring of staff behaviour" when next edited. | Review gap 14: per-identity baselining is workplace monitoring. |

If the editor prefers not to retire anything in the same commit as a new rule, the DR- draft works as written: it cross-references AC-07 and AC-08 as existing controls.

## Other edits the rule would need

Not made. For the editor.

- **Layer 0.** "The twelve rules" becomes thirteen. Fix the "What changed" paragraph (weak point 10). In "If you only do three things", the small-organisation row already has three. Suggest adding a row: "Anyone with an outside IT provider: rule 13 (ask who gets the alerts at night and what they're allowed to do)". The essential-service row could swap rule 8 for rule 13, though I'd leave it.
- **Layer 1.** Remove the "Noticing and responding" bullet from "What these principles don't solve". Change the table row "Defender bottleneck: Detection → Change approval and organisational complexity" only if the editor thinks rule 13 contradicts it. I don't: the bottleneck in the evidence is acting on the detection, which is organisational.
- **Pattern 10.** Cut "Use the records" and the "Automated response authority" decision down to a pointer to pattern 13. Keep "Records kept, never read" in its failure list.
- **Pattern 09.** Its standards list cites "NCSC (NZ and UK) incident-management and exercise guidance". That belongs in pattern 13 now. Leave a pointer.
- **Controls.** "Suggested sequence": add DR-01 to DR-04 to the first 30 days (they're decisions and phone calls), DR-05 to DR-07 to the next quarter, DR-08 to DR-13 before any agent goes to production alongside AC-04.
- **Theses.** Add T10 (wording in the brief). P13 depends on T10, T1 and T2.
- **MAINTAINING.md.** Close known gap 3. Add to gap 12: no outcome evidence for incident exercises. Add: open the CISA advisories and ASD documents that refused automated access.
- **README, patterns index, CHANGELOG, GLOSSARY.** Per the evolve-manual checklist.

## Suggested lines for "How the principles interact"

- **P13 is what makes P10 and P9 useful.** P10 keeps the records. P9 rebuilds. P13 is the person who reads the first and triggers the second.
- **P5 buys time for P13.** Compartments turn minutes into hours. Without them, nobody can respond fast enough.
- **P13 uses the same lever as P6 and P8.** Decide in advance who may act without asking. P6 does it for fixes, P8 for cutting off a partner, P13 for locking an account at 2 am.
- **P13 needs P2.** You can't spot odd behaviour by an identity that five people share.
- **P13 watches P3.** Agents are identities to monitor, and a defensive agent is an agent: it gets a narrow grant and an off switch too.
- **P13 without limits is P6's risk again.** Automatic containment with no ceiling and no undo can take down the business faster than an attacker.

## Suggested sub-section for the small-organisation edition

To sit after rule 12 in "Rule by rule". The existing "When something goes wrong" section stays as the first-hour guide. This covers what to set up beforehand.

```markdown
### 13. Watch for trouble. Rehearse your response.

You won't have a security team watching screens. You don't need one. You need three things: alerts that reach a real person, a provider who is allowed to act, and a plan you've walked through once.

**Do this yourself**

- Find out where the warnings go. Sign-in alerts, antivirus alerts, backup failures, bank alerts. Make sure each reaches a person's phone or inbox, and a second person for when the first is away. A shared mailbox nobody opens doesn't count.
- Decide who's in charge if something happens, and who steps in if they're on holiday. Write both names down.
- Tell your IT provider, in writing, what they may do without ringing you first: lock an account, sign everyone out, cut a computer off from the network. At 2 am you want them to act, then tell you.
- Fill in the "if something goes wrong" sheet from rule 9 with the numbers for your IT provider, bank fraud line, insurer and the NCSC. Print it. Keep a copy at home.
- Know who you'd have to tell. If personal information is exposed and someone could be seriously harmed, you must tell the Privacy Commissioner and the people affected as soon as you practicably can. The Commissioner expects that within about three days. Your insurer and some customers will have their own deadlines.
- Once a year, spend an hour on a pretend incident. "It's Friday night. Our email has been taken over and invoices with new bank details have gone to customers. What do we do, in what order, and who does it?" Invite your IT provider. Write down what you'd change.
- If something does happen, keep notes as you go, and don't let anyone wipe a computer until the records have been copied.

**Ask your IT provider or supplier**

| Question | A good answer sounds like |
|---|---|
| "Who gets our security alerts, and who looks at them at night and on weekends?" | A named team or service, and an honest answer about hours. "Nobody until Monday" is a real answer. Then ask what happens automatically. |
| "If you saw one of our accounts being misused at 2 am, what would you do before you reached us?" | "Lock it and sign it out, then ring you." Not "send an email". |
| "How do I reach you out of hours, and how fast will someone answer?" | A phone number and a time in minutes, in the contract. |
| "Have you tested that our alerts actually arrive? Can we try one?" | "Yes, let's trigger a test now." |
| "Do you offer round-the-clock monitoring, or work with a service that does? What does it cost for our size?" | A price per person or device, and a clear list of what they'd do and not do. |
| "If we had a break-in, would you keep the records before rebuilding anything?" | "Yes. We export the sign-in and activity history first." |
| "If your own systems were broken into, how and when would we hear?" | A time in hours, and a named contact. See also rule 8. |

**Related controls:** [DR-01](../3-controls.md#dr-detection-and-response) to [DR-07](../3-controls.md#dr-detection-and-response). At this size DR-01 and DR-02 are mostly your provider's job and the questions above are how you check. DR-03 to DR-06 are yours. The evidence that paid monitoring services reduce losses for small organisations comes from the companies that sell them (brief, H3), so treat it as sensible, not proven. For the first hour of a real incident, see [When something goes wrong](#when-something-goes-wrong).
```

The edition's "The short version" list may also want one line: "Know who gets the alerts, and who to ring."

## New glossary terms

| Term | Meaning |
|---|---|
| **Alert fatigue** | Getting so many warnings, most of them false, that real ones are missed or ignored |
| **Behaviour baseline** | A picture of what normal activity looks like for an account or system, used to spot what isn't normal |
| **Breakout time** | How long an intruder takes to move from the first system they got into onto another one |
| **Canary** (also honeytoken, tripwire) | A fake account, file or key that nobody legitimate should touch. Any use of it is a warning. |
| **Containment (incident)** | Stopping an intrusion from spreading or doing more harm, for example by locking an account or cutting a device off the network |
| **Detection engineering** | Writing, testing and maintaining the rules that turn records into alerts |
| **Dwell time** | How long an intruder is inside before anyone notices |
| **False positive** | An alert about something that turned out to be harmless |
| **Incident** | An event that has harmed, or is likely to harm, your systems, information or ability to operate |
| **Incident lead** | The person who runs the response and makes the decisions. Not the person doing the hands-on technical work. |
| **Living off the land** | An intruder using the tools already built into your systems, so there's no malicious software to find |
| **Managed detection and response (MDR)** | An outside service whose staff watch your alerts at all hours and can take agreed actions for you |
| **Notifiable privacy breach** | Under New Zealand's Privacy Act 2020, a privacy breach that has caused or is likely to cause serious harm. It must be reported to the Privacy Commissioner and the people affected. |
| **Playbook** (also runbook) | Written steps for handling one kind of incident |
| **Pre-authorised action** | Something a named person, provider or automated system may do at once in an incident, without asking first |
| **Security operations centre (SOC)** | The team, in-house or outsourced, that watches for and responds to security alerts |
| **Tabletop exercise** | A rehearsal where people talk through a made-up incident and say what they'd do |
| **Time to contain** | How long from first noticing an intrusion to stopping it spreading |
| **Triage** | The first look at an alert to decide whether it's real and how urgent |
