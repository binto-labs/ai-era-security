# Benchmarks: the manual's time targets against opened frameworks

*12 December 2026. Scope: every numeric target in [Layer 3](../manual/3-controls.md). Companion to the [v0.1 review](2026-12-12-v0.1.md), which compared targets using search results only.*

## Summary

1. **Two of the three frameworks the manual leans on most could not be opened.** ASD's site (Essential Eight) dropped every connection. CISA's site (BOD 22-01, BOD 26-04, Performance Goals) answered "Access Denied". Their figures below are still the unverified ones from the v0.1 review.
2. **UK NCSC publishes a table that maps almost exactly onto VR-02.** It was not in the v0.1 review. It supports the 24-hour Baseline row and shows two Baseline rows are looser than published guidance.
3. **The 72-hour Baseline row is looser than NCSC NZ's two days.** Now confirmed on the primary. The v0.1 review said this from search results.
4. **The 7-day Baseline row for internal, known-exploited flaws is also looser.** UK NCSC says under 72 hours. NCSC NZ says two days where working exploits exist. The v0.1 review called this row "Tighter. Plausible." That was wrong.
5. **NZISM's two-day patching control is a SHOULD, not a MUST.** The v0.1 review recorded it as a MUST.
6. **No opened standard sets an access-token lifetime, an inventory freshness in hours, or a revocation delivery time.** CR-01, AS-01, EC-02 and VR-01 have no comparator. They stand as the manual's own proposals.
7. **CR-06 conflicts with FAPI 2.0.** The manual asks for refresh tokens to be rotated on use. FAPI 2.0 says authorisation servers "shall not use refresh token rotation except in extraordinary circumstances".

Nothing in `manual/3-controls.md` was changed. These are findings for the editor.

## How sources were read

| Marker | Meaning |
|---|---|
| **F** | Opened and read against the primary document on 12 December 2026 |
| **P** | Publisher's own page, seen through a search extract only (figures carried from the v0.1 review) |
| **S** | Secondary coverage only |

Long documents were opened and searched for lifetimes, timeouts and deadlines. They were not read cover to cover. Section numbers are the ones seen in the document.

| Framework | Version opened | Checked | URL |
|---|---|---|---|
| NCSC NZ Minimum Cyber Security Standards (Patching standard, and the NZISM controls it quotes) | 2025, v3 PDF. Page published 30 October 2025. | F | https://www.ncsc.govt.nz/assets/guidance/Documents/NCSC-Minimum-cyber-security-standards-2025-v3.pdf |
| NZISM | Not opened: `nzism.gcsb.govt.nz` is blocked. Control text read only as quoted in the NCSC NZ standards PDF. | F for the quoted controls only | As above |
| UK NCSC Vulnerability management guidance, "Policy: update by default" | Version 2.1, reviewed 1 May 2026 | F | https://www.ncsc.gov.uk/collection/vulnerability-management/guidance/policy-update-by-default |
| UK NCSC Vulnerability management guidance, "Responding to active exploitation of vulnerabilities" | Version 2.1, published 1 May 2026 | F | https://www.ncsc.gov.uk/collection/vulnerability-management/guidance/responding-to-active-exploitation |
| UK NCSC Cyber Essentials: Requirements for IT Infrastructure | v3.3, April 2026 | F | https://www.ncsc.gov.uk/sites/default/files/2026-11/Cyber-Essentials-Requirements-for-IT-Infrastructure-v3-3.pdf |
| UK NCSC, "Choosing a managed service provider (MSP)" | Version 1.0, 24 November 2025 | F | https://www.ncsc.gov.uk/guidance/choosing-a-managed-service-provider-msp |
| NIST SP 800-63B-4 | Web edition dated 26 August 2025. Says it supersedes SP 800-63B. | F | https://pages.nist.gov/800-63-4/sp800-63b.html |
| FAPI 2.0 Security Profile | Final, 22 February 2025 | F | https://openid.net/specs/fapi-security-profile-2_0-final.html |
| OpenID Shared Signals Framework 1.0 | Final, 29 August 2025 | F | https://openid.net/specs/openid-sharedsignals-framework-1_0-final.html |
| OpenID CAEP 1.0 | Final, 29 August 2025 | F | https://openid.net/specs/openid-caep-1_0-final.html |
| RFC 9700 (BCP 240), Best Current Practice for OAuth 2.0 Security | January 2025 | F | https://www.rfc-editor.org/rfc/rfc9700.txt |
| RFC 9449, OAuth 2.0 Demonstrating Proof of Possession (DPoP) | September 2023, Standards Track | F | https://www.rfc-editor.org/rfc/rfc9449.txt |
| RFC 8705, OAuth 2.0 Mutual-TLS Client Authentication and Certificate-Bound Access Tokens | February 2020, Standards Track | F | https://www.rfc-editor.org/rfc/rfc8705.txt |
| ASD Essential Eight Maturity Model | Not opened. `www.cyber.gov.au` dropped every connection. | P | https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight/essential-eight-maturity-model |
| CISA BOD 22-01 and BOD 26-04 | Not opened. `www.cisa.gov` answered "Access Denied" on every path tried. | P and S | https://www.cisa.gov/news-events/directives |
| CISA Cybersecurity Performance Goals | Not opened. Same reason. | P | https://www.cisa.gov/cpg |

