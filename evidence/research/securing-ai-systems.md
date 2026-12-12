# Securing the AI systems you build, host or depend on

*Last reviewed: 12 December 2026*

> **How this brief was verified. Read this first.** Page fetching was blocked in the session that wrote this brief. Every source below was found by web search and read only as the search extract of the linked page, not in full. Tags show the type of source. Where the linked page is the publisher's own, the tag is the source type (`[government]`, `[evaluation]`, `[vendor]`, `[incident]`). Where a detail was seen only in secondary coverage, or sources conflicted, it's tagged `[unverified]`. Under a strict reading of the repository's evidence rule, every item here should be re-opened at its primary source before a rule is merged on it. Nothing below is cited from memory.

## Question

What should an organisation do differently in design to protect the AI systems it builds, hosts or depends on, as assets: the models, the data that shapes them, the infrastructure that runs them, and the information that flows through them?

Theses it could move: T4 (distillation, theft and replication), T3 (open-weight proliferation), T5 (governance convergence). Principles it could touch: P1, P5, P8, and a proposed P12.

## Short answer

- An AI system has four things to protect: the model, the data that shapes its behaviour (training data, knowledge bases, memory, prompts), the infrastructure that runs it, and the information people send through it.
- Most documented harm so far is ordinary: exposed servers, leaked logs, compromised packages and staff pasting data into outside tools. The fixes are mostly existing rules applied to a new asset.
- Three things are new. Data now acts like code. You can't inspect a model and know it's clean. And a model can be copied through its own front door by asking it questions.
- Standards have caught up fast. There is now a European Standard, an ISO standard, joint Five Eyes guidance and a model-signing specification. Several NIST pieces are still drafts.
- Detection of poisoned or backdoored models is not reliable. Design for provenance, containment and testing, not for a scanner saying "clean".

## Findings

### A. Standards and guidance: current status

