# Pattern 12: Protecting AI systems as assets

Principle: [P12](../1-principles.md#p12-protect-the-ai-itself) · Controls: [`MS-`](../3-controls.md#ms-model-and-ai-system-security)

*Status: proposed. Not yet adopted. Evidence is in [evidence/research/securing-ai-systems.md](../../evidence/research/securing-ai-systems.md).*

## In one line

Treat the model, everything that shapes its behaviour, the machines that run it and the data you send through it as assets with an owner, a known origin, a controlled write path and a test before use.

## The problem

An AI system isn't one thing. It has four parts, and each fails differently.

| Asset | What it is | How it's attacked | What's new about it |
|---|---|---|---|
| **The model** | Weights, adapters, the files that hold them | A swapped or backdoored model. A model file that runs code when loaded. Theft of weights. Copying through the API by asking many questions. | You can't read a model to see what it will do. A clean scan doesn't mean clean behaviour. |
| **Shaping data** | Training and fine-tuning data, knowledge bases, agent memory, system prompts, guardrail settings | Poisoned documents. Planted memories. A quietly edited prompt. | Data acts like code. Whoever can write to these can change what the system does, without touching software. |
| **Infrastructure** | Inference servers, GPU clusters, notebooks, vector databases, gateways | Exposed with no sign-in. Hijacked for compute. Used as a way in. | Much AI tooling ships open by default and assumes a trusted network. |
| **Information in transit** | Prompts, uploads, logs, transcripts, embeddings, sent to your own or someone else's AI | Staff paste sensitive data into outside tools. Provider logs leak. Text is recovered from stored vectors. | A prompt is a copy of your data held by someone else. |

Most documented incidents so far are the ordinary kind: exposed servers, leaked logs, compromised packages. The laboratory results on poisoning and backdoors are strong but prevalence is unknown. Design for both, and don't spend the whole budget on the exotic end.

This page doesn't cover what an agent is allowed to do. That's [pattern 03](03-delegated-authority.md).

## The design

```mermaid
flowchart LR
    S[Outside sources: hubs, providers, datasets, documents] --> G[Admission gate: origin, format, signature, licence]
    G --> R[Internal registry: models, adapters, datasets, prompts]
    R --> E[Evaluation: quality and security tests]
    E --> P[Production: pinned versions, isolated serving]
    K[Knowledge sources and memory: owned, write-controlled] --> P
    P --> M[Monitoring: use, drift, extraction, config changes]
    U[Staff and applications] -->|data allowed for this tool| P
    U -->|data allowed for this tool| X[Approved outside AI services]
```

**1. Admit models like software, then go further.**

[Pattern 08](08-ecosystem-trust.md) already says to pin, verify and gate third-party models and tools. Add what's specific to models:

- **One way in.** Production pulls models and adapters only from an internal registry. Nothing downloads from a public hub at runtime.
- **Safe file formats only.** Formats that can run code when loaded are refused, or converted in a sandbox ([pattern 05](05-containment.md)) before admission. Scanners help. They've been bypassed repeatedly, so they aren't the control.
- **Record origin.** Publisher, version, hash, licence, base model and, where known, training data source. Verify a signature when the publisher offers one. Sign your own models and adapters at build.
- **Adapters and fine-tunes count.** A small add-on file can carry a backdoor. Treat it exactly like a full model.
- **Know the limit.** Provenance tells you who published a file and that it hasn't changed. It doesn't tell you the model is honest. That's what steps 3 and 5 are for.

**2. Control who can write to anything that shapes behaviour.**

- **Every source has an owner and a write list.** Training sets, fine-tuning sets, each knowledge-base source, memory stores, prompts.
- **Separate trusted from untrusted content.** Keep staff-authored policy apart from customer emails, web pages and tickets. Label origin on every chunk. Decide per use case whether untrusted content may be retrieved at all.
- **Make it removable.** You can delete a document or a memory and prove it no longer comes back in retrieval. You can rebuild an index from sources.
- **Carry permissions into retrieval.** The system returns only what the asking user could open directly. A vector store that flattens permissions is a data leak with a chat interface.
- **Memory is written under rules.** What may be remembered, from which inputs, for how long, and who can review and clear it.
- **Prompts and settings are code.** System prompts, guardrail settings, tool definitions and model version live in version control, change through review, and are checked against what's running. No secrets in them ([pattern 04](04-credentials.md)). Assume a system prompt can be read by users.

**3. Test before you trust, and again when anything changes.**

- A release gate with two parts: does it do the job, and does it fail safely. Security tests include injected instructions in retrieved content, attempts to pull out other users' data, and known-poisoned documents.
- Re-run on a new model version, a new data source, a changed prompt or a provider-side update.
- Pin model versions. If a provider changes a model under the same name, you should notice.
- For agents, [pattern 03](03-delegated-authority.md) and AG-11 already require adversarial testing. This extends the same habit to AI systems that only answer.

**4. Run AI infrastructure as hostile-by-default territory.**

[Pattern 05](05-containment.md) applies in full. The AI-specific points:

- Inference servers, model management interfaces, notebooks and vector databases are never reachable from the internet, and need sign-in inside the network too. Many don't by default.
- Some AI frameworks are only safe inside a closed network. Find out which before you deploy them, and isolate accordingly.
- Training and build environments get no production credentials and narrow egress.
- A vector store is classified at the level of the text it was built from. Embeddings aren't anonymised data.
- Prompts, transcripts and traces are sensitive records. Apply the same access, retention and deletion rules as the data in them ([pattern 10](10-accountability.md)).

**5. Protect the model in proportion to what it's worth.**

- **Using someone else's model:** nothing to protect here. Skip to step 6.
- **A fine-tuned or self-trained model:** it may embed the data it was trained on. Classify it at least as high as that data. Store weights encrypted, with few named people able to read them, no bulk export path and logged access.
- **A model you offer to others through an API:** sign-in per caller, rate and volume limits, and monitoring for bulk, systematic querying. Extraction through the front door needs no break-in.
- **A model that is the business:** use a published security-level framework for weights and pick a level against a named class of attacker.

**6. Decide what leaves, and what you require of whoever receives it.**

- **An approved list of AI tools**, with the classes of data each may receive. Easy to find. Discovery of unapproved tools is already AS-07.
- **Organisation accounts, not personal ones.** Sign-in through your identity provider, so access ends when employment does and settings are yours to set.
- **Know the terms.** For each provider: is your data used for training, how long is it kept, where is it processed, who are their suppliers, how fast do they tell you about a breach.
- **Don't rely on the promise alone.** For the most sensitive data, don't send it, or strip it first. A retention promise is a contract term, not a control.
- **Plan to leave.** Keep prompts, evaluation sets and configuration in your own hands so you can move. Know which AI dependencies are too concentrated to cut off ([pattern 08](08-ecosystem-trust.md), [pattern 09](09-resilience.md)).

### What a small organisation does

If you only use AI tools others run, steps 1 to 5 mostly don't apply. Step 6 does: a short approved list, organisation accounts, a rule for what may be pasted in, and a read of the provider's data terms.

## Decisions you have to make

- **Build, host or buy.** Self-hosting keeps data in and puts the infrastructure, supply-chain and patching burden on you. A hosted provider does the reverse. Decide by data sensitivity and by whether you can actually run the infrastructure well. Exposed self-hosted servers are one of the most common failures.
- **Open or closed knowledge base.** Letting the system retrieve from content anyone can write to is useful and is the poisoning path. Decide per source.
- **How much provenance is enough.** For a model from a major publisher with a signature, a hash and a registry entry may do. For an unknown fine-tune from a public hub, the honest answer may be "don't use it".
- **Whether memory is worth it.** Persistent memory helps users and gives an attacker somewhere to wait. If you keep it, scope it per user and make it reviewable.
- **Test depth.** A regression suite on every change is cheap. Independent red-teaming is not. Reserve it for systems where a wrong or leaked answer has consequences.
- **Which provider terms are deal-breakers.** Decide before procurement, not after staff are using the tool.
- **What you do when a provider changes the model.** Accept, re-test first, or hold on the old version while it's available.

## How it goes wrong

- A model server started for a trial is still running, open to the internet, months later.
- Models are pulled from a public hub at start-up, by name, with no pinning.
- The pipeline trusts a "scanned: clean" badge and loads a code-carrying format.
- Code and containers go through supply-chain checks. Models, adapters and datasets don't.
- The knowledge base indexes a shared drive that anyone, or any customer email, can write to.
- The vector store ignores document permissions, so the assistant answers with files the user couldn't open.
- The system prompt holds an API key or the only copy of a business rule, and is edited in a web console with no history.
- Evaluation was done once, at launch. The model, the prompt and the data have all changed since.
- Staff use personal accounts on outside AI tools because the approved one is worse.
- Transcripts and traces are kept forever in an analytics tool nobody classified.
- The security team is told the provider "doesn't retain data" and nobody has read the terms.
- A fine-tuned model built from customer records is stored as an ordinary build artefact.

## Standards to reach for

- ETSI EN 304 223 (baseline cyber security requirements for AI models and systems) and its implementation guide ETSI TR 104 128. A lifecycle structure to organise the work.
- NIST AI 100-2e2025 (adversarial machine learning taxonomy) for attack and mitigation vocabulary. A 2026 draft, SP 2400-102, appears to succeed it *(emerging)*.
- NIST SP 800-218A for secure development of generative AI, alongside the Secure Software Development Framework.
- NIST Cyber AI Profile (IR 8596, initial preliminary draft) and the NIST IR 8605 series of control overlays for SP 800-53, in initial public draft since December 2026 *(emerging)*. The overlay series was first announced as COSAiS and its drafts use a new title, so check the current name.
- Joint agency guidance co-sealed by NCSC-NZ: "Guidelines for secure AI system development" (2023), "Deploying AI Systems Securely" (2024), "AI Data Security" (2025), and "Engaging with Artificial Intelligence" (2024) for organisations that only use AI.
- OWASP Top 10 for LLM Applications (2026 edition) and MITRE ATLAS for threat modelling and test cases.
- RAND "Securing AI Model Weights" security levels, for organisations whose weights are a prime asset. Not opened at source during verification.
- OpenSSF Model Signing specification and CoSAI "Signing ML Artifacts" *(emerging)*, with Sigstore and SLSA from [pattern 08](08-ecosystem-trust.md).
- ISO/IEC 42001 for the management system. ISO/IEC 27090 for AI security threats *(emerging: newly published in late 2026, check status)*.
- EU AI Act Article 15 where high-risk systems are in scope. Application dates have moved, so check them.
- For NZ public sector: the GCDO Responsible AI Guidance for the Public Service.
