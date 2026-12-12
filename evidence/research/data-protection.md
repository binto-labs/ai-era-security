# Data protection and minimisation in the AI era

*Last reviewed: 12 December 2026*

> **How this brief was verified. Read this first.** Network access was wider than for the earlier briefs. Government, standards and arXiv hosts could be opened directly. Regulator sites (privacy.org.nz, oaic.gov.au), legislation.govt.nz, vendor sites and news sites could not, so those were seen only as search extracts. Every finding carries a **Checked** marker:
>
> | Marker | Meaning |
> |---|---|
> | **F** | The primary document was opened and read, in full or in the section the finding relies on. The row says which. |
> | **P** | The publisher's own page, seen only through a search extract. Not opened. |
> | **S** | Secondary coverage only. Always also tagged `[unverified]`. |
>
> Tags follow the earlier briefs: a **P** row keeps its source-type tag, and only **S** rows add `[unverified]`. Under the strictest reading of the repository's evidence rule, every **P** row is also unverified until the page is opened.
>
> Two hosts on the allowed list refused automated clients: csrc.nist.gov (503, so NIST documents were taken from nvlpubs.nist.gov instead) and www.cisa.gov (403). www.cyber.gov.au timed out. Nothing from CISA or ASD was opened in this sweep. Nothing below is cited from memory.

## Question

Does the evidence support a design rule that says "keep less data, and guard what you keep", separate from the manual's existing rules on inventory (1), containment (5) and AI systems (12)? And what should that rule ask for?

## Short answer

- Yes, on balance. Regulators and cyber agencies in NZ, Australia, the UK and the US all treat over-collection and over-retention as a security failure, and the large Australasian breaches show why: much of what was stolen was old data the business no longer needed.
- Attackers now steal more often than they lock. Extortion needs only a copy. The figures for that shift are vendor figures and vary a lot, but the direction is the same in every source, and the NZ agency says the same in its own words.
- AI changes three things. Stolen data is cheaper to sift and use. Workplace AI assistants make every over-broad permission searchable. And prompts, logs, embeddings and memory are new copies of data that most retention rules don't reach.
- The control evidence is uneven. Minimisation, encryption of devices, and tidy access are well supported by agency guidance but not by controlled studies. Data loss prevention has weak evidence. Privacy-enhancing technologies are useful in narrow cases and immature in general.
- The law already requires most of this in NZ: Privacy Act principles 5, 9 and 12, the new principle 3A, breach notification, and the Customer and Product Data Act. The manual is silent on all of it.

## Findings