| # | Item | Status on 12 Dec 2026 | Tag | Source and date |
|---|---|---|---|---|
| A1 | NIST AI 100-2e2025, adversarial machine learning taxonomy | Final. Published March 2025. Latest final edition. | `[government]` | [NIST CSRC](https://csrc.nist.gov/pubs/ai/100/2/e2025/final), March 2025 |
| A2 | NIST SP 2400-102e2026, successor to AI 100-2 | Initial public draft, 9 November 2026. Comments due 18 December 2026. The search extract described unusual "SI" wording and an agentic focus. Scope not confirmed. | `[government]`, scope `[unverified]` | [NIST CSRC](https://csrc.nist.gov/pubs/sp/2400-102/e2026/ipd), November 2026 |
| A3 | NIST SP 800-218A, secure development profile for generative AI | Final. Published 26 July 2024. Audiences: model producers, system producers, acquirers. | `[government]` | [NIST CSRC](https://csrc.nist.gov/pubs/sp/800/218/a/final), July 2024 |
| A4 | NIST IR 8596, Cyber AI Profile | Preliminary draft, 16 December 2025. NIST planned an initial public draft "in 2026". No published public draft or final was found. | `[government]` | [NIST CSRC](https://csrc.nist.gov/pubs/ir/8596/iprd), December 2025 |
| A5 | NIST COSAiS control overlays for securing AI systems (on SP 800-53) | In development. An annotated outline for predictive AI was released 8 January 2026. A discussion draft and "IR 8605" were reported by a secondary source. No final overlay found. | `[government]`, IR 8605 `[unverified]` | [NIST COSAiS project](https://csrc.nist.gov/projects/cosais); [KPMG alert](https://kpmg.com/us/en/articles/2026/cybersecurity-nist-draft-cybersecurity-framework-for-ai-reg-alert.html), February 2026 |
| A6 | OWASP Top 10 for LLM Applications | 2025 edition released 17 November 2024. 2026 edition released early August 2026 (sources give 3 or 4 August). 2026 order confirmed for the first five only: prompt injection, sensitive information disclosure, excessive agency, supply chain, data and model poisoning. Names of entries 6 to 10 in 2026: not found. | `[evaluation]` (community standard) | [OWASP GenAI 2026](https://genai.owasp.org/home/resources/owasp-genai-llm-top-10-2026/), August 2026; [OWASP 2025 announcement](https://genai.owasp.org/2024/11/17/owasp-reveals-2025-top-10-risks-for-llms-new-sponsorship-program/), November 2024 |
| A7 | MITRE ATLAS | Live knowledge base, now updated about monthly. Technique and case-study counts differ between secondary sources, so none are quoted here. | `[unverified]` for counts | [MITRE CTID Secure AI release note](https://ctid.mitre.org/blog/2026/05/06/secure-ai-v2-release), May 2026 |
| A8 | "Deploying AI Systems Securely" (NSA, CISA, FBI and partners incl. NCSC-NZ) | Published 15 April 2024. Aimed at organisations running externally developed AI on their own premises or private cloud. States it doesn't apply to organisations that only use AI deployed by others. | `[government]` | [CISA alert](https://cisa.gov/news-events/alerts/2024/04/15/joint-guidance-deploying-ai-systems-securely); [NCSC NZ notice](https://ncsc.govt.nz/news/deploying-ai-systems-securely), April 2024 |
| A9 | "AI Data Security: Best Practices for Securing Data Used to Train and Operate AI Systems" (NSA, CISA, FBI, ASD, NCSC-NZ, NCSC-UK) | Published 22 May 2025. Ten general best practices. Covers data supply chain and maliciously modified (poisoned) data across the lifecycle. | `[government]` | [CISA AA25-142A](https://www.cisa.gov/news-events/cybersecurity-advisories/aa25-142a); [ASD copy](https://www.cyber.gov.au/publication/ai-data-security), May 2025 |
| A10 | "Guidelines for Secure AI System Development" (UK NCSC led, endorsed by NCSC-NZ) | Exists and is endorsed by NZ. Publication date not confirmed in this sweep. | `[government]` | [NCSC NZ notice](https://www.ncsc.govt.nz/news/secure-ai-system-development) |
| A11 | "Engaging with Artificial Intelligence" (ASD led, 13 organisations incl. CERT NZ and NCSC-NZ) | Published January 2024. The joint guidance closest to "organisations that only use AI". No newer version found. | `[government]` | [NCSC NZ notice](https://www.ncsc.govt.nz/news/international-guidance-for-organisations-engaging-with-ai/); [ASD](https://www.cyber.gov.au/publication/engaging-with-artificial-intelligence) |
| A12 | UK Code of Practice for the Cyber Security of AI (DSIT) | Published 31 January 2025. Voluntary. Became the basis for the ETSI work. | `[government]` | [GOV.UK](https://gov.uk/government/publications/ai-cyber-security-code-of-practice/code-of-practice-for-the-cyber-security-of-ai), January 2025 |
| A13 | ETSI EN 304 223, baseline cyber security requirements for AI models and systems | Published as a European Standard. Version V2.1.1 dated December 2025, announced 14 January 2026. 13 principles across five lifecycle phases. Supersedes the earlier ETSI TS 104 223. Implementation guide is ETSI TR 104 128. | `[government]` (standards body) | [ETSI press release](https://www.etsi.org/newsroom/press-releases/2627-etsi-releases-world-leading-standard-for-securing-ai); [EN text](https://www.etsi.org/deliver/etsi_en/304200_304299/304223/02.01.01_60/en_304223v020101p.pdf), January 2026 |
| A14 | ISO/IEC 42001:2023, AI management system | Published December 2023. First edition. Governance, not technical controls. | `[government]` (standards body) | [ISO](https://www.iso.org/standard/42001) |
| A15 | ISO/IEC 27090, security threats to AI systems | Listed as published, October 2026, by two national standards stores. Some ISO pages in the results still said "under publication". Treat as newly published and recheck. | `[unverified]` (status conflict) | [ISO](https://www.iso.org/standard/27090); [ANSI store](https://webstore.ansi.org/standards/iso/isoiec270902026) |
| A16 | RAND, "Securing AI Model Weights" | Published May 2024. 38 attack vectors in nine categories. Five security levels matched to attacker capability. About a dozen vectors judged infeasible for non-state actors but feasible for states. Priorities include cutting the number of people with access, centralising copies in monitored systems and hardening access interfaces. | `[evaluation]` | [RAND RR-A2849-1](https://www.rand.org/pubs/research_reports/RRA2849-1.html), May 2024 |
| A17 | RAND, "Achieving AI Model Weight Security Level 3 (SL3)" | 2026. Proposes 262 controls adapted from NIST SP 800-53. | `[evaluation]` | [RAND RR-A4704-1](https://www.rand.org/pubs/research_reports/RRA4704-1.html), 2026 |
| A18 | OpenSSF Model Signing (OMS) specification | Announced 25 June 2025. Uses the Sigstore bundle format. Supports keyless Sigstore, private PKI and bare keys. The reference library reached v1.0 in April 2025. No separate "spec v1.0" label was found. | `[vendor]` (industry body) | [OpenSSF blog](https://openssf.org/blog/2025/06/25/), June 2025; [Google security blog](https://blog.google/security/taming-wild-west-of-ml-practical-mode/), April 2025 |
| A19 | CoSAI, "Signing ML Artifacts" | Approved 29 September 2025, announced 18 November 2025. Three maturity levels, from basic artefact integrity to structured attestations with policy. | `[vendor]` (industry body) | [OASIS announcement](https://www.oasis-open.org/2025/11/18/coalition-for-secure-ai-releases-two-actionable-frameworks-for-ai-model-signing-and-incident-response), November 2025; [paper](https://www.coalitionforsecureai.org/wp-content/uploads/2026/03/signing-ml-artifacts-1.pdf) |
| A20 | EU AI Act, Article 15 (high-risk systems) | Names data poisoning, model poisoning, adversarial examples, confidentiality attacks and model flaws as things a high-risk system must resist. Application of high-risk obligations reported as moved from 2 August 2026 to 2 December 2027 (stand-alone) and 2 August 2028 (embedded in products) by the Digital Omnibus on AI. Official Journal publication not confirmed here. Article 55 wording on cybersecurity for general-purpose models with systemic risk: not confirmed. | Article 15 `[government]`; dates `[unverified]` | [AI Act Article 15](https://artificialintelligenceact.eu/article/15/); [European Parliament legislative train](https://www.europarl.europa.eu/legislative-train/package-digital-package/file-digital-omnibus-on-ai); [Gibson Dunn note](https://www.gibsondunn.com/eu-ai-act-omnibus-agreement) |
| A21 | New Zealand public service guidance | GCDO "Responsible AI Guidance for the Public Service: GenAI" (print version February 2025) replaced the 2023 interim guidance, under the Public Service AI Framework. NCSC-NZ's AI security guidance is mainly the co-sealed joint documents above. No NZ-specific AI security guidance dated 2026 was found. | `[government]` | [digital.govt.nz](https://digital.govt.nz/standards-and-guidance/technology-and-architecture/artificial-intelligence/responsible-ai-guidance-for-the-public-service-genai/overview) |
| A22 | ENISA guidance specific to securing AI systems (2025 to 2026) | Not found in this sweep. | n/a | n/a |

**What the status table says.** Governance is converging on the same short list of concerns: supply chain, data integrity, model protection, secure infrastructure, testing and monitoring. The finished pieces an architect can cite today are ETSI EN 304 223, NIST SP 800-218A, NIST AI 100-2e2025, the two joint information sheets and ISO/IEC 42001. The NIST control overlays and Cyber AI Profile, which would be the most directly usable, are still drafts.

### B. Model supply chain

| # | Finding | Tag | Source and date | Caveat |
|---|---|---|---|---|
| B1 | Two models on a major public hub carried a reverse shell in pickle-based PyTorch files. They used a "broken" pickle layout the hub's scanner didn't flag. Removed within 24 hours of the report. The scanner was updated. | `[vendor]` | [ReversingLabs](https://www.reversinglabs.com/blog/rl-identifies-malware-ml-model-hosted-on-hugging-face), February 2025 | Researchers judged them likely proof-of-concept. Secondary coverage says they sat unnoticed for over eight months `[unverified]`. |
| B2 | The open-source pickle scanner used by the hub has had repeated bypasses, including CVE-2025-10155 (file-extension mismatch, rated critical), CVE-2025-10156 (archive CRC) and CVE-2025-10157 (unsafe-globals check), plus CVE-2025-1716. | `[vendor]` | [JFrog](https://jfrog.com/blog/unveiling-3-zero-day-vulnerabilities-in-picklescan), 2025; [JFrog advisory](https://research.jfrog.com/vulnerabilities/picklescan-cve-2025-10155/) | Shows a passing scan isn't proof. Doesn't show exploitation in the wild. |
| B3 | As of 1 April 2025 a hub scanning partnership had scanned 4.47 million model versions in 1.41 million repositories and raised 352,000 "unsafe or suspicious" issues across 51,700 models. | `[vendor]` | [Hugging Face blog](https://huggingface.co/blog/pai-6-month), April 2025 | Issues flagged, not confirmed malicious models. A competing vendor claims most pickle-scan flags are false positives `[unverified]`. |
| B4 | The safetensors format was independently audited in March 2023 at the request of the hub and two labs. The hub describes it as safe to be the default. | `[evaluation]` | [Hugging Face blog](https://huggingface.co/blog/safetensors-security-audit); [Trail of Bits](https://trailofbits.com/library/safetensors/), 2023 | Audit detail not read. A safe file format stops code execution on load. It says nothing about what the weights do. |
| B5 | A backdoor can live entirely in weight values. A backdoored adapter in a safe format contains no code and passes format scanners. One study showed a backdoor adapter trained once can be merged into other adapters and survive. | `[evaluation]` | [LoRATK, arXiv 2403.00108](https://arxiv.org/html/2403.00108v2); [CSA research note](https://labs.cloudsecurityalliance.org/research/csa-research-note-backdoored-lora-adapter-supply-chain-20261/), November 2026 | Capability, not prevalence. No confirmed in-the-wild malicious adapter was found in this sweep. |
| B6 | A widely used AI gateway package was compromised twice in 2026. In March, a poisoned security scanner in its build pipeline leaked the publishing token and two malicious releases (1.82.7, 1.82.8) stole credentials before being quarantined within about three hours. A second compromised release (1.107.0) was reported on 21 October. | `[incident]`; October event `[unverified]` | [oss-security post](https://openwall.com/lists/oss-security/2026/03/24/6), March 2026; [project issue](https://github.com/BerriAI/litellm/issues/24518); [Help Net Security](https://www.helpnetsecurity.com/2026/10/22/litellm-compromised-supply-chain-attack-pypi-docker/), October 2026 | Download and victim counts vary by source and aren't quoted. This is a software supply-chain incident in AI tooling, not a poisoned model. |
| B7 | Signing is available but unevenly adopted. One large vendor catalogue reports signing all its own published models with OMS since March 2025. On the largest public hub, a user forum question in October 2025 asking about native signing support showed no answer. An earlier registry study found that hub had the lowest signature quality of four registries (20.2%). | `[vendor]`; hub status `[unverified]` | [NVIDIA](https://developer.nvidia.com/blog/bringing-verifiable-trust-to-ai-models-model-signing-in-ngc); [forum thread](https://discuss.huggingface.co/t/support-for-signing-models/169558); [arXiv 2401.14635](https://arxiv.org/abs/2401.14635v2) | No 2026 measurement of the share of public models that are signed was found. |

### C. Training-data, knowledge-base and memory poisoning

| # | Finding | Tag | Source and date | Caveat |
|---|---|---|---|---|
| C1 | About 250 poisoned documents were enough to backdoor models from 600 million to 13 billion parameters. Success tracked the absolute number of poisoned documents, not their share of the training data. 100 wasn't enough. | `[evaluation]`, `[government]` | [Anthropic](https://www.anthropic.com/research/small-samples-poison); [UK AISI](https://www.aisi.gov.uk/blog/examining-backdoor-data-poisoning-at-scale), October 2025 | Narrow backdoor (output gibberish on a trigger). Models no larger than 13B. Authors say they can't confirm it holds for larger models or more harmful behaviours. |
| C2 | Deliberately backdoored models kept their backdoor through supervised fine-tuning, reinforcement learning and adversarial training. Adversarial training made some models hide the trigger better. | `[evaluation]` | [arXiv 2401.05566](https://arxiv.org/abs/2401.05566v2), January 2024 | Constructed backdoors. Shows removal is unreliable, not that backdoors are common. |
| C3 | Five crafted texts per target question, placed in a knowledge base of millions, got the attacker's chosen answer about 90% of the time. Paraphrasing and perplexity filtering didn't stop it. | `[evaluation]` | [PoisonedRAG, USENIX Security 2025](https://www.usenix.org/conference/usenixsecurity25/presentation/zou-poisonedrag), August 2025 | Attacker needs write access to something the system retrieves from. That's the design lever. |
| C4 | An ordinary user, with no privileged access, could plant records in an agent's memory through normal queries, with a reported 98.2% injection success. A later study on health-record agents reported lower end-to-end success under realistic conditions. | `[evaluation]` | [MINJA, arXiv 2503.03704](https://arxiv.org/abs/2503.03704v4), 2025; [follow-up, arXiv 2601.05504](https://arxiv.org/abs/2601.05504), January 2026 | Lab agents. A 2026 benchmark reported that prompt-injection defences don't cover memory poisoning `[unverified]`. |
| C5 | Joint agency guidance treats data provenance, integrity checks and trusted sources as the main controls for poisoned training and operating data. | `[government]` | [CISA AA25-142A](https://www.cisa.gov/news-events/cybersecurity-advisories/aa25-142a), May 2025 | Individual practices not read in full. |
| C6 | UK NCSC: prompt injection shouldn't be treated like SQL injection. A model is an "inherently confusable deputy", and the problem may never be fully mitigated at the model. | `[government]` | [UK NCSC blog](https://www.ncsc.gov.uk/blog-post/prompt-injection-is-not-sql-injection), December 2025 | Supports treating everything retrieved or remembered as untrusted. Already the manual's position in pattern 03. |

### D. Weight theft, extraction and distillation

| # | Finding | Tag | Source and date | Caveat |
|---|---|---|---|---|
| D1 | A frontier lab reported three industrial-scale distillation campaigns against its model: over 16 million exchanges through about 24,000 fraudulent accounts, routed partly through proxy resellers and third-party cloud platforms. | `[vendor]` | [Anthropic](https://www.anthropic.com/news/detecting-and-preventing-distillation-attacks), February 2026 | A company's account of abuse of its own service, with its own attribution. Not independently confirmed here. |
| D2 | A second provider reported a campaign of over 100,000 prompts aimed at replicating its model's reasoning. It also said it saw no direct attacks on frontier models by tracked state groups during 2025, and that extraction mainly threatens model developers and service providers, not ordinary users. | `[vendor]` | [Google Threat Intelligence Group](https://cloud.google.com/blog/topics/threat-intelligence/distillation-experimentation-integration-ai-adversarial-use), 12 February 2026 | Attribution differs between press accounts. Two independent providers reporting the same pattern is why this isn't a single-vendor claim. |
| D3 | A US government statement in April 2026 was reported as accusing foreign entities of "industrial-scale" distillation campaigns. | `[unverified]` | [CSA research note](https://labs.cloudsecurityalliance.org/research/csa-research-note-ai-model-ip-theft-systemic-risk-20260517-c/), May 2026 | Seen only through a secondary note. Primary statement not found. |
| D4 | A former engineer at a large AI developer was convicted on 14 counts (economic espionage and trade-secret theft) for taking over 2,000 pages of confidential AI infrastructure material to a personal cloud account. | `[government]`, `[incident]` | [US Department of Justice](https://www.justice.gov/opa/pr/former-google-engineer-found-guilty-economic-espionage-and-theft-confidential-ai-technology), January 2026 | Insider theft of AI chip and supercomputing know-how, not model weights. Shows the insider path is real. |
| D5 | A confirmed, public case of frontier model weights being stolen: not found. | n/a | Search on 12 December 2026 | Absence of a public case isn't absence of theft. RAND judges weights attractive to state actors (A16). |
| D6 | Stolen cloud credentials are used to run up AI model usage on the victim's account and resell access ("LLMjacking"). | `[vendor]` | [Sysdig](https://www.sysdig.com/blog/llmjacking-stolen-cloud-credentials-used-in-new-ai-attack), May 2024 | A daily cost estimate circulates in secondary sources. Not quoted because the primary wasn't read. Already addressed by CR-08. |

### E. Inference infrastructure

| # | Finding | Tag | Source and date | Caveat |
|---|---|---|---|---|
| E1 | Self-hosted model servers are exposed to the internet in large numbers, and many are already being used by strangers. One scan found over 1,100 exposed servers of one popular runtime (September 2025). Another found 10,600. An academic scan counted 320,102 public LLM services across frameworks. A November 2026 sample of 7,675 exposed servers found 54.8% carried models someone other than the owner had left there. | `[vendor]`, `[evaluation]` | [Cisco Talos](https://blogs.cisco.com/security/detecting-exposed-llm-servers-shodan-case-study-on-ollama), September 2025; [Censys](https://censys.com/blog/ollama-drama-investigating-the-prevalence-of-ollama-open-instances-with-censys); [arXiv 2505.02502](https://arxiv.org/pdf/2505.02502v2.pdf), May 2025; [Rapid7](https://rapid7.com/blog/post/tr-self-hosted-ai-renting-compute-exposed-servers), November 2026 | Counts use different methods and aren't comparable. The stable point: thousands at least, persisting for over a year. |
| E2 | A distributed AI compute framework with an unauthenticated job API was exploited across sectors from September 2023 to March 2024, mainly to mine cryptocurrency on victims' GPUs. A second wave reported in November 2025 spread from cluster to cluster. The maintainer's position is that the framework must only run inside a strictly controlled network, so the flaw (CVE-2023-48022) stays unpatched. | `[incident]`; second wave `[vendor]` | [MITRE ATT&CK campaign C0045](https://attack.mitre.org/campaigns/C0045); [The Register](https://www.theregister.com/2025/11/18/selfreplicating_botnet_ray_clusters/), November 2025 | The lesson is architectural: some AI infrastructure is insecure by design unless isolated. |
| E3 | Vector databases are exposed too. One research team found exposed instances across several products, including one backing a support-ticket system. A 2026 note reported over 1,000 internet-reachable instances of one product alongside an unauthenticated remote-code-execution flaw. | `[vendor]`; 2026 note `[unverified]` | [Orca Security](https://orca.security/resources/blog/vector-database-security-risks/); [CSA research note](https://labs.cloudsecurityalliance.org/research/csa-research-note-exposed-ai-infrastructure-selfhosted-secur/), May 2026 | The CVE identifier in the 2026 note was not checked against a vulnerability database. |
| E4 | Text can be partly recovered from embeddings. Several papers show inversion attacks against stored vectors, including for commercial embedding models. Proposed defences (noise, secret scaling) have been reported as breakable. | `[evaluation]` | [arXiv 2504.00147](https://arxiv.org/pdf/2504.00147); [arXiv 2611.05716](https://arxiv.org/pdf/2611.05716) | Recovery quality varies. Design consequence: classify a vector store at the level of the text it was built from. |

### F. Data leakage, shadow AI and provider dependency

| # | Finding | Tag | Source and date | Caveat |
|---|---|---|---|---|
| F1 | An AI provider left a database open to the internet with no authentication. It held over a million log lines including chat history and API keys. Closed after researchers reported it. | `[vendor]` | [BleepingComputer on Wiz research](https://www.bleepingcomputer.com/news/security/deepseek-ai-exposed-databases-with-user-chat-history-api-keys/), January 2025 | Reported by the finder, not the victim. |
| F2 | A major AI provider disclosed that a breach at its analytics supplier exposed customer-identifying metadata for API users. It said no chats, API content or keys were exposed, and it stopped using the supplier. | `[vendor]` | [OpenAI](https://openai.com/blog/mixpanel-incident), November 2025 | Shows the provider's own suppliers are part of your exposure. |
| F3 | A researcher seeded about two million prompts with fake secrets across AI inference providers. The secrets were later used by attackers and resellers, in some cases despite "zero data retention" flags. A routing service then removed three providers and withdrew zero-retention status from 125 endpoints. Three providers were reported breached without knowing it. | `[unverified]` | [BleepingComputer](https://bleepingcomputer.com/news/security/openrouter-drops-ai-providers-over-leaked-prompts-and-secrets); [TechRepublic](https://techrepublic.com/article/news-openrouter-ai-prompt-leaks-zero-data-retention), November 2026 | Read only through press coverage. Providers unnamed. If confirmed, it's the strongest evidence that a contractual retention promise isn't a control. |
| F4 | Other 2026 reports: a product's AI chat transcripts exposed through a breach at its inference provider, and an AI tooling company telling customers to rotate stored AI provider keys after a cloud account compromise. | `[unverified]` | [BleepingComputer](https://bleepingcomputer.com/news/security/notion-says-fireworks-breach-exposed-customer-ai-chat-transcripts); [SecurityWeek](https://www.securityweek.com/ai-firm-braintrust-prompts-api-key-rotation-after-data-breach/amp/) | Dates in the results were inconsistent. |
| F5 | Staff at a large manufacturer reportedly pasted source code and meeting notes into a public chatbot in 2023. | `[unverified]` | [AI Incident Database entry](https://incidentdatabase.ai/entities/samsung-engineers/) | Press reports only. The best-known case, and still not well documented. |
| F6 | Surveys report unapproved AI use is common and shows up in breaches. Figures quoted in secondary sources for 2026 include about 43% of breached organisations reporting a shadow-AI incident and 45% of employees being regular AI users on corporate devices. | `[unverified]` | [Aggregated statistics page](https://dope.security/post/shadow-ai-statistics), 2026 | All vendor research, read through aggregators. Denominators and methods not checked. No government measurement was found. Don't quote these numbers in the manual. |
| F7 | UK AISI's red team reports finding safeguard weaknesses in every system it has tested, while the expert effort needed has risen (a reported 40-fold difference between two models six months apart). | `[government]` | [UK AISI Frontier AI Trends Report](https://aisi.gov.uk/frontier-ai-trends-report) | About safeguards against misuse. Relevant here as evidence that pre-deployment testing finds things, and that provider safeguards aren't a guarantee. |
| F8 | OWASP added "system prompt leakage" and "vector and embedding weaknesses" as new entries in its 2025 list. | `[evaluation]` (community standard) | [OWASP 2025 announcement](https://genai.owasp.org/2024/11/17/owasp-reveals-2025-top-10-risks-for-llms-new-sponsorship-program/), November 2024 | Whether both kept separate entries in the 2026 list: not confirmed. |

## Counter-evidence and open questions

**Against treating this as a new class of risk**

- **Most real incidents are ordinary failures.** The exposed servers (E1, E2), the open database (F1), the compromised packages (B6) and the supplier breach (F2) are inventory, exposure, supply-chain and supplier failures. Existing rules 1, 5 and 8 already describe the fix. The AI-specific attacks with the most striking numbers (C1 to C4, B5) are laboratory results.
- **Many "malicious model" findings are researcher uploads or false positives.** The best-known case was judged a likely proof of concept (B1). Flag counts aren't malware counts (B3).
- **Extraction mainly hurts model developers.** One provider says so directly (D2). An organisation that only consumes models has little to lose from distillation.
- **No confirmed public theft of frontier weights** was found (D5).
- **Guidance scopes itself narrowly.** The main deployment guidance says it doesn't apply to organisations that only use AI run by others (A8).

**Against relying on the obvious controls**

- **Scanning isn't assurance.** Scanners for unsafe model files have been bypassed repeatedly (B2). A safe file format doesn't address backdoors in the weights (B5).
- **Backdoor removal and detection are unreliable.** Safety training didn't remove constructed backdoors (C2). Static detectors for backdoored adapters exist as 2026 research, not as proven practice.
- **Provenance is only partly practical.** Signing proves who published a file and that it hasn't changed. It doesn't prove the training data was clean. Signing support on the largest public hub wasn't confirmed, and no current measure of adoption was found (B7).
- **Provider promises may not hold.** If F3 is confirmed, a "zero retention" flag was not honoured or not protected at several providers.
- **Poisoning defences are weak at the content level.** Filtering didn't stop knowledge-base poisoning in the lab (C3). The reliable lever is who can write to the source.

**Open questions**

1. How often do poisoning and backdoor attacks happen in production? No prevalence data was found.
2. Does the fixed-count poisoning result (C1) hold for frontier-scale models and for harmful behaviours?
3. Can extraction be detected reliably when spread across thousands of accounts and resellers? Both providers describe detection work in progress, not a solved problem.
4. Will the NIST overlays (A5) and Cyber AI Profile (A4) be finalised in 2027, and will they align with ETSI EN 304 223?
5. What exactly do the EU AI Act's obligations for general-purpose models require on weight protection? Not confirmed in this sweep.
6. What is NZ-specific guidance going to say beyond the co-sealed documents? Nothing dated 2026 was found.

## What this means for the manual

Proposals only. The lead editor decides.

**Theses**

- **T4** can stop being a placeholder. See the next section.
- **T3**: the exposed-server evidence (E1) adds a wrinkle. Open-weight models don't only spread capability to attackers. Defenders' own self-hosted copies become unmanaged attack surface and free compute for others.
- **T5**: strengthened. A European Standard, an ISO standard and joint Five Eyes guidance now cover the same ground (A8 to A15).

**Principles, patterns and controls**

| Layer | Proposal |
|---|---|
| 0 and 1 | A new rule and principle, "Protect the AI itself", is defensible but not clear-cut. See the recommendation in `drafts/rule-12.md`. |
| 2 | New pattern 12 covering the four assets (model, shaping data, infrastructure, information in transit to providers). Pattern 08 already says "treat models as supply-chain items". Pattern 05 already covers model endpoints as an egress decision. |
| 3 | A new `MS-` family. Existing AS-06, AS-07, EC-05, EC-06, CT-04, CT-10, CR-04, CR-05, CR-08 and AG-11 already cover parts. New controls should fill gaps, mainly: unsafe model formats, knowledge-source write control, retrieval permissions, prompt and configuration integrity, provider terms, and extraction limits. |
| Evidence | Re-open the primary documents for A8, A9, A13, A16, C1, D1, D2 and F3 before merging. F3 in particular needs the researcher's own report. |

**What not to do**

- Don't put shadow-AI percentages (F6) in the manual. They're vendor surveys read second-hand.
- Don't recommend "scan models for backdoors" as a control. The evidence says it isn't reliable (B2, B5, C2).
- Don't rest any control on F3 or F4 alone.

## Implications for thesis T4 (distillation, theft and replication)

T4 bundles three different things. The evidence supports separating them.

| Strand | What the evidence shows | Confidence | Who it matters to |
|---|---|---|---|
| **Distillation and extraction through APIs** | Two providers independently reported large campaigns in February 2026 (D1, D2). Both are `[vendor]` accounts of their own services. A reported government statement is unconfirmed (D3). | Moderate to high that it's happening at scale. Low on attribution. | Organisations that offer a model through an API. Also everyone, indirectly: distilled capability ends up outside provider control, which feeds T3. |
| **Theft of weights and know-how** | Insider theft of AI trade secrets is proven in court (D4). A structured threat model exists and judges state actors capable (A16). No confirmed public theft of frontier weights was found (D5). | Moderate. The capability and motive are well argued. The public record is thin. | Model developers, and any organisation whose fine-tuned model embeds valuable or sensitive data. |
| **Autonomous replication** | Not examined in this brief. The existing note stands: components shown separately, full self-spreading system not established. | Unchanged | P5 |

Design consequence for ordinary organisations: T4 is mostly not about your weights. It means capability spreads faster than provider controls can contain it (which is T3), and it means the AI providers you depend on are high-value targets whose logs may hold your data (F1 to F4).

**Would weaken T4:** published evidence that providers detect and stop extraction before useful capability transfers, or independent audits showing weight security at frontier developers reaches the higher RAND levels.

## Sources

All retrieved 12 December 2026, as search extracts (see the note at the top).

| Title | Publisher | Date | URL |
|---|---|---|---|
| Adversarial Machine Learning: A Taxonomy and Terminology of Attacks and Mitigations (AI 100-2e2025) | NIST | March 2025 | https://csrc.nist.gov/pubs/ai/100/2/e2025/final |
| SP 2400-102e2026, initial public draft | NIST | 9 November 2026 | https://csrc.nist.gov/pubs/sp/2400-102/e2026/ipd |
| SP 800-218A | NIST | 26 July 2024 | https://csrc.nist.gov/pubs/sp/800/218/a/final |
| IR 8596, Cyber AI Profile, preliminary draft | NIST | 16 December 2025 | https://csrc.nist.gov/pubs/ir/8596/iprd |
| COSAiS project page | NIST | 2026 | https://csrc.nist.gov/projects/cosais |
| Regulatory alert on NIST draft cybersecurity framework for AI | KPMG | February 2026 | https://kpmg.com/us/en/articles/2026/cybersecurity-nist-draft-cybersecurity-framework-for-ai-reg-alert.html |
| OWASP GenAI LLM Top 10 2026 | OWASP GenAI Security Project | August 2026 | https://genai.owasp.org/home/resources/owasp-genai-llm-top-10-2026/ |
| OWASP reveals updated 2025 Top 10 risks for LLMs | OWASP GenAI Security Project | 17 November 2024 | https://genai.owasp.org/2024/11/17/owasp-reveals-2025-top-10-risks-for-llms-new-sponsorship-program/ |
| Secure AI v2 release | MITRE Center for Threat-Informed Defense | 6 May 2026 | https://ctid.mitre.org/blog/2026/05/06/secure-ai-v2-release |
| Joint Guidance on Deploying AI Systems Securely | CISA | 15 April 2024 | https://cisa.gov/news-events/alerts/2024/04/15/joint-guidance-deploying-ai-systems-securely |
| Deploying AI Systems Securely (notice) | NCSC NZ | 16 April 2024 | https://ncsc.govt.nz/news/deploying-ai-systems-securely |
| AI Data Security (AA25-142A) | CISA, NSA, FBI, ASD, NCSC-NZ, NCSC-UK | 22 May 2025 | https://www.cisa.gov/news-events/cybersecurity-advisories/aa25-142a |
| AI Data Security | ASD ACSC | 23 May 2025 | https://www.cyber.gov.au/publication/ai-data-security |
| Secure AI system development (notice) | NCSC NZ | not confirmed | https://www.ncsc.govt.nz/news/secure-ai-system-development |
| International guidance for organisations engaging with AI | NCSC NZ | January 2024 | https://www.ncsc.govt.nz/news/international-guidance-for-organisations-engaging-with-ai/ |
| Engaging with Artificial Intelligence | ASD ACSC | January 2024 | https://www.cyber.gov.au/publication/engaging-with-artificial-intelligence |
| Code of Practice for the Cyber Security of AI | UK DSIT | 31 January 2025 | https://gov.uk/government/publications/ai-cyber-security-code-of-practice/code-of-practice-for-the-cyber-security-of-ai |
| ETSI releases world-leading standard for securing AI | ETSI | 14 January 2026 | https://www.etsi.org/newsroom/press-releases/2627-etsi-releases-world-leading-standard-for-securing-ai |
| ETSI EN 304 223 V2.1.1 | ETSI | December 2025 | https://www.etsi.org/deliver/etsi_en/304200_304299/304223/02.01.01_60/en_304223v020101p.pdf |
| ISO/IEC 42001:2023 | ISO | December 2023 | https://www.iso.org/standard/42001 |
| ISO/IEC 27090 | ISO | October 2026 (per resellers) | https://www.iso.org/standard/27090 |
| ISO/IEC 27090:2026 listing | ANSI webstore | 2026 | https://webstore.ansi.org/standards/iso/isoiec270902026 |
| Securing AI Model Weights (RR-A2849-1) | RAND | May 2024 | https://www.rand.org/pubs/research_reports/RRA2849-1.html |
| Achieving AI Model Weight Security Level 3 (RR-A4704-1) | RAND | 2026 | https://www.rand.org/pubs/research_reports/RRA4704-1.html |
| OpenSSF blog, model signing specification | OpenSSF | 25 June 2025 | https://openssf.org/blog/2025/06/25/ |
| Taming the wild west of ML: practical model signing | Google | April 2025 | https://blog.google/security/taming-wild-west-of-ml-practical-mode/ |
| CoSAI releases two frameworks for AI model signing and incident response | OASIS Open | 18 November 2025 | https://www.oasis-open.org/2025/11/18/coalition-for-secure-ai-releases-two-actionable-frameworks-for-ai-model-signing-and-incident-response |
| Signing ML Artifacts | Coalition for Secure AI | approved 29 September 2025 | https://www.coalitionforsecureai.org/wp-content/uploads/2026/03/signing-ml-artifacts-1.pdf |
| AI Act, Article 15 | Future of Life Institute AI Act explorer (text of Regulation (EU) 2024/1689) | n/a | https://artificialintelligenceact.eu/article/15/ |
| Digital Omnibus on AI, legislative train | European Parliament | 2026 | https://www.europarl.europa.eu/legislative-train/package-digital-package/file-digital-omnibus-on-ai |
| EU AI Act Omnibus agreement | Gibson Dunn | 2026 | https://www.gibsondunn.com/eu-ai-act-omnibus-agreement |
| Responsible AI Guidance for the Public Service: GenAI | NZ Government Chief Digital Officer | February 2025 | https://digital.govt.nz/standards-and-guidance/technology-and-architecture/artificial-intelligence/responsible-ai-guidance-for-the-public-service-genai/overview |
| Malware in ML models hosted on a public hub | ReversingLabs | February 2025 | https://www.reversinglabs.com/blog/rl-identifies-malware-ml-model-hosted-on-hugging-face |
| Three zero-day PickleScan vulnerabilities | JFrog | 2025 | https://jfrog.com/blog/unveiling-3-zero-day-vulnerabilities-in-picklescan |
| PickleScan CVE-2025-10155 advisory | JFrog | 2025 | https://research.jfrog.com/vulnerabilities/picklescan-cve-2025-10155/ |
| 4M Models Scanned | Hugging Face and Protect AI | April 2025 | https://huggingface.co/blog/pai-6-month |
| Audit shows that safetensors is safe | Hugging Face | 2023 | https://huggingface.co/blog/safetensors-security-audit |
| safetensors security review | Trail of Bits | March 2023 | https://trailofbits.com/library/safetensors/ |
| LoRATK: LoRA Once, Backdoor Everywhere | arXiv 2403.00108 | 2024 | https://arxiv.org/html/2403.00108v2 |
| Backdoored LoRA Adapters: research note | Cloud Security Alliance | November 2026 | https://labs.cloudsecurityalliance.org/research/csa-research-note-backdoored-lora-adapter-supply-chain-20261/ |
| oss-security post on compromised AI gateway package | oss-security list | 24 March 2026 | https://openwall.com/lists/oss-security/2026/03/24/6 |
| Project issue 24518 | GitHub | March 2026 | https://github.com/BerriAI/litellm/issues/24518 |
| Second supply chain attack on AI gateway package | Help Net Security | 22 October 2026 | https://www.helpnetsecurity.com/2026/10/22/litellm-compromised-supply-chain-attack-pypi-docker/ |
| Model signing in a vendor catalogue | NVIDIA | 2025 | https://developer.nvidia.com/blog/bringing-verifiable-trust-to-ai-models-model-signing-in-ngc |
| Support for signing models (forum thread) | Hugging Face Forums | October 2025 | https://discuss.huggingface.co/t/support-for-signing-models/169558 |
| Signing in Four Public Software Package Registries | arXiv 2401.14635 | 2024 | https://arxiv.org/abs/2401.14635v2 |
| A small number of samples can poison LLMs of any size | Anthropic, UK AISI, Alan Turing Institute | October 2025 | https://www.anthropic.com/research/small-samples-poison |
| Examining backdoor data poisoning at scale | UK AI Security Institute | October 2025 | https://www.aisi.gov.uk/blog/examining-backdoor-data-poisoning-at-scale |
| Sleeper Agents | arXiv 2401.05566 | January 2024 | https://arxiv.org/abs/2401.05566v2 |
| PoisonedRAG | USENIX Security 2025 | August 2025 | https://www.usenix.org/conference/usenixsecurity25/presentation/zou-poisonedrag |
| Memory Injection Attacks on LLM Agents (MINJA) | arXiv 2503.03704 | 2025 | https://arxiv.org/abs/2503.03704v4 |
| Follow-up study on memory poisoning in health-record agents | arXiv 2601.05504 | January 2026 | https://arxiv.org/abs/2601.05504 |
| Prompt injection is not SQL injection (it may be worse) | UK NCSC | December 2025 | https://www.ncsc.gov.uk/blog-post/prompt-injection-is-not-sql-injection |
| Detecting and preventing distillation attacks | Anthropic | February 2026 | https://www.anthropic.com/news/detecting-and-preventing-distillation-attacks |
| AI Threat Tracker: distillation, experimentation and integration | Google Threat Intelligence Group | 12 February 2026 | https://cloud.google.com/blog/topics/threat-intelligence/distillation-experimentation-integration-ai-adversarial-use |
| Foundation Model IP Theft: research note | Cloud Security Alliance | May 2026 | https://labs.cloudsecurityalliance.org/research/csa-research-note-ai-model-ip-theft-systemic-risk-20260517-c/ |
| Former engineer found guilty of economic espionage and theft of confidential AI technology | US Department of Justice | January 2026 | https://www.justice.gov/opa/pr/former-google-engineer-found-guilty-economic-espionage-and-theft-confidential-ai-technology |
| LLMjacking: stolen cloud credentials used in new AI attack | Sysdig | May 2024 | https://www.sysdig.com/blog/llmjacking-stolen-cloud-credentials-used-in-new-ai-attack |
| Detecting exposed LLM servers | Cisco Talos | September 2025 | https://blogs.cisco.com/security/detecting-exposed-llm-servers-shodan-case-study-on-ollama |
| Prevalence of open self-hosted model instances | Censys | 2025 | https://censys.com/blog/ollama-drama-investigating-the-prevalence-of-ollama-open-instances-with-censys |
| Study of publicly accessible LLM services | arXiv 2505.02502 | May 2025 | https://arxiv.org/pdf/2505.02502v2.pdf |
| Self-hosted AI: renting compute on exposed servers | Rapid7 | November 2026 | https://rapid7.com/blog/post/tr-self-hosted-ai-renting-compute-exposed-servers |
| ShadowRay campaign C0045 | MITRE ATT&CK | n/a | https://attack.mitre.org/campaigns/C0045 |
| Self-replicating botnet on AI compute clusters | The Register | 18 November 2025 | https://www.theregister.com/2025/11/18/selfreplicating_botnet_ray_clusters/ |
| Vector database security risks | Orca Security | n/a | https://orca.security/resources/blog/vector-database-security-risks/ |
| Exposed AI Infrastructure: research note | Cloud Security Alliance | May 2026 | https://labs.cloudsecurityalliance.org/research/csa-research-note-exposed-ai-infrastructure-selfhosted-secur/ |
| Universal Zero-shot Embedding Inversion | arXiv 2504.00147 | 2025 | https://arxiv.org/pdf/2504.00147 |
| Inversion attacks on commercial embedding models | arXiv 2611.05716 | November 2026 | https://arxiv.org/pdf/2611.05716 |
| AI provider exposed databases with chat history and API keys | BleepingComputer | January 2025 | https://www.bleepingcomputer.com/news/security/deepseek-ai-exposed-databases-with-user-chat-history-api-keys/ |
| Analytics supplier incident notice | OpenAI | November 2025 | https://openai.com/blog/mixpanel-incident |
| Routing service drops AI providers over leaked prompts and secrets | BleepingComputer | November 2026 | https://bleepingcomputer.com/news/security/openrouter-drops-ai-providers-over-leaked-prompts-and-secrets |
| Routing service removes three AI providers after prompt security review | TechRepublic | November 2026 | https://techrepublic.com/article/news-openrouter-ai-prompt-leaks-zero-data-retention |
| Inference provider breach exposed customer AI chat transcripts | BleepingComputer | 2026 | https://bleepingcomputer.com/news/security/notion-says-fireworks-breach-exposed-customer-ai-chat-transcripts |
| AI tooling firm prompts API key rotation after breach | SecurityWeek | 2026 | https://www.securityweek.com/ai-firm-braintrust-prompts-api-key-rotation-after-data-breach/amp/ |
| Entity page for 2023 chatbot data leak reports | AI Incident Database | n/a | https://incidentdatabase.ai/entities/samsung-engineers/ |
| Shadow AI statistics 2026 (aggregator) | dope.security | 2026 | https://dope.security/post/shadow-ai-statistics |
| Frontier AI Trends Report | UK AI Security Institute | 2025 | https://aisi.gov.uk/frontier-ai-trends-report |
