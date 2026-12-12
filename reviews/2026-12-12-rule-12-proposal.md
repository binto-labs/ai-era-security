# Draft: rule 12, "Protect the AI itself"

*Proposal from the research agent, 12 December 2026. Sections (a) to (c) were merged into the manual in v0.2. Kept for section (d): the reasoning and the weakest parts of the case.*

Evidence: [evidence/research/securing-ai-systems.md](../evidence/research/securing-ai-systems.md). Pattern: [manual/patterns/12-protecting-ai-systems.md](../manual/patterns/12-protecting-ai-systems.md).

Merge text is in fenced blocks so links resolve from the destination file, not from here.

**Before merging, note two things.**

1. Page fetching was blocked while the evidence was gathered. Sources were read as search extracts only. Re-open the primaries listed in the brief before this becomes a rule.
2. The pattern page links to `#p12-protect-the-ai-itself` and `#ms-model-and-ai-system-security`. The link checker will fail until sections (b) and (c) below are merged.

---

## (a) Layer 0

For `manual/0-start-here.md`, after rule 11.

```markdown
**12. Protect the AI itself.**
An AI system can be stolen, swapped for a bad copy, or taught the wrong things. Know where your AI and the information it relies on came from, keep them locked up, and test before you trust. Be careful what you tell an AI that someone else runs: once it's sent, you can't take it back.
```

Suggested extra row for "If you only do three things", only if the editor wants one:

```markdown
| Using AI tools at work | Rule 12 (agree which tools are allowed and what may go into them), rule 1, rule 4 |
```

---

## (b) Layer 1

For `manual/1-principles.md`, after P11.

```markdown
## P12. Protect the AI itself.

**Why.** An AI system is a new kind of asset with new ways to fail. Its behaviour is set by data as much as by code: a small number of planted documents can change what a model or a knowledge base says, and tests have shown such changes are hard to detect or remove afterwards. Model files from public sources have carried malicious code. Self-hosted AI servers are found open on the internet in their thousands. Providers report large-scale attempts to copy their models through ordinary queries. And every prompt sent to an outside service is a copy of your data in someone else's logs.

**What it means.** Treat four things as assets: the model, everything that shapes its behaviour (training data, knowledge sources, memory, prompts and settings), the infrastructure that runs it, and the information sent through it. Each has an owner and a known origin. Only named parties can write to what shapes behaviour. Models enter through one gate and are tested before use and after change. AI infrastructure is never open by default. Staff know which AI tools are approved and what may go into them, and you know what each provider does with it.

**Trade-off.** Friction and false comfort. Approved lists and gates slow people down, and if the approved tool is worse they'll go around it. Provenance and scanning show where a model came from, not that it's honest, so they can reassure more than they should. Strong protection of weights is expensive and matters to few organisations.

**You're doing it when** you can say, for any AI system you rely on, where the model came from, who can change what it knows and how it's instructed, when it was last tested, and what data goes to whom.

→ [Pattern 12](patterns/12-protecting-ai-systems.md) · Controls `MS-`
```

Suggested additions to "How the principles interact":

```markdown
- **P12 is P1, P5 and P8 applied to a new asset, plus one new idea.** Inventory, containment and supply-chain trust carry over. The new idea is that data which shapes an AI's behaviour needs the same write control as code.
- **P12 protects the AI. P3 limits what it may do.** You need both. A well-protected model with too much authority is still a risk, and a tightly scoped agent built on a poisoned knowledge base is too.
```

---

## (c) Layer 3

For `manual/3-controls.md`, after the previous family.

```markdown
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
```

Notes for the editor:

- **Proposed numbers.** "Within 30 minutes" (MS-02) and "fewer than ten" (MS-13) are proposals with no evidence behind the specific figure.
- **Deliberately left out.** "Scan models for backdoors" isn't a control here. The evidence says detection is unreliable. MS-05, MS-06 and MS-11 carry that risk instead.
- **Not duplicated.** Agent permissions and tool allowlists stay in AG-. Signature and provenance checking of third-party artefacts stays in EC-05. AI assets in inventory stays in AS-06. Limiting which workloads reach model endpoints stays in CT-04. Compute monitoring stays in CT-10. Spend alerts on AI keys stay in CR-08.
- **Suggested sequence addition:** "Before any AI system handles organisational data: MS-01 to MS-04. Before any self-hosted or self-built AI system goes to production: MS-05 to MS-11."

---

## (d) Recommendation

### Rule or fold?

**My view: adopt it as its own rule, narrowly, with moderate confidence. It's a closer call than the topic's profile suggests.**

Against the four tests in the evolve-manual skill:

| Test | Result | Reason |
|---|---|---|
| 1. Distinct design idea, or a detail of an existing rule? | Partly distinct | About two thirds of the pattern is rules 1, 5 and 8 applied to a new asset. One idea is new: data that shapes behaviour (knowledge sources, memory, prompts) needs write control like code, and you can't inspect the result to confirm it's clean. No existing rule says that. |
| 2. More than one independent source? | Pass, with a caveat | Two Five Eyes joint documents, a European Standard, NIST, and several independent incident and research reports agree. The caveat: sources were read as search extracts, not in full. |
| 3. One plain sentence a non-technical reader would act on? | Pass | "Know where your AI came from, keep it locked up, test before you trust, and be careful what you tell someone else's." |
| 4. Would the manual be wrong without it? | Less complete, not wrong | Today the manual treats AI as an attacker's tool and as an agent to constrain. It doesn't treat it as something of yours that can be corrupted. `MAINTAINING.md` already lists this as known gap 7. |

