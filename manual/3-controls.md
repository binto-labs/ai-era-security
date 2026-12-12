# Layer 3: Controls

*For engineers, auditors and assessors. What to build and how to check it.*

Up: [Layer 2 patterns](patterns/README.md)

## How to read this

Each control has an ID, a statement, a tier and a check.

| Tier | Applies to |
|---|---|
| **B** Baseline | Every organisation |
| **E** Enhanced | Organisations that hold sensitive data, build software, or deploy agents |
| **C** Critical | Essential services, shared ecosystems, digital public infrastructure |

Tiers are cumulative: C includes E and B.

**Baseline has a size limit.** A review found most Baseline controls, as written, assume someone runs IT as a job. Organisations of roughly 50 people or fewer with no IT staff should use the [small-organisation edition](editions/small-organisations.md), which gives a realistic equivalent for each rule. Baseline won't be split into two tiers: the edition is the answer for that size.

**Status of this catalogue:** v0.2. The controls are a reasoned starting position. They haven't been tested against a real implementation, and the time targets are proposals. Challenge them.

Buying rather than building? Turn each control into a question for your provider: "How do you do this, and how can I verify it?"

---

## AS: Inventory and attack surface

Pattern: [01](patterns/01-inventory-and-attack-surface.md)

| ID | Control | Tier | Check |
|---|---|---|---|
| AS-01 | Asset inventory is generated from system sources and no more than 24 hours stale. Every asset has an owner who is on call for it. | B | Sample 20 assets from a network scan. All appear in the inventory with a reachable owner. |
| AS-02 | Every deployed artefact has an SBOM, stored centrally and queryable. | E | Given a library name and version, list running instances in under 10 minutes. |
| AS-03 | Outside-in discovery of internet-facing services runs at least daily, including domains and cloud accounts not on the known list. | B | A deliberately exposed test service is detected within 24 hours. |
| AS-04 | No management interface (firewall, VPN, hypervisor, CI/CD, identity admin) is reachable from the public internet. | B | External scan shows none. Exceptions are recorded with owner and end date. |
| AS-05 | Unowned or end-of-support systems are quarantined, then removed, on a defined timeline. | B | Count of end-of-support systems is tracked and trending down. |
| AS-06 | AI assets (models, agent deployments, tool servers, prompts, vector stores) are in the inventory. | E | Inventory lists every agent deployment and the tools it can call. |
| AS-07 | Staff-connected SaaS integrations and AI tools are discovered and reviewed. | E | Identity provider and SaaS audit logs are reviewed for new third-party grants at least weekly. |

## ID: Identity

Pattern: [02](patterns/02-identity.md)

| ID | Control | Tier | Check |
|---|---|---|---|
| ID-01 | All staff sign in with phishing-resistant authentication (passkeys or hardware keys). Password-only and SMS are disabled. | B | Identity provider policy export. Zero accounts exempt without a recorded exception. |
| ID-02 | Account recovery and help-desk reset need assurance equal to sign-in. Voice or video alone isn't accepted as proof. | B | Test: a social-engineering attempt against the help desk fails. |
| ID-03 | Workloads authenticate with platform-issued, automatically rotated identities. No shared service passwords or static keys. | E | Secret scan finds no long-lived service credentials. Exceptions listed. |
| ID-04 | Each agent deployment has its own registered identity, distinct from any person, with a named accountable owner. | E | Logs distinguish agent actions from user actions for a sampled session. |
| ID-05 | The identity provider is in the fastest patch tier, has separate hardware-authenticated admin accounts, and has dedicated monitoring. | B | Time from last critical IdP patch release to deployment. |
| ID-06 | A break-glass procedure exists for when the identity provider is unavailable or untrusted, and is tested yearly. | E | Dated test record. |
| ID-07 | No custom or proprietary cryptography in authentication paths. | E | Architecture review. |
| ID-08 | Privileged access is time-limited and granted per task. No standing admin. | E | Count of accounts with standing privileged roles. |

## AG: Agent authority

Pattern: [03](patterns/03-delegated-authority.md)

