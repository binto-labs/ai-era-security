# Pattern 02: Identity for people, workloads and agents

Principle: [P2](../1-principles.md#p2-give-every-person-machine-and-agent-its-own-identity) · Controls: [`ID-`](../3-controls.md#id-identity)

## In one line

Three kinds of actor, three kinds of identity, no sharing between them, and an identity provider defended as the crown jewels.

## The problem

Access decisions are only as good as the answer to "who is asking?". Shared service accounts, API keys pasted into config, and agents running under a staff member's own login all destroy that answer. And the identity provider itself is a prime target: compromise of a single sign-on platform exposes every system behind it.

## The design

| Actor | Identity mechanism | Proof |
|---|---|---|
| Person | Account in the identity provider | Passkey or hardware key (phishing-resistant) |
| Workload (service, job, container) | Identity issued automatically by the platform | Short-lived certificate or signed token tied to the workload |
| Agent | Its own registered identity, linked to the software it runs and the party accountable for it | Workload identity, plus a delegation from a principal ([pattern 03](03-delegated-authority.md)) |

Key rules:

- **An agent is never the user.** It doesn't borrow the user's session or password. It has its own identity and carries evidence of who it's acting for. Logs show both.
- **No human-style credentials for machines.** No passwords or static API keys for services. Use platform-issued identity (cloud workload identity, SPIFFE).
- **Protect the identity provider like nothing else.** Separate administration, hardware-backed admin sign-in, minimal plugins, fastest patch tier, its own monitoring, and a tested plan for when it's down or untrusted.
- **Recovery is part of authentication.** Account recovery and help-desk reset are the soft path. AI voice cloning makes "call the help desk" an attack. Recovery needs the same strength as sign-in.

## Decisions you have to make

- **How agent identities are registered and by whom.** Per deployment, per instance, or per task? Finer is safer and noisier. A reasonable start: one identity per agent deployment, with per-task delegations.
- **Break-glass access.** How do you get in when the identity provider is the thing that's compromised?
- **Federation.** Every trusted external identity provider extends your attack surface to theirs.

## How it goes wrong

- Agents run with a developer's personal token "for now".
- Strong sign-in, weak recovery.
- The identity provider is patched on the same slow cycle as everything else.
- Service accounts accumulate permissions and never lose them.
- Custom or proprietary cryptography in the authentication path. An AI assistant has been reported reverse-engineering one such component in minutes.

## Standards to reach for

- WebAuthn / passkeys for people.
- SPIFFE/SPIRE and cloud-native workload identity for services.
- IETF WIMSE *(emerging)* for workload identity across systems.
- OpenID Connect and FAPI 2.0 for high-value API access.
