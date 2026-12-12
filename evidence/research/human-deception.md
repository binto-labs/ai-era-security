# AI-enabled deception of people: what the evidence supports
*Last reviewed: 2026-12-12*

## Question

Does the evidence justify a design rule that says "build processes so one deceived person can't cause serious harm", and which process designs does it support?

Scope: AI-generated phishing, voice cloning, deepfake video, synthetic identities, help-desk and account-recovery social engineering, business email compromise and payment redirection, fake job candidates, and approval ("consent") fatigue.

Theses it could move: none of T1 to T8 covers this. A new thesis is proposed below (T9). Principles it touches: P2 (identity), P3 (agent step-up approvals), and the "What these principles don't solve" note in Layer 1.

## How to read the tags in this brief

This sweep ran on web search only. Direct page fetches to government hosts (NIST, NCSC NZ, IC3, UK NCSC) were blocked from the research environment, so **no primary document was opened and read in full**. Each finding therefore carries a tag and a "Seen" marker:

| Seen | Meaning | Tagging |
|---|---|---|
| **P** | Search returned the publisher's own page and quoted its text | Tagged by type. Re-read the primary before a rule rests on the detail. |
| **S** | Seen only in secondary coverage or a search summary | Type tag plus `[unverified]` |

Under the strictest reading of `evidence/README.md`, every "P" item is also "not read in full". Treat the numbers as leads to confirm, not as checked figures.

## Short answer

- People can't reliably tell synthetic voice, video or text from real. Pooled lab accuracy is near chance. `[evaluation]`
- Awareness training has a small measured effect. Two large field studies found little or none from the common formats. `[evaluation]`
- The big losses come from ordinary processes: a payment approved, a password reset, a hire made. In each documented case one deceived person, or one deceived call, was enough. `[incident]`
- Official guidance already points at process design: call back on a known number, two people for payments, stronger help-desk reset. `[government]`
- The weak spots: AI's measured share of fraud losses is still small, and nobody has published a controlled test showing how much callbacks or dual control cut losses.

## Findings

### A. Incidents