Reasons to make it a rule:

- **Findability.** Folded, the content scatters across AS-, CT-, EC- and CR-. A team building its first AI feature won't assemble it. A team that only uses AI tools has no natural home for "what may we paste in".
- **The data-as-code idea doesn't fit elsewhere.** Rule 8 is about trusting parties. Rule 5 is about reach. Neither covers who may write to a knowledge base.
- **Governance has converged on this as its own subject.** There are now dedicated standards for it.

Reasons to fold instead:

- **Most real incidents are ordinary.** Open servers, leaked logs, compromised packages. Existing rules already describe the fix.
- **Rule count.** Each rule added dilutes the others. Layer 0 is meant to change yearly at most.

If the editor folds it, the map is:

| Content | Goes to |
|---|---|
| AI assets, exposed AI infrastructure, shadow AI | Rule 1 (AS-06, AS-07, AS-04 extended) |
| Isolation of serving and training, vector stores, weight storage | Rule 5 (CT-) |
| Model supply chain, formats, registry, provider terms and exit | Rule 8 (EC-05 extended, new EC- controls) |
| Knowledge-source write control, retrieval permissions, prompt integrity, evaluation | No good home. This is the argument for the rule. |

### The weakest part of the case

1. **Prevalence.** The AI-specific attacks with the most striking results (poisoning with 250 documents, knowledge-base corruption, memory injection, backdoored adapters) are laboratory demonstrations. No data on how often they happen in production was found. The rule rests on capability plus government guidance, not on a record of harm.
2. **Reach.** Weight theft and extraction matter to model developers. For an organisation that only uses AI, the realistic harm is data going to a provider and coming out somewhere else. The strongest evidence for that (a canary study showing prompts leaking from several providers despite retention promises) is `[unverified]`, seen only in press coverage.
3. **The controls can't deliver certainty.** There is no reliable way to prove a model isn't backdoored. The pattern is honest about that, but it means the rule's promise ("test before you trust") is weaker than it sounds.
4. **Verification.** No primary source was opened in full for this draft. By the repository's own invariant 8, that should be fixed before merge.

### Proposed replacement for the T4 note in `evidence/theses.md`

```markdown
### T4: Distillation, theft and replication

T4 bundles three strands. They have different evidence and matter to different people. Detail is in [research/securing-ai-systems.md](research/securing-ai-systems.md).

**Distillation and extraction through APIs.** Two frontier providers independently reported large-scale campaigns to copy their models through ordinary queries in February 2026, one citing millions of exchanges through thousands of fraudulent accounts `[vendor]`. A government statement to the same effect was reported second-hand `[unverified]`. Confidence that this is happening at scale: moderate to high. Confidence in attribution: low.

**Theft of weights and know-how.** Insider theft of AI trade secrets has been proven in court `[government]` `[incident]`. A published threat model judges state actors capable of stealing weights from most developers `[evaluation]`. No confirmed public theft of frontier model weights was found as of this review.

**Autonomous replication.** Component capabilities have been shown separately. A fully autonomous, self-hosting, self-spreading system on the public internet is **not established** as of this review.

**Caveat:** provider reports describe abuse of their own services and can't be independently checked. One provider states extraction is mainly a risk to model developers, not to ordinary users.

**Design consequence:** for most organisations T4 isn't about protecting their own weights. It means capability leaves provider control faster than expected (reinforcing T3), and it means the AI providers they depend on are high-value targets holding their data. P12 depends on it for organisations that train or offer models.

**Would weaken it:** evidence that providers detect and stop extraction before useful capability transfers, or independent audits showing weight security at frontier developers meets the higher published security levels.
```

Table row change: add P12 to "Principles that depend on it" for T4 (P5, P8, P12). Confidence stays Moderate. Trend stays "Concern rising".

### Proposed glossary terms

```markdown
| **Adapter** | A small add-on file that changes how a base model behaves, without retraining the whole model |
| **Backdoor (model)** | Hidden behaviour planted in a model that appears only when a particular trigger is present |
| **Data poisoning** | Planting content in the data a model learns from or looks things up in, to change what it does |
| **Distillation** | Training a new model to imitate another by using the other's answers as examples |
| **Embedding** | A list of numbers that represents the meaning of a piece of text, so similar text can be found. Not anonymised: text can sometimes be recovered from it. |
| **Fine-tuning** | Further training of an existing model on your own data |
| **Inference server** | The software and hardware that runs a model and answers requests |
| **Knowledge base (RAG)** | Documents an AI system searches at question time and uses in its answer. RAG stands for retrieval-augmented generation. |
| **Memory (agent)** | Notes an AI system keeps between conversations and reads back later |
| **Model extraction** | Copying a model's abilities by sending it many questions and learning from the answers |
| **Model registry** | An internal store of approved models with their origin, version and owner |
| **Model weights** | The numbers that make up a trained model. Whoever holds them can run the model. |
| **Shadow AI** | AI tools staff use for work without the organisation's knowledge or approval |
| **System prompt** | Standing instructions given to a model by whoever deploys it, before any user input |
| **Unsafe model format** | A way of saving a model that can run code when the file is opened |
| **Vector database** | A database that stores embeddings so an AI system can search by meaning |
```
