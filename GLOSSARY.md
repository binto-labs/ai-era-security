# Glossary

Plain definitions for terms used in Layers 1 to 3. Layer 0 shouldn't need this page.

| Term | Meaning |
|---|---|
| **Adapter** | A small add-on file that changes how a base model behaves, without retraining the whole model |
| **Agent** | Software that uses an AI model to decide on and take actions, often by calling tools, with some independence |
| **Agentic offensive framework** | A toolkit that lets an operator direct AI agents to carry out intrusion steps |
| **Aggregation risk** | Pieces of information that are harmless alone but sensitive when combined |
| **Alert fatigue** | Getting so many warnings, most of them false, that real ones are missed or ignored |
| **Approval fatigue** (also consent fatigue) | Being asked to approve so often that you stop reading what you're approving |
| **Attestation** | A system proving, with cryptographic evidence, what software and configuration it's running |
| **Backdoor (model)** | Hidden behaviour planted in a model that appears only when a particular trigger is present |
| **Bearer token** | A credential that works for whoever holds it. Like cash. |
| **Behaviour baseline** | A picture of what normal activity looks like for an account or system, used to spot what isn't normal |
| **Breakout time** | How long an intruder takes to move from the first system they got into onto another one |
| **Business email compromise** | Fraud where a criminal uses a hacked or look-alike email account to get someone to send money or information |
| **Callback** | Checking a request by phoning the person on a number you already held, not one supplied in the request |
| **Canary** (also honeytoken, tripwire) | A fake account, file or key that nobody legitimate should touch. Any use of it is a warning. |
| **CBOM** | Cryptographic bill of materials. A list of where and how cryptography is used. |
| **Confidential computing** | Hardware features that keep data protected while it's being processed, even from whoever runs the machine. Has known limits against someone with physical access. |
| **Confirmation of Payee** | A bank check that the account name you typed matches the account number before you pay |
| **Containment (incident)** | Stopping an intrusion from spreading or doing more harm, for example by locking an account or cutting a device off the network |
| **Content provenance** | A signed record attached to a photo, video or document saying where it came from and how it was edited |
| **Cooling-off period** | A set wait between a change (such as new bank details) and the first action that relies on it |
| **Crypto agility** | Being able to replace cryptographic algorithms and keys without redesigning systems |
| **Cryptographic erase** | Making data unreadable by destroying the key it was encrypted with, in place of wiping every copy |
| **Data loss prevention (DLP)** | Tools that look for sensitive data leaving by email, upload or copy, and block it or raise an alert |
| **Data minimisation** | Collecting and keeping only the data a stated purpose needs |
| **Data poisoning** | Planting content in the data a model learns from or looks things up in, to change what it does |
| **Data register** | A list of the data an organisation holds: what, why, where, who owns it and when it's deleted |
| **De-identification** | Removing or changing details so data no longer points to a person. Often reversible if done by removing names alone. |
| **Deepfake** | Audio, image or video made or altered by AI to look or sound like a real person |
| **Delegation / grant** | A record that a principal has given an agent permission to do specific things |
| **Detection engineering** | Writing, testing and maintaining the rules that turn records into alerts |
| **Differential privacy** | A mathematical way to limit how much any published result can reveal about one person, by adding controlled noise |
| **Distillation** | Training a new model to imitate another by using the other's answers as examples |
| **DPoP** | A way of tying a token to a key held by the client, so a stolen copy doesn't work |
| **Dual control** | A rule, enforced by the system, that two different people must act before something happens |
| **Dwell time** | How long an intruder is inside before anyone notices |
| **Egress** | Outbound network traffic leaving a system |
| **Embedding** | A list of numbers that represents the meaning of a piece of text, so similar text can be found. Not anonymised: text can sometimes be recovered from it. |
| **Encryption at rest** | Scrambling stored data so a stolen disk or device can't be read. Doesn't protect against someone who is signed in with access. |
| **Enforcement point** | The component that checks a request against policy and allows or blocks it |
| **Failure domain** | A set of things that fail together because they share a dependency |
| **False positive** | An alert about something that turned out to be harmless |
| **Field-level encryption** | Encrypting individual sensitive fields inside the application, so the database and its administrators see only scrambled values |
| **Fine-tuning** | Further training of an existing model on your own data |
| **Harvest now, decrypt later** | Capturing encrypted data today in the hope of decrypting it when cryptography weakens |
| **Incident lead** | The person who runs the response and makes the decisions. Not the person doing the hands-on technical work. |
| **Incident** | An event that has harmed, or is likely to harm, your systems, information or ability to operate |
| **Inference server** | The software and hardware that runs a model and answers requests |
| **Injection attack (identity checks)** | Feeding a fake video or image straight into an identity-check system in place of a real camera feed |
| **KEV** | CISA's Known Exploited Vulnerabilities catalogue |
| **Knowledge base (RAG)** | Documents an AI system searches at question time and uses in its answer. RAG stands for retrieval-augmented generation. |
| **Living off the land** | An intruder using the tools already built into your systems, so there's no malicious software to find |
| **Managed detection and response (MDR)** | An outside service whose staff watch your alerts at all hours and can take agreed actions for you |
| **MCP / tool server** | A service that offers tools (actions, data) to AI agents |
| **Memory (agent)** | Notes an AI system keeps between conversations and reads back later |
| **Model extraction** | Copying a model's abilities by sending it many questions and learning from the answers |
| **Model registry** | An internal store of approved models with their origin, version and owner |
| **Model weights** | The numbers that make up a trained model. Whoever holds them can run the model. |
| **Notifiable privacy breach** | Under New Zealand's Privacy Act 2020, a privacy breach that has caused or is likely to cause serious harm. It must be reported to the Privacy Commissioner and the people affected. |
| **Open-weight model** | An AI model whose trained parameters are published, so anyone can run it without a provider |
| **Out-of-band verification** | Confirming a request through a different channel from the one it arrived on |
| **Oversharing** | Files or folders open to far more people than need them. An AI assistant makes these easy to find. |
| **Passkey** | A sign-in method using a device-held key in place of a password. Resistant to phishing. |
| **Payment redirection** | Tricking someone into paying a genuine bill to the criminal's bank account |
| **Playbook** (also runbook) | Written steps for handling one kind of incident |
| **Post-quantum cryptography (PQC)** | Algorithms designed to resist attack by quantum computers |
| **Pre-authorised action** | Something a named person, provider or automated system may do at once in an incident, without asking first |
| **Principal** | The person or organisation on whose behalf an agent acts |
| **Prompt injection** | Getting an AI to follow instructions hidden in content it reads |
| **Pseudonymisation** | Replacing identifiers with codes, with the key kept separately. The data is still personal data. |
| **Push bombing** | Flooding someone with sign-in approval prompts until they accept one |
| **Re-identification** | Working out who a "de-identified" record belongs to, usually by matching it with other data |
| **Read scope** | The set of data an agent or AI system is able to read. Narrower is safer. |
| **Retention period** | How long a kind of data is kept before it's deleted |
| **SBOM** | Software bill of materials. A list of the components in a piece of software. |
| **Security operations centre (SOC)** | The team, in-house or outsourced, that watches for and responds to security alerts |
| **Sender-constrained token** | A token that only works when presented by the client it was issued to |
| **Shadow AI** | AI tools staff use for work without the organisation's knowledge or approval |
| **Synthetic data** | Made-up data with the same shape as real data, used for testing or training so real records aren't needed |
| **Synthetic identity** | A made-up person assembled from real and fake details, used to pass identity checks |
| **System prompt** | Standing instructions given to a model by whoever deploys it, before any user input |
| **Tabletop exercise** | A rehearsal where people talk through a made-up incident and say what they'd do |
| **Time to contain** | How long from first noticing an intrusion to stopping it spreading |
| **Tokenisation** | Swapping a sensitive value for a meaningless stand-in, with the real value held in a separate, tightly guarded store |
| **Triage** | The first look at an alert to decide whether it's real and how urgent |
| **Unsafe model format** | A way of saving a model that can run code when the file is opened |
| **Vector database** | A database that stores embeddings so an AI system can search by meaning |
| **Voice cloning** | Using AI to copy a person's voice from a short recording |
| **Workload identity** | A cryptographic identity for a piece of running software, issued automatically |
| **Zero-day** | A flaw exploited before a fix exists |
