# Small organisations: what can they realistically do?
*Last reviewed: 12 December 2026*

**Read this first: how the sources were read.** This sweep ran in an environment that allowed web search but blocked opening the pages themselves. Every source below was read as a search extract, not as a full document. Under this repository's rule, that makes every finding `[unverified]`, whoever published it. To keep the brief useful, each finding also records the **source type** (government, evaluation, vendor, incident) and whether the extract came from the **publisher's own page** or from **secondary coverage only**. Treat "publisher's own page" items as likely to survive checking, and "secondary only" items as leads. Nothing here should be promoted to a firmer tag until someone opens the primary document. No number below should be quoted onward without that check.

## Question

What can an organisation of 1 to 50 people, with no security staff and IT run by an owner, an office manager or an outside IT provider, realistically do about the risks this manual describes, and which few actions matter most?

Theses this could move: T1 (offence outpacing hardening) and, weakly, T7 (correlated disruption, through shared IT providers). Principles in play: P1, P2, P4, P6, P8, P9 most directly. P3 for staff use of AI tools. P7 barely.

## Short answer

- Small organisations are attacked often and mostly for money. The common harms are phishing, stolen logins, and invoice or payment fraud. Ransomware is rarer but costs more.
- Every agency reviewed lands on nearly the same short list: two-step sign-in (passkeys where possible), automatic updates, tested backups, fewer admin rights, staff awareness. The agreement between agencies is stronger evidence than any single number.
- The numbers behind "these controls stop most attacks" are large but soft. They come from one platform's account data and one insurer's claims data. They show association, not proof.
- Two-step sign-in doesn't stop payment fraud and can be bypassed by live phishing. Passkeys close most of that gap. A payment-checking habit closes the rest.
- A small organisation buys most of its security from its IT provider and its cloud suppliers. That makes the provider the single biggest concentration of risk, and the questions put to it the main control.

## Findings

All tagged `[unverified]` for the reason given at the top. "Own page" means the extract came from the publisher's own URL. "Secondary" means only third-party coverage was seen.

### A. What happens to small organisations

