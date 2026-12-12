# Pattern 01: Inventory and attack surface

Principle: [P1](../1-principles.md#p1-know-what-you-have-remove-what-you-dont-need) · Controls: [`AS-`](../3-controls.md#as-inventory-and-attack-surface)

## In one line

Maintain a queryable, current model of what you run and expose, and treat reduction of that model as a security outcome.

## The problem

Automated attackers discover your exposed systems faster than a spreadsheet-based asset register updates. When a new flaw is announced, the first hours go on working out whether you're affected. Forgotten systems, test environments and abandoned integrations are the usual way in.

## The design

Four inventories, generated from systems rather than typed by people:

| Inventory | Source of truth | Answers |
|---|---|---|
| Assets | Cloud APIs, device management, network discovery | What exists, who owns it? |
| Software components | Build pipeline (SBOM per artefact) | Where is library X version Y running? |
| Identities and permissions | Identity provider, cloud IAM, secret stores | Who and what can reach this? |
| External exposure | Outside-in scanning of your own address space and domains | What can an attacker see right now? |

Join them so that one query takes you from a CVE to affected components, to running instances, to exposure, to owner.

Then reduce. Every internet-facing service needs a named owner and a reason. Management interfaces (firewalls, VPN gateways, build servers, hypervisors) come off the public internet. These edge and management products are the most consistently exploited class of system.

## Decisions you have to make

- **What counts as "owned".** A team name in a tag isn't ownership unless that team gets paged.
- **How to treat the unowned.** Recommended default: quarantine after a notice period, then remove.
- **AI assets.** Models, agent deployments, tool servers (such as MCP servers), prompts and vector stores are assets. Include them from the start.

## How it goes wrong

- The inventory is an annual audit artefact, not a live system.
- SBOMs are produced but nobody can query them.
- Outside-in scanning covers known ranges only, so it never finds the unknown ones.
- SaaS and "shadow" agent tools connected by individual staff are invisible.
- Decommissioning has no budget line, so nothing is ever turned off.

## Standards to reach for

- CycloneDX or SPDX for SBOMs; VEX for "affected or not" statements.
- CISA Known Exploited Vulnerabilities catalogue as a priority signal.
- ASD Essential Eight (application control, patching) and NZISM for baseline expectations.
