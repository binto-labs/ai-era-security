# Pattern 09: Resilience and recovery

Principle: [P9](../1-principles.md#p9-keep-working-while-under-attack) · Controls: [`RS-`](../3-controls.md#rs-resilience)

## In one line

Decide what must keep running, give it somewhere independent to run, and prove you can rebuild it on a clock.

## The problem

Planning has usually assumed one incident, at one organisation, with everyone else available to help. The emerging pattern is correlated disruption: many organisations, sharing the same vendors and the same flaws, hit in the same week. Your fallback provider, your incident-response firm and your identity provider may all be busy or down at once.

## The design

**1. Name the minimum viable service.**

For each essential service: what's the smallest version that still meets the need? Paying staff, dispensing medicine, taking emergency calls, authenticating users. Design for that to survive.

**2. Independent failure domains.**

- The essential path doesn't share identity, network, cloud account, supplier or admin credentials with the rest, as far as that's practical.
- Map shared dependencies honestly. Two "independent" systems on the same identity provider aren't independent.
- Recovery tooling and communications sit outside the environment being recovered.

**3. A second channel.**

- Another way to deliver the service: a different digital channel, a phone line, a counter, paper.
- People need to know it exists and how to use it. Vulnerable users are hit hardest by digital-only failure.

**4. Recoverable state.**

- Backups that are immutable or offline, with credentials separate from production.
- Infrastructure defined as code, so rebuilding is a pipeline run.
- Restore is tested, timed and includes the identity system.
- Know what clean looks like: how you'd decide a restored system is trustworthy.

**5. Degrade deliberately.**

- Pre-planned modes: read-only, reduced features, queue-and-process-later, offline.
- Authority to enter each mode is delegated in advance ([pattern 06](06-remediation-speed.md), shielding).

**6. Rehearse.**

- Exercises that include losing the identity provider, a major supplier, and normal communications.
- At least one scenario where several things fail together.

## Decisions you have to make

- **How much independence to buy.** Full multi-provider redundancy is expensive and adds complexity that itself causes outages. Target the minimum viable service only.
- **Recovery time you'll commit to.** And whether the business has actually accepted the gap between that and what it expects.
- **Manual fallback capacity.** A paper process that handles 2% of normal volume is a triage tool, not a fallback. Say so.

## How it goes wrong

- Backups reachable with the same admin credentials as production.
- Recovery plan stored on the system that's down.
- Restore tested for one database, never for the whole service.
- Fallback channel depends on the same identity provider.
- Exercises scripted so they can't fail.
- Assuming outside help will be available during a national-scale event.

## Standards to reach for

- NIST Cybersecurity Framework 2.0 (Recover function) and SP 800-34.
- Sector operational-resilience requirements (for NZ financial services, RBNZ and FMA expectations).
- NCSC (NZ and UK) incident-management and exercise guidance.
