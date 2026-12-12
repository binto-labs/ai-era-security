# Pattern 13: Detection and response

Principle: [P13](../1-principles.md#p13-watch-for-trouble-rehearse-your-response) · Controls: [`DR-`](../3-controls.md#dr-detection-and-response)

Status: proposed. Evidence and how far each source was checked are in [evidence/research/detection-and-response.md](../../evidence/research/detection-and-response.md).

## In one line

Every alert has a named person who receives it, the authority to act on it, and a plan they have practised, at whatever hour it fires.

## The problem

The rest of the manual assumes something will get in and limits what it can do. It keeps records ([pattern 10](10-accountability.md)) and it recovers ([pattern 09](09-resilience.md)). Nothing in between says who notices, who decides and who acts.

Four things make that gap expensive now.

1. **Intruders move faster than alerts get read.** Vendor case data put the median time to discover an intrusion at 3 to 14 days, and the average time from first access to the first sideways move at about half an hour. The numbers come from companies that sell detection, from their own cases, and measure different things. They agree on direction. New Zealand's cyber agency says attacks now run "faster than businesses and organisations can detect and respond".
2. **The intruder is often signed in.** Stolen credentials and built-in tools leave no malware to find. What's left to detect is behaviour: a sign-in at an odd hour, a new forwarding rule, an account touching things it never touches.
3. **Tools aren't the usual failure.** Two government red-team reports found alerts that fired and weren't acted on, an operations centre buried in false positives, and an alert dismissed because nobody knew who owned the system.
4. **The decisions are hard to make for the first time at 2 am.** Who may disconnect the payroll server? Who rings the bank, the insurer, the regulator? What must be kept as evidence? Without answers agreed in advance, people wait for permission while the intruder works.

Agents add a fifth. An agent acting outside its task looks like a busy, legitimate user. It needs watching like one.

## The design

Six parts. A small organisation needs all six in miniature. A large one needs each as a function.

**1. Someone is watching, and you've decided when.**

Coverage is a decision. Make it on purpose and write it down.

| Model | What you get | What you give up |
|---|---|---|
| Business hours, in-house | People who know the systems | Nights, weekends and holidays. One vendor's case data, seen second-hand, puts most ransomware launches there. |
| Business hours, with automatic containment out of hours | Cover for the known-bad cases at all hours | Anything the automation doesn't recognise waits until morning |
| Managed detection and response, 24/7 | Trained people at all hours, who see patterns across many customers | They don't know your business. They need authority to act, in the contract, or they can only ring you. |
| In-house 24/7 | Both | Cost. One seat around the clock takes several people. |

Whichever you choose: every alert source has a named receiver and a time by which a person looks. An out-of-hours route exists and has been rung. The outside provider's authority to act is in writing: what they may do without asking, and what they may not.

**2. Detect behaviour, starting with identity.**

Records come from [pattern 10](10-accountability.md). This pattern decides what to look for in them.

| Look for | Examples |
|---|---|
| Identity changes | New sign-in method registered. Password or sign-in reset. New admin role. Re-enabled or long-idle account in use. |
| Sign-in behaviour | New device or country. Impossible travel. One address trying many accounts. Machine-tempo activity from a human account. |
| Mail and data | New forwarding or inbox rule. New third-party app consent. Bulk download or export. |
| Defence tampering | Logging switched off. Security software changed or stopped. Logs cleared. |
| Movement | A device talking to internal systems it never talks to. Admin tools used from an unusual place. |
| Agents | Actions refused by policy. Budget breaches. Tool use outside the agent's normal pattern. An agent active when its owner isn't. |
| AI traffic | Model endpoints called from workloads that shouldn't. Local inference or unexpected compute use ([pattern 05](05-containment.md)). |
| Tripwires | Decoy credentials, files or accounts that nobody legitimate touches ([`CR-08`](../3-controls.md#cr-credentials)). Cheap, quiet, and they need an owner like any other alert. |

Fewer, better alerts. Each one should carry enough context to be judged quickly: who, what, from where, and who owns the system. Combine weak signals instead of alerting on each.

**3. Prove the detections fire.**

A detection that has never fired is unproven, not healthy. Simulate the behaviour and follow the alert all the way to a person. Measure three things: did it fire, did someone receive it, how long until they acted. Retire or fix what fails. Protect the list of detections: it's a map of your blind spots.

**4. Pre-authorise the first moves.**

Decide in advance which containment actions need no approval, who may take them, and their limits. This is the same idea as shield actions for vulnerabilities ([pattern 06](06-remediation-speed.md)), applied to a live intrusion.

| Action | Typical authority | Why it's safe to pre-authorise |
|---|---|---|
| Lock one account. Revoke its sessions. | On-call person, or the provider | Reversible in minutes |
| Isolate one workstation | On-call person, the provider, or automation | Reversible. Affects one person. |
| Suspend an agent's grant | On-call person or automation ([pattern 03](03-delegated-authority.md)) | Reversible. Designed for it. |
| Block a sender, address or domain | On-call person | Reversible |
| Isolate a server, or many devices | Incident lead | Affects service. Needs a person. |
| Take an essential service offline | Named senior person, with a deputy | The business decision. Agree the criteria beforehand ([pattern 09](09-resilience.md), degraded modes). |

Automation may take the top rows by itself for clear signals. Give it limits: how many accounts or devices it may act on in an hour before it stops and calls a person, a list of systems it must never isolate, and an undo that has been tested. Roll out changes to detection rules and security agents in stages, like any other change. The largest outage in the evidence file was caused by a security product update.

**5. A plan people can find and follow.**

Short. On paper as well as on screen, and reachable when the main systems are down ([`RS-04`](../3-controls.md#rs-resilience)).

- **Roles.** Who leads. Who investigates. Who talks to staff, customers and the press. Who keeps the business running. The lead is not the hands-on technical person. Each role has a deputy.
- **Decision rights.** Who may shut what down, spend money and call in outside help, including out of hours.
- **Severity.** Three or four levels with examples, and what each triggers.
- **Contacts.** IT or security provider, incident response firm, insurer, bank fraud line ([pattern 11](11-deception-resistant-processes.md)), lawyer, national cyber agency, privacy regulator, sector regulator, key suppliers and customers. With phone numbers.
- **A second way to talk.** If email or chat is compromised, the intruder is reading it. Name the fallback.
- **Duties to tell people.** A table of who must be told, what triggers it, by when, and who decides. See the decisions below.
- **Evidence.** What to capture before anything is wiped: logs exported, a copy of affected machines where possible, and a running record of times, actions and decisions. Records and their integrity come from [pattern 10](10-accountability.md).
- **Playbooks** for the few likely cases: account takeover, ransomware, payment fraud, lost device, supplier compromise, an agent misbehaving.

**6. Rehearse, measure, learn.**

- Walk through a scenario at least yearly. Include the provider and whoever makes the business decisions. Include one at an awkward hour.
- Time it: how long to notice, to reach the lead, to decide, to contain.
- After every incident and exercise, write down what happened, what worked and what to change. Give each change an owner and a date. Feed missed detections back into part 3.
- Report to the national agency even when you've coped. It helps them warn others.

```mermaid
flowchart TD
    A[Signal: alert, staff report, outside tip] --> B{Known-bad and within automation limits?}
    B -- Yes --> C[Automatic containment. Person reviews after.]
    B -- No --> D[Named person triages within the set time]
    D --> E{Incident?}
    E -- No --> F[Close. Tune the detection.]
    E -- Yes --> G[Pre-authorised first moves. Start the record.]
    C --> G
    G --> H[Lead assigns roles. Preserve evidence.]
    H --> I[Notify: bank, insurer, agency, regulator, people affected]
    I --> J[Eradicate and recover: pattern 09]
    J --> K[Review. Fix. Retest.]
```

### AI in the watch room

AI is useful for sorting, summarising and correlating alerts. The evidence is mixed: vendor-run trials show large gains on single tasks, and an independent benchmark found AI triage missing 40% of attack alerts until a second, separate check was added. Three rules follow.

- **Log content is hostile input.** Usernames, web addresses and file names in logs are written by the attacker. A test showed instructions hidden there can make an AI analyst dismiss or misdescribe an attack. Keep raw log text apart from instructions. See [pattern 03](03-delegated-authority.md) on reading and acting.
- **Dismissal needs more proof than escalation.** An AI may raise an alert's priority alone. It doesn't close a high-severity alert, or take an irreversible action, without a person. Sample what it closed and check it.
- **Never the only control.** [`AC-10`](../3-controls.md#ac-accountability) applies. A defensive agent with power to isolate systems is an agent: give it a narrow grant, a budget and an off switch.

## Decisions you have to make

- **Coverage hours.** If nobody watches at night, say so and decide what automation does instead. An unstated gap is the dangerous kind.
- **Build, buy or both.** A managed service gives 24/7 cover most organisations can't staff. It also gives an outside party privileged access. Treat them as a supplier under [pattern 08](08-ecosystem-trust.md).
- **How much the provider may do unasked.** Too little and they ring an empty office. Too much and a mistake takes you offline. Start with reversible actions on single accounts and devices.
- **Time targets.** Time to a human look, and time to a containment decision, by severity. The targets in [`DR-`](../3-controls.md#dr-detection-and-response) are proposals. Set yours, then test whether you meet them.
- **Automation limits.** How many things an automatic action may touch before it stops. Which systems are off limits because isolating them is the hazard: safety systems, plant control, clinical systems.
- **Contain now or watch first.** Watching an intruder can reveal more. It also gives them time. Default to containing. Decide who may choose otherwise, with legal advice.
- **Who must be told, and when.** In New Zealand, a privacy breach likely to cause serious harm must be notified to the Privacy Commissioner and the people affected as soon as practicable. The Commissioner's stated expectation is 72 hours. Australia's scheme allows up to 30 days to assess a suspected breach, then requires notice as soon as practicable, and since May 2025 larger Australian businesses must report a ransomware payment within 72 hours. Financial firms, critical infrastructure and others have sector rules. Contracts and insurance policies add their own clocks. Get this table checked by a lawyer before the day. This page isn't legal advice.
- **Ransom.** Decide your position, who would decide on the day, and who you'd consult, before there's a demand.
- **Staff privacy.** Watching behaviour per person is workplace monitoring. Tell staff what's monitored and why, keep it proportionate, and agree it with whoever leads privacy ([`AC-09`](../3-controls.md#ac-accountability)).
- **What to share and with whom.** Agree in advance what goes to the national agency, peers and customers, and under what handling label.

## How it goes wrong

- Alerts go to a shared mailbox nobody reads.
- The person who gets the alert has no authority to act and can't reach anyone who does.
- A 24/7 service detects the intrusion at 1 am and can only send an email.
- Nobody can say who owns the affected system, so the alert is closed.
- So many false positives that the real one is dismissed.
- The baseline was taken after the intruder arrived, so their activity looks normal.
- Detections exist for malware and not for signed-in misuse.
- A detection broke when a log source changed, and nobody noticed for a year.
- The plan is stored on the system that's encrypted. The contact list is in the mailbox that's been taken over.
- The response is discussed in the email or chat the intruder is reading.
- Machines are wiped and rebuilt before anyone copies the logs.
- Automatic containment isolates the domain controllers, the plant network or half the laptops.
- A security tool update goes to every machine at once.
- An AI assistant summarises an attack as routine because the attacker's text told it to.
- The exercise is a slideshow, held at 10 am, with the provider absent.
- Legal notification is remembered on day five.
- The review produces a list of actions with no owners.
- The managed provider is itself compromised, and it holds admin rights to everything.
- Agents are left out of monitoring because they're "just automation".

## Standards to reach for

- NIST SP 800-61 Rev. 3, Incident Response Recommendations and Considerations for Cybersecurity Risk Management (April 2025). It replaces the older handling guide and maps response onto CSF 2.0.
- NIST Cybersecurity Framework 2.0 (February 2024): the Detect and Respond functions, and Improvement (ID.IM) for exercises and lessons.
- "Best practices for event logging and threat detection" (August 2024), led by ASD's ACSC with partner agencies including NCSC NZ and CERT NZ. For what to log, retention, protecting the log platform and behaviour-based detection.
- "Implementing SIEM and SOAR platforms" (May 2025), ASD's ACSC with NCSC NZ and partners. Executive and practitioner guides, and a priority list of logs. Only the NCSC NZ summary was read for this page.
- NCSC NZ Minimum Cyber Security Standards (October 2025): "Detect Unusual Behaviour" and "Response Planning". Written for government agencies. Usable by anyone as a maturity ladder.
- Own Your Online, "Create an incident response plan" (NCSC NZ). The right size for a small organisation.
- UK NCSC incident management collection (2019), "Building a Security Operations Centre" (2022) and "Effective steps to cyber exercise creation" (2020). The exercise guide is written for small to medium organisations.
- NIST SP 800-84 for test, training and exercise programmes. Dated 2006 and still the NIST reference.
- MITRE ATT&CK as the vocabulary for what to detect and for checking coverage. T1078 (Valid Accounts) is the place to start.
- FIRST CSIRT Services Framework v2.1 for what a response team does. FIRST Traffic Light Protocol 2.0 for labelling shared incident information.
- Privacy Act 2020 (NZ), notifiable privacy breaches, and the Privacy Commissioner's NotifyUs tool. In Australia, the Notifiable Data Breaches scheme and the ransomware payment reporting rules under the Cyber Security Act 2024. Seen through search extracts and summaries only. Check the current text.
- UK NCSC, "Managing the cyber risk of agentic AI" (August 2026), for bringing agents into monitoring and response. Interim advice *(emerging)*.
- Safe use of AI assistants and agents for alert triage: no standard found. Research preprints only *(emerging)*.
- Limits on automatic containment (how much it may do unasked): no standard found. The limits in this pattern are proposals *(emerging)*.
- Mandatory incident reporting for New Zealand critical infrastructure, and UK ransomware reporting: proposed, not law when checked in December 2026 *(emerging)*.
