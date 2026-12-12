# Draft: rule 11 text for the shared files

*Proposal from the research agent, 12 December 2026. Sections (a) to (c) were merged into the manual in v0.2. Kept for section (d): the reasoning and the weakest parts of the case.*

Evidence: `evidence/research/human-deception.md`. Pattern page: `manual/patterns/11-deception-resistant-processes.md`.

The Layer 1 and Layer 3 text is in code fences so the link checker ignores it until it's merged. Paste the contents, not the fences.

Note: the pattern page already links to the P11 and `HD-` anchors. `tools/check_links.py` will report those two links as missing until sections (b) and (c) are merged.

---

## (a) Layer 0

For `manual/0-start-here.md`, after rule 10. The heading "The ten rules" becomes "The eleven rules".

```markdown
**11. Design so one fooled person can't cause serious harm.**
A computer can now copy a voice, a face or a way of writing well enough to fool almost anyone. So don't count on people spotting fakes. For anything that matters, like paying money or resetting a password, check through a second route you already trust, and make it take two people.
```

Optional change to "If you only do three things", small organisation row: add "and rule 11 (ring back on a number you already have before you pay a new account)". That makes four things, so the editor may prefer to leave the table alone.

---

## (b) Layer 1

For `manual/1-principles.md`, after P10 and before the horizontal rule.

```markdown
## P11. Design so one fooled person can't cause serious harm.

**Why.** People can't reliably tell a synthetic voice, face or message from a real one. In pooled studies they do little better than chance. Large field studies show the usual awareness training changes behaviour only slightly. Meanwhile the costly incidents have a common shape: one person believed a call, an email or a video meeting, and that was enough to move money, reset an account or hire an impostor. Most of this still works without AI. AI makes it cheaper and more convincing.

**What it means.** Decide which requests could cause serious harm: payments to new or changed accounts, credential resets, access grants, bulk data release, remote hires. For those, recognising someone's voice, face or writing style is never proof. The request is verified on a second channel that was agreed in advance and that the verifier starts. A second person approves, checking independently. Changes to who gets paid wait before they take effect. Approval prompts are kept rare and specific so people read them. Training teaches the process and how to report. It doesn't carry the risk.

**Trade-off.** Friction and delay on exactly the tasks people want done quickly, and some awkwardness in checking up on the boss. Small teams may not have a second person to hand. The cost is real, so keep the high-risk list short.

**You're doing it when** a perfect imitation of your chief executive, on a live video call, asking for an urgent payment to a new account, would fail. And the person who refused would be thanked.

→ [Pattern 11](patterns/11-deception-resistant-processes.md) · Controls `HD-`
```

