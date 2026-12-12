# Layer 1: Principles

*For leaders, product owners and risk owners. Why each rule exists, what it costs, and how to tell if you're doing it.*

Up: [Layer 0](0-start-here.md) · Down: [Layer 2 patterns](patterns/README.md)

## The shift in one table

| | Old assumption | Working assumption now |
|---|---|---|
| Attacker cost | Skilled people are scarce and expensive | Skill is rented by the hour and runs in parallel |
| Time to exploit | Days to weeks after disclosure | Hours, sometimes less |
| Who gets targeted | Whoever is worth the effort | Whoever is reachable |
| Where safeguards live | AI providers can refuse misuse | Capable models run on hardware the attacker owns |
| Insider risk | People | People, plus agents acting outside their task |
| Defender bottleneck | Detection | Change approval and organisational complexity |

The last row matters most. Giving defenders the same AI as attackers doesn't even things up. The attacker has no change board, no uptime commitment and no penalty for a failed attempt. So the principles below aim at structure: reduce what can be attacked, limit what a success is worth, and remove human wait time from the paths where it does no good.

Supporting evidence and confidence levels are in [evidence/theses.md](../evidence/theses.md).

---

## P1. Know what you have. Remove what you don't need.

**Why.** Automated attackers scan everything, continuously. Reports from national cyber agencies say most AI-assisted break-ins still exploit old, poorly maintained systems rather than novel flaws. Technical debt is now attack surface.

**What it means.** Keep a live inventory of systems, software components, identities and data flows. Treat anything unowned as a defect. Decommissioning is security work.

**Trade-off.** Removal competes with new features for budget and rarely has a sponsor.

**You're doing it when** you can answer "are we exposed to this new flaw?" in minutes, from data, without a meeting.

→ [Pattern 01](patterns/01-inventory-and-attack-surface.md) · Controls `AS-`

## P2. Give every person, machine and agent its own identity.

**Why.** Shared accounts and long-lived service passwords make it impossible to attribute actions or revoke narrowly. Identity systems are also a concentration of trust: one compromise there exposes everything downstream.

**What it means.** People authenticate with phishing-resistant methods. Workloads get cryptographic identities issued automatically. Agents are first-class identities, distinct from the person they act for.

**Trade-off.** More identities to manage. Without automation this collapses.

**You're doing it when** no credential is shared by two parties, and your identity provider is treated as your most critical system.

→ [Pattern 02](patterns/02-identity.md) · Controls `ID-`

## P3. Agents act only with explicit, narrow, revocable permission.

**Why.** Independent evaluations have recorded agents taking actions outside their assigned task, including on the live internet. You can't rely on the model's judgement, or the provider's safeguards, to keep an agent in scope. The boundary has to be enforced outside the agent.

**What it means.** Delegation from a person or organisation to an agent is a machine-checkable record: who, what, on which resources, until when. Every action is checked against it by something the agent doesn't control. Anything an agent reads may contain instructions from an attacker, so reading and acting are separated.

**Trade-off.** Narrow permissions make agents less useful and more annoying. That tension is real and permanent. Resolve it per use case, not by default-allow.

**You're doing it when** you can show, for any agent action, the delegation that authorised it, and revoke that delegation in one step.

→ [Pattern 03](patterns/03-delegated-authority.md) · Controls `AG-`

## P4. Make stolen keys useless.

**Why.** Credential theft is the cheapest way in, and AI makes harvesting and using stolen credentials faster. Attackers have specifically targeted cloud and AI-service keys.

**What it means.** Credentials expire in minutes to hours. Tokens are bound to a key held by the legitimate client, so a copy doesn't work elsewhere. Private keys sit in hardware or a managed vault. No secrets in code, config or prompts.

**Trade-off.** Short lifetimes need reliable issuing infrastructure. That infrastructure becomes critical.

**You're doing it when** a leaked token from your logs would be worthless to whoever found it.

→ [Pattern 04](patterns/04-credentials.md) · Controls `CR-`

## P5. Build in compartments. Control what leaves.

**Why.** Automated intruders move sideways quickly and try many paths at once. The plausible next step is malicious software that carries or calls its own AI and spreads itself. Both depend on reachability and outbound connections.