| # | Claim | Tag | Seen | Source, date | Caveat |
|---|---|---|---|---|---|
| A1 | An employee of Arup in Hong Kong joined a video call where the CFO and colleagues were all fakes, then made 15 transfers to five accounts, about HK$200 million (about US$25 million). Arup confirmed fake voices and images were used. | `[incident]` `[unverified]` | S | [South China Morning Post](https://scmp.com/news/hong-kong/law-and-crime/article/3263151/uk-multinational-arup-confirmed-victim-hk200-million-deepfake-scam-used-digital-version-cfo-dupe), May 2024. [CFO Dive](https://www.cfodive.com/news/scammers-siphon-25m-engineering-firm-arup-deepfake-cfo/716501/), May 2024 | Press reports of police and company statements. No forensic report published. Whether dual approval existed is not stated. |
| A2 | A finance director in Singapore joined a Zoom call with deepfaked executives and sent US$499,000. He raised the alarm when asked for a further US$1.4 million. Singapore and Hong Kong anti-scam centres recovered the money. | `[incident]` `[government]` | P | [Singapore Police Force news release](https://www.police.gov.sg/media-hub/news/2025/04/20250407_singapore_and_hong_kong_police_force_recover_over_-670000_in_a_scam), 7 April 2025 | Recovery depended on fast reporting and bank cooperation. |
| A3 | Marks & Spencer's 2025 incident began with impersonation. The company booked a £101.6 million charge in the half year, expected about £34 million more, and recorded £100.0 million of insurance income. Statutory pre-tax profit for the half fell from £391.9 million to £3.4 million. | `[incident]` | P (costs). S (entry method) | [M&S half-year results](https://corporate.marksandspencer.com/media/press-releases/half-year-results-26-weeks-ended-27-september-2025), 5 November 2025. [BleepingComputer](https://www.bleepingcomputer.com/news/security/mands-confirms-social-engineering-led-to-massive-ransomware-attack/?web_view=true), 2025 | That the impersonation was a help-desk password reset via a third party is press reporting. Tag that detail `[unverified]`. No evidence AI was used. |
| A4 | The group known as Scattered Spider poses as employees to get IT help desks to reset passwords and move MFA to new devices. Advisory updated 29 July 2025. | `[government]` | P | [CISA, FBI and partners, AA23-320A](https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-320a). [CISA alert](https://www.cisa.gov/news-events/alerts/2025/07/29/cisa-and-partners-release-updated-advisory-scattered-spider-group), 29 July 2025 | Technique is human social engineering. The advisory text seen doesn't attribute it to AI. |
| A5 | A caller using a cloned voice of Ferrari's chief executive was stopped when an executive asked a question only the real person could answer. | `[incident]` `[unverified]` | S | [Fortune](https://fortune.com/europe/2024/07/27/ferrari-deepfake-attempt-scammer-security-question-ceo-benedetto-vigna-cybersecurity-ai/), 27 July 2024 | Originally Bloomberg. It worked because one person was alert, not because a process required it. |
| A6 | KnowBe4 hired a remote engineer who was a North Korean operative using a stolen identity and an AI-altered photo. The candidate passed four video interviews and background checks. Endpoint detection flagged malware on the issued laptop on 15 July 2024 and the device was contained in about 25 minutes. | `[vendor]` `[incident]` | P | [KnowBe4 blog](https://blog.knowbe4.com/how-a-north-korean-fake-it-worker-tried-to-infiltrate-us?hsLang=en-us), July 2024 | Company's account of its own incident. Containment, not recognition, limited the harm. |
| A7 | North Korean IT workers use AI and face-swapping in video interviews (January 2025). They now pay local facilitators to appear on camera and pass identity checks, and "cannot be identified reliably with a single indicator" (October 2026). | `[government]` | P | FBI IC3 [I-012325-PSA](https://ic3.gov/PSA/2025/PSA250123), 23 January 2025. [I-101326-PSA](https://www.ic3.gov/PSA/2026/PSA261013), 13 October 2026 | Scale not quantified in the text seen. |
| A8 | Since at least April 2025, and per a later update since 2023, attackers have sent texts and AI-generated voice messages posing as senior US officials to build rapport and take over accounts. | `[government]` | P | FBI IC3 [PSA250515](https://ic3.gov/PSA/2025/PSA250515), 15 May 2025. [I-121925-PSA](https://www.ic3.gov/PSA/2025/PSA251219), 19 December 2025 | No loss figures. |

### B. Prevalence, with denominators

| # | Claim | Tag | Seen | Source, date | Caveat |
|---|---|---|---|---|---|
| B1 | FBI IC3 2025: 1,008,597 complaints and US$20.877 billion reported losses. Business email compromise: 24,768 complaints, US$3.046 billion, second-largest category by loss. | `[government]` `[unverified]` | S | [The Register](https://www.theregister.com/2026/04/07/cybercrime_losses_reach_alltime_high/), 7 April 2026. [ABA Banking Journal](https://bankingjournal.aba.com/2026/04/fbi-cybercrime-losses-increased-26-in-2025/), April 2026 | Self-reported complaints, US-centred. Official PDF not opened. |
| B2 | IC3 2025 is the first year with an AI descriptor: 22,364 complaints and US$893 million. That is about 4% of all reported losses. AI-tagged business email compromise losses were just over US$30 million, about 1% of that category. | `[government]` `[unverified]` | S | [SecureWorld](https://www.secureworld.io/industry-news/ai-enabled-fraud-topped-893m-fbi), 2026 | Percentages are this brief's arithmetic. AI is counted only when the victim says so, so it is a floor. It is also the best available counter-weight to hype. |
| B3 | IC3's Recovery Asset Team handled about 3,900 incidents in 2025 covering US$1.164 billion and froze US$679 million (58%). The 2024 rate was 66%. | `[government]` `[unverified]` | S | [Alston & Bird privacy blog](https://www.alstonprivacy.com/cybercrime-trends-to-watch-takeaways-from-the-fbis-2025-ic3-annual-report/), 2026 | An IC3 brochure gives different figures (61%). Only cases referred to the team. Not a general recovery rate. |
| B4 | NCSC NZ, year to June 2025: 5,995 reports, 331 of potential national significance, NZ$26.9 million direct loss (NZ$21.6 million the year before). | `[government]` | P | [NCSC NZ Cyber Threat Report 2025](https://www.ncsc.govt.nz/insights-and-research/cyber-threat-reports/cyber-threat-report-2025/incident-reporting-analysis/), 2025 | NCSC says the figures are indicative and under-count. |
| B5 | NCSC NZ, first quarter 2025: NZ$7.8 million lost, of which around NZ$5 million came from unauthorised money transfers or business email compromise. Third quarter 2025: a large rise linked to a small number of high-value business email compromise and altered-payment cases. | `[government]` | P | [NCSC NZ news, Q1 2025](https://www.ncsc.govt.nz/news/rise-in-financial-losses-reported-to-the-ncsc/). [Q3 2025](https://www.ncsc.govt.nz/news/ncsc-report-for-quarter-3-2025-shows-large-increase-in-reported-financial-losses/) | A few incidents dominate each quarter. Small numbers, high variance. |
| B6 | ASD, year to June 2025: business email compromise fraud with financial loss was 15% of business cybercrime reports. Average self-reported cost per business report was A$80,850 (small business A$56,600). | `[government]` | P | [ASD Annual Cyber Threat Report 2024-25, business fact sheet](https://www.cyber.gov.au/sites/default/files/2025-10/Annual%20Cyber%20Threat%20Report%202024-25%20factsheet%20for%20businesses%20and%20organisations.pdf), October 2025 | The cost figure covers all business cybercrime, not this category alone. |
| B7 | UK: authorised push payment fraud losses were £576.4 million in 2025 across 248,070 cases, up 19%. 61% of losses were reimbursed. | `[unverified]` | S | [UK Finance press release](https://www.ukfinance.org.uk/news-and-insight/press-release/fraud-report-2026-press-release), 2026 | Industry body data. Mostly consumers. Figures taken from press coverage of the report. |
| B8 | FinCEN reports a rise since 2023 in suspicious activity reports describing deepfake media used to get past identity checks at financial institutions. | `[government]` | P | [FinCEN alert FIN-2024-Alert004](https://fincen.gov/news/news-releases/fincen-issues-alert-fraud-schemes-involving-deepfake-media-targeting-financial), 13 November 2024 | No counts published in the text seen. |
| B9 | ENISA analysed 4,875 incidents (July 2024 to June 2025). Phishing was the leading way in, at 60%. AI-supported phishing "reportedly" made up over 80% of observed social engineering by early 2025. | `[government]` `[unverified]` | S | [ENISA Threat Landscape 2025](https://www.enisa.europa.eu/sites/default/files/2025-11/ENISA%20Threat%20Landscape%202025.pdf), 2025 | ENISA itself hedges the 80% figure, which traces to vendor data. Don't build on it. |
| B10 | Europol says generative AI lets criminals tailor social engineering and automate it. | `[government]` `[unverified]` | S | [Europol IOCTA 2026](https://www.europol.europa.eu/cms/sites/default/files/documents/IOCTA-2026.pdf), 2026 | Only front matter seen. Qualitative. |

### C. What doesn't work well: human detection

| # | Claim | Tag | Seen | Source, date | Caveat |
|---|---|---|---|---|---|
| C1 | Meta-analysis of 56 papers: people detect deepfakes with 55.54% accuracy overall (95% interval 48.87 to 62.10, which includes chance). Audio 62.08%, video 57.31%, images 53.16%, text 52.00%. | `[evaluation]` | P (abstract) | [Diel et al., Computers in Human Behavior Reports](https://doaj.org/article/a2803c8a1b9441458f000fd0fe82ea47), December 2024 | Lab tasks, no context. Feedback training and AI aids raised scores to about 65%. |
| C2 | Listeners judged an AI clone to be the same person as the real speaker 80% of the time, and correctly labelled a voice as AI about 60% of the time. | `[evaluation]` | P (abstract) | [Barrington, Cooper and Farid, Scientific Reports](https://arxiv.org/abs/2410.03791v2), 2025 | Numbers from the preprint. Short clips. |
| C3 | A second study found people little better than chance at telling real voices from clones of the same voices. | `[evaluation]` `[unverified]` | S | [The Register](https://www.theregister.com/2025/10/09/voice_clone_detection_study/), 9 October 2025 | Reported as PLOS One, 2025. Paper not seen. |
| C4 | In a 101-person test, fully AI-written spear-phishing emails got a 54% click rate, the same as human experts (54%). Control emails got 12%. | `[evaluation]` | P (abstract) | [Heiding et al., arXiv 2412.00586](https://arxiv.org/abs/2412.00586), 2024 | Small sample, volunteers. Shows capability and cost, not prevalence. |

### D. What doesn't work well: training alone

| # | Claim | Tag | Seen | Source, date | Caveat |
|---|---|---|---|---|---|
| D1 | Eight-month randomised study of about 19,500 staff at a health system, ten simulated campaigns. No meaningful link between recent annual training and failure rate. Embedded training cut clicks by about 2%. Most users spent under a minute on training pages. The authors recommend technical countermeasures instead. | `[evaluation]` | P | [Ho et al., IEEE S&P 2025](https://sysnet.ucsd.edu/~voelker/pubs/phishtrain-oakland25.pdf). [UC San Diego release](https://today.ucsd.edu/story/cybersecurity-training-programs-dont-prevent-employees-from-falling-for-phishing-scams), 2025 | One organisation. Measures clicks on simulated email, not payment fraud. Staff who finished interactive training did somewhat better. |
| D2 | Fifteen-month study of about 14,700 staff at one company. Embedded training during simulated phishing did not make staff more resilient and may have side effects. Staff reporting of suspicious email worked well as a detection method. | `[evaluation]` | P (abstract) | [Lain, Kostiainen and Capkun, arXiv 2112.07498](https://arxiv.org/pdf/2112.07498), 2021 | "Made staff more susceptible" is the press wording. The paper is more cautious. |

### E. What official guidance says to do

| # | Claim | Tag | Seen | Source, date | Caveat |
|---|---|---|---|---|---|
| E1 | Verify payment or bank-detail changes by calling a known, verified number, not one in the email. Have a consistent written process. | `[government]` | P | [ASD, Preventing business email compromise](https://www.cyber.gov.au/protect-yourself/securing-your-email/email-security/preventing-business-email-compromise) | Main guide dates from 2021. |
| E2 | Check new bank account numbers by phone or text using details on file. For larger payments, have two people review the invoice. | `[government]` | P | [CERT NZ, Business email compromise](https://www.cert.govt.nz/business/common-threats/business-email-compromise). [Own Your Online, invoice scams](https://ownyouronline.govt.nz/personal/get-protected/guides/protect-yourself-from-invoice-scams) | Some CERT NZ material is from 2018. |
| E3 | Review how the help desk authenticates staff before resetting passwords, especially for privileged accounts. | `[government]` | P | [UK NCSC, Incidents impacting retailers](https://www.ncsc.gov.uk/blog-post/incidents-impacting-retailers), May 2025 | A blog post, not a standard. |
| E4 | Define what help-desk staff must know before they disclose information, reset passwords or change MFA. | `[government]` | P (partial) | [NCSC NZ, Attack on the helpdesk](https://www.ncsc.govt.nz/insights-and-research/insights-reports/quarter-two-cyber-security-insights-2025/attack-on-the-helpdesk/), 2025 | Only one recommendation was visible. |
| E5 | NIST SP 800-63-4 (final, July 2025) adds controls for injection attacks and forged media in remote identity proofing (SP 800-63A-4, section 3.14). Account recovery in SP 800-63B-4 uses recovery codes, a pre-arranged recovery contact, or repeating identity proofing. | `[government]` | P (overview). S (recovery detail) | [NIST SP 800-63-4](https://pages.nist.gov/800-63-4). [SP 800-63A-4 security](https://pages.nist.gov/800-63-4/sp800-63a/security). [SP 800-63B-4](https://csrc.nist.gov/pubs/sp/800/63/b/4/final) | Exact "SHALL" wording, the AAL2 recovery combinations and the post-recovery notification rule were seen only in vendor summaries. `[unverified]` for those. |
| E6 | Push-notification MFA can be beaten by flooding a user with prompts until they accept. Number matching is an interim fix. Phishing-resistant MFA is the real one. | `[government]` | P | [CISA, Implementing Number Matching in MFA Applications](https://www.cisa.gov/sites/default/files/publications/fact-sheet-implement-number-matching-in-mfa-applications-508c.pdf), October 2022 | |
| E7 | Families should agree a secret word or phrase to verify identity. Hang up and call the organisation directly. | `[government]` | P | [FBI IC3 I-120324-PSA](https://www.ic3.gov/psa/2024/PSA241203), 3 December 2024 | Aimed at individuals. A shared secret can leak. |
| E8 | Content Credentials (the C2PA specification) attach signed provenance to media. Joint guidance from NSA, ASD, the Canadian Centre for Cyber Security and UK NCSC recommends them and pairs them with watermarking and fingerprinting. | `[government]` | P | [NSA and partners, Content Credentials](https://media.defense.gov/2025/Jan/29/2003634788/-1/-1/0/CSI-CONTENT-CREDENTIALS.PDF), 29 January 2025. [ASD page](https://www.cyber.gov.au/publication/content-credentials-strengthening-multimedia-integrity-in-the-generative-ai-era) | Introductory guidance. It proves where signed media came from. It can't prove a live call is real. A C2PA deployment guide dated July 2026 refers to version 2.4 `[unverified]`. |
| E9 | FS-ISAC published a deepfake threat taxonomy and control summary for financial firms. | `[unverified]` | S | [FS-ISAC, Deepfakes in the Financial Sector](https://www.fsisac.com/hubfs/Knowledge/AI/DeepfakesInTheFinancialSector-UnderstandingTheThreatsManagingTheRisks.pdf), October 2024 | Industry body. Leans on education as well as controls. |
| E10 | NZ banks began Confirmation of Payee (the bank checks the account name matches) on 28 November 2024. The NZ Anti-Scam Alliance 2026 work programme lists expanding it. | `[unverified]` | S | [RNZ](https://www.rnz.co.nz/news/business/530354/banks-to-begin-rollout-of-confirmation-of-payee-service), 10 October 2024. [MBIE work programme 2026](https://www.mbie.govt.nz/dmsdocument/31971-new-zealand-anti-scam-alliance-work-programme-2026) | Coverage for business and bulk payments not confirmed. |
| E11 | Australia's Scams Prevention Framework puts duties on banks, telcos and digital platforms to prevent, detect, disrupt, report and respond to scams. | `[government]` | P | [ASIC](https://www.asic.gov.au/regulatory-resources/scams/scams-prevention-framework). [ACCC](https://www.accc.gov.au/media-release/accc-welcomes-passage-of-world-first-scams-prevention-laws), 2025 | Sector codes still in development per search results. Dates conflict across sources. |
| E12 | RBNZ and FMA are reported to have named deepfake impersonation, synthetic identities and better social engineering as supervisory concerns, and asked firms to check their customer and staff verification still holds. | `[government]` `[unverified]` | S | [MPA magazine](https://www.mpamag.com/nz/news/general/nz-regulators-tell-financial-firms-to-prepare-for-ai-cyber-incidents/593760), 2026 | Regulator document not found. Date not confirmed. |
| E13 | Researchers at Hugging Face and Data & Society describe "approval fatigue": repeated permission prompts from AI agents turn review into habit. They propose deciding in advance what an agent may do alone and saving human attention for judgement calls. | `[unverified]` | S | [BankInfoSecurity](https://www.bankinfosecurity.com/ai-agents-make-human-oversight-less-reliable-a-32768), 2026. [IEEE Spectrum](https://spectrum.ieee.org/agentic-ai-humans-in-loop) | Paper not seen. An argument more than a measurement. |

## Counter-evidence and open questions

**The AI share is small in the best data.** IC3's AI-tagged losses are about 4% of the total, and about 1% of business email compromise losses (B2). The figure is a floor because victims often can't tell. Still, on measured evidence most of this fraud works without AI. The case for the rule rests on deception in general, with AI lowering its cost. It doesn't rest on deepfakes being common.

**Vendor prevalence surveys disagree wildly.** Search results showed survey claims from 3% of firms targeted by deepfakes ([business.com](https://business.com/articles/deepfake-threats-study)) to 85% ([ITPro reporting a vendor survey](https://www.itpro.com/security/organizations-lag-on-deepfake-protection)). Definitions differ. All `[vendor]` `[unverified]`. None is used here.

**Training isn't worthless.** In D1, staff who completed interactive training clicked less, though they chose to complete it. In D2, staff reporting was a useful detector. C1 found feedback training lifted detection to about 65%. The fair reading: training helps a little and makes reporting faster. It can't be the control that stands between one person and a large loss.

**Lab detection studies may understate or overstate real performance.** In a lab there is no context. In real life a person knows what their colleague would plausibly ask (A5, where one question stopped the attack), but also faces urgency, authority and a prepared story (A1, A2).

**No controlled evidence for the process controls.** Not found: any study measuring how much callbacks, dual approval or cooling-off periods cut fraud losses in organisations. Support is from agency guidance (E1 to E4) and from reasoning about the incidents. That is a real gap.

**Dual control can be fooled together.** In A1 the fake call included several fake colleagues. A second approver invited to the same call would have seen the same fakes. Two people only count if they verify by different routes. Not found: data on how often dual approval fails this way.

**Callbacks have failure modes.** Phone numbers can be ported or diverted, and "the number on file" may have been changed by the same attacker a week earlier. Not found: figures on how often this happens.

**Recovery sometimes works.** In A2 the money was recovered. B3 suggests over half of referred funds were frozen in the US in 2025. Fast reporting is a control in its own right. It isn't a reason to skip prevention: the rate fell from 66% to 58% in a year.

**Provenance is immature for live communication.** Content Credentials cover files, not phone or video calls. Not found: a deployed standard that authenticates the person on a live call across organisations.

**Things looked for and not found.**

- APRA guidance that names deepfake or voice impersonation: not found.
- The RBNZ and FMA document behind E12: not found.
- IC3 2025 report PDF from the official site: not opened.
- UK Payment Systems Regulator figures on how well Confirmation of Payee prevents fraud: announcement found, numbers not found.
- Any NZ breakdown of how many business email compromise cases involved AI: not found.
- Measured rates of approval fatigue for AI agent prompts: not found. E13 is argument, not data.

## What this means for the manual

Proposals only. Nothing here edits the manual.

**Thesis (proposed T9).** "People can't reliably tell real from synthetic voice, video or text, and training doesn't close the gap. Deception of one person remains a cheap route to serious harm." Suggested confidence: moderate to high for the detection and training parts (C1, C2, D1, D2), moderate for the AI trend (B2 is a floor, C4 shows capability).

- For: C1, C2, C4, D1, D2 `[evaluation]`. A1 to A8 `[incident]` `[government]`. B4 to B6 `[government]`.
- Against: B2 (AI share small), training partly works (D1, C1), recovery sometimes works (A2, B3).
- Would weaken it: a replicated field study showing trained staff reliably resist AI-generated lures, or a deployed way to authenticate live voice and video across organisations.

**Layer 0 and 1.** A candidate rule 11, "Design so one fooled person can't cause serious harm". It passes the evidence rule: remove any one item above and the case still stands. Draft text is in `drafts/rule-11.md`.

**Layer 2.** A pattern page on deception-resistant processes: second-channel verification, two independent people, cooling-off for payee changes, authenticated request channels, recognition of voice or face removed as proof, help-desk reset, remote hiring, approval prompts.

**Layer 3.** A new `HD-` control family. `ID-02` stays where it is and is cross-referenced.

**Existing text to revisit if the rule is adopted.**

- `manual/1-principles.md`, "What these principles don't solve": the first bullet says deception isn't solved. It would need rewording.
- `manual/patterns/03-delegated-authority.md`: step-up confirmation is exposed to approval fatigue (E6, E13). Worth a cross-reference.
- `MAINTAINING.md` known gap 6 would close.

**Forecast to score.** "By December 2027, IC3's AI-tagged share of reported losses will exceed 10% (2025: about 4%)." `[forecast]`, this brief's own, low confidence. Check when the 2026 and 2027 IC3 reports are out.

## Sources

All retrieved 2026-12-12 via web search. "P" and "S" as defined above.

| Title | Publisher | Date | URL | Seen |
|---|---|---|---|---|
| UK multinational Arup confirmed as victim of HK$200 million deepfake scam | South China Morning Post | May 2024 | https://scmp.com/news/hong-kong/law-and-crime/article/3263151/uk-multinational-arup-confirmed-victim-hk200-million-deepfake-scam-used-digital-version-cfo-dupe | S |
| Scammers siphon $25M from engineering firm Arup via AI deepfake CFO | CFO Dive | May 2024 | https://www.cfodive.com/news/scammers-siphon-25m-engineering-firm-arup-deepfake-cfo/716501/ | S |
| Singapore and Hong Kong Police Force recover over $670,000 in a scam | Singapore Police Force | 7 April 2025 | https://www.police.gov.sg/media-hub/news/2025/04/20250407_singapore_and_hong_kong_police_force_recover_over_-670000_in_a_scam | P |
| Half Year Results for the 26 weeks ended 27 September 2025 | Marks and Spencer Group | 5 November 2025 | https://corporate.marksandspencer.com/media/press-releases/half-year-results-26-weeks-ended-27-september-2025 | P |
| M&S confirms social engineering led to massive ransomware attack | BleepingComputer | 2025 | https://www.bleepingcomputer.com/news/security/mands-confirms-social-engineering-led-to-massive-ransomware-attack/?web_view=true | S |
| Scattered Spider, advisory AA23-320A | CISA, FBI and partners | Updated 29 July 2025 | https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-320a | P |
| CISA and partners release updated advisory on Scattered Spider group | CISA | 29 July 2025 | https://www.cisa.gov/news-events/alerts/2025/07/29/cisa-and-partners-release-updated-advisory-scattered-spider-group | P |
| Ferrari deepfake attempt foiled by a security question | Fortune | 27 July 2024 | https://fortune.com/europe/2024/07/27/ferrari-deepfake-attempt-scammer-security-question-ceo-benedetto-vigna-cybersecurity-ai/ | S |
| How a North Korean fake IT worker tried to infiltrate us | KnowBe4 | July 2024 | https://blog.knowbe4.com/how-a-north-korean-fake-it-worker-tried-to-infiltrate-us?hsLang=en-us | P |
| Alert I-012325-PSA (North Korean IT workers) | FBI IC3 | 23 January 2025 | https://ic3.gov/PSA/2025/PSA250123 | P |
| Alert I-101326-PSA: North Korean IT workers expanding use of facilitators, broadening recruitment | FBI IC3 | 13 October 2026 | https://www.ic3.gov/PSA/2026/PSA261013 | P |
| PSA250515 (impersonation of senior US officials) | FBI IC3 | 15 May 2025 | https://ic3.gov/PSA/2025/PSA250515 | P |
| Alert I-121925-PSA (update on impersonation of senior US officials) | FBI IC3 | 19 December 2025 | https://www.ic3.gov/PSA/2025/PSA251219 | P |
| Alert I-120324-PSA: Criminals use generative AI to facilitate financial fraud | FBI IC3 | 3 December 2024 | https://www.ic3.gov/psa/2024/PSA241203 | P |
| Cybercrime losses reach all-time high | The Register | 7 April 2026 | https://www.theregister.com/2026/04/07/cybercrime_losses_reach_alltime_high/ | S |
| FBI: Cybercrime losses increased 26% in 2025 | ABA Banking Journal | April 2026 | https://bankingjournal.aba.com/2026/04/fbi-cybercrime-losses-increased-26-in-2025/ | S |
| FBI: AI-enabled fraud topped $893M in 2025 | SecureWorld | 2026 | https://www.secureworld.io/industry-news/ai-enabled-fraud-topped-893m-fbi | S |
| Cybercrime trends to watch: takeaways from the FBI's 2025 IC3 annual report | Alston & Bird | 2026 | https://www.alstonprivacy.com/cybercrime-trends-to-watch-takeaways-from-the-fbis-2025-ic3-annual-report/ | S |
| Cyber Threat Report 2025: Reporting to the NCSC | NCSC NZ | 2025 | https://www.ncsc.govt.nz/insights-and-research/cyber-threat-reports/cyber-threat-report-2025/incident-reporting-analysis/ | P |
| Rise in financial losses reported to the NCSC | NCSC NZ | 2025 | https://www.ncsc.govt.nz/news/rise-in-financial-losses-reported-to-the-ncsc/ | P |
| NCSC report for Quarter 3 2025 shows large increase in reported financial losses | NCSC NZ | 2025 | https://www.ncsc.govt.nz/news/ncsc-report-for-quarter-3-2025-shows-large-increase-in-reported-financial-losses/ | P |
| Focus area: Attack on the helpdesk (Quarter Two Cyber Security Insights 2025) | NCSC NZ | 2025 | https://www.ncsc.govt.nz/insights-and-research/insights-reports/quarter-two-cyber-security-insights-2025/attack-on-the-helpdesk/ | P (partial) |
| Annual Cyber Threat Report 2024-25, fact sheet for businesses and organisations | ASD | October 2025 | https://www.cyber.gov.au/sites/default/files/2025-10/Annual%20Cyber%20Threat%20Report%202024-25%20factsheet%20for%20businesses%20and%20organisations.pdf | P |
| Preventing business email compromise | ASD | Undated page | https://www.cyber.gov.au/protect-yourself/securing-your-email/email-security/preventing-business-email-compromise | P |
| Business email compromise | CERT NZ | Undated page | https://www.cert.govt.nz/business/common-threats/business-email-compromise | P |
| Protect yourself from invoice scams | Own Your Online (NCSC NZ) | Undated page | https://ownyouronline.govt.nz/personal/get-protected/guides/protect-yourself-from-invoice-scams | P |
| Incidents impacting retailers: recommendations from the NCSC | UK NCSC | May 2025 | https://www.ncsc.gov.uk/blog-post/incidents-impacting-retailers | P |
| Fraud Report 2026 press release | UK Finance | 2026 | https://www.ukfinance.org.uk/news-and-insight/press-release/fraud-report-2026-press-release | S |
| FinCEN issues alert on fraud schemes involving deepfake media targeting financial institutions (FIN-2024-Alert004) | FinCEN | 13 November 2024 | https://fincen.gov/news/news-releases/fincen-issues-alert-fraud-schemes-involving-deepfake-media-targeting-financial | P |
| ENISA Threat Landscape 2025 | ENISA | 2025 | https://www.enisa.europa.eu/sites/default/files/2025-11/ENISA%20Threat%20Landscape%202025.pdf | S |
| IOCTA 2026 | Europol | 2026 | https://www.europol.europa.eu/cms/sites/default/files/documents/IOCTA-2026.pdf | S |
| Human performance in detecting deepfakes: a systematic review and meta-analysis of 56 papers | Computers in Human Behavior Reports (Diel et al.) | December 2024 | https://doaj.org/article/a2803c8a1b9441458f000fd0fe82ea47 | P (abstract) |
| People are poorly equipped to detect AI-powered voice clones | Scientific Reports (Barrington, Cooper, Farid). Preprint on arXiv | 2025 | https://arxiv.org/abs/2410.03791v2 | P (abstract) |
| Voice clone detection study | The Register | 9 October 2025 | https://www.theregister.com/2025/10/09/voice_clone_detection_study/ | S |
| Evaluating Large Language Models' Capability to Launch Fully Automated Spear Phishing Campaigns | arXiv 2412.00586 (Heiding et al.) | 2024 | https://arxiv.org/abs/2412.00586 | P (abstract) |
| Understanding the Efficacy of Phishing Training in Practice | IEEE S&P 2025 (Ho et al.) | 2025 | https://sysnet.ucsd.edu/~voelker/pubs/phishtrain-oakland25.pdf | P |
| Cybersecurity training programs don't prevent employees from falling for phishing scams | UC San Diego | 2025 | https://today.ucsd.edu/story/cybersecurity-training-programs-dont-prevent-employees-from-falling-for-phishing-scams | P |
| Phishing in Organizations: Findings from a Large-Scale and Long-Term Study | arXiv 2112.07498 (Lain, Kostiainen, Capkun) | 2021 | https://arxiv.org/pdf/2112.07498 | P (abstract) |
| NIST SP 800-63 Digital Identity Guidelines, Revision 4 | NIST | July 2025 | https://pages.nist.gov/800-63-4 | P (overview) |
| SP 800-63A-4, security section | NIST | July 2025 | https://pages.nist.gov/800-63-4/sp800-63a/security | P (excerpt) |
| SP 800-63B-4 | NIST | July 2025 | https://csrc.nist.gov/pubs/sp/800/63/b/4/final | S (detail) |
| Implementing Number Matching in MFA Applications | CISA | October 2022 | https://www.cisa.gov/sites/default/files/publications/fact-sheet-implement-number-matching-in-mfa-applications-508c.pdf | P |
| Content Credentials: Strengthening Multimedia Integrity in the Generative AI Era | NSA, ASD, CCCS, UK NCSC | 29 January 2025 | https://media.defense.gov/2025/Jan/29/2003634788/-1/-1/0/CSI-CONTENT-CREDENTIALS.PDF | P |
| Content Credentials: Strengthening Multimedia Integrity in the Generative AI Era (ASD page) | ASD | 30 January 2025 | https://www.cyber.gov.au/publication/content-credentials-strengthening-multimedia-integrity-in-the-generative-ai-era | P |
| Content Credentials Deployment Guidance | C2PA | July 2026 | https://c2pa.org/wp-content/uploads/sites/33/2026/07/Content-Credentials-Deployment-Guidance.pdf | S |
| Deepfakes in the Financial Sector: Understanding the Threats, Managing the Risks | FS-ISAC | October 2024 | https://www.fsisac.com/hubfs/Knowledge/AI/DeepfakesInTheFinancialSector-UnderstandingTheThreatsManagingTheRisks.pdf | S |
| Banks to begin rollout of Confirmation of Payee service | RNZ | 10 October 2024 | https://www.rnz.co.nz/news/business/530354/banks-to-begin-rollout-of-confirmation-of-payee-service | S |
| New Zealand Anti-Scam Alliance work programme 2026 | MBIE | 2026 | https://www.mbie.govt.nz/dmsdocument/31971-new-zealand-anti-scam-alliance-work-programme-2026 | S |
| Scams Prevention Framework | ASIC | 2025 to 2026 | https://www.asic.gov.au/regulatory-resources/scams/scams-prevention-framework | P |
| ACCC welcomes passage of world-first scams prevention laws | ACCC | 2025 | https://www.accc.gov.au/media-release/accc-welcomes-passage-of-world-first-scams-prevention-laws | P |
| NZ regulators tell financial firms to prepare for AI cyber incidents | MPA magazine | 2026 | https://www.mpamag.com/nz/news/general/nz-regulators-tell-financial-firms-to-prepare-for-ai-cyber-incidents/593760 | S |
| AI agents make human oversight less reliable | BankInfoSecurity | 2026 | https://www.bankinfosecurity.com/ai-agents-make-human-oversight-less-reliable-a-32768 | S |
| Agentic AI and humans in the loop | IEEE Spectrum | 2025 or 2026 | https://spectrum.ieee.org/agentic-ai-humans-in-loop | S |
| Deepfake threats study | business.com | 2025 | https://business.com/articles/deepfake-threats-study | S |
| Organizations warned of "significant lag" in deepfake protection investment | ITPro | 2025 | https://www.itpro.com/security/organizations-lag-on-deepfake-protection | S |
| IETF publishes updated DMARC specification | dmarc.org | May 2026 | https://dmarc.org/2026/05/ietf-publishes-updated-dmarc-specification/ | S |
