# Small-organisation edition

*Up: [Layer 0: Start here](../0-start-here.md). For organisations of 1 to 50 people with no security staff: the owner or office manager, and the outside IT provider who supports them. Plain English. About 20 minutes.*

*Last reviewed: 12 December 2026. Status: first draft. The evidence behind it is in the [research brief](../../evidence/research/small-organisations.md), and the government sources there were checked against the originals on 12 December 2026. The rest still need checking. Letters and numbers like "A4" below point to findings in that brief.*

## Why a separate edition

The main manual assumes you have engineers. You don't. You mostly **buy** security from your email supplier, your accounting software and your IT provider. So this edition does two things for each rule: it says what you can do yourself in an afternoon, and it gives you the questions to put to the people you pay.

Three things to know before you start:

- **You are a target.** About half of New Zealand's small businesses say they met an online threat in a six-month period (brief, A1). Attackers use AI to try many organisations at once. Size doesn't hide you.
- **It's mostly about money and logins.** The common harms are stolen sign-ins, fake invoices and changed bank details. Ransomware is rarer but dearer (brief, A4, A5, A9).
- **A short list does most of the work.** The cyber agencies of New Zealand, Australia, the UK and Canada all give nearly the same few actions (brief, B1). The figures quoted for how well they work are large but soft (brief, B2, B4). We'd still do them first.

## The short version

Do these in order. If you stop after the first four, you've done the most valuable part.

| # | Do this | Effort | Rule |
|---|---|---|---|
| 1 | **Turn on two-step sign-in** for email, banking, accounting and anything with an "admin" login. Use a passkey where the service offers one. Otherwise an authenticator app. Codes by text only if nothing else is offered. | 1 to 2 hours to set up, then 15 minutes per person | 4 |
| 2 | **Turn on automatic updates** on every computer, phone, router and website. Replace or unplug anything that no longer gets updates. | 1 hour. Replacements cost money. | 6 |
| 3 | **Back up what you can't afford to lose**, keep one copy your everyday login can't delete, and restore one file to prove it works. | Half a day once, then 30 minutes each quarter | 9 |
| 4 | **Agree a payment rule.** Before paying a new account or a changed one, phone the supplier on a number you already had. Two people for large payments. | 30 minutes to agree. Free. | 11 |
| 5 | **Write one page listing what you have:** accounts, devices, who has access, which suppliers can get in. Close what you don't use. | 2 hours, then 30 minutes each quarter | 1 |
| 6 | **Give everyone their own login.** No shared passwords. Keep a separate admin account that isn't used for email or browsing. Use a password manager. | 2 to 3 hours | 2 |
| 7 | **Put the questions in this edition to your IT provider** and get the answers in writing. | A one-hour meeting | 8 |
| 8 | **Set house rules for AI tools:** business accounts only, training on your data switched off, a list of what never to paste, and no AI agent sends or pays without a person checking. | 1 hour | 3 |
| 9 | **Print a one-page "if something goes wrong" sheet:** who to call, how to cut off access, where the backups are. Keep a copy at home. | 1 hour | 9 |
| 10 | **Switch on sign-in alerts and activity history** in your email and accounting systems, and check you can read them yourself. | 30 minutes | 10 |

Items 1 to 3 match what every agency recommends first (brief, B1). Item 4 is there because payment fraud is the most common costly event, and two-step sign-in doesn't stop it (brief, A9, F1).

## Rule by rule

The rule wording is the same as in [Layer 0](../0-start-here.md). For each one: what to do yourself, what to ask, and where the engineering detail lives if your provider wants it.

### 1. Know what you have. Remove what you don't need.

**Do this yourself**

- Write the one-page list from the short version. Include: every online service you pay for, every device that connects to your network, every person with a login, every outside party who can get into your systems.
- Close accounts for people who've left. Do it the day they leave.
- Turn off old websites, test sites and web addresses you no longer use. Attackers' tools find these quickly (brief, C1, C3).
- Ask staff which apps and AI tools they've connected to work email or files. Remove the ones nobody needs.

**Ask your IT provider or supplier**

| Question | A good answer sounds like |
|---|---|
| "Can you give me a current list of every device and account you manage for us?" | "Yes, here it is, and it updates itself." Not "we'd have to put that together". |
| "Is anything of ours that manages our systems reachable from the open internet?" | "No. Remote management goes through a protected route with two-step sign-in." |
| "What do we have that no longer gets security updates?" | A named list with a date to replace each item. |