## What each opened framework actually says

**Patching and vulnerability response**

| Source | Requirement, as written | Force |
|---|---|---|
| NCSC NZ Minimum Cyber Security Standards, Patching standard, "Suggested actions" | "Application of all critical-rated security patches within two days (whether working days or not) of the release of the patch or update on external-facing systems, or where working exploits exist, and within two weeks on internal systems." | Suggested action. The minimum maturity level for this standard is CS-CMM 2, whose criteria name no timeframe. Written for mandated government agencies. |
| NZISM 12.4.4.C.01 (CID 3448), as quoted in the same PDF | "Agencies SHOULD apply all critical security patches as soon as possible and preferably within two (2) days of the release of the patch or update." | SHOULD |
| NZISM 12.4.4.C.02 (CID 3449), as quoted | "Agencies MUST implement a patch management strategy, including an evaluation or testing process." | MUST. No timeframe. |
| NZISM 12.4.4.C.05 (CID 3452), as quoted | "Agencies SHOULD apply all non-critical security patches as soon as possible." | SHOULD. No timeframe. |
| UK NCSC, "Policy: update by default", "Best-practice timescales" | Update completed within: 5 days for internet-facing services and software, 7 days for operating systems and applications, 14 days for internal or air-gapped services and software. "They apply to all updates, regardless of the vulnerability severity." | Best practice. For business as usual. |
| UK NCSC, "Responding to active exploitation", "Assess speed of action via SSVC" | For a flaw on the CISA KEV list, actively exploited, in a business-critical system. Internet accessible, automatable, total control: "Immediately <24 hrs + CIR". Internet accessible, not automatable, total control: "< 48 hrs + CIR". Not internet accessible, automatable, total control: "< 72 hrs + CIR". (CIR is an assured incident response provider.) | Guidance |
| UK Cyber Essentials requirements v3.3, "Security update management" | Software must "be updated, including vulnerability fixes, within 14 days of release" where the fix is rated critical or high risk, has a CVSS v3 base score of 7 or above, or the vendor gives no severity. All other updates within 14 days are "strongly" recommended, "not mandatory". | Certification requirement |

All of these start the clock at the release of the patch or update.

**Tokens, sessions and signals**

