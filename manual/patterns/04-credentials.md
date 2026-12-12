# Pattern 04: Theft-resistant credentials

Principle: [P4](../1-principles.md#p4-make-stolen-keys-useless) · Controls: [`CR-`](../3-controls.md#cr-credentials)

## In one line

Assume every credential will be copied, and make sure the copy doesn't work.

## The problem

A bearer token or API key works for whoever holds it. They leak through logs, repositories, crash dumps, browser storage, agent context windows and compromised laptops. Automated attackers harvest and replay them in seconds. Keys for cloud platforms and AI inference services are a specific target, because they give the attacker free compute for the next attack.

## The design

Three properties, in order of value:

| Property | Meaning | How |
|---|---|---|
| **Sender-constrained** | The token only works alongside proof of a private key the legitimate client holds | DPoP, mutual-TLS-bound tokens |
| **Short-lived** | Minutes to an hour for access tokens. Issued on demand. | Automated issuance from workload identity |
| **Protected keys** | The private key can't be exported | TPM, secure enclave, HSM, cloud KMS |

Supporting rules:

- **No static secrets.** Where a third party forces one on you, wrap it: store it in a vault, expose it only to a broker that makes the call, rotate it automatically.
- **Secrets never enter a model's context.** An agent calls a tool. The tool or a proxy attaches the credential. The model never sees it, so it can't be tricked into revealing it.
- **Narrow audience.** A token is valid for one resource. A token for service A is refused by service B.
- **Detect leaks.** Scan repositories, logs and agent transcripts for credential patterns. Plant canary credentials that alert when used.

## Decisions you have to make

- **Token lifetime.** Shorter is safer and more load on the issuer. Decide what happens when the issuer is unavailable: fail closed for high-value actions.
- **Refresh tokens.** Long-lived by nature. Bind them to the client key. Rotate on use only where binding isn't possible.
- **Legacy.** Some systems only speak static keys. Put a broker in front and record the exception with an owner and an end date.

## How it goes wrong

- Short-lived access tokens, with a year-long unbound refresh token beside them.
- Keys in environment variables that every process and every agent tool can read.
- Tokens written to logs and traces.
- AI service keys treated as low-sensitivity "developer keys".
- One powerful credential used by a whole fleet of agents.

## Standards to reach for

- OAuth 2.0 DPoP (RFC 9449) and mutual-TLS certificate-bound access tokens (RFC 8705).
- FAPI 2.0 Security Profile.
- OAuth 2.0 Security Best Current Practice (RFC 9700).
- Cloud workload identity federation in place of exported service-account keys.