Suggested additions elsewhere in the same file (editor's call):

- "How the principles interact": **P11 leans on P2 and P4.** Second-channel checks and authenticated request systems only work if sign-in is phishing-resistant. **P11 protects P3.** Agent step-up approvals fail if people approve by habit.
- "What these principles don't solve", first bullet. Proposed replacement: **People being deceived, completely.** P11 limits what one deceived person can do. It doesn't stop deception, and it doesn't protect decisions that never pass through a process.

---

## (c) Layer 3

For `manual/3-controls.md`, after `AC:` and before "Suggested sequence".

All amounts and time periods are proposals. None of these controls has been tested against a real implementation.

```markdown
## HD: Human deception

Pattern: [11](patterns/11-deception-resistant-processes.md)

| ID | Control | Tier | Check |
|---|---|---|---|
| HD-01 | A written, dated list names the high-risk requests: new or changed payee details, payments over a set amount, credential and MFA resets, access grants, payroll changes, bulk data release. Each has a required verification step. | B | Ask three staff who handle money or accounts to name the list and the step. All three can. |
| HD-02 | A change to a payee's bank details is confirmed by a call the verifier makes to a number held on file before the request arrived. Never a number, link or invite from the request. | B | Pull the last 10 bank-detail changes. Each has a record of who called, which number, and where the number came from. |
| HD-03 | Any payment to a new payee, or above a set amount (proposal: NZ$5,000 for a small organisation), needs two people. The bank or payment system enforces it. The second person checks independently, not from the same call or thread. | B | Bank portal settings show dual authorisation on. Attempt a single-approver payment above the limit. It doesn't release. |
| HD-04 | Voice, face on video, writing style, caller ID and display name are not accepted as proof of identity for a high-risk request. This applies to every level of seniority, and leadership has said so in writing. | B | Test: an urgent payment request "from the chief executive" by call or video from an unknown number. The staff member declines and starts the callback. |
| HD-05 | New or changed payee details wait before the first payment (proposal: one business day). Only a named person other than the requester can waive it, and waivers are logged. | B | Sample 10 new payees. Time from change to first payment meets the period, or a logged waiver exists. |
| HD-06 | Staff can report suspected deception in one step and aren't penalised for false alarms or for having been fooled. The bank's fraud line is in the incident plan. | B | Ask three staff where to report. Drill: time from report to a call to the bank is under 30 minutes (proposal). |
| HD-07 | Help-desk resets of passwords, passkeys or MFA follow a path the analyst can't override alone: an existing authenticator, a pre-registered recovery method, manager confirmation in an authenticated system, or repeat identity proofing. Privileged accounts need a second staff member. The account holder is notified on all channels on file. Outsourced desks are bound to the same rules. See also ID-02. | E | Sample 10 reset tickets for evidence of the path used. A test call asking for a reset with only personal details and a convincing story fails. |
| HD-08 | Internal high-risk requests are raised and approved in a system where the requester signs in with phishing-resistant authentication. A request arriving by email, chat or call isn't acted on until it's raised there. | E | Sample 10 payments and 10 access grants. Each traces to a workflow record with an authenticated requester and approver. |
| HD-09 | People hired without meeting in person have their identity verified against a government document, in person or through a proofing service designed to resist injected or synthetic video, before any access. Equipment ships only to an address tied to that identity. Access starts minimal for a set period (proposal: 30 days). | E | Sample the last 5 remote hires and contractors. Each has a proofing record dated before first access, and a matching shipping address. |
| HD-10 | Approval prompts (sign-in pushes, consent screens, agent confirmations) state what is being approved, to whom and how much. Push approvals need number matching or stronger. Approval volume per person is measured and reviewed. | E | Sign-in policy export shows number matching on. One sampled agent prompt shows the specifics. A report of approvals per person per day exists and has an owner. |
| HD-11 | The process is exercised at least twice a year with a realistic payee-change attempt and a help-desk reset attempt. The result recorded is whether the process held, not who was fooled. | E | Dated exercise records with outcome and fixes. |
| HD-12 | Customers and partners are told, in a published statement, how the organisation will and won't contact them and how to verify a request. High-value instructions between organisations travel through an authenticated channel (a signed message or an authenticated portal), not email or phone alone. Voice recognition isn't the sole factor for any customer action that moves money or changes credentials. | C | The statement is public and current. Sample 5 high-value inter-organisation instructions for the channel used. Call-centre procedures show no voice-only path. |
```

Suggested sequence note: for a small organisation, HD-02, HD-03 and HD-04 come before anything else in this family. They cost almost nothing.

Relationship to ID-02: keep ID-02 as it is. ID-02 states the requirement (recovery is as strong as sign-in). HD-07 describes the process that delivers it. No ID is retired.

---

## (d) Recommendation

### Own rule, or fold into rule 2?

**My view: make it rule 11.** With two conditions, set out under "Before merging".

Reasons, using the four tests in the `evolve-manual` skill:

| Test | Result | Why |
|---|---|---|
| Distinct design idea? | Yes | Rule 2 answers "who is at the keyboard?". This answers "what if the right person, properly signed in, believes something false?". The Arup and Singapore payments were made by legitimate, authenticated staff. No identity control would have stopped them. The design answers (second channel, two people, delay) are process design, not identity. |
| More than one independent source? | Yes | Two government-confirmed incidents (Singapore police, M&S filing), multi-agency advisories, three national agencies' loss data, two large field studies on training, one meta-analysis and one peer-reviewed study on detection. Remove any one and the case stands. |
| One plain sentence? | Yes | "Design so one fooled person can't cause serious harm." |
| Wrong without it? | Partly | The manual already admits the gap twice (Layer 1 "What these principles don't solve", and MAINTAINING known gap 6). Without it the manual is incomplete in the place where small organisations actually lose money. |

What folding would cost: payment controls (HD-02, HD-03, HD-05) have no natural home under identity. Help-desk controls would sit in `ID-`, approval controls in `AG-`, and the payment controls nowhere. The idea would be scattered and Layer 0 would still be silent on the most common loss in NCSC NZ's own figures.

What folding would gain: ten rules stay ten, and Layer 0 changes "rarely". That's a fair concern. MAINTAINING allows a new rule when "a whole class of risk is missing". This is one.

### The weakest parts of the case

1. **The AI link is thinner than the headline suggests.** In the FBI's 2025 data, AI-tagged losses are about 4% of the total and about 1% of business email compromise losses. That's a floor, but it's the best number there is. The rule is justified by deception with or without AI. If the manual is strictly about what AI changed, this is the soft spot. I'd word the principle the way the draft does: AI makes it cheaper and more convincing, not AI caused it.
2. **No controlled evidence that the process controls work.** I found no study measuring how much callbacks, dual approval or cooling-off reduce losses. Support is agency guidance plus reasoning from incidents. The controls are sensible and old. They aren't proven by trial. The "Status of this catalogue" caveat covers it, but say so.
3. **Dual control and callbacks can themselves be fooled.** Two people on one fake call. A number on file that was changed last week. The pattern page names these. There's no data on how often they happen.
4. **Verification of sources.** Page fetches to government sites were blocked in my environment. Every source was seen through search results only. Several key numbers (IC3 2025, Arup details, NIST recovery wording) are tagged `[unverified]`.
5. **Overlap.** HD-07 sits close to ID-02, and HD-10 close to the step-up idea in pattern 03. I've cross-referenced them. A reviewer may still call it duplication.

### Before merging

- Open and read the primaries for the findings the principle's "Why" leans on: the Diel meta-analysis, the Ho et al. and Lain et al. papers, the Singapore police release, the M&S results, and the IC3 2025 report. Adjust tags in the brief.
- Add the proposed thesis T9 to `evidence/theses.md` so P11 has a thesis to depend on. Wording is in the brief.

### If the editor decides to fold instead

- Move HD-07 and HD-09 into `ID-` as new IDs. Move HD-10 into `AG-`.
- Put HD-01 to HD-06 in a new pattern section under pattern 02 called "When the right person is deceived", and accept that payments sit awkwardly there.
- Keep the research brief as is.

### New glossary terms

| Term | Meaning |
|---|---|
| **Approval fatigue** (also consent fatigue) | Being asked to approve so often that you stop reading what you're approving |
| **Business email compromise** | Fraud where a criminal uses a hacked or look-alike email account to get someone to send money or information |
| **Callback** | Checking a request by phoning the person on a number you already held, not one supplied in the request |
| **Confirmation of Payee** | A bank check that the account name you typed matches the account number before you pay |
| **Content provenance** | A signed record attached to a photo, video or document saying where it came from and how it was edited |
| **Cooling-off period** | A set wait between a change (such as new bank details) and the first action that relies on it |
| **Deepfake** | Audio, image or video made or altered by AI to look or sound like a real person |
| **Dual control** | A rule, enforced by the system, that two different people must act before something happens |
| **Injection attack (identity checks)** | Feeding a fake video or image straight into an identity-check system in place of a real camera feed |
| **Out-of-band verification** | Confirming a request through a different channel from the one it arrived on |
| **Payment redirection** | Tricking someone into paying a genuine bill to the criminal's bank account |
| **Push bombing** | Flooding someone with sign-in approval prompts until they accept one |
| **Synthetic identity** | A made-up person assembled from real and fake details, used to pass identity checks |
| **Voice cloning** | Using AI to copy a person's voice from a short recording |
