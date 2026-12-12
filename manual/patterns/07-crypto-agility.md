# Pattern 07: Cryptographic agility

Principle: [P7](../1-principles.md#p7-keep-cryptography-swappable) · Controls: [`CY-`](../3-controls.md#cy-cryptography)

## In one line

Know where cryptography lives, keep algorithm choice out of application code, and be able to roll a change through automation.

## The problem

Three independent ways your cryptography can fail:

| Threat | What fails | Timing |
|---|---|---|
| Quantum computers | Today's public-key algorithms (RSA, elliptic curve) | Uncertain. Data captured now can be decrypted later. |
| AI-assisted cryptanalysis | Potentially any algorithm, including newer ones | Unknown. Treat as a reason not to bet on a single scheme. |
| Implementation flaws | Libraries, protocols, key management | Now. This is the most likely of the three. |

Current agency advice is to keep moving to post-quantum standards. No published research is known to break them. The design point is that you'll probably have to change again, at a time you don't choose.

## The design

- **Inventory.** A cryptographic bill of materials: which algorithms, key sizes, libraries, protocols and certificates are used where, and what data they protect for how long.
- **Abstraction.** Applications call a vetted library or platform service by purpose ("sign this", "encrypt for recipient") rather than by algorithm. Algorithms are configuration.
- **Negotiation.** Protocols and data formats carry algorithm identifiers and versions, so old and new can coexist during migration. Guard against downgrade.
- **Hybrid for transition.** Combine a classical and a post-quantum algorithm for key exchange, so a break in either alone doesn't expose the session.
- **Automated lifecycle.** Certificates and keys are issued, rotated and revoked by automation. If rotation is a manual project, agility is fiction.
- **Prioritise by data lifetime.** Long-lived secrets (health, identity, legal, state) and long-lived trust anchors (root keys, firmware signing) move first.

## Decisions you have to make

- **Order of migration.** Key exchange first (harvest-now-decrypt-later), signatures second, with firmware and root-of-trust signing brought forward because they're slow to change.
- **Hardware and embedded systems.** Devices that can't be updated set your real deadline. Find them early.
- **Performance and size.** Post-quantum keys and signatures are larger. Test constrained paths: handshakes, tokens in headers, smart cards.

## How it goes wrong

- Algorithm names hard-coded across hundreds of services.
- Home-grown cryptography or proprietary schemes.
- Certificates rotated by calendar reminder.
- Inventory covers TLS and misses everything else: tokens, stored data, backups, code signing, device firmware.
- Hybrid mode enabled with silent fallback to classical-only.
- Waiting for certainty before starting the inventory.

## Standards to reach for

- NIST FIPS 203 (ML-KEM), FIPS 204 (ML-DSA), FIPS 205 (SLH-DSA).
- Hybrid key exchange in TLS 1.3: X25519MLKEM768 (X25519 with ML-KEM-768), RFC 10024, built on the design in RFC 9954.
- CycloneDX CBOM for cryptographic inventory.
- ACME for automated certificate management.
- National migration guidance: NZISM, ASD, UK NCSC and NIST timelines.