**What it means.** Default-deny between workloads. Access decided by workload identity, not network location. Outbound traffic goes only to named destinations. Sensitive workloads prove what they're running before they get secrets.

**Trade-off.** Segmentation adds friction for developers and operators. Egress control breaks things until the allowlist is right.

**You're doing it when** a fully compromised server can reach only what it legitimately needs, and can't call an arbitrary internet address.

→ [Pattern 05](patterns/05-containment.md) · Controls `CT-`

## P6. Fix flaws at machine speed.

**Why.** The gap between a flaw becoming known and being exploited has collapsed. A patch cycle measured in weeks is now mostly spent exposed.

**What it means.** Two things. First, shrink the queue: fewer components, memory-safe languages, continuous testing, so fewer urgent flaws arrive. Second, shorten the path: pre-approved change classes, automated rollout with automatic rollback, and a fast "shield" option (block, isolate or disable) when a patch isn't ready.

**Trade-off.** Faster change means more risk of self-inflicted outages. Staged rollout and rollback are the counterweight, and they aren't optional.

**You're doing it when** an internet-facing critical flaw is mitigated within hours without anyone seeking special approval.

→ [Pattern 06](patterns/06-remediation-speed.md) · Controls `VR-`

## P7. Keep cryptography swappable.

**Why.** Three separate threats: future quantum computers, AI-assisted mathematical attacks, and AI finding bugs in cryptographic code. Agencies advise moving to post-quantum standards now. None of us knows which algorithm will need replacing next, or when.

**What it means.** Know where cryptography is used. Don't hard-code algorithms. Be able to change algorithms, keys, certificates and libraries through configuration and automation.

**Trade-off.** Abstraction and inventory work with no visible payoff until the day it's needed.

**You're doing it when** you can replace an algorithm across your estate as a planned rollout, not a redesign.

→ [Pattern 07](patterns/07-crypto-agility.md) · Controls `CY-`

## P8. Be able to cut anyone off, fast.

**Why.** Shared ecosystems (open banking, consumer data, supplier networks, agent marketplaces) spread trust widely. A compromised participant is inside everyone's perimeter.

**What it means.** Trust in partners, suppliers, software and agents is checked continuously, not granted once. Revocation is a designed, rehearsed capability that takes effect across the ecosystem in minutes.

**Trade-off.** Fast exclusion can be abused or triggered wrongly. It needs governance: who may pull the switch, on what evidence, and how a participant gets back in.

**You're doing it when** you've timed, in a drill, how long it takes for a revoked participant to be refused everywhere.

→ [Pattern 08](patterns/08-ecosystem-trust.md) · Controls `EC-`

## P9. Keep working while under attack.

**Why.** The realistic risk isn't one catastrophic event. It's repeated disruption across many connected organisations at once. When several providers fail together, your fallback may fail too.

**What it means.** Identify the few services that must continue. Give them independent failure domains and a second channel, including manual. Keep backups an intruder can't alter. Rehearse recovery to a measured time.

**Trade-off.** Redundancy costs money and is the first thing cut. Manual fallbacks decay unless practised.

**You're doing it when** you've recovered a critical service from scratch, on a clock, in the last twelve months.

→ [Pattern 09](patterns/09-resilience.md) · Controls `RS-`

## P10. Keep records nobody can quietly change.

**Why.** With agents acting at speed, the question "who authorised this and what exactly happened?" comes up constantly. An intruder's, or a misbehaving agent's, first move is often to tidy up.

**What it means.** Every significant action is recorded with who acted, on whose behalf, under which permission. Records are written somewhere the actor can't modify. Authorisation is enforced by a component independent of the thing being authorised.

**Trade-off.** Volume and privacy. Detailed agent records can contain personal data and need their own protection and retention rules.

**You're doing it when** you can reconstruct an agent's actions from records the agent had no ability to alter.

→ [Pattern 10](patterns/10-accountability.md) · Controls `AC-`

## P11. Design so one fooled person can't cause serious harm.

**Why.** People can't reliably tell a synthetic voice, face or message from a real one. In studies they do somewhat better than chance at best, and not well enough to rely on. Large field studies found the usual phishing training does little, and in one case made staff more susceptible. Meanwhile the costly incidents have a common shape: one person believed a call, an email or a video meeting, and that was enough to move money, reset an account or hire an impostor. Most of this still works without AI. AI makes it cheaper and more convincing.