| Source | Requirement, as written | Force |
|---|---|---|
| RFC 9700, section 2.2.1 | Authorisation and resource servers "SHOULD use mechanisms for sender-constraining access tokens", such as mutual TLS (RFC 8705) or DPoP (RFC 9449). | SHOULD |
| RFC 9700, sections 2.2.2 and 4.14.2 | "Refresh tokens for public clients MUST be sender-constrained or use refresh token rotation". Refresh tokens let the server "issue access tokens with a short lifetime". No lifetime in minutes or hours appears anywhere in the RFC. | MUST, either option |
| FAPI 2.0 Security Profile, section 5.3.2.1 | Authorisation servers "shall only issue sender-constrained access tokens" (mutual TLS or DPoP), "shall issue authorization codes with a maximum lifetime of 60 seconds", and "shall not use refresh token rotation except in extraordinary circumstances". | shall |
| FAPI 2.0, section 5.3.2.2 | Pushed authorisation request `request_uri` values expire in "less than 600 seconds". | shall |
| FAPI 2.0, section 6.1, "Access token lifetimes" | "If issuing long-lived grants (e.g. days/weeks), consider using short-lived (e.g. minutes/hours) access tokens combined with refresh tokens." Too short a lifetime "can increase the load on and dependency on the authorization server". | Security consideration. No number. |
| NIST SP 800-63B-4, sections 2.1.3, 2.2.3, 2.3.3 and 5.2 | Reauthentication overall timeout: "SHOULD be no more than 30 days at AAL1", "SHOULD be no more than 24 hours at AAL2", "SHALL be no more than 12 hours" at AAL3. Inactivity timeout: optional at AAL1, "SHOULD be no more than 1 hour" at AAL2, "SHOULD be no more than 15 minutes" at AAL3. | Mixed, as quoted |
| NIST SP 800-63B-4, section 5 ("Access Tokens") | An access token and its refresh tokens "could be valid long after the authentication session has ended". The relying party "SHALL NOT interpret the presence of an access token as an indicator of the subscriber's presence". No token lifetime is set. | SHALL NOT |
| NIST SP 800-63B-4, sections 3.1.3 and 4.2.1.2 | Out-of-band authentication is invalid "unless completed within 10 minutes". Issued recovery codes are valid for at most 10 minutes by text or voice, 24 hours by email, 21 or 30 days by post. | SHALL |
| RFC 9449 (DPoP) | "A mechanism for sender-constraining OAuth 2.0 tokens via a proof-of-possession mechanism on the application level", allowing "detection of replay attacks with access and refresh tokens". Section 3: DPoP "is not a client authentication method". Section 11.1: servers should accept proofs only for a brief period "on the order of seconds or minutes". No token lifetime. | Standards Track |
| RFC 8705 (mutual TLS) | Does two things: OAuth client authentication with X.509 certificates (section 2), and "certificate-bound access and refresh tokens" (sections 3 and 7.1). No token lifetime. | Standards Track |
| OpenID Shared Signals Framework 1.0 | Defines streams, and push (RFC 8935) and poll (RFC 8936) delivery of security event tokens. Searched for any delivery deadline, latency or "real time" requirement: none found. The only durations are a minimum interval between verification requests and a stream inactivity timeout, both set by the parties. | No delivery-time requirement |
| OpenID CAEP 1.0 | Defines event types (session revoked, credential change and others). No delivery-time requirement found. | No delivery-time requirement |

## Comparison table

"Reported, not opened" figures come from the v0.1 review and stay unverified.

