# Pattern 11: Deception-resistant processes

Principle: [P11](../1-principles.md#p11-design-so-one-fooled-person-cant-cause-serious-harm) · Controls: [`HD-`](../3-controls.md#hd-human-deception)

## In one line

For any action that could cause serious harm, the process demands proof that doesn't depend on one person believing what they see, hear or read.

## The problem

Good architecture authenticates the person at the keyboard. It doesn't check whether what that person believes is true. A finance officer signed in with a passkey can still pay a fake supplier. A help-desk analyst with the right permissions can still reset the wrong person's account.

Three things make this worse now:

1. **Recognition has stopped working as proof.** In lab studies people detect synthetic voice, video and text somewhat better than chance at best. In one, listeners took a cloned voice for the real speaker about four times in five. A familiar voice or face on a call proves nothing.
2. **Training has a small effect.** Large field studies found little benefit from the usual phishing training, and one found voluntary embedded training made staff more susceptible. It's worth doing for reporting. It can't be the main control.
3. **Tailored deception is cheap.** AI writes a convincing, personalised lure for cents, in any language, at any volume.

The documented losses share a shape. One person, or one call, was enough: a payment approved after a fake video meeting, a password reset after a confident phone call, a remote hire who passed every interview. Evidence is in [evidence/research/human-deception.md](../../evidence/research/human-deception.md).

Most of this fraud still works without AI. The design answer is the same either way.

## The design

Sort requests by consequence first. Most requests need no extra friction. A short list does.

| High-risk request | Why |
|---|---|
| New payee, or changed bank details for an existing one | Money goes to the wrong place and is hard to recall |
| Payment above a set amount, or outside the normal pattern | Size of loss |
| Password, passkey or MFA reset. New device enrolment. | Hands over an identity |
| Granting access or admin rights | Hands over systems |
| Payroll or contact-detail changes | Redirects money or future verification |
| Sending bulk personal or confidential data | Can't be undone |
| Hiring someone you've never met in person | Hands over an insider position |

For those, the process has six elements.

```mermaid
flowchart TD
    A[Request arrives: email, call, chat, video] --> B{On the high-risk list?}
    B -- No --> C[Normal handling]
    B -- Yes --> D[Stop. The inbound channel proves nothing.]
    D --> E[Verify on a second channel you chose: number on file, authenticated system, in person]
    E --> F{Verified?}
    F -- No --> G[Refuse and report]
    F -- Yes --> H[Second person approves, checking independently]
    H --> I[Cooling-off for new or changed payees]
    I --> J[Act. Record who verified, how, and when.]
```

- **Recognition isn't proof.** Voice, face on video, writing style, caller ID and email display name never count as authentication for a high-risk request. This applies to the chief executive too.
- **Second-channel verification, on a path agreed in advance.** The verifier starts the contact, using details held before the request arrived: a phone number on file, an authenticated internal system, or in person. Never a number, link or meeting invite supplied in the request.
- **Two people, independently.** A second person approves, and checks for themselves. Two people on the same fake call are one point of failure. The system enforces this (the bank's dual authorisation, a workflow tool), not a policy document.
- **Cooling-off.** New or changed payee details wait before the first payment. Deception relies on urgency. Delay gives the real party time to notice and the second check time to happen.
- **Authenticated request channels.** Inside the organisation, high-risk requests are raised in a system where the requester has signed in with phishing-resistant authentication ([pattern 02](02-identity.md)). A request that arrives by email, chat or call is an invitation to raise it properly, not an instruction.
- **Fast, blame-free stop.** Anyone can halt a payment or reset on suspicion. Everyone knows the bank's fraud line and the internal report route. Speed of reporting decides whether money comes back.

### Help desk and account recovery

Recovery is authentication ([pattern 02](02-identity.md), `ID-02`). The process detail:

- The analyst follows a path they can't override alone: proof with an existing authenticator, a pre-registered recovery code or contact, confirmation by the person's manager through an authenticated system, or repeat identity proofing.
- Resets for privileged accounts need a second staff member.
- After any reset, the account holder is notified on every channel on file, and the new credential has reduced rights for a short period.
- Outsourced help desks follow the same rules. Check the contract.

### Hiring people you never meet

- Verify identity against a government document through a proofing process built to resist injected or synthetic video, or in person, before any access is given.
- Ship equipment only to an address tied to the verified identity.
- Start new remote staff with minimal access. Widen it over time.
- Rely on containment ([pattern 05](05-containment.md)) to limit what a successful impostor can do.

### Approval prompts

An approval a person gives without reading is not a control. This applies to MFA pushes, consent screens and agent confirmations ([pattern 03](03-delegated-authority.md)).

- Make prompts rare. Pre-authorise routine, low-risk actions within limits so the prompts that remain mean something.
- Make each prompt specific: what, to whom, how much.
- Require the approver to do something that shows attention, such as entering a number shown on the sign-in screen.
- Measure how many approvals each person is asked for. A person asked fifty times a day is approving by habit.

### What training is for

Keep it, and change its job. Teach the process, not fake-spotting: which requests are high-risk, how to verify, how to report, and that nobody is in trouble for slowing down. Test the process with exercises. Don't score individuals on whether they clicked.

## Decisions you have to make

- **What's on the high-risk list, and the thresholds.** Too long and people route around it. Start with payee changes, large payments and credential resets.
- **Which second channel.** A callback to a number on file is the cheapest. It's weak if that number was changed recently or the phone is diverted. An authenticated portal is stronger and costs more. Decide per relationship.
- **How long the cooling-off is, and who can waive it.** A waiver that the requester can grant is no control. Decide who can, and make it visible.
- **How the second approver verifies.** Same evidence, or their own check? Their own check is the point.
- **What happens when the boss objects.** Decide in advance that verification applies to everyone and that waiting is always acceptable. Have the most senior person say so.
- **Shared secret words.** Cheap and useful for families and small teams. They leak and they get forgotten. Treat as a supplement.
- **Deepfake detection tools.** They can help a help desk or onboarding team. Detection is an arms race. Don't make a tool's "looks real" the deciding factor.
- **How suppliers and customers verify you.** Publish how you will and won't contact them, and how they can check.

## How it goes wrong

- The callback goes to the number in the email signature.
- The "number on file" was updated last week by the same attacker, with no check.
- Two approvers both rely on the same call, thread or forwarded email.
- Dual approval is policy, but the bank portal lets one person release payments.
- An urgent-payment exception exists, and the attacker's story is always urgent.
- Executives are exempt, so impersonating an executive works.
- The help desk is measured on speed of resolution only.
- Recovery is strong for staff and weak for contractors or the outsourced desk.
- Staff are disciplined for failing phishing tests, so they stop reporting.
- Approvals are so frequent that people accept them without reading.
- A video call is treated as stronger proof than a phone call. It isn't.
- The process covers payments and forgets payroll changes, gift cards and data exports.
- Controls exist on paper and have never been tested with a realistic attempt.

## Standards to reach for

- NIST SP 800-63-4, Digital Identity Guidelines (July 2025). SP 800-63A-4 for identity proofing, including controls against injected and forged media. SP 800-63B-4 for authentication and account recovery.
- WebAuthn / passkeys, so that staff requests and approvals come from a phishing-resistant sign-in.
- CISA guidance on phishing-resistant MFA and number matching for push approvals.
- CISA and partner advisory AA23-320A (Scattered Spider), for help-desk attack techniques to test against.
- ASD "Preventing business email compromise", and CERT NZ and Own Your Online guidance on business email compromise and invoice scams, for callback practice. Two-person approval for payments is long-standing financial control practice. No opened agency page was found that states it.
- UK NCSC and NCSC NZ guidance on help-desk password reset processes (2025).
- Email authentication: SPF, DKIM and DMARC. Reported as updated by the IETF in May 2026. Check the current RFC numbers before you cite them. It stops exact-domain spoofing only.
- Your bank's dual authorisation, payee verification (Confirmation of Payee in NZ) and payment-limit features. Turn them on.
- Content Credentials (C2PA) for provenance of media files *(emerging)*. It doesn't authenticate a live call.
- Authentication of people on live voice and video calls across organisations: no mature standard found. *(emerging)*
