# Pattern 14: Data protection and minimisation

Principle: [P14](../1-principles.md#p14-keep-less-data-guard-what-you-keep) · Controls: [`DP-`](../3-controls.md#dp-data-protection)

*Status: proposed. Not yet adopted. Evidence is in [evidence/research/data-protection.md](../../evidence/research/data-protection.md).*

## In one line

Hold the least data you can, know where every copy is, and make each copy hard to read, hard to reach and easy to delete.

## The problem

The other patterns protect systems, identities and network paths. None of them asks whether the data should be there at all.

Three things make that question urgent.

**Theft has overtaken locking.** An attacker who copies data doesn't need to encrypt anything. The threat is publication. National agencies report data and credential theft as a growing focus, aimed at whoever holds the most personal information. A good backup ([pattern 09](09-resilience.md)) gets you running again. It doesn't get the data back.

**Old data makes breaches bigger.** In the large Australasian breaches, much of what was stolen was years old: identity documents collected once for a check, records of former customers, accounts nobody had used. The business had no use for it. The attacker did.

**AI changes who can use data, on both sides.**

| What's changed | Why it matters |
|---|---|
| Stolen data is cheap to sift | A model can read a million stolen files and pick out what will hurt most. Bulk theft used to be partly wasted effort. |
| Workplace AI assistants search everything a user can open | Permissions that were always too broad were hidden by obscurity. An assistant removes the obscurity. |
| An agent reads at machine speed | Whatever an agent may read, it can read all of, and can be tricked into sending on. Its read scope is the real perimeter. |
| New copies appear | Prompts, transcripts, traces, embeddings, agent memory, fine-tuned models. Each is a copy of the data, usually outside the retention schedule. |
| Pieces combine | Harmless fields joined across sources identify people or reveal what was meant to stay private. "Anonymous" data often isn't. |
| Captured data can wait | Encrypted traffic taken today may be readable when cryptography weakens ([pattern 07](07-crypto-agility.md)). Data you never held can't be captured. |

This page doesn't cover network egress ([pattern 05](05-containment.md)), what an agent may do ([pattern 03](03-delegated-authority.md)), or protecting models and knowledge bases ([pattern 12](12-protecting-ai-systems.md)). It covers the data those patterns move and guard.

## The design

```mermaid
flowchart LR
    C[Collect: only what the purpose needs] --> K[Know: register, owner, label, keep-until date]
    K --> G[Guard: encrypt, separate keys, protect fields]
    G --> A[Access: by need and purpose, people and agents]
    A --> W[Watch: bulk reads, exports, odd queries]
    K --> D[Delete: every copy, on schedule, provably]
    X[Copies: backups, test, analytics, logs, AI stores, suppliers] --> K
```

**1. Collect less.**

- Every field has a purpose someone can state. If nobody can say why it's collected, stop collecting it.
- Verify, then discard. If you need to check an identity document, record that you checked and when. Don't keep the scan unless a law says to.
- Prefer a derived fact to the raw one: "over 18" in place of a date of birth, a token in place of a card number.
- Decide this at design time. It's far cheaper than deleting later.

**2. Know what you hold and where.**

- A register of data stores: what's in each, why, who owns it, where it lives, how sensitive it is, how long it's kept, and how long it must stay secret. This extends the inventory in [pattern 01](01-inventory-and-attack-surface.md) from systems to data.
- Count the copies: backups, replicas, exports, spreadsheets, email attachments, test databases, analytics stores, logs, search indexes, embeddings, AI memory, and anything a supplier holds.
- Labels people will actually use. Three or four, no more. The top label comes with a plain list of what counts and where it may live. A scheme nobody applies protects nothing.

**3. Set a keep-until date, and delete.**

- Each store has a retention period. Where a law sets a minimum (tax, employment, health, public records), write down which law. Where none does, the period is as short as the purpose allows.
- Deletion runs on a schedule, by automation where possible, and leaves evidence.
- Dormant accounts and abandoned applications are data too. Close them on a timer.
- Records kept for accountability ([pattern 10](10-accountability.md)) follow the same rule: keep what the purpose needs, for a stated time.

**4. Make deletion reach the copies.**

- Deleting the main record isn't deletion. The procedure covers replicas, caches, indexes, embeddings, AI memory, logs, exports and suppliers.
- Backups are the hard case. They should be unchangeable ([pattern 09](09-resilience.md)), so you can't edit them. Give them a fixed life, let them expire, and re-apply deletions after any restore.
- Where data is encrypted with its own key, destroying the key is a fast way to put every copy out of reach.
- For AI stores, [pattern 12](12-protecting-ai-systems.md) already requires that a document or memory can be removed and shown to be gone. A model trained on the data is harder: assume it can't be made to forget, and decide before training.

**5. Guard what's left.**

- Encrypt at rest everywhere: laptops, phones, removable media, databases, object stores, backups. This is the floor. It protects against a lost device or a stolen disk. It doesn't protect against someone signed in with access.
- For the most sensitive fields, protect the field itself: encrypt or tokenise identity numbers, payment details and health details inside the application, so the database and its administrators hold only ciphertext or tokens.
- Keep keys apart from data. A different service, different administrators, and every key use recorded. If one compromised account gets both, the encryption did nothing. Key storage is [pattern 04](04-credentials.md).
- Data in use: confidential computing can shield data from the platform operator while it's being processed. Treat it as extra depth for high-assurance work ([pattern 05](05-containment.md)), with known limits against an attacker with physical access.

**6. Give access by need and by purpose, to people and to agents.**

- Named groups, not "everyone". Review who's in them. Remove access when people move roles.
- No "anyone with the link" on sensitive data. Review organisation-wide and public sharing regularly.
- **Before turning on an AI assistant or organisation-wide search, test what an ordinary account can find.** If a new starter's account can pull up payroll, fix the permissions first. The assistant is doing what it was allowed to do.
- **An agent's read scope is set for its task, not copied from its user.** A person with access to everything rarely reads everything. An agent might. [Pattern 03](03-delegated-authority.md) limits what an agent may do and warns against combining private data, untrusted content and a way out. This pattern adds: shrink the private data it can see in the first place. Retrieval that respects source permissions is in [pattern 12](12-protecting-ai-systems.md).
- Purpose matters as well as identity. Data collected for one job isn't automatically available for another, including for training or testing an AI system.
- Administrators don't need to read the data they administer. Design so they can't, or so it raises an alert when they do.

**7. Limit and notice bulk movement.**

- No screen or interface that lets an ordinary user pull the whole data set. If the function doesn't exist, it can't be abused.
- Rate-limit record access to a little above what the job needs.
- Alert on bulk exports, unusual queries, and access with no matching case or ticket. Records and baselines are [pattern 10](10-accountability.md). Outbound network limits are [pattern 05](05-containment.md).
- Data loss prevention tools help spot accidents and careless sharing. The evidence that they stop a determined thief is thin. Use them as a tripwire, not as the wall.

**8. Keep real data out of places built for something else.**

- Test, development and training environments get synthetic or masked data. They're less protected than production, more widely accessed, and often forgotten.
- Analytics and reporting copies are in the register, with the same label as their source.
- De-identified data is still sensitive until someone has tested whether it can be re-identified. Removing names isn't enough. Formal methods such as differential privacy give a measurable guarantee and are still maturing in practice.

**9. Follow the data to third parties.**

- For every supplier that holds your data: what they hold, where, for how long, who their own suppliers are, and how they delete it when you leave. For AI services this is already in [pattern 12](12-protecting-ai-systems.md).
- Sending personal information overseas is a disclosure with its own legal test. Record the basis.
- When a contract ends, get deletion confirmed in writing. Being able to cut a supplier off is [pattern 08](08-ecosystem-trust.md).

**10. Be ready to say whose data it was.**

A breach of personal information that's likely to cause serious harm must be notified. You can only do that quickly if, for each sensitive store, you can list who's in it and how to reach them. Holding less makes this list shorter. Who is told, and when, belongs to incident response in [pattern 13](13-detection-and-response.md) (also proposed).

### What a small organisation does

Write one page listing where customer and staff information lives. Stop keeping copies of identity documents. Pick a keep-until rule and do a yearly clear-out. Turn on device encryption. Check what's shared with "anyone with the link". Before switching on an AI assistant, sign in as an ordinary user and search for "salary" and "password". Ask each supplier how they delete your data when you leave.

## Decisions you have to make

- **What "needed" means.** Someone has to own the answer for each data set. Analytics and AI teams will argue that more data is always useful. Decide who can say no.
- **Retention periods where the law is silent.** Shorter is safer and sometimes inconvenient. Pick a number, write the reason, and review it.
- **How many labels.** Fewer than you think. Two that are applied beat five that aren't.
- **Field-level protection versus simplicity.** Encrypting fields in the application breaks search, reporting and some integrations. Reserve it for the fields whose theft would hurt most.
- **Who holds the keys.** Provider-managed keys are simple and protect against lost disks. Your own keys add protection against the provider and add a way to lock yourself out.
- **Backup life versus the right to delete.** Longer backups help recovery. They also keep deleted data alive. Set one period and say so in your privacy statement.
- **Agent read scope versus usefulness.** A narrowly scoped agent asks for more or does less. Decide per task, and start narrow.
- **Whether to fix permissions before or after an AI assistant.** Before is slower. After is a data exposure you've chosen to find in production.
- **Which privacy-enhancing technology, if any.** Most organisations need none beyond masking and tokenisation. Use the heavier ones when sharing or publishing data, and get specialist review.

## How it goes wrong

- Identity documents scanned "for the file" and kept for fifteen years.
- A retention schedule exists. Nothing has ever been deleted under it.
- Former customers' records live on because nobody owns the decision to remove them.
- The main database is cleaned. The nightly export, the analytics copy and the test database aren't.
- Personal data in debug logs, abandoned application forms and caches.
- A five-level classification scheme that staff ignore, so everything is "internal".
- Disk encryption is on, and it's the only control. The intruder signs in as a user and reads everything in the clear.
- Encryption keys stored beside the data, readable by the same administrator account.
- A shared drive open to the whole organisation since a migration years ago. The AI assistant finds the salary spreadsheet in its first week.
- An agent runs with its user's full access and reads far more than the task needs.
- Prompts, transcripts and embeddings kept indefinitely, outside any schedule.
- "De-identified" data released with dates, postcodes and rare conditions intact.
- A supplier leaves with a full copy of the customer list and no deletion duty.
- A data loss prevention tool sends so many alerts that nobody reads them.
- Minimisation used as an excuse to delete records the law, or an investigation, needed.

## Standards to reach for

- **NIST Privacy Framework 1.1** (final, December 2026). Data processing management and disassociated processing are the closest match to this pattern.
- **NIST SP 800-53 Rev. 5**, control SI-12 and its enhancements, for limiting, minimising and disposing of personal information.
- **UK NCSC "Protecting bulk personal data"**: fifteen measures with a red, amber, green test for each. Old (2016, reviewed 2018) and still the most practical checklist found.
- **NIST SP 800-88 Rev. 2** (2025) for media sanitisation and cryptographic erase.
- **NIST SP 800-188** (2023) for de-identification and its limits. **NIST SP 800-226** (2025) for judging differential privacy claims.
- **ENISA** reports on data protection engineering (2022) and pseudonymisation techniques (2019).
- **OWASP Top 10 for LLM Applications**, the entry on sensitive information disclosure, and **MITRE ATT&CK** technique T1213 for threat modelling.
- **NCSC NZ Minimum Cyber Security Standards** (2025) for the asset and least-privilege floor. They don't cover retention or minimisation.
- **Privacy Act 2020 (NZ)**: principle 5 (security), principle 9 (don't keep longer than needed), principle 12 (disclosure overseas), principle 3A (telling people about indirect collection, in force 1 May 2026), and Part 6 (notifiable breaches). The **Health Information Privacy Code 2020** and the **Biometric Processing Privacy Code 2025** where they apply.
- **Customer and Product Data Act 2025 (NZ)** where you're a data holder or accredited requestor. Certain storage and security failures are treated as breaches of principle 5.
- **Privacy Act 1988 (Australia)**, APP 11, where you operate there. A second tranche of reform was an exposure draft in late 2026 *(emerging)*.
- **GDPR** Article 5 (data minimisation, storage limitation) and Article 25 (data protection by design) as a reference model, and as law if you handle EU residents' data.
- Confidential computing and remote attestation *(emerging for general use)*, listed in [pattern 05](05-containment.md).
- Not verified for this page, so check before relying on them: NZISM and ASD Information Security Manual data controls, ISO/IEC 27701, PCI DSS for card data.