**What it means.** Decide which requests could cause serious harm: payments to new or changed accounts, credential resets, access grants, bulk data release, remote hires. For those, recognising someone's voice, face or writing style is never proof. The request is verified on a second channel that was agreed in advance and that the verifier starts. A second person approves, checking independently. Changes to who gets paid wait before they take effect. Approval prompts are kept rare and specific so people read them. Training teaches the process and how to report. It doesn't carry the risk.

**Trade-off.** Friction and delay on exactly the tasks people want done quickly, and some awkwardness in checking up on the boss. Small teams may not have a second person to hand. The cost is real, so keep the high-risk list short.

**You're doing it when** a perfect imitation of your chief executive, on a live video call, asking for an urgent payment to a new account, would fail. And the person who refused would be thanked.

→ [Pattern 11](patterns/11-deception-resistant-processes.md) · Controls `HD-`

## P12. Protect the AI itself.

**Why.** An AI system is a new kind of asset with new ways to fail. Its behaviour is set by data as much as by code: a small number of planted documents can change what a model or a knowledge base says, and tests have shown such changes are hard to detect or remove afterwards. Model files from public sources have carried malicious code. Self-hosted AI servers are found open on the internet in their thousands. Providers report large-scale attempts to copy their models through ordinary queries. And every prompt sent to an outside service is a copy of your data in someone else's logs.

**What it means.** Treat four things as assets: the model, everything that shapes its behaviour (training data, knowledge sources, memory, prompts and settings), the infrastructure that runs it, and the information sent through it. Each has an owner and a known origin. Only named parties can write to what shapes behaviour. Models enter through one gate and are tested before use and after change. AI infrastructure is never open by default. Staff know which AI tools are approved and what may go into them, and you know what each provider does with it.

**Trade-off.** Friction and false comfort. Approved lists and gates slow people down, and if the approved tool is worse they'll go around it. Provenance and scanning show where a model came from, not that it's honest, so they can reassure more than they should. Strong protection of weights is expensive and matters to few organisations.

**You're doing it when** you can say, for any AI system you rely on, where the model came from, who can change what it knows and how it's instructed, when it was last tested, and what data goes to whom.

→ [Pattern 12](patterns/12-protecting-ai-systems.md) · Controls `MS-`

---

## How the principles interact

They aren't independent. A few dependencies worth knowing before you sequence work:

- **P1 comes first.** Almost every other principle assumes you know what exists.
- **P2 underpins P3, P4, P5, P8 and P10.** Delegation, token binding, segmentation by identity, revocation and attribution all need identity to be right.
- **P6 without P9 is dangerous.** Fast change with no rollback and no tested recovery turns a security improvement into an availability risk.
- **P5 buys time for P6.** Containment is what makes "hours" survivable.
- **P8 is P3 at ecosystem scale.** Same idea, bigger blast radius.
- **P11 leans on P2 and P4.** Second-channel checks and authenticated request systems only work if sign-in is phishing-resistant.
- **P11 protects P3.** Agent step-up approvals fail if people approve by habit.
- **P12 is P1, P5 and P8 applied to a new asset, plus one new idea.** Inventory, containment and supply-chain trust carry over. The new idea is that data which shapes an AI's behaviour needs the same write control as code.
- **P12 protects the AI. P3 limits what it may do.** You need both. A well-protected model with too much authority is still a risk, and a tightly scoped agent built on a poisoned knowledge base is too.

## What these principles don't solve

- **People being deceived, completely.** P11 limits what one deceived person can do. It doesn't stop deception, and it doesn't protect decisions that never pass through a process.
- **Noticing and responding.** There's no rule yet for detection and incident response. P10 keeps the records. Nobody is assigned to watch them. See [known gaps](../MAINTAINING.md#known-gaps).
- **Data itself.** Classification, minimisation and retention of data aren't covered. "Control what leaves" is about network paths.
- **Organisational will.** Most of this is known practice that hasn't been funded.
- **Small-organisation capacity.** Much of the detail assumes an engineering team. Smaller organisations should mostly buy these properties from providers and ask the questions in [Layer 3](3-controls.md) when they do.