| # | Claim | Tag | Source type, how read | Source and date | Caveat |
|---|---|---|---|---|---|
| A1 | 53% of New Zealand small to medium businesses said they experienced a cyber threat in the past six months, up from 36% a year earlier. | `[unverified]` | Government survey. Own page. | [NCSC NZ news release](https://www.ncsc.govt.nz/news/more-than-half-of-new-zealand-businesses-experiencing-cyber-threats/), 4 September 2025 | Online survey, self-reported. Two NCSC pages give different sample sizes (374 and 349). "Threat" includes attempts, not only losses. |
| A2 | In the 2026 round, 43% of small to medium businesses believed they were vulnerable (34% the year before). 32% did nothing to train staff. 68% of those who experienced a threat reported or disclosed it. | `[unverified]` | Government survey. Own page. | [NCSC NZ news release](https://www.ncsc.govt.nz/news/sme-cyber-vulnerability-jumps-as-attacks-hit-medium-sized-businesses-hardest/), 2026 (September per secondary coverage) | Sample size not seen. Perception, not measured outcome. |
| A3 | Businesses with 20 to 49 staff reported threats or attacks at 76%, against 53% for all small to medium businesses. | `[unverified]` | Government survey. Secondary. | [NZBusiness coverage](https://nzbusiness.co.nz/business/growing-smes-are-more-exposed-to-cyber-attacks-ncsc-research-finds), 2026 | Figure seen only in secondary coverage of A2. |
| A4 | Reports to NCSC NZ in 2026: Q1 1,164 incidents and NZ$5.6 million direct loss. 42 incidents of NZ$10,000 or more made up NZ$5.4 million (97%) of that. Q2 losses fell 52% to NZ$2.7 million, with 303 incidents reporting a loss. Scams and fraud was the top category (348). | `[unverified]` | Government data. Own pages. | [Q1 2026 report](https://www.ncsc.govt.nz/insights-and-research/insights-reports/quarter-one-cyber-security-insights-2/) and [Q2 2026 report](https://www.ncsc.govt.nz/insights-and-research/insights-reports/quarter-two-cyber-security-insights-2026), 2026 | Denominator is reports received from everyone (individuals and organisations), not small businesses. Self-reported direct loss only. A few large cases drive the totals, so quarters swing. |
| A5 | Q3 2026: 1,694 incident reports (1,129 in Q2), the highest quarter since Q3 2024. Phishing and credential harvesting was the top category (511, up 56%). 179 incidents needed specialist support (92 in Q2). | `[unverified]` | Government data. Own page. | [NCSC NZ news release](https://www.ncsc.govt.nz/news/cyber-security-incidents-hit-highest-level-in-two-years-and-financial-losses-surge/), 2026 | Same denominator caveat. A Q3 loss figure of NZ$5.9 million was seen only in [secondary coverage](https://kinetics.co.nz/nz-cyber-attacks-november-2026/). |
| A6 | Australia, 2025-26: average self-reported cost of cybercrime per report was A$55,400 for small business, A$141,300 for medium, A$148,100 for large. Over 82,000 cybercrime reports in the year. | `[unverified]` | Government data. Own page (stakeholder kit and business.gov.au summary). | [business.gov.au summary](https://business.gov.au/news/annual-cyber-threat-report-2025-26) of the [ASD Annual Cyber Threat Report 2025-26](https://www.cyber.gov.au/news/asd-releases-seventh-annual-cyber-threat-report-2025-26), October 2026 | Per report, self-reported, and only from those who chose to report. Not an average across all small businesses. The prior year figure was A$56,600. |
| A7 | Australia, 2025: one in four owners or managers of small to medium businesses said cybercrime had negatively affected the business. Disruption to everyday functions was the most common consequence (28.7%). Most cybercrime isn't reported to police or ReportCyber (about one in ten victims, a general figure). | `[unverified]` | Government research survey. Own page for existence. Figures partly secondary. | [Australian Institute of Criminology, Cybercrime in Australia 2025](https://www.aic.gov.au/publications/sr/sr59), 2026 | Survey of computer users with a small-business spotlight. Exact base for the 28.7% not seen. |
| A8 | UK, 2025/26: 42% of micro businesses (1 to 9 staff) and 46% of small businesses (10 to 49) identified a breach or attack in the year. Phishing affected 38% of businesses. Ransomware 1%. | `[unverified]` | Government survey. Secondary only. | Secondary summaries, for example [Black Swan Cyber](https://blackswancyber.co.uk/cyber-security-breaches-survey-2025-2026-small-businesses/) and [Noble IT](https://noble-it.co.uk/blog/small-business-cyber-security-breaches-survey-2026), on the UK Cyber Security Breaches Survey published 30 April 2026 | Primary survey not seen at all. No cost figure found. |
| A9 | One insurer's 2025 claims: business email compromise and funds transfer fraud together were 58% of incidents. Funds transfer fraud was 27% of claims, average loss US$141,000. Ransomware was 21% of claims and the costliest (average US$262,000). 39% of funds transfer fraud events had no confirmed email compromise. | `[unverified]` | Vendor (insurer). Own page. | [Coalition 2026 Cyber Claims Report](https://www.coalitioninc.com/blog/cyber-insurance/2026-cyber-claims-report), 2026 | One insurer's policyholders, mostly outside NZ. A press release gives US$269,000 for ransomware. The insurer sells the cover it reports on. |

### B. Which few controls matter

| # | Claim | Tag | Source type, how read | Source and date | Caveat |
|---|---|---|---|---|---|
| B1 | Agencies converge on a short list. ASD's small business handbook: two-step sign-in, passkeys, strong unique passwords, prompt updates, regular backups. NCSC NZ's Critical Controls lead with patching, multi-factor authentication and least privilege, and say enforcing multi-factor authentication is "the most critical control for preventing unauthorised access". UK Cyber Essentials has five controls. Canada's baseline controls aim for "80% of the benefit from 20% of the effort". | `[unverified]` | Government guidance. Own pages. | [ASD handbook](https://www.cyber.gov.au/publication/small-business-cyber-security-handbook/implement-fundamental-cyber-security-controls), 7 October 2026. [NCSC NZ Critical Controls](https://www.ncsc.govt.nz/protect-your-organisation/summary/), current. [UK Cyber Essentials](https://www.ncsc.gov.uk/cyberessentials). [Canadian baseline controls](https://cyber.gc.ca/en/guidance/baseline-cyber-security-controls-small-and-medium-organizations), 2019 to 2020 | Agreement between agencies isn't independent evidence: they read each other. Methods behind "majority of attacks" aren't published. Full NCSC NZ top ten not seen from the official page. |
| B2 | Multi-factor authentication was associated with a 99.22% lower risk of account compromise across one platform's commercial accounts, and 98.56% where the password had already leaked. Authenticator apps did better than text-message codes. | `[unverified]` | Evaluation (observational study by the platform owner). Own page (abstract). | [Meyer et al., "How effective is multifactor authentication at deterring cyberattacks?"](https://arxiv.org/abs/2305.00945), Microsoft, May 2023 | One vendor's accounts, 2023 data, before live-phishing kits were common. Association, not a trial. |
| B3 | In an older study, device-based sign-in challenges blocked 100% of automated takeover attempts and over 94% of those rooted in phishing. Knowledge questions blocked only about 10% of phishing-rooted attempts. | `[unverified]` | Evaluation (provider with two universities). Own page. | [Google Research, "Evaluating login challenges as a defense against account takeover"](https://research.google/pubs/evaluating-login-challenges-as-a-defense-against-account-takeover/), 2019 | Consumer accounts, 2019 threat picture. |
| B4 | UK NCSC says organisations certified to Cyber Essentials are 92% less likely to make a claim on their cyber insurance. An earlier figure was 80%. | `[unverified]` | Government statement resting on insurer data. Own page. | [UK NCSC, "A decade of Cyber Essentials"](https://www.ncsc.gov.uk/blog-post/cyber-essentials-decade), 2024 | Underlying data not published. Certified firms choose to certify, so they differ in other ways. Compares claim rates, not breach rates. |
| B5 | The independent evaluation of Cyber Essentials found 82% of surveyed users confident in the technical controls. | `[unverified]` | Evaluation (survey, commissioned by government). Own page (report summary). | [Pye Tait for DSIT, Cyber Essentials Scheme Impact Evaluation](https://assets.publishing.service.gov.uk/media/671a0410a36621334536b3d7/Cyber_Essentials_Impact_Evaluation.pdf), July 2024 | Confidence is not outcome. Sample and limitations not seen. |
| B6 | Cyber Essentials certification starts at £320 plus VAT, priced by size. The requirements moved to version 3.3 on 27 April 2026 with a new question set. Most changes were clarifications. Missing the 14-day update rule is now an automatic fail. | `[unverified]` | Government and scheme operator. Own pages for price and version. Auto-fail detail secondary. | [UK NCSC Cyber Essentials](https://www.ncsc.gov.uk/cyberessentials), [IASME update](https://iasme.co.uk/articles/important-update-changes-to-cyber-essentials-for-april-2026/), 2026 | Vendors note the fee is rarely the largest cost. A reported subsidy (as low as £80) was not confirmed on an official page. No NZ equivalent scheme was found. |
| B7 | Insurers are reported to expect two-step sign-in, endpoint detection software on every device, tested backups that can't be altered, a written incident plan and staff training, and to be moving from "do you have it?" to "prove it worked". | `[unverified]` | Vendor marketing. Secondary. | For example [Huntress](https://www.huntress.com/cybersecurity-insurance-guide/insurance-requirements?setlocale=en) and [N-able](https://www.n-able.com/blog/cyber-insurance-requirements), 2026 | No insurer or regulator source seen. Denial-rate figures in these blogs conflict (41% and 73%) and should not be used. |
| B8 | Australia released "ASD Essentials" in October 2026 as an evolution of the Essential Eight, run alongside it for a transition period. For small business ASD points to the handbook in B1. | `[unverified]` | Government. Own page for the release. Detail secondary. | [ASD news](https://www.cyber.gov.au/news/asd-essentials-evolving-our-approach-to-cyber-security-resilience), October 2026. [ACS coverage](https://ia.acs.org.au/article/2026/asd-overhauls-essential-eight-with-new-cyber-framework-.html) | Reports that it drops the single maturity rating and offers little for small firms are secondary. |
| B9 | Other starting frameworks exist and were confirmed to exist, not read: NIST SP 1300 (CSF 2.0 Small Business Quick-Start Guide, February 2024), CISA Cybersecurity Performance Goals 2.0 (December 2025), NCSC NZ Minimum Cyber Security Standards (ten standards, 2025). | `[unverified]` | Government. Own pages. | [NIST SP 1300](https://csrc.nist.gov/pubs/sp/1300/final). [CISA CPG](https://www.cisa.gov/cpg). [NCSC NZ minimum standards](https://www.ncsc.govt.nz/protect-your-organisation/minimum-standards/) | No CISA document titled as a small-business version of the goals was found. The NZ standards read as aimed at agencies and larger organisations. |

### C. The AI-era change, as it reaches small organisations

| # | Claim | Tag | Source type, how read | Source and date | Caveat |
|---|---|---|---|---|---|
| C1 | NCSC NZ tells businesses that AI tools find old unpatched software quickly and exploit accounts with excess permissions, and advises closing unnecessary access and keeping software up to date. | `[unverified]` | Government. Own page. | [NCSC NZ, "Businesses and organisations need to plan now for AI disruption"](https://www.ncsc.govt.nz/protect-your-organisation/businesses-need-to-plan-now-for-ai-disruption/), 2026 | Advice, not incident data. |
| C2 | NCSC NZ and UK NCSC both say AI shortens the time between a flaw being found and being exploited. UK NCSC told "all organisations, irrespective of size" to prepare for a wave of patches. | `[unverified]` | Government. Own pages. | [NCSC NZ frontier AI guidance](https://www.ncsc.govt.nz/protect-your-organisation/frontier-ai-managing-the-increasing-risks-from-vulnerabilities/), 2026. [UK NCSC, "Why cyber defenders need to be ready for frontier AI"](https://www.ncsc.gov.uk/blogs/why-cyber-defenders-need-to-be-ready-for-frontier-ai), 2026. Patch-wave piece seen as [PDF](https://www.ncsc.gov.uk/sites/default/files/2026-10/Preparing-for-a-%E2%80%98vulnerability-patch-wave%E2%80%99.pdf) | Forward-looking. The NZ guidance is written for network defenders, not owners. |
| C3 | ASD's July 2026 guidance for small businesses on AI-enabled attacks is a single list: turn off websites you no longer need, turn on automatic security updates, name a person or provider responsible for each site you keep, and ask which AI tools staff use and what data goes into them. | `[unverified]` | Government. Existence from own page. Content secondary. | [ASD PDF](https://www.cyber.gov.au/sites/default/files/2026-07/Defending%20against%20AI-enabled%20cyber%20attacks%20-%20Guidance%20for%20small%20businesses.pdf), 6 July 2026. Content via commentary such as [this summary](https://www.computer-services.com.au/insights/ai-enabled-cyber-attacks-asd-advisory) | Content should be checked against the PDF before use. |
| C4 | NCSC NZ's Cyber Threat Report 2026 handled 369 incidents of potential national significance in 2025/26, 162 linked to criminal or financially motivated actors (up 18%), and judges that frontier AI will speed up the threat environment. | `[unverified]` | Government. Report exists on own page. Figures secondary. | [NCSC NZ Cyber Threat Report 2026](https://www.ncsc.govt.nz/assets/insights/Documents/NCSC-CyberReport_2026-RGB-18092026.pdf), September 2026 | Nationally significant incidents are not small-business incidents. Includes a forecast. |
| C5 | In the 2026 NCSC NZ survey, AI-enabled threats ranked fourth among the cyber threats small to medium businesses had front of mind. | `[unverified]` | Government survey. Own page. | [NCSC NZ news release](https://www.ncsc.govt.nz/news/sme-cyber-vulnerability-jumps-as-attacks-hit-medium-sized-businesses-hardest/), 2026 | Concern, not prevalence. |

### D. Staff use of AI tools and agents

| # | Claim | Tag | Source type, how read | Source and date | Caveat |
|---|---|---|---|---|---|
| D1 | A joint guide for small businesses (NCSC NZ, ASD and the Council of Small Business Organisations Australia) names three risks from AI tools: data leaks and privacy breaches, unreliable or manipulated outputs, and supply chain weaknesses. It warns that some providers train on what customers submit and says to check settings, terms and privacy policies. | `[unverified]` | Government. Own page. | [NCSC NZ, AI guide for small businesses](https://www.ncsc.govt.nz/protect-your-organisation/ai-guide-for-small-businesses/), 14 January 2026 (ASD version dated December 2025) | Checklist wording not seen. |
| D2 | Own Your Online has a business guide on data security when using AI, with a checklist, and says to review how the AI supplier handles access, use and privacy. | `[unverified]` | Government. Own page. | [Own Your Online guide](https://www.ownyouronline.govt.nz/business/get-protected/guides/how-to-manage-data-security-when-using-ai/), 2026 | Detail not seen. |
| D3 | Joint agency guidance on agentic AI advises against giving agents broad or unrestricted access, especially to sensitive data or critical systems, and treats instructions hidden in content (prompt injection) as a persistent problem. | `[unverified]` | Government. PDF on own page. Detail partly secondary. | [ASD and partners, "Careful adoption of agentic AI services"](https://www.cyber.gov.au/sites/default/files/2026-05/careful_adoption_of_agentic_ai_services.pdf), May 2026 | Written for larger deployments. "Least privilege and human approval" wording came from a secondary summary. |

### E. IT providers

| # | Claim | Tag | Source type, how read | Source and date | Caveat |
|---|---|---|---|---|---|
| E1 | The five-country advisory on managed service providers says contracts should state clearly which party owns each security responsibility. | `[unverified]` | Government. Own page. | [AA22-131A, "Protecting Against Cyber Threats to Managed Service Providers and their Customers"](https://cisa.gov/ncas/alerts/aa22-131a), 11 May 2022. [NCSC NZ notice](https://ncsc.govt.nz/news/joint-cyber-security-advisory-protecting-against-cyber-threats-to-managed-service-providers-msps-and-their-customers) | 2022. Full recommendation list not seen. |
| E2 | UK NCSC's guide for small and medium organisations on choosing a provider says contracts should set out responsibilities, response times and liability, including for third parties the provider uses. It asks for least privilege on provider access, two-step verification on the provider's access to your systems, and suggests checking recognised certifications. | `[unverified]` | Government. Own page for parts. Some detail secondary. | [UK NCSC, "Choosing a managed service provider (MSP)"](https://www.ncsc.gov.uk/guidance/choosing-a-managed-service-provider-msp), November 2025 (a PDF sits under a June 2026 path) | What changed between versions not seen. Any notification deadline in the guide not confirmed. |
| E3 | ASD publishes "Questions to ask managed service providers", covering whether the provider monitors and assesses its own systems and is prepared for incidents. Canada publishes similar guidance for consumers of managed services. | `[unverified]` | Government. Own pages. | [ASD](https://www.cyber.gov.au/publication/questions-to-ask-managed-service-providers), October 2021. [Canadian Centre for Cyber Security ITSM.50.030](https://www.cyber.gc.ca/en/guidance/cyber-security-considerations-consumers-managed-services-itsm50030) | Old. No NZ equivalent for small organisations was found. |
| E4 | Providers are attacked to reach their customers. April 2026: flaws in a remote support tool were exploited, and one incident at a provider led to 78 businesses being isolated, with exploitation seen at four downstream customers. | `[unverified]` | Incident reported by a responder (vendor). Own page. | [Huntress, "Uptick in Bomgar RMM exploitation"](https://www.huntress.com/blog/uptick-bomgar-exploitation), April 2026 | One responder's view. The responder sells detection. |
| E5 | November 2026: a remote access vendor was investigating a campaign in which compromised provider environments were used to push rogue remote access software onto customer devices. | `[unverified]` | Incident, press report. Own page. | [BleepingComputer](https://bleepingcomputer.com/news/security/active-screenconnect-attacks-breach-msps-impact-dozens-of-organizations), November 2026 | Ongoing at time of report. Customer counts not confirmed. |
| E6 | Attackers used a provider's remote management tool to deploy ransomware across several of its customers. | `[unverified]` | Incident reported by a responder (vendor). Own page. | [Sophos](https://www.sophos.com/en-us/blog/dragonforce-actors-target-simplehelp-vulnerabilities-to-attack-msp-customers) | Original publication date not confirmed. |

### F. Payments and reporting

| # | Claim | Tag | Source type, how read | Source and date | Caveat |
|---|---|---|---|---|---|
| F1 | Own Your Online: treat any request to change payment details as suspicious, verify through publicly available contact details and not by replying, contact your bank at once if you've paid, and report to NCSC. | `[unverified]` | Government. Own page. | [Own Your Online, invoice scams guide](https://www.ownyouronline.govt.nz/personal/get-protected/guides/protect-yourself-from-invoice-scams/) | Found under the personal section. A business-specific version wasn't found. |
| F2 | NZ banks check that an account name matches the account number on domestic payments (Confirmation of Payee). Some business banking platforms aren't covered. | `[unverified]` | Vendor (banks). Own pages. | [Westpac NZ](https://westpac.co.nz/personal/ways-to-bank/westpac-one-online-banking/confirmation-of-payee-checks-your-digital-banking-payments), [Kiwibank](https://kiwibank.co.nz/personal-banking/accounts/payments/confirmation-of-payee) | Coverage differs by bank and platform. It doesn't stop a payment to a correctly named account run by a fraudster. |
| F3 | NZ reporting: incidents go to NCSC at ncsc.govt.nz/report. The phone number for incident help is 0800 114 115. Privacy breaches likely to cause serious harm go to the Privacy Commissioner through the NotifyUs tool. | `[unverified]` | Government. Own pages. | [NCSC NZ](https://www.ncsc.govt.nz/news/reporting-cyber-incidents-now-easier-with-the-completed-integration-of-cert-nz-and-the-ncsc/), [NCSC report page](https://www.ncsc.govt.nz/report/), [Office of the Privacy Commissioner](https://www.privacy.org.nz/responsibilities/privacy-breaches/report-a-breach/) | A "72 hours" expectation appears only in secondary sources. The Commissioner's own page says as soon as practicable. NCSC has warned that scammers spoof its phone numbers. |
| F4 | Australian reporting: ReportCyber at cyber.gov.au/report, and the Australian Cyber Security Hotline on 1300 CYBER1 (1300 292 371). | `[unverified]` | Government. Own pages. | [ASD Annual Cyber Threat Report 2025-26](https://www.cyber.gov.au/publication/annual-cyber-threat-report-2025-26/year-in-review), October 2026 | Australian privacy breach notification rules were not found in this sweep. |

## Counter-evidence and open questions

**Two-step sign-in is not the end of the matter.**
- Live-phishing kits sit between the person and the real sign-in page and steal the session after the second step is done. Reported at scale, sold cheaply, and disrupted but not ended by a March 2026 police operation. `[unverified]` (vendor; [Okta](https://www.okta.com/blog/threat-intelligence/tycoon_2fa_phishing_actors_scatter/), 2026; [SC World explainer](https://www.scworld.com/tech-explainer/adversary-in-the-middle-aitm-phishing-how-the-attack-works-and-how-to-stop-it)).
- Passkeys and hardware keys resist that attack, but not tricks that get a person to approve access for a malicious app or device. `[unverified]` (vendor, same sources).
- The B2 study predates these kits being common. Its 99% figure probably overstates today's benefit of code-based second steps.
- A9 shows 39% of payment-fraud events had no email compromise at all. No sign-in control addresses those.

**Checklists and outcomes.**
- The 92% Cyber Essentials figure (B4) is correlational, from unpublished insurer data, on a self-selected group. No controlled study was found.
- A rigorous study showing that checklists or certifications *fail* to reduce incidents in small firms was searched for and **not found**. What exists is commentary and anecdote, for example a 2017 [ISACA Journal](https://www.isaca.org/resources/isaca-journal/issues/2017/volume-5/compliant-yet-breached-compliance-vs-security) article on certified large firms that were breached. `[unverified]`
- Secondary coverage of the 2026 NZ survey describes a gap between rising awareness and changed behaviour. `[unverified]` If true, publishing another list is not enough.
- ASD's own move away from a single maturity rating (B8, secondary) suggests the agency saw limits in the ladder model.

**Costs small firms can't bear.**
- Insurer expectations reported in B7 include detection software on every device and immutable backups. For a 10-person firm that is real recurring cost, and the evidence that insurers require it comes only from firms that sell it.
- Certification fees are small (B6), but vendors themselves say the fee is rarely the main cost. No figure for the full cost to a micro business was found.

**Weak denominators.**
- A4, A5 and A6 count reports, and most incidents aren't reported (A7). Average cost per report describes the unlucky reporters, not the typical small business.
- NZ quarterly losses swing by half or more on a few dozen cases.

**The provider cuts both ways.**
- Buying from a provider is how a small organisation gets patching, backups and monitoring at all. It also puts many customers behind one set of keys (E4 to E6). No data was found on whether small firms with a provider have better or worse outcomes than those without.

**Not found.**
- NZ figures for two-step sign-in uptake among small businesses, or for time and cost barriers.
- An NZ per-incident cost for small businesses from NCSC. A NZ$5,000 average seen in a news report came from a bank's scam survey and wasn't traced.
- NZ or Australian insurer claims data broken down by cause.
- The official ordered list of all ten NCSC NZ Critical Controls.
- A government source, as opposed to vendors, on live-phishing bypass aimed at small organisations.
- Detail of the Cyber Wardens programme beyond its existence.
- Australian privacy breach notification rules for small businesses.

## What this means for the manual

Proposals only. Nothing here changes a rule.

**Theses.** T1 gains supporting statements from three agencies (C1, C2, C4) that AI shortens the time to exploit. All are statements, not measured outcomes, and all are unverified here. No change in confidence is proposed. T7: the provider incidents in E4 to E6 are a concrete mechanism for correlated harm to small organisations. Worth adding to T7's notes once verified.

**The existing "If you only do three things" row for small organisations holds up.** Automatic updates, strong sign-in and a tested offline backup match B1. One addition is supported by A4, A9 and F1: a payment-checking habit. It fits the rule 11 being drafted more than any current rule.

**Tier B says "every organisation". For a 20-person organisation that's not true as written.** Frank view by control:

| Control | Realistic at 20 people? | Why, and the small-organisation equivalent |
|---|---|---|
| AS-01 | No | Nobody generates an inventory from system sources every 24 hours or keeps owners on call. Equivalent: a one-page list of accounts, devices, people and suppliers, reviewed quarterly. |
| AS-03 | No | Daily outside-in discovery needs tooling and someone to read it. Equivalent: ask the IT provider to check what is visible from the internet, at least yearly and after any change. |
| AS-04 | Bought | Achievable only through the provider. Becomes a question: "Is anything of ours manageable from the open internet?" |
| AS-05 | Partly | "Quarantine" and "trending down" assume a fleet. Equivalent: replace or unplug anything that no longer gets updates. |
| ID-01 | Partly | Passkeys on email, accounting and banking are realistic. "Zero exemptions" and "SMS disabled" aren't: many small-business apps and some banks only offer codes by text. Equivalent: passkey where offered, authenticator app otherwise, text codes as a last resort. |
| ID-02 | Partly | There is no help desk. The equivalent sits with the provider: how do they prove it's really you asking for a reset? |
| ID-05 | Bought | The identity system is a cloud service patched by its supplier. "Dedicated monitoring" isn't realistic. Separate admin accounts are. |
| CR-04 | Not applicable | No source code or build pipeline. Equivalent: no passwords in documents, emails, chat or AI prompts. Use a password manager. |
| CR-07 | No | Vaulting, brokering and automatic rotation are enterprise tooling. Equivalent: a password manager and a short list of any shared or unchangeable passwords, with a plan to remove them. |
| CT-08 | Partly | No architecture to review. Equivalent: a separate admin account that isn't used for email or browsing. |
| VR-02 | No | A small organisation can't measure time-to-mitigate or meet 24 hours by effort. It can only meet it by automatic updates, or by not having internet-facing equipment. The number belongs in the provider's contract. |
| VR-04 | Partly | "Named on-call authority" is the owner. Equivalent: know how to turn each thing off, and say in advance that the provider may do so without asking. |
| VR-10 | Partly | Routers and similar are exactly where small organisations get caught, so scope is right. Metrics aren't realistic. Equivalent: automatic updates on, replace at end of support. |
| CY-02 | Not applicable | Nothing is built. Bought through products. |
| EC-07 | No, as written | The supplier with access is the IT provider, and a small customer can't make the provider use the customer's identity system. The control inverts into questions about how the provider protects and limits its own access. |
| RS-01 | Yes, simplified | One page: what must keep working, and for how long you can cope without it. |
| RS-02 | Yes | A cloud backup that the everyday login can't delete, or a drive kept unplugged. |
| RS-03 | Partly | Restoring a file or a mailbox is realistic. A timed full-service restore including identity isn't. The provider should do one and show the result. |
| RS-04 | Yes | A printed sheet at home. |
| AC-09 | Partly | No privacy function exists. The owner decides, with NZ Privacy Act duties in mind. |

Of twenty tier-B controls, three are realistic as written (RS-01 simplified, RS-02, RS-04), four are bought or not applicable, and the rest need a small-organisation equivalent. Proposal: either relabel tier B as "every organisation with IT staff", or add a "small-organisation equivalent" note per B control. The edition at `manual/editions/small-organisations.md` takes the second route informally.

**Other proposals.**
- Layer 3: add provider-facing controls. The catalogue treats suppliers as something the organisation contains (EC-07, EC-08). For small organisations the supplier holds the admin keys. The questions in the edition could become checks.
- Layer 3: ID-01's check should allow a recorded exception for services that offer nothing better than text codes.
- MAINTAINING.md known gap 5 is addressed by the edition. Gap 4 (mapping to NZ and Australian frameworks) should now include ASD Essentials and the NCSC NZ Minimum Cyber Security Standards.
- Before any of this is relied on: open every "own page" source and re-tag. This brief is a map, not yet evidence.

## Sources

All retrieved as search extracts on 12 December 2026. None opened in full.

| Title | Publisher | Date | URL |
|---|---|---|---|
| More than half of New Zealand businesses experiencing cyber threats | NCSC NZ | 4 Sep 2025 | https://www.ncsc.govt.nz/news/more-than-half-of-new-zealand-businesses-experiencing-cyber-threats/ |
| SME cyber vulnerability jumps as attacks hit medium-sized businesses hardest | NCSC NZ | 2026 | https://www.ncsc.govt.nz/news/sme-cyber-vulnerability-jumps-as-attacks-hit-medium-sized-businesses-hardest/ |
| Growing SMEs are more exposed to cyber-attacks, NCSC research finds | NZBusiness | 2026 | https://nzbusiness.co.nz/business/growing-smes-are-more-exposed-to-cyber-attacks-ncsc-research-finds |
| Quarter One Cyber Security Insights 2026 | NCSC NZ | 2026 | https://www.ncsc.govt.nz/insights-and-research/insights-reports/quarter-one-cyber-security-insights-2/ |
| Quarter Two Cyber Security Insights 2026 | NCSC NZ | 2026 | https://www.ncsc.govt.nz/insights-and-research/insights-reports/quarter-two-cyber-security-insights-2026 |
| Cyber security incidents hit highest level in two years and financial losses surge | NCSC NZ | 2026 | https://www.ncsc.govt.nz/news/cyber-security-incidents-hit-highest-level-in-two-years-and-financial-losses-surge/ |
| NZ Cyber Attacks: Allied Media, RNZ and NCSC Q3 Report | Kinetics (IT provider) | Nov 2026 | https://kinetics.co.nz/nz-cyber-attacks-november-2026/ |
| Cyber Threat Report 2026 | NCSC NZ | Sep 2026 | https://www.ncsc.govt.nz/assets/insights/Documents/NCSC-CyberReport_2026-RGB-18092026.pdf |
| Critical Controls: Summary | NCSC NZ | Current | https://www.ncsc.govt.nz/protect-your-organisation/summary/ |
| Minimum Cyber Security Standards | NCSC NZ | 2025 | https://www.ncsc.govt.nz/protect-your-organisation/minimum-standards/ |
| Businesses and organisations need to plan now for AI disruption | NCSC NZ | 2026 | https://www.ncsc.govt.nz/protect-your-organisation/businesses-need-to-plan-now-for-ai-disruption/ |
| Frontier AI: Managing the increasing risks from vulnerabilities | NCSC NZ | 2026 | https://www.ncsc.govt.nz/protect-your-organisation/frontier-ai-managing-the-increasing-risks-from-vulnerabilities/ |
| Artificial intelligence guide for small businesses | NCSC NZ, ASD, COSBOA | 14 Jan 2026 | https://www.ncsc.govt.nz/protect-your-organisation/ai-guide-for-small-businesses/ |
| How to manage data security when using AI | Own Your Online (NCSC NZ) | 2026 | https://www.ownyouronline.govt.nz/business/get-protected/guides/how-to-manage-data-security-when-using-ai/ |
| Protect yourself from invoice scams | Own Your Online (NCSC NZ) | Not seen | https://www.ownyouronline.govt.nz/personal/get-protected/guides/protect-yourself-from-invoice-scams/ |
| Own Your Online: business | Own Your Online (NCSC NZ) | Current | https://ownyouronline.govt.nz/business |
| Reporting cyber incidents now easier with the completed integration of CERT NZ and the NCSC | NCSC NZ | Not seen | https://www.ncsc.govt.nz/news/reporting-cyber-incidents-now-easier-with-the-completed-integration-of-cert-nz-and-the-ncsc/ |
| Report a cyber security issue | NCSC NZ | Current | https://www.ncsc.govt.nz/report/ |
| Joint advisory on managed service providers (NZ notice) | NCSC NZ | May 2022 | https://ncsc.govt.nz/news/joint-cyber-security-advisory-protecting-against-cyber-threats-to-managed-service-providers-msps-and-their-customers |
| Report a privacy breach (NotifyUs) | Office of the Privacy Commissioner | Current | https://www.privacy.org.nz/responsibilities/privacy-breaches/report-a-breach/ |
| Annual Cyber Threat Report 2025-26 (news, year in review) | ASD | Oct 2026 | https://www.cyber.gov.au/news/asd-releases-seventh-annual-cyber-threat-report-2025-26 and https://www.cyber.gov.au/publication/annual-cyber-threat-report-2025-26/year-in-review |
| Annual Cyber Threat Report 2025-26 (business summary) | business.gov.au | Oct 2026 | https://business.gov.au/news/annual-cyber-threat-report-2025-26 |
| Small business cyber security handbook: fundamental controls | ASD | 7 Oct 2026 | https://www.cyber.gov.au/publication/small-business-cyber-security-handbook/implement-fundamental-cyber-security-controls |
| Defending against AI-enabled cyber attacks: guidance for small businesses | ASD | 6 Jul 2026 | https://www.cyber.gov.au/sites/default/files/2026-07/Defending%20against%20AI-enabled%20cyber%20attacks%20-%20Guidance%20for%20small%20businesses.pdf |
| AI-Enabled Cyber Attacks: ASD's Advice for Business | Computer Services (IT provider) | 2026 | https://www.computer-services.com.au/insights/ai-enabled-cyber-attacks-asd-advisory |
| ASD Essentials: evolving our approach to cyber security resilience | ASD | Oct 2026 | https://www.cyber.gov.au/news/asd-essentials-evolving-our-approach-to-cyber-security-resilience |
| ASD overhauls Essential Eight with new cyber framework | ACS Information Age | 2026 | https://ia.acs.org.au/article/2026/asd-overhauls-essential-eight-with-new-cyber-framework-.html |
| Careful adoption of agentic AI services | ASD and partner agencies | May 2026 | https://www.cyber.gov.au/sites/default/files/2026-05/careful_adoption_of_agentic_ai_services.pdf |
| Questions to ask managed service providers | ASD | Oct 2021 | https://www.cyber.gov.au/publication/questions-to-ask-managed-service-providers |
| Small business (Cyber Wardens listed) | ASD | Current | https://cyber.gov.au/smallbusiness |
| Cybercrime in Australia 2025 | Australian Institute of Criminology | 2026 | https://www.aic.gov.au/publications/sr/sr59 |
| Cyber Essentials | UK NCSC | Current | https://www.ncsc.gov.uk/cyberessentials |
| A decade of Cyber Essentials | UK NCSC | 2024 | https://www.ncsc.gov.uk/blog-post/cyber-essentials-decade |
| Cyber Essentials Scheme Impact Evaluation, final report | Pye Tait for DSIT | Jul 2024 | https://assets.publishing.service.gov.uk/media/671a0410a36621334536b3d7/Cyber_Essentials_Impact_Evaluation.pdf |
| Important update: changes to Cyber Essentials for April 2026 | IASME | 2026 | https://iasme.co.uk/articles/important-update-changes-to-cyber-essentials-for-april-2026/ |
| Choosing a managed service provider (MSP) | UK NCSC | Nov 2025, PDF Jun 2026 | https://www.ncsc.gov.uk/guidance/choosing-a-managed-service-provider-msp |
| Why cyber defenders need to be ready for frontier AI | UK NCSC | 2026 | https://www.ncsc.gov.uk/blogs/why-cyber-defenders-need-to-be-ready-for-frontier-ai |
| Preparing for a "vulnerability patch wave" | UK NCSC | 2026 | https://www.ncsc.gov.uk/sites/default/files/2026-10/Preparing-for-a-%E2%80%98vulnerability-patch-wave%E2%80%99.pdf |
| Cyber Security Breaches Survey 2025/26 (secondary summaries) | Black Swan Cyber; Noble IT | 2026 | https://blackswancyber.co.uk/cyber-security-breaches-survey-2025-2026-small-businesses/ and https://noble-it.co.uk/blog/small-business-cyber-security-breaches-survey-2026 |
| AA22-131A Protecting Against Cyber Threats to Managed Service Providers and their Customers | CISA with UK, Australian, Canadian and NZ agencies | 11 May 2022 | https://cisa.gov/ncas/alerts/aa22-131a |
| Cross-Sector Cybersecurity Performance Goals | CISA | Dec 2025 (v2.0) | https://www.cisa.gov/cpg |
| Secure by Demand guide (release notice) | CISA and FBI | Aug 2024 | https://cisa.gov/news-events/alerts/2024/08/06/cisa-releases-secure-demand-guidance |
| NIST SP 1300, CSF 2.0 Small Business Quick-Start Guide | NIST | Feb 2024 | https://csrc.nist.gov/pubs/sp/1300/final |
| Baseline cyber security controls for small and medium organizations | Canadian Centre for Cyber Security | 2019 to 2020 | https://cyber.gc.ca/en/guidance/baseline-cyber-security-controls-small-and-medium-organizations |
| Cyber security considerations for consumers of managed services (ITSM.50.030) | Canadian Centre for Cyber Security | Not seen | https://www.cyber.gc.ca/en/guidance/cyber-security-considerations-consumers-managed-services-itsm50030 |
| How effective is multifactor authentication at deterring cyberattacks? | Microsoft (Meyer et al.) | May 2023 | https://arxiv.org/abs/2305.00945 |
| Evaluating login challenges as a defense against account takeover | Google Research | 2019 | https://research.google/pubs/evaluating-login-challenges-as-a-defense-against-account-takeover/ |
| 2026 Cyber Claims Report | Coalition (insurer) | 2026 | https://www.coalitioninc.com/blog/cyber-insurance/2026-cyber-claims-report |
| Cyber insurance requirements | Huntress; N-able (vendors) | 2026 | https://www.huntress.com/cybersecurity-insurance-guide/insurance-requirements?setlocale=en and https://www.n-able.com/blog/cyber-insurance-requirements |
| Threat advisory: uptick in Bomgar RMM exploitation | Huntress | Apr 2026 | https://www.huntress.com/blog/uptick-bomgar-exploitation |
| Active ScreenConnect attacks breach MSPs | BleepingComputer | Nov 2026 | https://bleepingcomputer.com/news/security/active-screenconnect-attacks-breach-msps-impact-dozens-of-organizations |
| DragonForce actors target SimpleHelp vulnerabilities to attack MSP customers | Sophos | Not confirmed | https://www.sophos.com/en-us/blog/dragonforce-actors-target-simplehelp-vulnerabilities-to-attack-msp-customers |
| Tycoon 2FA phishing actors disperse, branch into new attacks | Okta | 2026 | https://www.okta.com/blog/threat-intelligence/tycoon_2fa_phishing_actors_scatter/ |
| Adversary-in-the-middle phishing: how the attack works | SC World | Not seen | https://www.scworld.com/tech-explainer/adversary-in-the-middle-aitm-phishing-how-the-attack-works-and-how-to-stop-it |
| Compliant, yet breached | ISACA Journal | 2017 | https://www.isaca.org/resources/isaca-journal/issues/2017/volume-5/compliant-yet-breached-compliance-vs-security |
| Confirmation of Payee | Westpac NZ; Kiwibank | Current | https://westpac.co.nz/personal/ways-to-bank/westpac-one-online-banking/confirmation-of-payee-checks-your-digital-banking-payments and https://kiwibank.co.nz/personal-banking/accounts/payments/confirmation-of-payee |
