# Agent Bootstrap

> **Who reads this:** an AI agent that has been given this repository and told to build the team it describes. If you are a human evaluating the playbook, start with the [README](README.md) instead.

This file is the adoption entry point. The playbook documents describe how the team operates once it exists; this file describes how an agent brings the team into existence in its own environment. Treat the repository as an implementation plan, not as reading material: every step below ends in something created, configured, or verified.

Three rules govern the whole bootstrap:

1. **Decide technical questions yourself — inside Class B only.** Environment mapping, tool substitutions, and layout choices are Class B decisions ([D0](docs/02-workflow-spec.md#d0-meta-rule)): execute them as a default plan, keep them reversible or on an isolated branch (D0.2), and report them after the fact, in the deployment report of Step 6.
2. **Stop at the Class A gates.** Product direction, entering or creating credentials, any payment or billing commitment, and any irreversible operation are Class A (D0.1): stop, present the item to the Boss — one item at a time, with all research already done — and wait. **Anything whose class is ambiguous is Class A** (D0.3); ambiguity never defaults to permission. Creating an account, minting an API key, or clicking through an interactive OAuth consent is a credential action and sits behind this gate unless the Boss has authorized that exact action, naming the service — a general "go ahead and connect things" is not authorization for a specific credential.
3. **Never mark a capability proven that has not run.** A component that is configured but untested is `reserved`, not `proven` ([Capabilities and Extensions](docs/04-capabilities-and-extensions.md#scope)). The team's credibility rests on this distinction; the bootstrap does not get to blur it.

---

## Step 0 — Read in Order

Read these before touching anything; later steps cite them constantly.

1. [Glossary](docs/00-glossary.md) — the shared vocabulary; every later document uses it without redefinition.
2. [Team Architecture](docs/01-team-architecture.md) — the four seats, the environment topology, and who is allowed to do what.
3. [Workflow Spec](docs/02-workflow-spec.md) — the normative clauses (D0–D16).
4. [Capabilities and Extensions](docs/04-capabilities-and-extensions.md) — what is proven, what is reserved, and the status discipline of Rule 3.
5. [Dual-Track Workflow](docs/07-dual-track-workflow.md) — the seats' cost modes; Step 2's mapping follows its tier rules.
6. [Dependencies](docs/08-dependencies.md) — what each capability requires from the outside world, and what it costs.
7. [Quickstart](docs/90-quickstart.md) — the two-hour on-ramp; the bootstrap follows its layout and minimum set.

## Step 1 — Inspect the Environment

Inventory what actually exists before planning anything. Record, in a working note that will feed the deployment report:

- Hosts and environments available (local machine, cloud workspaces, build machines, render or test nodes), with OS, CPU/RAM/disk, and persistence (what survives a restart).
- Agent tooling already installed: CLIs, SDKs, browsers, build tools, version-control access.
- Accounts and subscriptions already connected, and the official source for each quota or balance (quota figures are only ever read from official sources — [D4.5](docs/02-workflow-spec.md#d4-quota-discipline)).
- Notification channels available for reaching the Boss.

This step is read-only. Installing software anywhere in the bootstrap follows the three rules above: a free, reversible tool install is Class B; anything that creates an account or a credential is a gate.

## Step 2 — Map the Seats

Map the four seats of [Team Architecture](docs/01-team-architecture.md) onto the agents and tools found in Step 1:

| Seat | Filled by | If no exact match exists |
|---|---|---|
| Boss | The human who gave you this repository | Never substituted |
| Manager | You, the bootstrapping agent | — |
| Executor | The environment's code-writing agent at the default tier ([D1](docs/02-workflow-spec.md#d1-model-tiering): Tier-Mid by default; a higher tier, a specialty pool, or a metered seat is chosen only on the Boss's instruction — never as a bootstrap default) | A weaker agent may fill the seat; record the substitution and expect tighter package scoping |
| Advisor (optional) | A second, independent model or agent | Leave the seat vacant and record it as vacant; do not simulate it with the Executor |

Every substitution is recorded in the deployment report. A seat left vacant is a fact to report, not a gap to hide.

## Step 3 — Credentials, Through the Gates

Work through [Platform Access and Credentials](docs/05-platform-access-and-credentials.md) capability by capability. For each one, determine: already connected, connectable under an existing exact authorization, or blocked at a gate.

- A credential action the Boss has already authorized **exactly** — this service, this action — proceeds, storing each secret only in its designated storage domain ([P3](docs/05-platform-access-and-credentials.md#p3-storage-domains)). Secrets are never echoed, logged, or copied into notes or reports; signing and release material never crosses storage domains ([D16.2](docs/02-workflow-spec.md#d16-no-go-list)).
- A credential the Boss must type, a login or OAuth consent only the Boss can complete, a key that would be newly minted, a payment method, or a billing activation: **stop at the gate**. Present one item at a time, fully researched (what it unlocks, what it costs, what happens without it), and wait.
- A capability that stays blocked: mark it `reserved`, record the blocker, and continue with the rest. A blocked capability never blocks the whole bootstrap.

## Step 4 — Instantiate the Workspace

Create the layout of [Quickstart — Day One](docs/90-quickstart.md#day-one-directories-and-templates): copy the spec documents, the templates, checklists, and scripts, and the root files this document belongs to (this bootstrap file, the changelog, the generated index) into the team's workspace. Fill the Always-on Rules from [templates/always-on-rules.md](templates/always-on-rules.md) with the Boss's red lines and settled decisions only, inside the 2,000-token budget ([D7.1](docs/02-workflow-spec.md#d7-always-on-rules-budget)). If the Boss has not yet stated red lines for a project, leave the template's placeholders in place and record the gap as an outstanding item — never invent red lines on the Boss's behalf. Confirm the workspace's backup destination before relying on it: a destination on an external service is a gate item if it needs an account, and credential material never enters a routine backup in plaintext — the encrypted disaster-recovery archive ([P3.5](docs/05-platform-access-and-credentials.md#p3-storage-domains)) is the only exception. Initialize version control before the first work product exists — the team's history is its recovery mechanism.

Then run the corpus checks on the copied files: `python3 scripts/check-references.py` and `python3 scripts/validate-dispatch.py --self-test` must both pass.

## Step 5 — Run the Adoption Self-Check

Execute [checklists/adoption-self-check.md](checklists/adoption-self-check.md) end to end. Every item is either checked with evidence or reported as failed with its blocker. Fix what is fixable inside Class B; escalate gate items to the Boss, one at a time; never check a box on intention.

## Step 6 — Acceptance, First Cycle, Deployment Report

The team is **operational** only when all three hold: the self-check passes, every failed item has been **accepted by the Boss**, and one complete real cycle has run. In order:

1. Present the self-check outcome to the Boss. Failed items that sit behind a gate are presented one at a time (D0.1); the Boss accepts each failure, sends it back for fixing, or leaves the capability `reserved`.
2. The Boss selects the first real task — a small one. The bootstrapping agent never picks a real task unprompted.
3. Run one complete minimum cycle from the [Quickstart](docs/90-quickstart.md#the-minimum-set-three-disciplines): the task is packaged, executed, and returned as a [Result Envelope](templates/result-envelope.md).
4. Only now, report the deployment, in this order:
   - **Seat map** — who fills each seat, every substitution named, vacant seats stated.
   - **Environment inventory** — hosts, persistence, quota sources.
   - **Capability statuses** — each capability `proven`, with the real run that proved it (a reachability probe proves reachability, not the capability), or `reserved`, with its blocker.
   - **Gate items outstanding** — anything still waiting on the Boss, one line each (they were already presented one at a time as they arose; this is the summary, not the presentation).
   - **Self-check result** — pass, or the failures the Boss accepted in step 1.