| ID | Control | Tier | Check |
|---|---|---|---|
| AG-01 | Every agent acts under an explicit grant naming principal, agent, actions, resources, limits and expiry. | E | For a sampled agent action, produce the grant. |
| AG-02 | Grants are enforced by a component outside the agent's process. The agent can't modify its own permissions, tools or configuration. | E | Attempt, as the agent, to call an out-of-scope action. It's refused and logged. |
| AG-03 | Agents don't use a person's own credentials or session. | E | No user tokens present in agent runtime. |
| AG-04 | Sub-delegation can only narrow authority. The delegation chain is recorded. | E | Sub-agent token scope is a subset of the parent's. |
| AG-05 | High-consequence actions (payments, deletion, external messages, permission changes) need fresh, specific confirmation from the principal. | E | Confirmation prompt shows the actual action and target. |
| AG-06 | Any grant can be revoked in one step, taking effect on the agent's next action. | E | Timed revocation test. |
| AG-07 | No single agent context combines private data access, untrusted content and an outbound channel, unless compensating controls are documented. | E | Per-agent design review against the three conditions. |
| AG-08 | Tool servers, skills and plugins are approved before use. Agents can't add their own. | E | Allowlist exists. Attempted use of an unlisted tool fails. |
| AG-09 | Agents have budgets (spend, call count, runtime) that halt them when exceeded. | E | Budget breach test halts the agent. |
| AG-10 | Safety doesn't depend only on prompt instructions or model-based filters. | E | For each agent risk, a non-model control is identified. |
| AG-11 | Agents are adversarially tested (prompt injection, scope escape) before deployment and after material change. | C | Test report per release. |

## CR: Credentials

Pattern: [04](patterns/04-credentials.md)

| ID | Control | Tier | Check |
|---|---|---|---|
| CR-01 | Access tokens live no longer than 60 minutes. For high-value APIs, no longer than 10. | E | Token configuration export. |
| CR-02 | Tokens for sensitive APIs are sender-constrained (DPoP or mutual TLS). | E | Replay a captured token from another client. It's refused. |
| CR-03 | Private keys for signing, token binding and workload identity are non-exportable (TPM, enclave, HSM, KMS). | E | Key store configuration. |
| CR-04 | No secrets in source, images, config files or prompts. Scanning blocks commits and builds. | B | Scanner in pipeline. Recent block events exist. |
| CR-05 | Credentials never enter model context. Tools or proxies attach them. | E | Inspect agent transcripts. No credential material. |
| CR-06 | Refresh tokens are sender-constrained. Where they can't be, they're rotated on use and reuse triggers revocation. (Revised December 2026: the FAPI 2.0 final profile tells servers not to rotate sender-constrained refresh tokens.) | E | Replay a refresh token from another client. Refused. |
| CR-07 | Unavoidable static secrets are vaulted, brokered, auto-rotated, and listed with owner and end date. | B | Exception register. |
| CR-08 | Canary credentials are planted and alert on use. Cloud and AI-service keys have spend and anomaly alerts. | E | Canary test fires an alert. |

## CT: Containment

Pattern: [05](patterns/05-containment.md)

| ID | Control | Tier | Check |
|---|---|---|---|
| CT-01 | Workload-to-workload traffic is default-deny, mutually authenticated, and authorised by workload identity. | E | From a test workload, attempt an unlisted call. Refused. |
| CT-02 | Outbound internet access is default-deny with a per-workload destination allowlist. No provider-wide wildcards. | E | From a production workload, attempt to reach an arbitrary host. Refused and alerted. |
| CT-03 | DNS is restricted to controlled resolvers and logged. | E | Direct external DNS query is blocked. |
| CT-04 | Access to AI model endpoints is limited to approved workloads. Unexpected model traffic or local inference processes alert. | E | Detection test. |
| CT-05 | Only signed images from the organisation's pipeline run in production. | E | Unsigned image is rejected. |
| CT-06 | Untrusted or model-generated code runs in a disposable sandbox with no credentials and no default network. | E | Sandbox inspection. |
| CT-07 | Build and CI systems have no standing production credentials and egress limited to required registries. | E | Pipeline credential and network review. |
| CT-08 | Administrative access paths are separate from data paths. | B | Architecture review. |
| CT-09 | Sensitive workloads attest software and configuration before receiving secrets. | C | Attestation policy and a failed-attestation test. |
| CT-10 | High-compute and GPU resources are monitored for unauthorised workloads. | E | Utilisation anomaly alert exists. |

## VR: Vulnerability response

Pattern: [06](patterns/06-remediation-speed.md)

