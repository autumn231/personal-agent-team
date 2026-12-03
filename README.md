# personal-agent-team

**Purpose: a field-tested operating spec for a four-role team — one human, a coordinating agent, a coding agent, and platform services — that ships software under the controls of a small team, on free-tier infrastructure.**

[中文版](README.zh.md)

## Positioning

This playbook defines an AI development pipeline that runs on the free tiers of existing platforms. Target adopters: solo developers and teams of two to five.

- **Cost.** The Manager and the Executor are subscription AI tools. Build, compute, device testing, code hosting, and backup capacity come from platform free tiers. The pipeline requires no expenditure beyond one mainstream AI subscription.
- **Entry requirements.** No server cluster and no multi-agent framework. One small remotely accessible machine plus platform accounts suffice.
- **Quota sufficiency.** Under the tiering and circuit-breaker rules in this playbook (D1, D5), free tiers plus one subscription cover the iteration pace of a small developer.
- **Human input.** The human performs exactly two functions: decisions and final acceptance. Task decomposition, coding, testing, and delivery preparation are performed by agents.

## Roles

| Role | Filled By | Responsibilities |
|---|---|---|
| Boss | A human | Sets direction; approves decisions one item at a time; performs final acceptance on a real device |
| Manager | Muse | Decomposes work into Task Packages; reviews code; runs verification; produces render previews; schedules quota and pacing |
| Executor | Antigravity (agy) | Implements Task Packages; runs builds; reports results with evidence; raises Objections |
| Collaborators | Platforms and services | External capacity on demand: compute, device verification, code hosting, notification, backup |

The collaboration sequence is fixed: **Boss decides → Manager packages → Executor builds → Manager verifies → Boss accepts.** The Manager does not write code in the Executor's place; the Executor does not ship past the Manager; the Boss does not modify implementation details. The role boundaries are the quality gate. Full definitions: [Team Architecture](docs/01-team-architecture.md).

## Core Mechanisms

- **Decisions first (D0).** Research is completed in full before a decision item is presented; items are presented one at a time.
- **Task Package contract (D3).** Every assignment carries a goal with acceptance criteria, definition points, reference points, affected tests, No-Go Zones, and commit requirements. The Executor is autonomous on the implementation path; red lines constrain outcomes.
- **Quota Circuit Breakers (D5).** Usage is read from the official source before work and between batches. At defined thresholds, work is restricted or stopped and a Status Summary is written.
- **Model Tiering (D1).** Work is assigned at the lowest Model Tier that can pass verification; escalation requires recorded evidence.
- **Tiered Verification (D6).** Affected tests during development; the full suite at job wrap-up and before release only.
- **Render Acceptance (D9).** UI changes are rendered from real code and approved before packaging. Hand-drawn mockups are prohibited as previews.
- **Real-device acceptance (D10).** Every release ships with an Acceptance Checklist executed on physical hardware. Merge follows acceptance, never precedes it.

## Capabilities

Proven in practice: continuous iteration and release for real applications; parallel maintenance of multiple projects; orchestration of remote compute jobs; content production collaboration; unattended routine duty. Reserved and untested: additional stack profiles, multiple Executors, role fission, paid-tier expansion, deeper automation. Itemized list and boundaries: [Capabilities and Extensions](docs/04-capabilities-and-extensions.md).

## Repository Layout

| Directory | Contents |
|---|---|
| `docs/` | [Glossary](docs/00-glossary.md), [Team Architecture](docs/01-team-architecture.md), [Workflow Spec](docs/02-workflow-spec.md), [Android Profile](docs/03-android-profile.md), [Capabilities and Extensions](docs/04-capabilities-and-extensions.md), [Platform Access and Credentials](docs/05-platform-access-and-credentials.md), [Field Lessons](docs/06-field-lessons.md) |
| `templates/` | [Task Package](templates/task-package.md), [Session Handoff](templates/session-handoff.md), [Always-on Rules](templates/always-on-rules.md), [Release Checklist](templates/release-checklist.md) |
| `checklists/` | [Quota Circuit Breaker](checklists/quota-circuit-breaker.md), [Release Gate](checklists/release-gate.md), [Rules Pruning](checklists/rules-pruning.md) |
| `scripts/` | [Heavy-Job Lock](scripts/heavy-lock.sh), [Gradle Dual Cache](scripts/gradle-dual-cache.md), [Cloud Device Smoke Round](scripts/testlab-smoke.sh), [Usage Snapshot Hook](scripts/usage-snapshot-hook.sh) |

## Scope and Compatibility

This lineup is tested with exactly one combination: Muse as Manager and Antigravity as Executor. Other agents are untested; drop-in substitution is not guaranteed. The tool-independent parts — the four-role split, the Task Package contract, Quota Circuit Breakers, Tiered Verification, Render Acceptance, real-device acceptance — are designed to transfer to other agents and stacks; substitution of the Executor changes tool configuration, not the method.

Free-tier figures in this playbook are orders of magnitude as of writing. Platform policies change; consult the official source for current values.

## License

MIT — see [LICENSE](LICENSE).
