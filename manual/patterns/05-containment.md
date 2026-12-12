# Pattern 05: Containment and egress control

Principle: [P5](../1-principles.md#p5-build-in-compartments-control-what-leaves) · Controls: [`CT-`](../3-controls.md#ct-containment)

## In one line

Design every component as if its neighbour is already compromised, and make outbound connections a privilege.

## The problem

Once inside, an automated intruder explores in parallel and doesn't get bored. Flat networks and broad service permissions let one foothold become everything. Intruders and self-spreading malware also depend on outbound access: to fetch tools, to reach a model, to send data out, to take instructions. An agent that's been hijacked needs the same.

## The design

**Inbound and lateral: default deny, identity-based.**

- Workload-to-workload calls are authenticated in both directions and authorised by workload identity, not by IP address or network zone.
- Each workload has an explicit list of what it may call. Everything else is refused.
- Administrative paths are separate from data paths, and need stronger, time-limited access.

**Outbound: allowlist by destination.**

- Workloads reach the internet only through a controlled egress point, only to named destinations.
- DNS is controlled too. It's the usual bypass.
- Access to AI model endpoints is itself an egress decision. Only approved workloads can reach approved model endpoints. Unexpected model traffic, or unexpected local model processes, are an alert.

**Runtime: prove what's running.**

- Sensitive workloads attest to their software and configuration before they're given secrets or identity.
- Images are signed. Only signed images run.
- Anything that executes untrusted or model-generated code runs in a disposable sandbox with no credentials, no network by default, and resource limits.

**Agents get their own compartment.**

An agent runtime is a workload that processes untrusted input and runs code. Give it: its own identity, a sandbox, an egress allowlist limited to its tools, no standing access to the control plane, and budgets (spend, calls, runtime) that stop it when exceeded.

## Decisions you have to make

- **Granularity.** Per environment, per application or per workload. Go as fine as your tooling can sustain, and prioritise the crown jewels.
- **Egress for developer tools and coding agents.** These need package registries and little else. Broad internet access from build systems is a supply-chain risk.
- **Detection versus prevention.** Where you can't block yet, log and alert, with a date for moving to block.

## How it goes wrong

- Segmentation at the network edge, flat inside.
- Egress allowlist with a wildcard to a whole cloud provider.
- Build and CI systems with production credentials and open internet access.
- Sandboxes that mount the host's credential files.
- "Temporary" allow-all rules.
- GPU or high-compute nodes left unmonitored. These are what a self-hosting intruder wants.

## Standards to reach for

- NIST SP 800-207 (zero trust architecture).
- Service mesh or equivalent with mutual TLS and identity-based policy.
- Confidential computing and remote attestation (IETF RATS) for high-assurance workloads.
- Sigstore and SLSA for signed, traceable build artefacts.