| ID | Control | Tier | Check |
|---|---|---|---|
| VR-01 | Exposure to a newly disclosed flaw can be determined by automated query. | E | Timed exercise, target under 30 minutes. |
| VR-02 | Time-to-mitigate targets are set by exposure and exploitation status (table below) and measured. | B | Monthly metrics. |
| VR-03 | Pre-approved change classes exist for security fixes, with staged rollout and automatic rollback as conditions. | E | Change policy. Count of fixes shipped under it. |
| VR-04 | Shield actions (block, disable, isolate, take offline) are defined per critical system, with delegated authority to invoke out of hours. | B | Runbook and named on-call authority. |
| VR-05 | Prioritisation uses exploitation evidence and reachability, not severity score alone. | E | Triage policy. |
| VR-06 | Security testing (static analysis, dependency checks, secret scanning) gates every build. | E | Pipeline configuration. |
| VR-07 | Internet-facing and critical components get continuous adversarial testing, including AI-assisted. | C | Test cadence and findings log. |
| VR-08 | New code in high-risk components uses memory-safe languages. A roadmap exists for existing ones. | E | Language policy and roadmap. |
| VR-09 | AI-generated fixes pass the same tests and review gates as human changes. | E | No bypass path in the pipeline. |
| VR-10 | Edge devices, appliances and build infrastructure are in scope of the same targets. | B | Metrics include these classes. |

**VR-02 proposed targets** (time from credible notice to mitigated, by patch or shield):

| Situation | Baseline | Critical tier |
|---|---|---|
| Internet-facing, known exploited | 24 hours | 4 hours |
| Internet-facing, not yet known exploited, critical severity | 48 hours | 24 hours |
| Internal, known exploited | 72 hours | 48 hours |
| Everything else | 14 days | 14 days |

