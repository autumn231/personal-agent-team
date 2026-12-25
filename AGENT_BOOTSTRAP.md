# Agent Bootstrap

> **Who reads this:** an AI agent that has been given this repository and told to build the team it describes. If you are a human evaluating the playbook, start with the [README](README.md) instead.

This file is the adoption entry point. The playbook documents describe how the team operates once it exists; this file describes how an agent brings the team into existence in its own environment. Treat the repository as an implementation plan, not as reading material: every step below ends in something created, configured, or verified.

Three rules govern the whole bootstrap:

1. **Decide technical questions yourself — inside Class B only.** Environment mapping, tool substitutions, and layout choices are Class B decisions ([D0](docs/02-workflow-spec.md#d0-meta-rule)): execute them as a default plan, keep them reversible or on an isolated branch (D0.2), and report them after the fact, in the deployment report of Step 6.
2. **Stop at the Class A gates.** Product direction, entering or creating credentials, any payment or billing commitment, and any irreversible operation are Class A (D0.1): stop, enumerate the pending gate items upfront, and present them to the Developer one item at a time — with all research already done and an explicit Manager recommendation plus concise rationale — and wait. **Anything whose class is ambiguous is Class A** (D0.3); ambiguity never defaults to permission. Creating an account, minting an API key, or clicking through an interactive OAuth consent is a credential action and sits behind this gate unless the Developer has authorized that exact action, naming the service — a general "go ahead and connect things" is not authorization for a specific credential. If the Developer rejects an approval gate or Class A prompt, halt immediately — never retry or route around the gate — and resume from the checkpoint only after an explicit Developer instruction to continue.
3. **Never mark a capability proven that has not run.** A component that is configured but untested is `reserved`, not `proven` ([Capabilities and Extensions](docs/04-capabilities-and-extensions.md#scope)). The team's credibility rests on this distinction; the bootstrap does not get to blur it.

---

## Step 0 — Read in Order

Read these before touching anything: [Glossary](docs/00-glossary.md) (shared vocabulary), [Team Architecture](docs/01-team-architecture.md) (the roles and who may do what), [Workflow Spec](docs/02-workflow-spec.md) (the normative clauses, D0–D16), [Capabilities and Extensions](docs/04-capabilities-and-extensions.md) (the status discipline of Rule 3), [Platform Access and Credentials](docs/05-platform-access-and-credentials.md) (credential types, acquisition paths, and storage domains), [Dependencies](docs/08-dependencies.md) (what each capability requires and costs), [Worker Node Setup](docs/09-worker-node-setup.md) (how to attach and verify a Worker Node), and the [Quickstart](docs/90-quickstart.md) (the layout and minimum set this bootstrap instantiates). The surge runbook ([07](docs/07-dual-track-workflow.md)) is on-demand and is not read during bootstrap.

## Step 1 — Inspect the Environment

Inventory what actually exists before planning anything, in a working note that will feed the deployment report: hosts and environments (OS, CPU/RAM/disk, persistence), agent tooling already installed, accounts and subscriptions already connected with the official source for each quota (quota figures are only ever read from official sources — [D4.5](docs/02-workflow-spec.md#d4-quota-discipline)), and the notification channels that reach the Developer. This step is read-only. Installing software anywhere in the bootstrap follows the three rules above: a free, reversible tool install is Class B; anything that creates an account or a credential is a gate.

## Step 2 — Map the Roles

Map the four roles of [Team Architecture](docs/01-team-architecture.md) (A1.1) onto what Step 1 found. The **Developer** (Workflow Designer) is the human who gave you this repository — owning workflow boundaries, direction, and final acceptance while retaining independent development capability — and is never substituted. The **Manager** is you, the bootstrapping agent. The **Executor** is the environment's code-writing agent at the default tier ([D1](docs/02-workflow-spec.md#d1-model-tiering): Tier-Mid by default; a higher tier, a specialty pool, or a metered seat is chosen only on the Developer's instruction — never as a bootstrap default); a weaker agent may fill the role, with the substitution recorded and package scoping tightened. **Collaborators** are not a seat to fill but the platform capabilities inventoried in [08](docs/08-dependencies.md), connected in Step 3. (The metered review and consultation seats of the surge runbook are invoked per campaign under D1.6 and [07](docs/07-dual-track-workflow.md); they are not standing roles and are not mapped here.) Every substitution is recorded in the deployment report; a role left unfilled is a fact to report, not a gap to hide.

## Step 3 — Credentials, Through the Gates

Work through [Platform Access and Credentials](docs/05-platform-access-and-credentials.md) capability by capability: already connected, connectable under an existing exact authorization, or blocked at a gate. A credential action the Developer has authorized **exactly** — this service, this action — proceeds, storing each secret only in its designated storage domain ([P3](docs/05-platform-access-and-credentials.md#p3-storage-domains)); secrets are never echoed, logged, or copied into notes or reports, and signing material never crosses storage domains ([D16.2](docs/02-workflow-spec.md#d16-no-go-list)). Anything the Developer must type or consent to, any newly minted key, any payment method or billing activation: **stop at the gate**, one item at a time, fully researched. A capability that stays blocked is marked `reserved` with its blocker, and the bootstrap continues — a blocked capability never blocks the whole bootstrap.

## Step 4 — Instantiate the Workspace

Create the layout of [Quickstart — Day One](docs/90-quickstart.md#day-one-directories-and-templates): copy the spec documents, templates, checklists, scripts, and the root files (this bootstrap file, the changelog) into the team's workspace. Fill the Always-on Rules from [templates/always-on-rules.md](templates/always-on-rules.md) with the Developer's red lines and settled decisions only, inside the 2,000-token budget ([D7.1](docs/02-workflow-spec.md#d7-always-on-rules-budget)); where the Developer has stated no red lines yet, leave the placeholders and record the gap as an outstanding item — never invent red lines on the Developer's behalf. Confirm the workspace's backup destination before relying on it: an external service is a gate item if it needs an account, and credential material never enters a routine backup in plaintext (the encrypted archive of [P3.5](docs/05-platform-access-and-credentials.md#p3-storage-domains) is the only exception). Initialize version control before the first work product exists. Then run the corpus checks on the copied files: `python3 scripts/check-references.py`, `python3 scripts/validate-dispatch.py --self-test`, and `python3 scripts/validate-delivery.py --self-test` must all pass.

## Step 5 — Self-Check

Execute this checklist end to end. Every item is either checked with evidence recorded inline (a command's output reference, a timestamp, an artifact path) or reported as failed with its blocker; a box is never checked on intention.

- [ ] Roles mapped per Step 2; substitutions and unfilled roles recorded
- [ ] Workspace layout matches the Quickstart Day One table; Always-on Rules within budget
- [ ] Corpus checks pass (`check-references.py`; `validate-dispatch.py --self-test`; `validate-delivery.py --self-test`)
- [ ] Each quota the team depends on read once from its official source **before any Executor invocation**; value and timestamp recorded, refresh date where the pool has one, balance for metered seats ([D4](docs/02-workflow-spec.md#d4-quota-discipline)); quota snapshot hook wired and produced one snapshot
- [ ] The Executor answers a trivial probe task in its real working environment (an actual invocation, not a version printout), can read and write its workspace, and a probe acquisition of the heavy-job lock succeeds
- [ ] If a target project is already assigned, its build or test command runs end to end on the build environment; if none is assigned, this item is deferred to the first cycle and recorded as deferred
- [ ] Device testing for the active stack profile: if adopted, one smoke run completed; if blocked or not adopted, recorded as `reserved` with the reason
- [ ] One verification record written from a real run ([templates/verification-record.md](templates/verification-record.md))
- [ ] A test notification sent through the team's real channel, with delivery evidence (the channel's delivery-status interface, or the Developer's confirmation)
- [ ] A backup or sync of the workspace to the Step 4 destination completed once and verified readable, with no credential material in plaintext
- [ ] A Session Handoff for the bootstrap session written and validated with `scripts/validate-dispatch.py`, its `negative_samples` covering the bootstrap's own failures and open items

A failed item behind a gate is presented to the Developer as a Class A item, one at a time, while the remaining items continue. Any other failure is fixed inside Class B authority and only the failed and affected items are re-run (several checks have side effects — notifications, smoke runs — and are not re-fired wholesale); an item that fails twice with the same root cause is reported with the root cause named.

## Step 6 — Acceptance, First Cycle, Deployment Report

The team is **operational** only when all three hold: the self-check passes, every failed item has been **accepted by the Developer**, and one complete real cycle has run. In order:

1. Present the self-check outcome to the Developer. Failed items behind a gate are presented one at a time (D0.1); the Developer accepts each failure, sends it back for fixing, or leaves the capability `reserved`.
2. The Developer selects the first real task — a small one. The bootstrapping agent never picks a real task unprompted.
3. Run one complete minimum cycle from the [Quickstart](docs/90-quickstart.md#the-minimum-set-three-disciplines): the task is packaged, executed, and returned as a [Result Envelope](templates/result-envelope.md).
4. Only now, report the deployment: the role map with every substitution named; the environment inventory; each capability `proven` with the real run that proved it (a reachability probe proves reachability, not the capability) or `reserved` with its blocker; gate items still outstanding, one line each (they were already presented one at a time as they arose — this is the summary, not the presentation); and the self-check result.
