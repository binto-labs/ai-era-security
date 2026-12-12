# Layer 0: Start here

*Plain English. No background needed. Five minutes.*

## What changed

Breaking into computer systems used to need skilled people and a lot of time. AI now does much of that work. It doesn't get tired, it tries many things at once, and it's getting cheaper.

That changes three things:

- **Speed.** A newly found weakness can be attacked within hours, sometimes minutes. Most organisations take weeks to fix one.
- **Scale.** One attacker can run many break-ins at the same time. Small organisations are no longer too small to bother with.
- **Agents.** We're also putting AI agents inside our own systems, acting on our behalf. An agent with too much access is a risk even when nobody is attacking.

The old approach was: build a wall, wait for an alarm, fix things on a schedule. That's too slow now. The new approach is: assume something will get in, and design so that it can't do much, can't go far, and can't hide. Then make sure someone is watching and knows what to do.

## The fourteen rules

**1. Know what you have. Remove what you don't need.**
You can't protect a system you've forgotten about. Old, unused and unpatched systems are where most break-ins start.

**2. Give every person, machine and agent its own identity.**
No shared logins. If everything has its own name badge, you can see who did what and take one badge away without stopping everyone.

**3. Agents act only with explicit, narrow, revocable permission.**
An AI agent should carry a permission slip that says who it works for, what it may do, and for how long. Nothing more. And you can tear it up.

**4. Make stolen keys useless.**
Passwords and access keys will get stolen. Use keys that expire quickly and only work from the device they were issued to.

**5. Build in compartments. Control what leaves.**
Ships have bulkheads so one hole doesn't sink them. Split systems up so a break-in stays in one room. And watch the exits: an intruder needs to send things out.

**6. Fix flaws at machine speed.**
If attackers move in hours, a monthly fixing cycle loses. Automate testing and fixing, and agree in advance which fixes don't need a meeting.

**7. Keep cryptography swappable.**
The maths that keeps data secret may be weakened by new computers or new AI. Build so you can change the locks without rebuilding the house.

**8. Be able to cut anyone off, fast.**
A partner, supplier or agent you trust today may be compromised tomorrow. You need an off switch that works in minutes, everywhere.

**9. Keep working while under attack.**
Plan for services to go down. Have another way to do the important things, and practise recovering. A plan you haven't tested is a guess.

**10. Keep records nobody can quietly change.**
When something goes wrong you need to know what happened. Keep logs of actions where an intruder, or an agent, can't edit them.

**11. Design so one fooled person can't cause serious harm.**
A computer can now copy a voice, a face or a way of writing well enough to fool almost anyone. So don't count on people spotting fakes. For anything that matters, like paying money or resetting a password, check through a second route you already trust, and make it take two people.

**12. Protect the AI itself.**
An AI system can be stolen, swapped for a bad copy, or taught the wrong things. Know where your AI and the information it relies on came from, keep them locked up, and test before you trust. Be careful what you tell an AI that someone else runs: once it's sent, you can't take it back.

**13. Watch for trouble. Rehearse your response.**
Sooner or later something will get past your defences. Make sure someone is watching for the signs and can act straight away, even in the middle of the night, without waiting for permission. Decide now who does what, who you'll ring and who must be told, and practise it like a fire drill.

**14. Keep less data. Guard what you keep.**
Nobody can steal information you never collected or have already deleted. So only gather what you need, and clear out what you've finished with. Lock up the rest, know where every copy is, and let each person and each AI helper see only the part their job needs.

## If you only do three things

| If you are... | Start with |
|---|---|
| A small organisation | Rule 1 (turn off what you don't use, turn on automatic updates), rule 4 (passkeys or an authenticator app everywhere), rule 9 (a tested backup that's kept offline) |
| Building software | Rules 2, 4 and 6 |
| Deploying AI agents | Rules 3, 5 and 10 |
| Running an essential service | Rules 5, 8 and 9 |
| Paying bills or resetting accounts for others | Rule 11 (ring back on a number you already have before you pay a new account) |
| Holding customer or patient information | Rule 14 (stop keeping what you don't need, starting with copies of identity documents), rule 4, rule 9 |
| Using AI tools at work | Rule 12 (agree which tools are allowed and what may go into them), rule 1, rule 4 |

## Go deeper

Each rule has the same number in the next layer. For the reasoning and trade-offs, read [Layer 1: Principles](1-principles.md).