**Related controls:** [AS-01](../3-controls.md#as-inventory-and-attack-surface), [AS-03](../3-controls.md#as-inventory-and-attack-surface), [AS-04](../3-controls.md#as-inventory-and-attack-surface), [AS-05](../3-controls.md#as-inventory-and-attack-surface), [AS-06](../3-controls.md#as-inventory-and-attack-surface), [AS-07](../3-controls.md#as-inventory-and-attack-surface). The daily automated versions in AS-01 and AS-03 aren't realistic at this size. The one-page list and a yearly outside check are the equivalent.

### 2. Give every person, machine and agent its own identity.

**Do this yourself**

- One login per person. If a service only allows one login, keep its password in a password manager and share it through the manager, not by email or chat.
- Keep admin rights for a separate account. Use it only to change settings. Day-to-day work happens on an ordinary account.
- If you use an AI agent that acts for you, give it its own login where the service allows. Don't let it work as you.
- Agree how a password reset is proved. A voice on the phone isn't proof any more. Voices can be copied.

**Ask your IT provider or supplier**

| Question | A good answer sounds like |
|---|---|
| "Do your staff each have their own login to our systems, or do you share one?" | "Each technician has their own, with two-step sign-in. We can show you who did what." |
| "If someone rings you saying they're me and asks for a password reset, what do you do?" | "We call back on the number on file, or check through a second route. We never reset on a call alone." |
| "Who holds the top admin account for our email and files?" | "You do. We have our own separate admin accounts, and you can remove them." |

**Related controls:** [ID-01](../3-controls.md#id-identity), [ID-02](../3-controls.md#id-identity), [ID-04](../3-controls.md#id-identity), [ID-05](../3-controls.md#id-identity), [ID-08](../3-controls.md#id-identity).

### 3. Agents act only with explicit, narrow, revocable permission.

An AI agent is an AI tool that doesn't only answer questions. It does things: reads your inbox, books, sends, buys. Most small organisations are only starting to use these. The rule applies in full from the first day you do.

**Do this yourself**

- Start an agent with the least access that lets it do the job. Read-only first. One folder, not all your files.
- Don't let an agent send messages outside the organisation, pay, delete or change settings without a person approving that specific action.
- Know where the off switch is. For each agent or AI add-on, find the screen where you remove its access, before you need it.
- Only add AI tools, plug-ins and connectors from a short approved list. One person keeps the list.
- Set a spending limit where the tool has one.

**Ask your IT provider or supplier**

| Question | A good answer sounds like |
|---|---|
| "What exactly can this AI tool reach in our email and files?" | A specific list. "Only the shared sales folder, read-only." Not "whatever you can". |
| "Can it send, pay or delete without asking a person first?" | "No. It drafts and a person approves." Or a clear setting you can see. |
| "If it reads a document or email with hidden instructions in it, what stops it obeying them?" | "Limits outside the AI itself: it can't reach other data or send things out." Not "the AI is trained to ignore that". Agencies list hidden instructions as a known way to attack AI agents, and say never to give an agent broad or unrestricted access (brief, D3). |
| "How do I switch it off and remove its access?" | One place, one step, shown to you. |

**Related controls:** [AG-01](../3-controls.md#ag-agent-authority), [AG-03](../3-controls.md#ag-agent-authority), [AG-05](../3-controls.md#ag-agent-authority), [AG-06](../3-controls.md#ag-agent-authority), [AG-07](../3-controls.md#ag-agent-authority), [AG-08](../3-controls.md#ag-agent-authority), [AG-09](../3-controls.md#ag-agent-authority). You can't build most of these. You can refuse tools that don't offer them.

### 4. Make stolen keys useless.

**Do this yourself**

- Two-step sign-in everywhere it's offered. Start with email. Whoever controls your email can reset everything else.
- Prefer passkeys. A passkey only works on the real site, so a convincing fake sign-in page gets nothing. Codes from an app or a text can be captured by a fake page in real time (brief, counter-evidence).
- Use a password manager. Long, different password for every service. Never reuse the email password.
- Never put a password or a card number into an email, a chat, a shared document or an AI tool.
- Turn on spending alerts on cloud and AI services that bill by use.

Be clear about the limit. Two-step sign-in is strongly linked to fewer account break-ins (brief, B2, B3). It does not stop someone tricking you into paying a fake invoice. That needs the payment rule under rule 5.

**Ask your IT provider or supplier**

| Question | A good answer sounds like |
|---|---|
| "Which of our accounts still sign in with only a password?" | "None." Or a short list with a reason and a date. |
| "Can we use passkeys for email and files?" | "Yes, and we'll help each person set one up." |
| "Where do you keep the passwords you hold for us?" | "In a password manager with two-step sign-in, one login per technician." Not a spreadsheet or a shared note. |
| "If one of your staff leaves, how quickly do they lose access to us?" | "The same day, and we change anything they knew." |

**Related controls:** [ID-01](../3-controls.md#id-identity), [CR-04](../3-controls.md#cr-credentials), [CR-05](../3-controls.md#cr-credentials), [CR-07](../3-controls.md#cr-credentials), [CR-08](../3-controls.md#cr-credentials). Short-lived and device-bound keys ([CR-01](../3-controls.md#cr-credentials), [CR-02](../3-controls.md#cr-credentials)) are things your suppliers build. A passkey is the version you can buy.

### 5. Build in compartments. Control what leaves.

At this size you won't split networks into zones. The small version is: don't let one login open everything, and check before money or data goes out.

**Do this yourself**

- Check before money goes out. The payment rule is under [rule 11](#11-design-so-one-fooled-person-cant-cause-serious-harm).
- Give people access to the folders they need, not all of them.
- Put visitors and smart devices on the guest Wi-Fi.
- Don't do email and web browsing on an account with admin rights.

**Ask your IT provider or supplier**

| Question | A good answer sounds like |
|---|---|
| "If one staff laptop is taken over, what else can the attacker reach?" | "Only what that person could. Not the backups, not the admin settings." |
| "Are the accounts you use to manage us separate from the ones you use for your own email?" | "Yes. Separate accounts, separate sign-in." |
| "Would anyone notice if a large amount of our data was being copied out?" | An honest answer. "The system alerts on unusual downloads" is good. "Probably not" is at least true, and tells you to limit access harder. |

**Related controls:** [CT-08](../3-controls.md#ct-containment), [CT-02](../3-controls.md#ct-containment), [CT-06](../3-controls.md#ct-containment). Most of this section of the catalogue is for people who run their own servers.

### 6. Fix flaws at machine speed.

You can't fix flaws by effort. You fix them by turning on automatic updates and by owning less. Agencies say AI is shortening the gap between a flaw being found and being used, and expect more updates, more often (brief, C2).

**Do this yourself**

- Automatic updates on, for everything: computers, phones, browsers, the router, the website and its add-ons.
- Restart when asked. An update that's waiting for a restart isn't installed.
- Replace equipment when the maker stops updating it. Routers and remote-access boxes are the usual culprits.
- Decide now that your provider may take a system offline in an emergency without ringing you first. Put that in writing.

**Ask your IT provider or supplier**

| Question | A good answer sounds like |
|---|---|
| "When a serious flaw is announced in something we use, how soon is it fixed?" | "Within a day or two for anything facing the internet, and we tell you." A firm number, in the contract. |
| "Do you update our router, firewall and remote-access tools, or only the computers?" | "All of them. Here's the last date each was updated." |
| "If you can't fix something quickly, what do you do instead?" | "Switch it off or block it until we can." |
| "Who updates our website and its add-ons?" | A name. If the answer is "nobody", that's your first job. |

**Related controls:** [VR-02](../3-controls.md#vr-vulnerability-response), [VR-04](../3-controls.md#vr-vulnerability-response), [VR-10](../3-controls.md#vr-vulnerability-response). The time targets under VR-02 are for your provider to meet, not you. Ask them which row they commit to.

### 7. Keep cryptography swappable.

This rule mostly doesn't apply to you directly. You don't build the locks. Your suppliers do. The small-organisation version is: use products that are still being updated, because that's how new locks arrive.

**Do this yourself**

- Keep updates on (rule 6). That's how your devices get stronger protection when the old kind is retired.
- Turn on the built-in disk protection on laptops and phones, so a lost device is a nuisance and not a data breach.
- Make sure your website shows the padlock. If it doesn't, ask whoever runs it.
- Note any old equipment that can't be updated at all: door systems, cameras, older machinery. Plan to replace it or keep it off the internet.

**Ask your IT provider or supplier**

| Question | A good answer sounds like |
|---|---|
| "Do you use any security methods you built yourselves?" | "No. Standard, widely tested ones only." |
| "What's your plan for moving to newer encryption as standards change?" | "Our main suppliers are handling it and we follow their updates." You're listening for awareness, not detail. |

**Related controls:** [CY-02](../3-controls.md#cy-cryptography), [CY-07](../3-controls.md#cy-cryptography).

### 8. Be able to cut anyone off, fast.

For you, "anyone" is mainly three groups: a staff member who leaves, an app or AI tool you connected, and your IT provider. The third is the hard one. They hold your keys, so you can't cut them off unless you've kept a key of your own.

**Do this yourself**

- Hold your own top admin login for email, files, your web address and your backups. In a sealed envelope or a password manager only the owner can open. Test it once a year.
- Make sure the web address, the email service and the software licences are registered in the organisation's name, not the provider's.
- Keep a list of every outside party with access, and how to remove each one.
- When someone leaves, remove access the same day. Work down the list from rule 1.

**Ask your IT provider or supplier**

| Question | A good answer sounds like |
|---|---|
| "If we had to end this arrangement tomorrow, could we lock you out and carry on?" | "Yes. You hold the top admin account, and here's the handover list." |
| "If you were broken into, how soon would you tell us?" | "Within hours, by phone, and it's in the contract." |
| "Which other companies do you use to deliver our service, and can they reach our systems?" | A named list. Not "a few partners". |
| "Can we suspend your access ourselves, right now, if we need to?" | "Yes, here's how." |

**Related controls:** [EC-07](../3-controls.md#ec-ecosystem-trust), [EC-08](../3-controls.md#ec-ecosystem-trust), [EC-09](../3-controls.md#ec-ecosystem-trust), [EC-06](../3-controls.md#ec-ecosystem-trust). EC-07 assumes the supplier fits into your controls. At this size it's the other way round, which is why the questions matter.

### 9. Keep working while under attack.

**Do this yourself**

- Decide what must keep going: taking orders, paying staff, reaching customers. Write down how you'd do each for a week without your computers.
- Back up. Keep one copy that the everyday login can't change or delete: a cloud backup with that protection switched on, or a drive you unplug.
- Check that your online email and files are backed up too. Many people assume the supplier does it. Often they don't, or not for long.
- Restore something every quarter. One file is enough to start. A backup you've never restored is a guess.
- Print the "if something goes wrong" sheet. Phone numbers, account names, where the backups are. Keep it somewhere that isn't the office computer.

**Ask your IT provider or supplier**

| Question | A good answer sounds like |
|---|---|
| "If everything was encrypted tonight, how long until we're working again?" | A number of days, based on a test they've done. |
| "Could someone using our admin login, or yours, delete the backups?" | "No. They're locked for a set period and need a separate login." |
| "When did you last restore our data as a test, and can I see the result?" | A date in the last year and a short record. |
| "If your own systems were down, how would we reach you?" | A phone number and a named person, not only a ticket system. |

**Related controls:** [RS-01](../3-controls.md#rs-resilience), [RS-02](../3-controls.md#rs-resilience), [RS-03](../3-controls.md#rs-resilience), [RS-04](../3-controls.md#rs-resilience). A full timed restore of everything (RS-03) is the provider's job. Restoring one file is yours.

### 10. Keep records nobody can quietly change.

You won't build a tamper-proof log. Your suppliers already keep records. Your job is to make sure they're switched on, kept long enough, and readable by you.

**Do this yourself**

- Turn on sign-in alerts for email and banking: new device, new country, new forwarding rule.
- Find the activity history in your email, file and accounting systems. Check how far back it goes. Lengthen it if you can.
- Check mailbox forwarding rules now and then. A hidden rule that copies mail to a stranger is a classic sign of a break-in.
- Use accounting software that records who changed what, and don't share logins, or the record is useless.
- If you use AI agents, keep their history of actions switched on.

**Ask your IT provider or supplier**

| Question | A good answer sounds like |
|---|---|
| "How long are sign-in and admin records kept for our systems?" | A number, in months and not days, and longer for admin actions. |
| "Can I see what your staff did in our systems last month?" | "Yes, here's the report." |
| "Could someone with admin rights wipe those records?" | "Not without it showing, and copies are kept elsewhere." |

**Related controls:** [AC-01](../3-controls.md#ac-accountability), [AC-02](../3-controls.md#ac-accountability), [AC-04](../3-controls.md#ac-accountability), [AC-09](../3-controls.md#ac-accountability).

### 11. Design so one fooled person can't cause serious harm.

This rule matters more at your size than almost any other. Payment fraud is the most common costly event for small organisations, and it needs no break-in. Someone just has to believe an email, a call or a video. People can't reliably spot a copied voice or face, so don't ask them to. Give them a routine instead (see the [human deception brief](../../evidence/research/human-deception.md)).

**Do this yourself**

- **The payment rule.** Any new payee, or any change to bank details, gets a phone call to a number you already had. Not the number on the email or the invoice. Treat urgency as a warning sign (brief, F1).
- **Two people for large payments.** Set the limit in your bank's system so the bank enforces it, not just good intentions. If you're a sole operator, add a one-day wait before paying any new account.
- **Say it out loud, from the top.** The owner tells everyone: "If I ever ask for an urgent payment or a password by call, text or video, check with me another way first. You won't be in trouble for checking."
- **Write the short list** of requests that always get checked: new bank details, large payments, password resets, payroll changes, sending a lot of data.
- **Make reporting easy and blame-free.** If you've paid a fraudster, ring your bank at once. Speed matters more than anything else.

Your bank may check that an account name matches the number. That helps with mistakes. It doesn't cover every business banking system, and it won't catch a fraudster's account opened in a plausible name (brief, F2).

**Ask your IT provider or supplier**

| Question | A good answer sounds like |
|---|---|
| "If someone rings you claiming to be me and asks for a password reset, what happens?" | "We ring back on the number on file, or confirm with a second named person at your office. Nobody resets on a story alone." |
| "Can our bank account require two approvers above a limit?" (ask the bank) | "Yes, here's how to switch it on." |
| "How will you contact us about something urgent, and how do we know it's you?" | A set channel and a named person, agreed in advance. |

**Related controls:** [HD-01](../3-controls.md#hd-human-deception) to [HD-06](../3-controls.md#hd-human-deception). HD-02, HD-03 and HD-04 come first and cost almost nothing. The amounts and waiting periods in the catalogue are proposals.

### 12. Protect the AI itself.

You're unlikely to build or train AI. At this size the rule means: know which AI tools are in use, control what goes into them, and control who can change what they read. The practical steps are in [Using AI tools safely at this size](#using-ai-tools-safely-at-this-size) below.

**Do this yourself**

- Keep a short list of approved AI tools. Business accounts, not personal ones.
- Agree what never goes in: customer personal details, passwords, bank details, anything under a confidentiality agreement.
- If an AI tool answers from your documents, limit who can add or edit those documents. Whoever can write there can change its answers.
- Treat a document or web page the AI reads like an email from a stranger. It may contain instructions meant for the AI.

**Ask your IT provider or supplier**

| Question | A good answer sounds like |
|---|---|
| "Is our data used to train the AI, and how long are our prompts kept?" | A clear no on training, a retention period, and where it's written down. |
| "Which AI features are switched on in the software we already pay for?" | A list, and who decided. |
| "Who can change the instructions or the documents our AI assistant uses?" | Named people, and a record of changes. |

**Related controls:** [MS-01](../3-controls.md#ms-model-and-ai-system-security) to [MS-04](../3-controls.md#ms-model-and-ai-system-security). The rest of that family is for organisations that host or build AI.

### 13. Watch for trouble. Rehearse your response.

You won't have a security team watching screens. You don't need one. You need three things: alerts that reach a real person, a provider who is allowed to act, and a plan you've walked through once.

**Do this yourself**

- Find out where the warnings go. Sign-in alerts, antivirus alerts, backup failures, bank alerts. Make sure each reaches a person's phone or inbox, and a second person for when the first is away. A shared mailbox nobody opens doesn't count.
- Decide who's in charge if something happens, and who steps in if they're on holiday. Write both names down.
- Tell your IT provider, in writing, what they may do without ringing you first: lock an account, sign everyone out, cut a computer off from the network. At 2 am you want them to act, then tell you.
- Fill in the "if something goes wrong" sheet from rule 9 with the numbers for your IT provider, bank fraud line, insurer and the NCSC. Print it. Keep a copy at home.
- Know who you'd have to tell. If personal information is exposed and someone could be seriously harmed, you must tell the Privacy Commissioner and the people affected as soon as you practicably can. The Commissioner expects that within about three days. Your insurer and some customers will have their own deadlines.
- Once a year, spend an hour on a pretend incident. "It's Friday night. Our email has been taken over and invoices with new bank details have gone to customers. What do we do, in what order, and who does it?" Invite your IT provider. Write down what you'd change.
- If something does happen, keep notes as you go, and don't let anyone wipe a computer until the records have been copied.

**Ask your IT provider or supplier**

| Question | A good answer sounds like |
|---|---|
| "Who gets our security alerts, and who looks at them at night and on weekends?" | A named team or service, and an honest answer about hours. "Nobody until Monday" is a real answer. Then ask what happens automatically. |
| "If you saw one of our accounts being misused at 2 am, what would you do before you reached us?" | "Lock it and sign it out, then ring you." Not "send an email". |
| "How do I reach you out of hours, and how fast will someone answer?" | A phone number and a time in minutes, in the contract. |
| "Have you tested that our alerts actually arrive? Can we try one?" | "Yes, let's trigger a test now." |
| "Do you offer round-the-clock monitoring, or work with a service that does? What does it cost for our size?" | A price per person or device, and a clear list of what they'd do and not do. |
| "If we had a break-in, would you keep the records before rebuilding anything?" | "Yes. We export the sign-in and activity history first." |
| "If your own systems were broken into, how and when would we hear?" | A time in hours, and a named contact. See also rule 8. |

**Related controls:** [DR-01](../3-controls.md#dr-detection-and-response) to [DR-07](../3-controls.md#dr-detection-and-response). At this size DR-01 and DR-02 are mostly your provider's job and the questions above are how you check. DR-03 to DR-06 are yours. The evidence that paid monitoring services reduce losses for small organisations comes from the companies that sell them (brief, H3), so treat it as sensible, not proven. For the first hour of a real incident, see [When something goes wrong](#when-something-goes-wrong).

### 14. Keep less data. Guard what you keep.

You probably hold more than you think: old customer files, staff records, copies of driver licences, years of email. If someone breaks in, all of it goes with them, and you have to tell everyone in it. The Privacy Act already says not to keep personal information longer than you need it. At this size the rule means: keep less, know where it is, and check who can see it. Do this before you switch on any AI assistant, because the assistant will find whatever your sharing settings allow.

**Do this yourself**

- Write one page: what personal information you hold, where it lives (including email, laptops and each online service), and who can get at it. Add it to your list from rule 1.
- Stop keeping copies of identity documents. Check the licence or passport, note that you checked and the date, and delete the scan. Keep it only if a law says you must.
- Choose a keep-until rule for each kind of record and do a clear-out once a year. Ask your accountant which records the law makes you keep, and for how long.
- Close accounts and delete files for customers and staff who left long ago, once nothing requires you to keep them.
- Look at what's shared with "anyone with the link" or "everyone in the organisation" and turn off what shouldn't be.
- Before turning on an AI assistant, sign in as an ordinary staff member and search for "salary", "password" and a colleague's name. Fix what turns up first.
- Make sure you could list who to tell, and who would do the telling, if customer information were stolen.

**Ask your IT provider or supplier**

| Question | A good answer sounds like |
|---|---|
| "Is every laptop and phone encrypted, and can you show me?" | A report listing each device with encryption on. |
| "What can a brand-new staff account open on day one?" | A short list, and a test they've actually run. |
| "Can you give me a report of everything shared publicly or with the whole organisation?" | A report, and an offer to run it every quarter. |
| "How long do our backups keep things we've deleted?" | A number of days, and the same number every time you ask. |
| "When we leave a service, how is our data deleted, and will you confirm it in writing?" | A process and a written confirmation. |
| "Which countries is our customer information stored in?" | A list by service, not "the cloud". |

**Related controls:** [DP-01](../3-controls.md#dp-data-protection) to [DP-08](../3-controls.md#dp-data-protection). DP-09 onward is for organisations that deploy agents, build software or hold large sensitive data sets. For AI tools see also rule 12.

## Using AI tools safely at this size

Staff are already using AI assistants. Banning them mostly moves the use to personal accounts where you can't see it. Set a few rules and make the safe way the easy way. New Zealand and Australian agencies have published a joint guide for small businesses on this (brief, D1, D2).

**Accounts and settings**

- Use business accounts, bought by the organisation, with two-step sign-in. Not personal sign-ups.
- Turn off "use my content to improve the model" or its equivalent. Some tools train on what you type unless you say no (brief, D1). Check again after big updates. Settings move.
- Know where the supplier keeps your data and for how long. If you can't find out, don't put customer data in.
- Remove leavers from AI tools the same day as everything else.

**What never to paste**

| Never | Why |
|---|---|
| Passwords, access codes, card or bank details | Treat an AI chat like an email to a stranger. |
| Customer or staff personal details: health, money, identity documents, addresses | Your privacy duties still apply inside the tool. |
| Anything a client gave you in confidence | It isn't yours to share. |
| Unreleased accounts, payroll, contracts in negotiation | Hard to take back once it's out. |

If you need AI help with a sensitive document, strip the names and numbers first, or use a tool your provider has confirmed keeps data private.

**Limit what an agent can reach**

- Connect an AI tool to one mailbox or one folder, not everything.
- Avoid the risky combination: an agent that can read private data, can read things strangers send you, and can send things out. Any two is manageable. All three means a cleverly worded email could get it to leak your data.
- Review connected apps every quarter. Remove what isn't used.

**Check before it sends or pays**

- A person reads every AI-written message before it goes to a customer.
- An agent never pays, never changes bank details and never deletes without a person approving that exact action.
- Check facts and figures. AI tools state wrong things confidently.
- An AI-written reply to a payment request doesn't replace the phone call in rule 5.

**One page of house rules** is enough. Review it every six months.

## Choosing and checking an IT provider

Your IT provider (often called a managed service provider) is the most useful security purchase you'll make. They're also your biggest concentration of risk. They hold admin access to many customers, which makes them a prize. In 2026 attackers broke into providers' remote support tools and used them to reach the providers' customers. In one case 78 businesses had to be cut off at once (brief, E4, E5, E6).

So ask how they protect themselves, not only how they protect you. Put these to a new provider before signing and to your current one every year. Get answers in writing. The questions draw on government guides for buyers (brief, E1, E2, E3).

| Ask | Good answer | Bad answer |
|---|---|---|
| Who is responsible for what? | A written list: what they do, what you must do, what nobody does. | "We look after everything." |
| How do your staff sign in to our systems? | Own login each, two-step sign-in, passkey or security key for admin work. | A shared admin password. |
| How do you protect your remote support tools? | Kept updated within days, not open to the whole internet, access logged. They can name the tool. | "It's secure." No detail. |
| Do you keep our systems separate from your other customers'? | Separate admin accounts per customer. A break-in at one doesn't open the rest. | One master login for all customers. |
| What can your staff see and do in our systems? | Only what the job needs. Access to more is requested and recorded. | Full access for everyone, always. |
| How fast do you apply security updates for us? | A number of days in the contract, shorter for anything facing the internet. | "When we get to it." "Monthly." |
| Can you delete our backups? | No. They're locked, and a separate login is needed. | "Yes, but we wouldn't." |
| When did you last test restoring a customer's data? | A recent date and a willingness to test yours. | "We've never needed to." |
| If you're attacked, when do we hear? | Within hours, by phone. Written into the contract. | "We'd let you know once we'd sorted it." |
| Have you had an incident? What changed? | A straight account and what they fixed. | "Never." Possible, but ask how they'd know. |
| Do you hold a recognised security certification, or follow a named standard? | Yes, with a current certificate you can check, or an honest "no, but here's what we do against the national guidance". | A logo with no certificate behind it. |
| Who else do you rely on, and can they reach us? | Named companies and what each can access. | "That's commercially sensitive." |
| Do we hold the top admin account and own our web address? | Yes, in your organisation's name. | Everything registered to the provider. |
| How do we leave? | A handover list, your data returned, their access removed, within a set time. | Vague, or a penalty for asking. |
| Do you carry cyber insurance? | Yes, and they can say roughly what it covers. | "We don't need it." |

You're not looking for perfect answers. You're looking for a provider who has thought about each question and tells you the truth. "We don't do that yet, here's our plan" beats a smooth "all covered".

One caution. A certificate or a completed checklist shows effort at a point in time. It isn't proof things work. The evidence that certified firms have fewer incidents is encouraging but not conclusive (brief, B4, counter-evidence).

## When something goes wrong

Don't wait until you're sure. Acting early on a false alarm costs an hour. Acting late on a real one can cost the business.

**First hour**

1. **Money first.** If a payment has gone to a fraudster, ring your bank's fraud line now. Use the number on your card or their website.
2. **Cut off the access.** Change the password on the affected account from a different device. Sign out all other sessions. If a device is acting strangely, disconnect it from the network. Don't wipe it.
3. **Ring your IT provider.** Use the phone. If your email is the thing that's broken into, don't use email to discuss it.
4. **Don't delete anything.** Leave messages, files and records as they are. They show what happened.
5. **Write down what you see and when.** Times, messages, names, amounts. A notebook is fine.
6. **Tell the people who could be hurt next.** If your email was taken over, warn customers and suppliers not to trust payment requests from you until you say so.
7. **Don't pay a ransom demand on the spot.** Get advice first.

**Who to call in New Zealand**

| Who | When | How |
|---|---|---|
| Your bank | Any payment or account fraud. First call. | The number on your card or statement. |
| National Cyber Security Centre (NCSC) | Any cyber incident. Reporting is free, and they can advise. | Report at [ncsc.govt.nz/report](https://www.ncsc.govt.nz/report/). Phone 0800 114 115, free within New Zealand, 7am to 7pm Monday to Friday, closed public holidays. |
| Own Your Online | Plain guidance for small businesses, from the NCSC. | [ownyouronline.govt.nz/business](https://ownyouronline.govt.nz/business) |
| Police | Someone is in danger or a crime is in progress: 111. Otherwise report through the NZ Police website. | [police.govt.nz](https://www.police.govt.nz/) |
| Office of the Privacy Commissioner | Personal information was exposed and it could cause someone serious harm. You must notify, as soon as you practicably can. Own Your Online says no later than 72 hours after you become aware. | The NotifyUs tool at [privacy.org.nz](https://www.privacy.org.nz/responsibilities/privacy-breaches/report-a-breach/) |
| Your insurer | If you have cyber cover. Many policies need early notice, and some provide a response team. | Your policy documents. |

Scammers have pretended to be the NCSC on the phone. If someone rings you claiming to be from an agency or your bank, hang up and call back on a number you looked up yourself.

**For Australian readers.** Report through ReportCyber at [cyber.gov.au/report](https://www.cyber.gov.au/report), or ring the Australian Cyber Security Hotline on 1300 CYBER1 (1300 292 371). Call your bank first for payment fraud. Privacy breach rules differ from New Zealand's: check with the Office of the Australian Information Commissioner. The Australian Signals Directorate publishes a small business handbook that covers the same first steps as this edition (brief, B1).

**Afterwards.** Ask one question: which rule would have stopped this, or made it smaller? Fix that one thing.

## What this edition leaves out

- **Anything you'd have to build.** Most of the control catalogue assumes you write software or run servers. If you do, read the [full controls](../3-controls.md).
- **Tricks aimed at people.** Fake voices, fake video calls, pressure from a "boss". Rule 11 here covers payments and resets. Hiring checks and customer-facing fraud are in [pattern 11](../patterns/11-deception-resistant-processes.md).
- **Protecting AI systems you build or train yourself.** See [pattern 12](../patterns/12-protecting-ai-systems.md). This edition only covers using AI tools made by others.
- **Legal advice.** Privacy law, contracts and sector rules (health, finance, education) add duties we haven't covered.
- **Insurance advice.** Insurers increasingly ask for the actions in the short version, but we found only sales material on exactly what they require (brief, B7). Ask your broker.
- **Product recommendations.** We don't name tools. Your provider should, and should explain why.
- **Proof.** The actions here are what the agencies agree on. The numbers behind them are weaker than they sound, and not every source has been checked in full. See the [research brief](../../evidence/research/small-organisations.md) for what's known and what isn't.
- **Staff training.** Agencies recommend it and we don't argue. We haven't said how, because we didn't find good evidence on what works at this size.
- **Businesses with special risks.** If you hold very sensitive data, run equipment that controls physical things, or supply a critical service, this edition is a floor, not a ceiling.