| Manual target | Manual value | Opened frameworks (**F**) | Reported, not opened | Checked | Verdict |
|---|---|---|---|---|---|
| VR-02, internet-facing, known exploited, Baseline | 24 hours | UK NCSC active-exploitation table: under 24 hours for the worst case, under 48 hours if not automatable. NCSC NZ standards: two days where working exploits exist. NZISM 12.4.4.C.01: preferably two days. Cyber Essentials v3.3: 14 days. | Essential Eight: 48 hours (P). BOD 26-04: 3 days for the worst combination (S). | F | **In line with** UK NCSC's worst case. **Tighter than** NCSC NZ, NZISM and Cyber Essentials. |
| VR-02, internet-facing, known exploited, Critical tier | 4 hours | Nothing opened asks for less than "immediately, under 24 hours". | None found. | F | **Tighter than** everything opened. No precedent found. |
| VR-02, internet-facing, critical severity, not known exploited, Baseline | 72 hours | NCSC NZ standards: two days on external-facing systems. NZISM 12.4.4.C.01: preferably two days. UK NCSC business as usual: 5 days. Cyber Essentials v3.3: 14 days. | Essential Eight: 48 hours (P). | F | **Looser than** NCSC NZ and NZISM by one day. **Tighter than** both UK figures. |
| VR-02, same row, Critical tier | 24 hours | As above. | As above. | F | **Tighter than** everything opened. |
| VR-02, internal, known exploited, Baseline | 7 days | UK NCSC active-exploitation table: under 72 hours when not internet accessible but automatable. NCSC NZ standards: two days "where working exploits exist", which is not limited to external systems. | BOD 26-04: 14-day tier (S). | F | **Looser than** both opened sources. The v0.1 review's "Tighter" was wrong. |
| VR-02, internal, known exploited, Critical tier | 72 hours | As above. | As above. | F | **In line with** UK NCSC. **Looser than** NCSC NZ's two days. |
| VR-02, everything else, Baseline | 30 days | UK NCSC business as usual: 5, 7 or 14 days by estate type, for all severities. Cyber Essentials v3.3: 14 days for critical and high, recommended for all. NCSC NZ standards: two weeks for critical patches on internal systems. NZISM 12.4.4.C.05: non-critical "as soon as possible". | Essential Eight: two weeks to one month by class (P). BOD 26-04: 60 days (S). | F | **Looser than** UK NCSC best practice and Cyber Essentials. The row lumps together things the opened frameworks separate. |
| VR-02, everything else, Critical tier | 14 days | As above. | As above. | F | **In line with** UK NCSC (internal) and Cyber Essentials. Looser than UK NCSC's 5 days for internet-facing. |
| VR-02, clock start | "Credible notice" | Every opened framework counts from release of the patch or update. | Essential Eight: from release (P). | F | Different basis. Notice usually comes before or with the patch, so the manual's clock starts no later. It should say so. |
| CR-01, access token lifetime | 60 minutes. 10 for high-value APIs. | RFC 9700: "short lifetime", no number. FAPI 2.0 section 6.1: "short-lived (e.g. minutes/hours)", no number. SP 800-63B-4: no token lifetime. RFC 9449 and RFC 8705: none. | Australian CDR: 2 to 10 minutes (S, vendor documentation). | F | **No comparable requirement found.** The values sit inside FAPI's "minutes/hours" example. |
| CR-02, sender-constrained tokens (no number) | DPoP or mutual TLS for sensitive APIs | RFC 9700 section 2.2.1: SHOULD. FAPI 2.0 section 5.3.2.1: shall, for every access token. | None. | F | **In line with** RFC 9700. Looser than FAPI 2.0, which allows no bearer tokens at all. |
| CR-06, refresh tokens (no number) | Sender-constrained and rotated on use | RFC 9700 sections 2.2.2 and 4.14.2: one or the other, for public clients. FAPI 2.0 section 5.3.2.1: no rotation "except in extraordinary circumstances", because sender-constraining already covers the risk and rotation causes failures. | None. | F | **Tighter than** RFC 9700. **Conflicts with** FAPI 2.0. The editor should choose. |
| AS-01, inventory staleness | 24 hours | NCSC NZ standards: an asset inventory "exists and is kept up to date". UK NCSC: asset discovery "is a continual process" and should be automated. Neither gives a number. | BOD 23-01: discovery every 7 days (S). CISA Performance Goals: not opened. | F | **No comparable requirement found** in opened sources. Tighter than the reported US federal figure. |
| AS-03, outside-in discovery | Daily. Test service found within 24 hours. | No opened framework sets a cadence. | None. | F | **No comparable requirement found.** |
| AS-02, find a library by name | Under 10 minutes | UK NCSC says software bills of material "can be queried for the affected package". No time. | None. | F | **No comparable requirement found.** |
| VR-01, exposure by automated query | Under 30 minutes | UK NCSC notes it "may take a few hours or more" for a scanner to add a detection for a new flaw. No requirement. | None. | F | **No comparable requirement found.** UK NCSC's remark suggests 30 minutes needs an inventory query, not a scan. |
| EC-02, ecosystem revocation | 15 minutes (proposed) | Shared Signals Framework 1.0 and CAEP 1.0 set no delivery time. | Australian CDR: act on status changes within 5 minutes (S, vendor documentation). | F | **No comparable requirement found.** The standards carry the event. The deadline has to come from the ecosystem's own rules. |
| EC-03, pushed revocation events (no number) | Push, not only poll | Shared Signals Framework 1.0 profiles both push (RFC 8935) and poll (RFC 8936). It prefers neither. | None. | F | **Tighter than** the framework, which allows poll-only. |
| EC-08, supplier incident notice | "Within hours" | UK NCSC provider guide: the contract should state "the timeframes in which you will be notified". No deadline. Standard response time for urgent issues is "under 1 hour". | None. | F | **No comparable requirement found.** Direction agrees. |
| AS-05, end-of-support systems (no number) | "Defined timeline" | NCSC NZ standards, Patching: systems retired or replaced at least 6 months (CS-CMM 3) or 12 months (CS-CMM 4) before end of support. Cyber Essentials v3.3: software removed "when it becomes unsupported". | None. | F | The manual sets no number. Both opened sources are **tighter than** "quarantine, then remove". |
| Session lifetime (no manual target) | None | SP 800-63B-4: 24 hours overall and 1 hour idle at AAL2, 12 hours and 15 minutes at AAL3. | None. | F | A gap, as the v0.1 review said. A 60-minute token under a 30-day session does little. |
| AS-07 (weekly review), CY-01 (quarterly), ID-06, RS-03, CY-08 (yearly), HD-03 (NZ$5,000), HD-05 (one business day), HD-06 (30 minutes), HD-09 (30 days), HD-11 (twice a year), MS-02 (30 minutes), MS-13 (fewer than ten) | Various | None of the frameworks opened here covers these. | None. | Not compared | **No comparable requirement found.** Out of scope of the documents opened. |