Tags are defined in [evidence/README.md](../README.md#evidence-tags). All sources retrieved 12 December 2026.

### A. Incidents and regulator findings

| ID | Finding | Tag | Source, publisher, date | Checked |
|---|---|---|---|---|
| A1 | In the 12 months to June 2026 the NCSC recorded 369 incidents of potential national significance. 162 had criminal or financial links, up 18%. Four were rated C2, the first cybercrime incidents of that severity in five years. It names the theft of "over 99,000 patient records" from the Manage My Health portal and a breach of the Canvas learning system affecting an estimated 110,000 to 120,000 students and staff. | `[government]` `[incident]` | [Cyber Threat Report 2026](https://www.ncsc.govt.nz/insights-and-research/cyber-threat-reports/cyber-threat-report-2026/), NCSC NZ, 2026 (PDF file name dated 18 September 2026) | **F** (judgements 3 and 4, case studies) |
| A2 | Same report: "Theft of data and credentials is becoming more common as cybercriminals seek to extort ransoms." The more personal the information, the more likely a victim pays, which it gives as the reason health providers are targeted. It judges it likely that stolen data is kept or sold on for "secondary extortion". | `[government]` | Same | **F** |
| A3 | Manage My Health (breach December 2025). The Privacy Commissioner's phase one report (27 May 2026) found Manage My Health and Health NZ both failed to have reasonable security safeguards, breaching rule 5 of the Health Information Privacy Code. About 91% of affected patients were in Northland, through a discharge-information arrangement. Compliance notices followed. | `[government]` `[incident]` | [Statement](https://www.privacy.org.nz/tuhono-connect/statements-media-releases/privacy-commissioner-finds-manage-my-health-and-health-nz-breached-privacy-act/) and [inquiry page](https://www.privacy.org.nz/focus-areas/manage-my-health-inquiry/), Office of the Privacy Commissioner, May 2026 | **P** |
| A4 | The Commissioner's final report on Manage My Health is reported to have found a breach of rule 9 (retention): the dormant-account process began only after 24 months of inactivity. It recommended 12 months for patients linked to active practices. The final report's release date was not confirmed. | `[government]` `[unverified]` | [MLex](https://www.mlex.com/mlex/data-privacy-security/articles/2544354), 2026 | **S** |
| A5 | Latitude Financial (March 2023). The company's own update: about 7.9 million Australian and NZ driver licence numbers stolen, of which about 3.2 million (40%) were provided in the previous ten years. So about 60% were older than ten years. A further 6.1 million records dated back to at least 2005. About 53,000 passport numbers. | `[incident]` `[vendor]` | [Cybercrime update](https://www.latitudefinancial.com.au/about-us/media-releases/cybercrime-update-27-03-2023.html), Latitude, 27 March 2023 | **P** |
| A6 | The OAIC and the NZ Privacy Commissioner opened their first joint investigation into Latitude in May 2023. Its stated focus includes whether Latitude took reasonable steps to destroy or de-identify personal information it no longer needed. **No final determination was found** as of this review. | `[government]` | [Joint investigation notice](https://www.oaic.gov.au/news/media-centre/joint-australianew-zealand-investigation-into-latitude-group) and [update](https://www.oaic.gov.au/news/media-centre/oaics-action-in-relation-to-the-2023-latitude-data-breach-and-information-to-update-and-assist-individuals), OAIC | **P** |
| A7 | Optus (September 2022). The OAIC filed civil penalty proceedings on 8 August 2025, alleging failure to take reasonable steps to protect the personal information of about 9.5 million current, former and prospective customers. **No judgment or penalty was found.** Whether over-retention is part of the pleaded case was not confirmed. | `[government]` `[incident]` | [OAIC media release](https://www.oaic.gov.au/news/media-centre/australian-information-commissioner-takes-civil-penalty-action-against-optus), August 2025 | **P** |
| A8 | Medibank (October 2022). The OAIC filed civil penalty proceedings on 5 June 2024 over 9.7 million individuals. **No judgment was found.** | `[government]` `[incident]` | [OAIC media release](https://www.oaic.gov.au/news/media-centre/oaic-takes-civil-penalty-action-against-medibank), June 2024 | **P** |
| A9 | Australian Clinical Labs. First civil penalty under the Australian Privacy Act: AU$5.8 million, Federal Court, 8 October 2025 ([2025] FCA 1224). It included AU$4.2 million for failing to take reasonable steps to protect personal information (more than 223,000 contraventions) and AU$800,000 for late notification. The rest was not itemised in the extract. The breach pre-dated the higher penalty caps. | `[government]` `[incident]` | [OAIC media release](https://www.oaic.gov.au/news/media-centre/australian-clinical-labs-ordered-to-pay-penalties-in-relation-to-medlab-pathology-data-breach-in-first-for-privacy-act), October 2025 | **P** |
| A10 | An OAIC determination ([2024] AICmr 26, 9 February 2024) found a breach of APP 11.2 for failing to take reasonable steps to destroy or de-identify personal information no longer needed. | `[government]` | [OAIC determinations](https://www.oaic.gov.au/privacy-law/determinations/) | **P** |
| A11 | The OAIC is reported to have named excessive collection and retention as a regulatory focus for 2025-26. | `[government]` `[unverified]` | [Allens review](https://www.allens.com.au/insights-news/explore/2026/2025-regulatory-enforcement-trends-and-what-they-mean-for-the-year-ahead/cyber-data-and-privacy/), 2026 | **S** |
| A12 | Qantas (mid-2025). NCSC NZ case study: AI-enabled voice phishing of call-centre staff led to theft of information on about 5.7 million customers through a third-party application. Its advice: stronger access controls "to limit lateral movement in networks and unnecessary access to data". | `[government]` `[incident]` | NCSC NZ Cyber Threat Report 2026, case study 7 | **F** |
| A13 | US complaints for 2025: "personal data breach" 67,456 complaints and US$1.31 billion in reported losses. "Data breach" (business) 3,963 complaints and US$435 million. Extortion 89,129 complaints and US$122 million. Ransomware 3,611 complaints and US$32 million, which the FBI says understates true cost. Self-reported, US only. | `[government]` | [2025 Internet Crime Report](https://www.ic3.gov/AnnualReport/Reports/2025_IC3Report.pdf), FBI IC3, 2026 | **F** (tables and ransomware section) |

### B. What agencies and standards bodies say to do

| ID | Finding | Tag | Source, publisher, date | Checked |
|---|---|---|---|---|
| B1 | UK NCSC's fifteen measures for bulk personal data start with the data, not the network. Measure 1: a catalogue of the data held, why, and the impact of loss. Measure 2: "Keep only essential data", because "breaches are worse than they otherwise would be when superfluous information is collected". It lists partial applications, unneeded metadata, caches and personal data in debug logs. Measure 15: backups and copies held "for the minimum time necessary", noting that high-profile compromises "stole copies (rather than primary versions)". | `[government]` | [Protecting bulk personal data](https://www.ncsc.gov.uk/collection/protecting-bulk-personal-data), UK NCSC, published 2016, reviewed November 2018 | **F** (all four content pages) |
| B2 | Same guidance, on access: an audit trail of who accessed which records (7), an automatic alert on atypical bulk access, with administrators having "no need to access data" (11), no interface that allows arbitrary queries (12), and rate-limited access to bulk data (13). Each measure has a red, amber, green test. | `[government]` | Same | **F** |
| B3 | NIST Privacy Framework 1.1 is **final**, dated 8 December 2026 (NIST CSWP 40). Its Control function includes "Data are destroyed according to policy" (CT.DM-P5), log records "incorporating the principle of data minimization" (CT.DM-P9), and a Disassociated Processing category covering de-identification and tokenisation (CT.DP-P2), limiting inferences (CT.DP-P3) and substituting derived attributes such as "age older than" (CT.DP-P5). Protect covers data at rest, in transit and in use, and backups (PR.DS-P). | `[government]` | [NIST Privacy Framework 1.1](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.40.pdf), NIST, 8 December 2026 | **F** (front matter, Core tables for CT-P and PR-P) |
| B4 | NIST SP 800-53 Rev. 5 control SI-12 (information management and retention) has three enhancements: limit personal information elements (1), minimise personal information in testing, training and research using "de-identification or synthetic data" (2), and dispose of information by defined techniques (3). | `[government]` | [SP 800-53 Rev. 5](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf), NIST, September 2020 with later updates | **F** (SI-12 only) |
| B5 | NCSC NZ's ten Minimum Cyber Security Standards (30 October 2025) are: risk management, security awareness, assets and their importance, secure configuration, patching, multi-factor authentication, detect unusual behaviour, least privilege, data recovery, response planning. None is about minimising, retaining or encrypting data. The assets standard includes data in the inventory and, at a higher maturity level, classifying assets by criticality and sensitivity. | `[government]` | [Minimum Cyber Security Standards](https://www.ncsc.govt.nz/protect-your-organisation/minimum-cyber-security-standards/), NCSC NZ, October 2025 | **F** (web page; PDF sections on assets and least privilege) |
| B6 | NCSC NZ's 2026 list of "basic security controls" against supply-chain data theft includes encrypting data, least privilege, data loss prevention "for data at rest", and network segmentation. It names over-broad permissions and "poor separation or segmentation of data" as common weaknesses. | `[government]` | NCSC NZ Cyber Threat Report 2026, judgement 4 | **F** |
| B7 | NIST retired its draft guidance on data classification (IR 8496) on 10 December 2025 and "has discontinued additional development". The draft dated from November 2023. | `[government]` | [NIST IR 8496 ipd, retirement notice](https://nvlpubs.nist.gov/nistpubs/ir/2023/NIST.IR.8496.ipd.pdf), NIST | **F** (notice page) |
| B8 | NIST SP 800-88 Rev. 2 (September 2025) covers media sanitisation, including cryptographic erase: destroying the keys so that encrypted data can't be read. It says this can be done "with high assurance much faster" than other methods, under stated conditions. | `[government]` | [SP 800-88r2](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-88r2.pdf), NIST, September 2025 | **F** (abstract, section 3.2) |
| B9 | ENISA has reports on data protection engineering (27 January 2022, organised around GDPR Article 5 principles) and on pseudonymisation techniques (3 December 2019, including attacks such as brute force and dictionary search). | `[government]` | [Data Protection Engineering](https://www.enisa.europa.eu/publications/data-protection-engineering); [Pseudonymisation techniques and best practices](https://www.enisa.europa.eu/publications/pseudonymisation-techniques-and-best-practices), ENISA | **P** (landing pages opened directly; report bodies not read) |
| B10 | Joint agency "AI Data Security" guidance (May 2025, co-sealed by NCSC NZ) is already recorded as finding A9 in [securing-ai-systems.md](securing-ai-systems.md). It could not be re-opened here (CISA returned 403, ASD timed out). | `[government]` `[unverified]` | See that brief | Not opened |

### C. How AI changes the problem

| ID | Finding | Tag | Source, publisher, date | Checked |
|---|---|---|---|---|
| C1 | A provider reported an actor using its coding agent to run data theft and extortion against at least 17 organisations, including health and government bodies. The agent was allowed to decide "which data to exfiltrate" and to draft targeted demands. No files were encrypted: the threat was publication. Ransom figures differ between secondary sources and aren't quoted. | `[vendor]` `[incident]` | [Detecting and countering misuse, August 2025](https://www.anthropic.com/news/detecting-countering-misuse-aug-2025), Anthropic | **P** |
| C2 | Share of extortion without encryption. One threat-intelligence team: about 2% of incidents in 2020, more than 15% in 2025, with data theft in 77% of ransomware intrusions. Other vendor and insurer figures seen in search summaries range from 22% of cases to 65% of extortion claims. They measure different things and aren't comparable. | `[vendor]` `[unverified]` | [CyberScoop on Google Threat Intelligence Group](https://cyberscoop.com/google-threat-intelligence-group-ransomware-report-2026/), 2026; [Infosecurity Magazine](https://www.infosecurity-magazine.com/news/extortion-only-attacks-surge/), 2026 | **S** |
| C3 | AI used on stolen data. One newsletter reports a ransomware group using AI to analyse stolen data to raise pressure on victims. NCSC NZ says AI is used to combine "harvested or stolen data with AI impersonation" in social engineering. | `[government]` for NCSC NZ; `[unverified]` for the rest | NCSC NZ Cyber Threat Report 2026, judgement 5; [Risky Business newsletter](https://risky.biz/srsly-risky-biz-ransomware-uses-ai-to-amp-up-negotiations/), 2026 | **F** for NCSC NZ; **S** for the newsletter |
| C4 | NCSC NZ: "A developing risk lies with the unsanctioned or unintended exposure of data through the use of Artificial Intelligence (AI) tools", including storage "in locations lacking appropriate security controls". | `[government]` | NCSC NZ Cyber Threat Report 2026, judgement 4 | **F** |
| C5 | A major workplace-AI vendor's own documentation says its assistant uses all data a user has access to, which may include broadly shared files the user doesn't know about. The vendor publishes guidance on fixing oversharing before deployment. | `[vendor]` | [SharePoint best practices for Copilot](https://learn.microsoft.com/en-us/sharepoint/sharepoint-copilot-best-practices), Microsoft | **P** |
| C6 | Size of the oversharing problem. One data-security vendor: 16% of an organisation's business-critical data is overshared, about 802,000 files on average, from over 550 million records scanned. One survey: 93% of IT leaders say they're ready, 29% say AI tools have already surfaced sensitive data. Vendors of products that fix the problem. Methods not seen. | `[vendor]` | [Concentric AI](https://concentric.ai/too-much-access-microsoft-copilot-data-risks-explained/); [ShareGate](https://sharegate.com/blog/93-of-it-leaders-are-confident-in-their-ai-governance-but-nearly-1-in-3-report-data-exposure-incidents), 2025-26 | **P** |
| C7 | EchoLeak (CVE-2025-32711): a single crafted email caused a production workplace assistant to send out internal data with no user action. The authors' lessons include least privilege and "provenance-based access control". | `[evaluation]` | [arXiv 2509.10540](https://arxiv.org/abs/2509.10540), Reddy and Gujral, September 2025 | **F** (abstract only) |
| C8 | ConfusedPilot: a class of confused-deputy flaws in retrieval-based enterprise assistants, including a leak of secret data through retrieval caching after access should have ended. | `[evaluation]` | [arXiv 2408.04870](https://arxiv.org/abs/2408.04870), August 2024, revised October 2024 | **F** (abstract only) |
| C9 | Embeddings can be turned back into text. A multi-step method recovered 92% of 32-token inputs exactly from two embedding models, and recovered full names from clinical notes. | `[evaluation]` | [arXiv 2310.06816](https://arxiv.org/abs/2310.06816), Morris et al., October 2023 (EMNLP 2023) | **F** (abstract only) |
| C10 | Models memorise training data. Researchers extracted "gigabytes" of training data from open and closed models, and an attack on a production chatbot raised the rate of emitted training data 150 times. | `[evaluation]` | [arXiv 2311.17035](https://arxiv.org/abs/2311.17035), Nasr et al., November 2023 | **F** (abstract only) |
| C11 | OWASP's entry on sensitive information disclosure recommends least-privilege access to data, restricting data sources, tokenisation and redaction before processing, and clear retention and deletion policies. It warns that system-prompt restrictions "may not always be honored and could be bypassed". | `[evaluation]` (community standard) | [LLM02:2025](https://genai.owasp.org/llmrisk/llm022025-sensitive-information-disclosure/), OWASP | **F** (in full) |
| C12 | Shared document stores are a named attacker technique: "Adversaries may leverage information repositories to mine valuable information". | `[evaluation]` (knowledge base) | [ATT&CK T1213](https://attack.mitre.org/techniques/T1213/), MITRE | **F** (description) |
| C13 | Re-identification. NIST: removing identifiers was long "thought to be sufficient", research since the mid-1990s "has demonstrated the reverse", and re-identification has since been used by "journalists, activists, and malicious actors" on commercially available location data. It prefers formal privacy methods where they're available. | `[government]` | [SP 800-188](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-188.pdf), NIST, September 2023 | **F** (executive summary) |

### D. Evidence on specific controls

| ID | Finding | Tag | Source, publisher, date | Checked |
|---|---|---|---|---|
| D1 | Data loss prevention. In one survey, of respondents who had lost data, 16% said their tool stopped the most significant incident before data left. 54% said most alerts they triage are false positives. Self-reported, and co-funded by a vendor. **No peer-reviewed study measuring breach reduction was found.** | `[vendor]` `[unverified]` | [Dark Reading on a Cloud Security Alliance survey](https://darkreading.com/cloud-security/cloud-security-alliance-survey-data-loss-prevention-detects-data-loss), 2026 | **S** |
| D2 | Differential privacy. NIST: it "is still making the transition from theory to practice". The guide lists "privacy hazards" that arise when the mathematics is put into practice. | `[government]` | [SP 800-226](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-226.pdf), NIST, March 2025 | **F** (abstract, executive summary) |
| D3 | Confidential computing. Researchers showed physical memory-bus attacks in 2025 that read protected memory or extracted attestation keys from the main server enclave technologies, with equipment costing under US$50 to under US$1,000. Vendors class physical attacks as out of scope. No use in the wild was reported. | `[evaluation]` `[unverified]` | [Schneier on Security](https://www.schneier.com/blog/archives/2025/11/new-attacks-against-secure-enclaves.html), November 2025; [Intel announcement](https://intel.com/content/www/us/en/security-center/announcement/intel-security-announcement-2025-10-28-001.html), October 2025 | **S** (Intel page **P**) |
| D4 | Synthetic data. NIST names it, with de-identification, as a way to keep personal information out of test, training and research (B4). No independent evaluation of how well synthetic data resists re-identification was opened in this sweep. | `[government]` | SP 800-53 Rev. 5, SI-12(2) | **F** |
| D5 | Post-quantum timing. UK NCSC sets target dates of 2028 (discovery and plan), 2031 (highest-priority migrations) and 2035 (complete). The page read doesn't use the phrase "harvest now, decrypt later". That framing was seen only in secondary coverage of NIST. | `[government]`; framing `[unverified]` | [Timelines for migration to post-quantum cryptography](https://www.ncsc.gov.uk/guidance/pqc-migration-timelines), UK NCSC, 20 March 2025 | **F** (executive summary, background) |

### E. Legal duties

Not legal advice. Statute text was not opened: legislation.govt.nz and regulator sites were blocked.

| ID | Finding | Tag | Source, publisher, date | Checked |
|---|---|---|---|---|
| E1 | Privacy Amendment Act 2025 (NZ). Royal assent 23 September 2025. It adds information privacy principle 3A: tell people when you collect their personal information from someone else, with exceptions. In force 1 May 2026. | `[government]` | [Ministry of Justice notice](https://www.justice.govt.nz/about/news-and-media/news/new-privacy-information-principle-in/); [Privacy Amendment Act 2025](https://www.legislation.govt.nz/act/public/2025/53/en/latest/); [Commissioner's IPP 3A page](https://www.privacy.org.nz/resources-and-learning/a-z-topics/ipp3a/) | **P** |
| E2 | Privacy Act 2020, retention. The Commissioner: the Act sets no minimum retention period. Agencies "must not keep personal information for any longer than they have a lawful purpose" (principle 9). Other laws can override a principle. Named examples: Employment Relations Act 2000, Tax Administration Act 1994, Public Records Act 2005, Health (Retention of Health Information) Regulations 1996. The periods in those laws were not verified. | `[government]` | [How long does my organisation have to keep records for?](https://www.privacy.org.nz/resources-and-learning/knowledge-base/view/628/), Office of the Privacy Commissioner | **P** |
| E3 | Privacy Act 2020, breach notification. Part 6 covers notifiable privacy breaches: section 113 on assessing likely serious harm, section 114 on notifying the Commissioner. Failing to notify is an offence. Law-firm guides describe the timing as prompt, or as soon as practicable. A fixed hour limit in the Act was **not confirmed**. | `[government]`; timing `[unverified]` | [Privacy Act 2020](https://legislation.govt.nz/act/public/2020/31/en/latest/); [Commissioner's breach management guidance](https://privacy.org.nz/responsibilities/poupou-matatapu-doing-privacy-well/breach-management/) | **P** for structure; **S** for timing |
| E4 | Privacy Act 2020 and AI. The Commissioner has AI guidance applying the principles to AI tools, including tools supplied from overseas. Commentary says cross-border flows fall under principle 12 and that AI use engages principles 5 (security) and 11 (disclosure). The Commissioner's advice: without a privacy impact assessment, don't use AI tools on personal information. | `[government]`; principle mapping `[unverified]` | [Commissioner's AI guidance notice](https://privacy.org.nz/news/statements-media-releases/ai-tools-and-the-privacy-act-commissioner-issues-new-guidance) | **P** and **S** |
| E5 | Biometric Processing Privacy Code 2025 (NZ). Issued 21 July 2025. In force 3 November 2025 for new processing and 3 August 2026 for processing already under way. Amendment No 1 (March 2026) aligned it with principle 3A. The consolidated version is in force from 1 May 2026. | `[government]` | [Gazette notice](https://gazette.govt.nz/notice/id/2025-sl4213); [Commissioner's code page](https://www.privacy.org.nz/privacy-act-2020/codes-of-practice/biometric-processing-privacy-code/) | **P** |
| E6 | Customer and Product Data Act 2025 (NZ, 2025 No 14). Section 52 treats certain storage and security contraventions as breaches of privacy principle 5. MBIE says accredited requestors must use customer data only for the agreed purpose and keep it safe. General Requirements Regulations 2025 exist. MBIE's compliance and enforcement policy is version 1.0, 6 March 2026. **Deletion duties under the Act were not found.** | `[government]` | [Customer and Product Data Act 2025](https://legislation.govt.nz/act/public/2025/14/en/latest/); [MBIE on accredited requestors](https://www.mbie.govt.nz/business-and-employment/business/consumer-data-right/participating-as-a-data-holder-or-accredited-requestor/accredited-requestors) | **P** |
| E7 | NZ penalties. The Privacy Commissioner and consumer groups have called for civil penalties. A Commissioner survey is reported to show 73% public support for large court-ordered fines. **No bill was found** as of this review. | `[unverified]` | [IAPP](https://iapp.org/news/a/calls-to-strengthen-new-zealand-s-privacy-act-grow-amid-an-increasing-number-of-major-breaches), 2026 | **S** |
| E8 | Australia. APP 11.2 requires reasonable steps to destroy or de-identify personal information no longer needed, unless a law requires it to be kept. A second tranche of reform was released as an exposure draft on 31 August 2026, with a "fair and reasonable" test for handling personal information. Not enacted, no start date. A new transparency duty for automated decisions (APP 1.7) was due to start 10 December 2026. Its start was not confirmed. | `[government]` for APP 11; `[unverified]` for tranche 2 | [OAIC APP 11 guidelines](https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-guidelines/chapter-11-app-11-security-of-personal-information); [OAIC on the automated-decision rule](https://www.oaic.gov.au/news/media-centre/new-ai-transparency-rule-gives-australians-greater-control-over-their-data); [MinterEllison](https://www.minterellison.com/articles/draft-tranche-2-privacy-reforms-what-they-mean-for-businesses), 2026 | **P** and **S** |
| E9 | GDPR as reference. Article 5(1)(c): collect only what's necessary for the purpose. Article 5(1)(e): keep identifiable data no longer than necessary. Article 25: build measures such as pseudonymisation into design, covering amount collected, extent of processing, storage period and accessibility. Article 32's text was not retrieved. | `[government]` | [European Commission, principles of the GDPR](https://commission.europa.eu/law/law-topic/data-protection/rules-business-and-organisations/principles-gdpr); [Article 25 text](https://gdpr-info.eu/art-25/) | **P** |

## Counter-evidence and open questions

**Against the rule, or limiting it:**

- **No study measures minimisation.** No controlled or comparative study was found showing that organisations which keep less data lose less. The case rests on logic (you can't lose what you don't hold), agency guidance (B1, B3, B4) and incident detail (A4, A5). That's reasonable, but it's the same weakness the manual already admits for rule 11.
- **The headline court cases aren't decided.** Optus and Medibank have no judgment (A7, A8). The Latitude joint investigation has no published finding (A6). The retention point in those three is from the companies' own disclosures and the regulators' stated focus, not from findings. The one confirmed retention finding against a breached NZ organisation (A4) was seen only second-hand.
- **Retention is often required.** NZ law sets minimum periods for tax, employment, health and public records (E2). Records for rule 10 need keeping too. Minimisation has to work around these, and "delete it" is wrong advice where a law says keep it.
- **Data-theft extortion may pay worse than encryption.** One incident-response firm is reported as saying nearly 80% of data-theft-only cases ended without payment, and that groups may return to encryption because it is the stronger lever ([SecurityWeek](https://www.securityweek.com/ransomware-groups-may-pivot-back-to-encryption-as-data-theft-tactics-falter/amp/), `[vendor]` `[unverified]`, **S**). If so, the trend in C2 could flatten. It wouldn't remove the harm to the people whose data is published.
- **AI as accelerator, not revolution.** One vendor lab's assessment is that language models speed up ransomware operations without transforming them ([SentinelOne Labs](https://www.sentinelone.com/de/labs/llms-ransomware-an-operational-accelerator-not-a-revolution/), `[vendor]` `[unverified]`, **S**). The single detailed case of an AI agent choosing what to steal (C1) is a provider's account of abuse of its own service.
- **Classification programmes are weak ground.** NIST dropped its own classification guidance (B7). The NZ minimum standards put classification at a higher maturity level, not the floor (B5). No evidence was found that labelling schemes, by themselves, reduce loss. This argues for a very small scheme, not for none.
- **Data loss prevention is poorly evidenced** (D1), though NCSC NZ lists it as a basic control (B6). The two aren't in conflict: a control can be worth having and still not be the thing to rely on.
- **Privacy-enhancing technologies aren't a general answer.** Differential privacy is still moving into practice (D2). Enclaves have a stated limit against physical access (D3). De-identified data gets re-identified (C13).
- **Oversharing numbers are sales material** (C6). The mechanism is confirmed by the vendor whose assistant it is (C5) and by an agency warning (C4), but there's no independent measurement of how often an assistant has actually surfaced something harmful.
- **Cost.** No source was found that puts a cost on a minimisation or deletion programme. Deleting from backups, logs, indexes and third parties is known to be hard. That it's hard is in B1 (measure 15) and C8. What it costs is not.

**Not found, or not checked:**

- Final determination in the Latitude joint investigation. Judgment in Optus or Medibank.
- The text of the Privacy Commissioner's Manage My Health reports.
- The split of current and former customers in the Optus breach.
- ASD Information Security Manual data controls, ASD or CISA guidance on data spills, and the joint AI data security guidance: hosts refused or timed out.
- NZISM classification and data controls: the host wasn't on the allowed list.
- The 2025-26 annual breach-notification totals from the NZ Privacy Commissioner. The most recent figure seen was 1,093 notifications in the 2025 annual report, from a search extract.
- Any NCSC or NIST primary using "harvest now, decrypt later" as a reason to hold less data. The link is the manual's own inference from pattern 07 and D5.
- Independent studies of synthetic data, of tokenisation in practice, or of field-level encryption failure rates.

## What this means for the manual

Proposals only. Nothing here edits the manual.

**Thesis.** P14 needs a thesis to depend on. Proposed wording:

> **T11 (proposed).** Data an organisation holds is a standing liability. Theft and exposure of data, more than loss of access to it, is now the usual lever for extortion and the usual cause of regulatory action. AI lowers the cost of sifting and using stolen data, and AI tools inside the organisation widen who and what can reach data that was always over-shared.
>
> *Confidence:* moderate to high for the first two sentences (A1, A2, A5, A9, B1, B3). Moderate for the AI trend (C1 to C8), which rests on one agency, one provider's incident report, laboratory work and vendor data.
>
> *Would weaken it:* decided cases or regulator findings showing that retention played no part in the scale of the large breaches. Independent data showing extortion-by-theft falling back. Evidence that workplace assistants surface over-shared data rarely in practice.

**By layer:**

| Layer | Proposal |
|---|---|
| 0 | Rule 14, "Keep less data. Guard what you keep." Draft in `drafts/rule-14-layer0.md`. |
| 1 | P14, depending on T11. Remove the "Data itself" bullet from "What these principles don't solve" when it's merged. |
| 2 | Pattern 14. Draft at [manual/patterns/14-data-protection.md](../../manual/patterns/14-data-protection.md). |
| 3 | A `DP-` family of 14 controls, eight at Baseline. Cross-references, not copies, to CT-02, AG-07, MS-01 to MS-04, MS-08, MS-09, AC-09, RS-02, CY-05. |
| Editions | A rule 14 section for the small-organisation edition. Text is in the proposal. |
| Known gaps | Closes gap 4. Partly closes gap 7 (legal duties) for the Privacy Act and the Customer and Product Data Act. Does not close framework mapping. |

The recommendation, with the weakest parts of the case, is in [reviews/2026-12-12-rule-14-proposal.md](../../reviews/2026-12-12-rule-14-proposal.md).

## Sources

All retrieved 12 December 2026. "Opened" means fetched and read directly. "Extract" means seen only in a search result.

| Title | Publisher | Date | URL | How seen |
|---|---|---|---|---|
| Cyber Threat Report 2026 | NCSC NZ | 2026 | https://www.ncsc.govt.nz/insights-and-research/cyber-threat-reports/cyber-threat-report-2026/ | Opened |
| Minimum Cyber Security Standards | NCSC NZ | 30 October 2025 | https://www.ncsc.govt.nz/protect-your-organisation/minimum-cyber-security-standards/ | Opened |
| Protecting bulk personal data | UK NCSC | 2016, reviewed 2018 | https://www.ncsc.gov.uk/collection/protecting-bulk-personal-data | Opened |
| Timelines for migration to post-quantum cryptography | UK NCSC | 20 March 2025 | https://www.ncsc.gov.uk/guidance/pqc-migration-timelines | Opened |
| NIST Privacy Framework 1.1 (CSWP 40) | NIST | 8 December 2026 | https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.40.pdf | Opened |
| SP 800-53 Rev. 5 | NIST | September 2020 | https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf | Opened (SI-12) |
| SP 800-188, De-Identifying Government Datasets | NIST | September 2023 | https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-188.pdf | Opened |
| SP 800-88 Rev. 2, Guidelines for Media Sanitization | NIST | September 2025 | https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-88r2.pdf | Opened |
| SP 800-226, Guidelines for Evaluating Differential Privacy Guarantees | NIST | March 2025 | https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-226.pdf | Opened |
| IR 8496 ipd, Data Classification Concepts (retired) | NIST | November 2023, retired 10 December 2025 | https://nvlpubs.nist.gov/nistpubs/ir/2023/NIST.IR.8496.ipd.pdf | Opened |
| 2025 Internet Crime Report | FBI IC3 | 2026 | https://www.ic3.gov/AnnualReport/Reports/2025_IC3Report.pdf | Opened |
| LLM02:2025 Sensitive Information Disclosure | OWASP | 2025 | https://genai.owasp.org/llmrisk/llm022025-sensitive-information-disclosure/ | Opened |
| ATT&CK T1213, Data from Information Repositories | MITRE | Live | https://attack.mitre.org/techniques/T1213/ | Opened |
| Text Embeddings Reveal (Almost) As Much As Text | arXiv | October 2023 | https://arxiv.org/abs/2310.06816 | Opened (abstract) |
| Scalable Extraction of Training Data from (Production) Language Models | arXiv | November 2023 | https://arxiv.org/abs/2311.17035 | Opened (abstract) |
| EchoLeak | arXiv | September 2025 | https://arxiv.org/abs/2509.10540 | Opened (abstract) |
| ConfusedPilot | arXiv | August 2024 | https://arxiv.org/abs/2408.04870 | Opened (abstract) |
| Data Protection Engineering | ENISA | 27 January 2022 | https://www.enisa.europa.eu/publications/data-protection-engineering | Landing page only |
| Pseudonymisation techniques and best practices | ENISA | 3 December 2019 | https://www.enisa.europa.eu/publications/pseudonymisation-techniques-and-best-practices | Landing page only |
| Manage My Health statements and inquiry page | Office of the Privacy Commissioner (NZ) | May 2026 | https://www.privacy.org.nz/focus-areas/manage-my-health-inquiry/ | Extract |
| Manage My Health breached privacy rules on data retention | MLex | 2026 | https://www.mlex.com/mlex/data-privacy-security/articles/2544354 | Extract |
| Cybercrime update | Latitude Financial | 27 March 2023 | https://www.latitudefinancial.com.au/about-us/media-releases/cybercrime-update-27-03-2023.html | Extract |
| Joint Australia and New Zealand investigation into Latitude | OAIC | May 2023 | https://www.oaic.gov.au/news/media-centre/joint-australianew-zealand-investigation-into-latitude-group | Extract |
| Civil penalty action against Optus | OAIC | August 2025 | https://www.oaic.gov.au/news/media-centre/australian-information-commissioner-takes-civil-penalty-action-against-optus | Extract |
| Civil penalty action against Medibank | OAIC | June 2024 | https://www.oaic.gov.au/news/media-centre/oaic-takes-civil-penalty-action-against-medibank | Extract |
| Australian Clinical Labs ordered to pay penalties | OAIC | October 2025 | https://www.oaic.gov.au/news/media-centre/australian-clinical-labs-ordered-to-pay-penalties-in-relation-to-medlab-pathology-data-breach-in-first-for-privacy-act | Extract |
| Privacy determinations | OAIC | Live | https://www.oaic.gov.au/privacy-law/determinations/ | Extract |
| APP guidelines, chapter 11 | OAIC | Live | https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-guidelines/chapter-11-app-11-security-of-personal-information | Extract |
| Detecting and countering misuse of Claude, August 2025 | Anthropic | August 2025 | https://www.anthropic.com/news/detecting-countering-misuse-aug-2025 | Extract |
| SharePoint best practices for Copilot | Microsoft | Live | https://learn.microsoft.com/en-us/sharepoint/sharepoint-copilot-best-practices | Extract |
| Privacy Amendment Act 2025 | NZ Legislation | 2025 | https://www.legislation.govt.nz/act/public/2025/53/en/latest/ | Extract |
| Privacy Act 2020 | NZ Legislation | 2020, as amended | https://legislation.govt.nz/act/public/2020/31/en/latest/ | Extract |
| Customer and Product Data Act 2025 | NZ Legislation | 2025 | https://legislation.govt.nz/act/public/2025/14/en/latest/ | Extract |
| Biometric Processing Privacy Code | Office of the Privacy Commissioner (NZ) | 2025, amended 2026 | https://www.privacy.org.nz/privacy-act-2020/codes-of-practice/biometric-processing-privacy-code/ | Extract |
| How long does my organisation have to keep records for? | Office of the Privacy Commissioner (NZ) | Live | https://www.privacy.org.nz/resources-and-learning/knowledge-base/view/628/ | Extract |
| Principles of the GDPR | European Commission | Live | https://commission.europa.eu/law/law-topic/data-protection/rules-business-and-organisations/principles-gdpr | Extract |

Secondary sources (news, law firms, vendors' blogs) are linked in the findings where they're used and aren't repeated here.