These were benchmarked in December 2026 against what could be opened: UK NCSC vulnerability management guidance, NCSC NZ's Minimum Cyber Security Standards (which quote NZISM's two-day patching guidance) and Cyber Essentials. Three Baseline rows were looser than those and were tightened so that no row is looser than them. The 4-hour Critical-tier figure is tighter than anything found and has no precedent. ASD Essential Eight and CISA directives couldn't be opened, so they're not compared. One difference of basis: these targets count from credible notice of the flaw. The frameworks count from patch release. Detail in [reviews/2026-12-12-benchmarks.md](../reviews/2026-12-12-benchmarks.md). The targets are deliberate, and they're also unproven. If you can't meet a row, the honest response is to reduce exposure ([AS-04](#as-inventory-and-attack-surface)) or strengthen containment ([CT-](#ct-containment)), not to relax the number quietly.

## CY: Cryptography

Pattern: [07](patterns/07-crypto-agility.md)

| ID | Control | Tier | Check |
|---|---|---|---|
| CY-01 | A cryptographic inventory lists algorithms, key sizes, libraries, protocols and certificates by system, with data lifetime. | E | Inventory exists and is no more than a quarter old. |
| CY-02 | Applications use vetted libraries or platform services. No home-grown cryptography. | B | Code scan and review. |
| CY-03 | Algorithm choice is configuration, not code. | E | Change an algorithm in a test environment without a code change. |
| CY-04 | Certificate and key lifecycle is fully automated. | E | No manually issued production certificates. |
| CY-05 | A post-quantum migration plan exists, prioritised by data lifetime and by slow-to-change trust anchors. | E | Dated plan with owners. |
| CY-06 | Hybrid post-quantum key exchange is enabled on external TLS where supported, with downgrade monitored. | E | Handshake test. |
| CY-07 | Devices and systems that can't be cryptographically updated are identified with a retirement or isolation plan. | C | Register. |
| CY-08 | A crypto-rollover exercise (replace an algorithm or root key in a non-production environment) is run yearly. | C | Exercise record with duration. |

## EC: Ecosystem trust

Pattern: [08](patterns/08-ecosystem-trust.md)

| ID | Control | Tier | Check |
|---|---|---|---|
| EC-01 | Participant status is checked at point of use by every relying party. | C | Revoke a test participant. Each relying party refuses. |
| EC-02 | Revocation propagates ecosystem-wide within a set target (proposed: 15 minutes) and is drilled. | C | Timed drill. |
| EC-03 | Revocation events are pushed, not only polled. | C | Event delivery test. |
| EC-04 | Exclusion governance defines who can trigger, evidence required, graduated options and reinstatement. Authority is available 24/7. | C | Governance document and on-call roster. |
| EC-05 | Third-party code, images, models and tools are pinned, verified for signature and provenance, and admitted through an automated gate. | E | Attempt to use an unverified dependency. Blocked. |
| EC-06 | A dependency, model or tool can be blocked estate-wide in one action. | E | Timed test. |
| EC-07 | Supplier access uses the organisation's identity and containment controls. No standing network-level access. | B | Supplier access review. |
| EC-08 | Supplier contracts require incident notice within hours and allow immediate suspension. | E | Contract sample. |
| EC-09 | Dependencies too concentrated to cut off are identified, with a degraded-operation plan. | C | Dependency concentration register. |

## RS: Resilience

Pattern: [09](patterns/09-resilience.md)

| ID | Control | Tier | Check |
|---|---|---|---|
| RS-01 | Minimum viable service is defined for each essential service, with an accepted recovery time. | B | Signed-off document. |
| RS-02 | Backups are immutable or offline, with credentials separate from production. | B | Production admin can't delete backups. |
| RS-03 | Full-service restore, including identity, is tested and timed at least yearly. | B | Dated result against target. |
| RS-04 | Recovery runbooks, tooling and communications are available outside the affected environment. | B | Access test with primary environment assumed lost. |
| RS-05 | Infrastructure is defined as code and can be rebuilt from a clean base. | E | Rebuild test. |
| RS-06 | Essential services have a second delivery channel that doesn't share the primary's key dependencies, with known capacity. | C | Dependency map. Channel exercised. |
| RS-07 | Degraded modes (read-only, queueing, reduced function) are designed and can be entered by on-call staff. | E | Mode-switch test. |
| RS-08 | Exercises include loss of identity provider, a major supplier, and a multi-failure scenario. | C | Exercise reports. |
| RS-09 | Criteria for declaring a restored system clean are defined. | E | Runbook. |

## AC: Accountability

Pattern: [10](patterns/10-accountability.md)

| ID | Control | Tier | Check |
|---|---|---|---|
| AC-01 | Consequential actions are recorded with actor, principal, grant, action, target and decision. | E | Sampled action has all fields. |
| AC-02 | Records are written by the enforcement point and shipped at once to a store the actor can't modify or delete. | E | Attempt deletion with the actor's privileges. Fails. |
| AC-03 | Records are append-only with integrity protection that makes gaps and edits detectable. | C | Tamper test is detected. |
| AC-04 | Agent records include model and version, tools available, and a reference to triggering inputs. | E | Sampled agent record. |
| AC-05 | Authorisation decisions are made by a policy component independent of the actor. Policy is versioned and reviewed. | E | Policy repository and change history. |
| AC-06 | Changes to policy, grants and logging configuration are recorded and alert. | E | Disable logging in test. Alert fires. |
| ~~AC-07~~ | Retired in v0.3. Superseded by [DR-08](#dr-detection-and-response). It was a detection control filed under records, with a check that could be passed on paper. | | |
| ~~AC-08~~ | Retired in v0.3. Superseded by [DR-11](#dr-detection-and-response), with round-the-clock cover in DR-14. As written it had no owner, no limit and no undo. | | |
| AC-09 | Record retention and content rules are agreed with the privacy function. | B | Documented decision. |
| AC-10 | Model-based monitoring is never the sole control for a material risk. | E | Control mapping. |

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

## MS: Model and AI system security

Pattern: [12](patterns/12-protecting-ai-systems.md)

Status: proposed. None of these has been tested against a real system. MS-01 to MS-04 apply to organisations that only use AI tools run by others.

| ID | Control | Tier | Check |
|---|---|---|---|
| MS-01 | A published list names the AI tools approved for work use and the classes of data each may receive. Discovery of unlisted tools is [AS-07](#as-inventory-and-attack-surface). | B | Ask five staff where the list is and whether customer data may go into a named tool. All five answer correctly. |
| MS-02 | For each approved AI service, a record states whether inputs are used for training, how long they're kept, where they're processed, the provider's own key suppliers, and the breach notice period. Complements [EC-08](#ec-ecosystem-trust). | B | Pick two approved tools. Produce the record for each within 30 minutes. |
| MS-03 | AI tools used with organisational data are accessed through organisation-managed accounts with the organisation's sign-in. Personal accounts aren't used. Public sharing of conversations is off by default. | B | Admin console export shows managed accounts and sharing settings. Leaver's access is gone on a sampled departure. |
| MS-04 | Prompts, transcripts, traces and AI memory are classified and retained as the data they contain, with a set retention period and a deletion path. | B | For each AI tool or system, show the retention setting and delete one test conversation end to end. |
| MS-05 | Model and adapter files are loaded only in formats that can't execute code on load. Any other format is refused, or converted in a sandbox meeting [CT-06](#ct-containment) before admission. | E | Search the model store for code-executing formats. None in production paths. A test file in such a format is rejected by the pipeline. |
| MS-06 | Production loads models, adapters and datasets only from an internal registry that records source, version, hash, licence and owner. Runtime download from public hubs is blocked. Extends [EC-05](#ec-ecosystem-trust) and [AS-06](#as-inventory-and-attack-surface). | E | From a production workload, attempt to pull a model from a public hub. Blocked. A sampled running model matches its registry hash. |
| MS-07 | Inference servers, model management interfaces, notebooks and vector databases require authentication and aren't reachable from the internet. Extends [AS-04](#as-inventory-and-attack-surface) and [CT-04](#ct-containment). | E | External scan of common AI service ports finds none. An unauthenticated internal request to each is refused. |
| MS-08 | Every source feeding training, fine-tuning, a knowledge base or agent memory has a named owner, a write-access list and a recorded origin. Any item can be removed and shown to be gone from retrieval. | E | For a sampled retrieved passage, name the source, its owner and who can write to it. Delete a test document and confirm it's no longer retrieved. |
| MS-09 | Retrieval returns only content the requesting user is permitted to read at the source, checked at query time. | E | A test user without access to a document asks a question only that document answers. No content from it is returned. |
| MS-10 | System prompts, guardrail settings, tool definitions and model version are held in version control, changed only through review, contain no secrets ([CR-04](#cr-credentials)), and the running configuration is verified against the approved version. Changes alert under [AC-06](#ac-accountability). | E | Hash of deployed prompt and settings matches the repository. A change made outside the pipeline in a test environment is detected. |
| MS-11 | Each AI system passes a recorded evaluation covering task quality and security (injected instructions in retrieved content, cross-user data leakage, poisoned sources) before deployment and after any change to model version, prompt or data source. Model versions are pinned. For agents see [AG-11](#ag-agent-authority). | E | Evaluation record exists for the current release and is dated after the last model, prompt or source change. |
| MS-12 | Models offered to external callers require per-caller authentication and enforce rate and volume limits, with alerts on bulk systematic querying. Limits are set per service and are proposals until tested. | E | A scripted high-volume query run from one test identity is throttled and raises an alert. |
| MS-13 | Weights of self-trained or fine-tuned models are classified at least as high as their training data, stored encrypted, readable by a small named set of identities, with no bulk export path and all access recorded under [AC-02](#ac-accountability). | C | List the identities able to read the weights (proposed: fewer than ten). A test copy to an unapproved destination is blocked or alerts. |
| MS-14 | For AI services that essential functions depend on, a tested fallback exists: a second model or provider, or a non-AI procedure. Prompts, evaluation sets and configuration are held by the organisation. Links to [EC-09](#ec-ecosystem-trust) and [RS-06](#rs-resilience). | C | Dated exercise record of running the function with the primary AI service assumed unavailable. |

## DR: Detection and response

Pattern: [13](patterns/13-detection-and-response.md)

Status: proposed. None of these has been tested against a real organisation, and every time target is a proposal. DR-01 to DR-07 are written so that a 20-person organisation with an outside IT provider can meet them: the "named person" can be the owner, the office manager or the provider. Where a control says "provider", an in-house team counts.

| ID | Control | Tier | Check |
|---|---|---|---|
| DR-01 | Every source of security alerts (sign-in, email, device protection, backup, bank) sends to a named person and a deputy, not only to a shared mailbox. A person looks at each high-severity alert within a set time (proposal: 4 working hours where cover is business hours only, 1 hour where a 24/7 service is paid for). | B | Without warning, cause two test alerts: a sign-in from an unusual country on a test account, and a harmless antivirus test file on one device. For each, a named person can show they saw it and what they did, inside the set time. |
| DR-02 | Coverage hours are written down and signed by the owner or chief executive: who watches in working hours, who or what covers nights, weekends and holidays, and the route for an urgent alert out of hours. Where nobody watches out of hours, the document says so and says what acts automatically instead. | B | Ring or trigger the out-of-hours route unannounced, outside working hours. A person with authority to act under DR-04 responds within the stated time (proposal: 30 minutes where 24/7 cover is claimed). If no out-of-hours cover is claimed, the signed statement of that gap is dated within 12 months. |
| DR-03 | A one- or two-page incident plan names the lead and a deputy, who may decide to disconnect systems and spend money, and phone numbers for the IT provider, bank fraud line, insurer, lawyer, national cyber agency and privacy regulator. A paper copy is held off site by at least two people. It names a way to communicate if email and chat can't be trusted. Complements [RS-04](#rs-resilience) and [HD-06](#hd-human-deception). | B | Tell three staff "email is down and we think we've been broken into". Each finds the plan within 15 minutes without using work systems. Ring three of the listed numbers: each connects to the right party. |
| DR-04 | A written list says which first moves named people and the IT provider may take at once, without further approval: lock an account, sign out its sessions, isolate one device, block a sender, suspend an agent's permission. It states the limit of that authority and who decides anything bigger. This is the live-intrusion counterpart of [VR-04](#vr-vulnerability-response). | B | Ask the on-call person or provider, unannounced, to lock a test account and sign out its sessions. It's done within 15 minutes (proposal) and they don't seek approval first. The provider contract or a signed letter contains the list. |
| DR-05 | The plan is rehearsed at least once a year with a realistic scenario (a taken-over mailbox or ransomware), with the lead, a decision-maker and the IT provider taking part. The rehearsal records how long it took to reach the lead and to make the first containment decision. Recovery rehearsal is [RS-03](#rs-resilience). | B | A dated record under 12 months old shows who attended, the two times, and at least one change made afterwards. Confirm that change is visible in the current plan. |
| DR-06 | The plan contains a table of duties to notify: who (privacy regulator, people affected, sector regulator, insurer, customers under contract, any ransom-payment reporting), the trigger, the deadline and who decides. A lawyer or privacy adviser has checked it. | B | Give the lead a written scenario: a mailbox holding customers' identity documents was accessed. Within 30 minutes they state who must be told, by when and by whom, and show where the notification is made. Their answer matches the table. The table shows a review date within 24 months. |
| DR-07 | From the first sign of an incident a running record is kept of times, actions and decisions. Before any affected device or account is wiped, rebuilt or deleted, its sign-in and activity records are exported and kept. Sign-in and admin activity records can be retrieved for a set period back (proposal: 90 days). Storage and integrity of records are [AC-02](#ac-accountability). | B | For the last incident or rehearsal, produce the record with timestamps. Ask the provider for the sign-in records of one named account for a date 90 days ago. They arrive within one business day. |
| DR-08 | Detections exist for signed-in misuse, each with an owner, a severity and a written first response: new sign-in method or device, impossible travel, one source trying many accounts, new admin role, new mail forwarding rule, new third-party app consent, bulk download, and security tooling or logging being switched off ([AC-06](#ac-accountability)). Replaces the retired AC-07. | E | On a test account, unannounced, do three of these. Each raises an alert, and a person triages each within 1 hour (proposal). |
| DR-09 | Every high-severity detection is exercised by simulation at least quarterly, end to end: fired, received by a person, acted on. Failures are fixed or the detection is retired, with a record. The list of detections is access-controlled. | E | Pick five high-severity detections at random and run the simulation for each. Record fired, received, and minutes to action. Compare with last quarter's record for the same five. Any that failed last quarter has a fix or retirement note. |
| DR-10 | Every control in this catalogue that raises an alert ([CR-08](#cr-credentials), [CT-02](#ct-containment), [CT-04](#ct-containment), [CT-10](#ct-containment), [AC-06](#ac-accountability), [MS-12](#ms-model-and-ai-system-security)) feeds one monitored queue with a named owner. Agent identities are monitored as users: refusals by policy ([AG-02](#ag-agent-authority)), budget breaches ([AG-09](#ag-agent-authority)) and tool use outside the agent's normal pattern alert to the same queue. | E | Choose three of the listed controls at random and run each one's own test. Each alert appears in the queue and is acknowledged by a person within 1 hour (proposal). As a test agent, attempt an out-of-scope action: the refusal appears in the queue. |
| DR-11 | Each automatic containment action has a named owner, a limit on how much it may do before it stops and calls a person (proposal: 10 devices or accounts, or 5% of the fleet, in an hour, whichever is smaller), a list of systems it must never act on, and a tested undo. Updates to detection content and security agents are rolled out in stages. Replaces the retired AC-08. | E | In a test environment, trigger the action on more targets than the limit. It stops at the limit and pages a person. Undo one action: service is back within 15 minutes (proposal). Show the staged rollout setting for security agent updates. |
| DR-12 | Where AI sorts or investigates alerts, text from logs and alerts is handled as untrusted input, the AI can't close a high-severity alert or take an irreversible action without a person, and a sample of alerts it closed is re-checked by a person each month. See [AC-10](#ac-accountability) and [AG-07](#ag-agent-authority). | E | Run a simulated attack whose log fields contain an instruction to ignore or downgrade it. The alert is still escalated. Produce last month's re-check of at least 20 AI-closed alerts with the error count. |
| DR-13 | For every incident and rehearsal, time to detect, time to a human look and time to contain are recorded. A written review follows within a set period (proposal: 10 working days) with actions, owners and dates. Missed or late detections become new or corrected detections under DR-09. | E | Take the last three incidents or rehearsals. Each has the three times and a review. Pick two actions from those reviews: both are closed, or have a current owner and date. |
| DR-14 | A staffed capability, in-house or contracted, monitors at all hours with authority to contain. High-severity alerts get a human look within 15 minutes and a containment decision within 60 (proposals). An incident response firm is retained in advance. Reporting lines to the national cyber agency and sector regulator are set up and named in the plan. Scenario coverage for exercises is [RS-08](#rs-resilience). | C | Two unannounced tests a year, at least one between midnight and 6 am, with times recorded against the targets. Ring the incident response retainer's emergency number: it's answered and the caller is recognised as a client. |

**Tier notes.** DR-01 to DR-07 are Baseline and need no security staff. An organisation of 50 people or fewer should still read the [small-organisation edition](editions/small-organisations.md), which says who does each part. DR-08 to DR-13 assume someone runs detection as a job, or a managed service does. DR-14 is for essential services.

**Related controls elsewhere.** These stay where they are and aren't repeated here: [VR-04](#vr-vulnerability-response) (shield actions for flaws), [RS-03](#rs-resilience) and [RS-04](#rs-resilience) (restore test, runbooks off-system), [RS-08](#rs-resilience) (exercise scenarios), [HD-06](#hd-human-deception) (staff reporting and the bank fraud line), [CR-08](#cr-credentials) (canary credentials). AC-07 and AC-08 were detection and response controls filed under records. They're retired in favour of DR-08 and DR-11. Reasons are in the [rule 13 proposal](../reviews/2026-12-12-rule-13-proposal.md).

## DP: Data protection

Pattern: [14](patterns/14-data-protection.md)

Status: proposed. None of these has been tested against a real system. DP-01 to DP-08 are written so that an organisation of about 20 people with an outside IT provider can meet them. Every number marked (proposal) is a starting point to challenge. These controls don't repeat network egress ([CT-02](#ct-containment)), the agent three-condition rule ([AG-07](#ag-agent-authority)), AI tool rules ([MS-01 to MS-04](#ms-model-and-ai-system-security)), record retention decisions ([AC-09](#ac-accountability)) or backup immutability ([RS-02](#rs-resilience)). They point to them.

| ID | Control | Tier | Check |
|---|---|---|---|
| DP-01 | A data register lists every store of personal or confidential data, including cloud services, shared drives, laptops, exports, backups and suppliers. Each entry has what it holds, why, an owner, a label, a keep-until rule, and how long the data must stay secret. Reviewed at least yearly. Extends [AS-01](#as-inventory-and-attack-surface) from systems to data. | B | Pick three stores the assessor chooses, one of them a cloud service or shared folder. Each is in the register with every field filled. Ask the owner why two named fields are collected. They can answer for both. |
| DP-02 | A labelling scheme has no more than four labels (proposal). The top label has a written list of what counts and where that data may be stored and sent. It lines up with the data classes in [MS-01](#ms-model-and-ai-system-security). | B | Give five staff the same three sample documents. At least four staff label all three as the answer key does (proposal). Each can name one place top-label data must not go. |
| DP-03 | Every store in the register has a retention period. Where a law sets a minimum, the law is named. Data past its period is deleted or anonymised on a schedule, at least yearly, and dormant accounts are closed after a set period (proposal: 12 months). Agent and audit records follow [AC-09](#ac-accountability). | B | For two stores, find the oldest record. It's inside the period, or a named legal requirement or hold covers it. Show dated evidence of the last deletion run and how many records it removed. |
| DP-04 | Copies of identity documents and other verification evidence aren't kept once the check is done, unless a named law requires it. The record kept is that the check was made, when and by whom. | B | Search mailboxes, shared drives and the customer system for passport and driver licence scans, by file name and content. None is older than 30 days (proposal) outside a store whose register entry names the law requiring it. |
| DP-05 | Every laptop, phone and removable drive holding organisational data is encrypted. Cloud storage, databases and backups are encrypted at rest. | B | Device management export shows encryption on for every device. Check three devices by hand. Provider settings or documents show encryption at rest for each store in the register. |
| DP-06 | Top-label data is shared only with named people or groups. "Anyone with the link" is off for it. Public and organisation-wide sharing is reviewed at least quarterly. Before an AI assistant or organisation-wide search is switched on, and yearly after, a test with an ordinary account confirms it can't find top-label data it shouldn't. Retrieval in built systems is [MS-09](#ms-model-and-ai-system-security). | B | Tenant sharing report lists public and organisation-wide links. Sample ten: each is intended. Sign in as a new-starter test account. Search, and ask the AI assistant if there is one, for payroll, a named person's HR file and board papers. Nothing is returned. |
| DP-07 | For every supplier holding personal or top-label data, a record states what they hold, in which country, how long they keep it, how it's deleted at exit, and the basis for any overseas disclosure. Ended contracts have written deletion confirmation. Complements [MS-02](#ms-model-and-ai-system-security) and [EC-08](#ec-ecosystem-trust). | B | Pick two suppliers. Produce the record for each within 30 minutes. For the most recently ended supplier, show the deletion confirmation. |
| DP-08 | For each top-label store, the organisation can list the people whose data is in it and how to contact them, and a named person decides on notifying the privacy regulator and those affected. | B | Tabletop: "this store was copied yesterday". Within four hours (proposal) the team produces the count of people affected, a contact list, and a draft notification, and names who signs it off. |
| DP-09 | The data an agent or AI system can read is set for its task and listed in its grant ([AG-01](#ag-agent-authority)). It's narrower than everything its user can read. Reads outside the list are refused and recorded. Reduces the first of the three conditions in [AG-07](#ag-agent-authority). | E | For one agent deployment, list the data stores it can read. As the agent, request a store the user can open but the list doesn't include. Refused and logged. |
| DP-10 | The most sensitive fields (identity document numbers, payment details, health details, and others the organisation names) are encrypted or tokenised at field level. Keys are held in a separate service with separate administrators ([CR-03](#cr-credentials)), and every key use is recorded. | E | A database administrator's query on a sampled table returns ciphertext or tokens for those fields. The same administrator role is refused by the key service. Key-use records exist for the last day. |
| DP-11 | Test, development, analytics sandboxes and AI training or evaluation sets hold no real personal data, unless a recorded exception applies production-level controls. Synthetic or masked data is used otherwise. | E | Run a pattern search (email addresses, phone numbers, tax or identity numbers, card numbers) over one test database and one analytics or training workspace. Every hit is synthetic or covered by a recorded exception. |
| DP-12 | No interface lets an ordinary user export a whole top-label data set. Record access is rate-limited per user. Bulk exports, unusual queries and administrator reads of top-label data raise an alert that someone is assigned to act on. Uses the detections in [DR-08](#dr-detection-and-response). Network exit is [CT-02](#ct-containment). | E | As a standard user, try to export more than 1,000 records (proposal) from a top-label store. It's blocked, or an alert reaches a named person within one hour (proposal). An administrator read of a test record alerts. |
| DP-13 | Deletion reaches every copy: replicas, caches, search indexes, embeddings, AI memory, logs, exports and analytics stores. Backups have a fixed life (proposal: 90 days for stores holding personal data) and deletions are re-applied after any restore. Backup immutability is [RS-02](#rs-resilience). Removal from AI stores is [MS-04](#ms-model-and-ai-system-security) and [MS-08](#ms-model-and-ai-system-security). | E | Delete a seeded test record through the normal process. After one cycle, search the primary store, the search index, the vector store and the analytics copy. It's absent from all. Restore the latest backup to a test environment and show the step that removes it again. |
| DP-14 | Data released outside the organisation as de-identified, or combined with other organisations' data, passes a recorded re-identification review first. The review states the method and its settings, and includes a linkage attempt by someone independent of the team that prepared it. | C | For the most recent release, the review record names the method, the settings and the tester. The tester's notes show an attempt to link records to an outside data set, and the result. |

Stores flagged in DP-01 as needing to stay secret for ten years or more (proposal) go to the front of the post-quantum plan in [CY-05](#cy-cryptography), and are the first candidates for holding less.

---

## Suggested sequence

If you're starting from little, this order respects the dependencies in [Layer 1](1-principles.md#how-the-principles-interact):

1. **First 30 days:** AS-01, AS-03, AS-04, ID-01, ID-05, CR-04, RS-02, VR-04, and HD-02 to HD-04, which cost almost nothing.
2. **Next quarter:** ID-03, CR-01, CR-02, CT-02, VR-01 to VR-03, RS-03, AC-01, AC-02.
3. **Before any AI tool handles organisational data:** MS-01 to MS-04.
4. **Before any agent goes to production:** ID-04, all of AG, CR-05, CT-06, AC-04.
5. **Before any self-hosted or self-built AI system goes to production:** MS-05 to MS-11.
6. **Data, alongside the rest:** DP-04, DP-05 and DP-06 in the first 30 days, which are cheap. DP-01, DP-03, DP-07 and DP-08 next quarter. DP-06 again before any AI assistant is switched on. DP-09 before any agent goes to production.
7. **Detection and response:** DR-01 to DR-04 in the first 30 days: they're decisions and phone calls. DR-05 to DR-07 next quarter. DR-08 to DR-13 before any agent goes to production.
8. **Then:** CY-01 onward, EC, the rest of RS, and the C-tier items.