## One-line verdict per target

| Target | Verdict |
|---|---|
| VR-02 internet-facing, known exploited (24 hours, 4 hours) | In line with UK NCSC at Baseline. Tighter than anything opened at Critical tier. |
| VR-02 internet-facing, critical, not exploited (72 hours, 24 hours) | Baseline looser than NCSC NZ and NZISM (two days). Critical tier tighter. |
| VR-02 internal, known exploited (7 days, 72 hours) | Baseline looser than UK NCSC (72 hours) and NCSC NZ (two days). Critical tier in line with UK NCSC. |
| VR-02 everything else (30 days, 14 days) | Baseline looser than UK NCSC and Cyber Essentials (14 days or less). Critical tier in line. |
| CR-01 (60 and 10 minutes) | No comparable requirement found. |
| AS-01 (24 hours) | No comparable requirement found in opened sources. |
| EC-02 (15 minutes) | No comparable requirement found. |
| VR-01 (30 minutes) | No comparable requirement found. |
| AS-02 (10 minutes), AS-03 (daily) | No comparable requirement found. |
| EC-08 (within hours) | No comparable requirement found. Direction agrees with UK NCSC. |
| CR-02 | In line with RFC 9700. Looser than FAPI 2.0. |
| CR-06 | Tighter than RFC 9700. Conflicts with FAPI 2.0. |

## Corrections to the v0.1 review

The v0.1 review is frozen. These notes stand in its place.

| v0.1 statement | What the primary says | Checked |
|---|---|---|
| "Search returned the two-day MUST for critical patches." | NZISM 12.4.4.C.01 is a SHOULD: "as soon as possible and preferably within two (2) days". The MUST is 12.4.4.C.02, which requires a patch management strategy and sets no time. | F (as quoted by NCSC NZ) |
| Control number "12.4.4.C.01 or C.02" not confirmed. | 12.4.4.C.01, CID 3448. | F (as quoted by NCSC NZ) |
| VR-02 internal, known exploited: "NCSC NZ minimum standard: two weeks on internal systems ... Tighter. Plausible." | The same sentence says two days "where working exploits exist". UK NCSC says under 72 hours. The Baseline 7 days is looser than both. | F |
| "The 60-second authorisation code limit was seen only in a pre-final draft." | It is in the final specification, section 5.3.2.1. | F |
| "No access token lifetime found" in FAPI 2.0. | Confirmed. Section 6.1 gives advice and no limit. | F |
| CAEP "overstated" as a revocation mechanism (E7). | Confirmed. CAEP 1.0 defines subject-level events and no delivery time. | F |
| RFC 9449 is application-level sender-constraint and not client authentication. | Confirmed in the abstract and sections 1 and 3. | F |

The manual's own note under the VR-02 table says "ASD Essential Eight and NZISM already ask for critical patches within 48 hours or two days". The NZISM half is confirmed, as a SHOULD. The Essential Eight half is still unverified.

## Not opened

| Item | Why | What it leaves open |
|---|---|---|
| ASD Essential Eight Maturity Model, current version and full patch table | `www.cyber.gov.au` dropped every connection from this session. Several paths tried. | Whether a model newer than November 2023 exists. The 48-hour, two-week and one-month figures for each maturity level. |
| CISA BOD 22-01 and BOD 26-04 | `www.cisa.gov` answered "Access Denied" on every path. | Whether BOD 26-04 exists as reported, and its 3, 14 and 60 day tiers. |
| CISA BOD 23-01 and Cybersecurity Performance Goals | Same. | The 7-day discovery figure used against AS-01. Patching and inventory items in the goals. |
| NZISM itself | `nzism.gcsb.govt.nz` is blocked. | Current version number. Any control beyond the five the NCSC NZ standards quote. |
| Australian CDR token and status-change figures | Not on an allowed host. | The only reported comparators for CR-01 and EC-02. |
| PCI DSS 6.3.3 | Not on an allowed host. | One month for critical patches, as reported. |
| NCSC NZ patching guidance page | Opened. It contains no timeframes. | Nothing. |
| UK NCSC guidance, RFCs, NIST and OpenID documents | Opened and searched, not read cover to cover. | A requirement phrased without a number could have been missed. |
