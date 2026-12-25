---
id: team-architecture
scope: Role definitions, collaborator inventory, and the collaboration sequence
status: proven
---

# Team Architecture

## Scope

This document defines the four roles of the pipeline, the responsibilities and prohibitions of each role, the [Collaborator](00-glossary.md#roles) inventory, and the fixed collaboration sequence. Terms follow the [Glossary](00-glossary.md).

## A1 Role Model

- A1.1 The pipeline consists of four roles: [Developer](00-glossary.md#roles), [Manager](00-glossary.md#roles), [Executor](00-glossary.md#roles), and [Collaborators](00-glossary.md#roles). All four roles MUST be filled; no role MAY absorb another role's verification duty.
- A1.2 The collaboration sequence is fixed: the Developer scopes and decides → the Manager packages → the Executor builds → the Manager verifies → the Developer accepts.
- A1.3 The first three roles are actors. Collaborators are not: a Collaborator is a capability provider (a platform or service), carries no duties, and performs no verification. For the Collaborator role, "filled" in A1.1 means that every capability the pipeline needs has a provider registered in [08 Dependencies](08-dependencies.md).

## A2 Developer

- A2.1 The Developer designs and iterates the workflow boundaries and sets direction: scope, exclusions, and priority order.
- A2.2 The Developer approves decision items one at a time. The Manager MUST complete research before presenting an item (see [D0](02-workflow-spec.md#d0-meta-rule)).
- A2.3 The Developer performs final acceptance on a real device against the [Acceptance Checklist](00-glossary.md#work-units-and-artifacts).
- A2.4 During an active pipeline batch, the Developer (the human workflow designer) MUST NOT directly edit the Executor's in-flight implementation or perform the Manager's scheduling — this is a division-of-labor boundary to preserve independent review and prevent self-review, not a limitation on coding capability. Outside delegated batches, the Developer owns workflow and architecture evolution and retains full independent development capability.

## A3 Manager

- A3.1 The Manager decomposes the Developer's direction into [Task Packages](00-glossary.md#work-units-and-artifacts), each independently verifiable (see [D3](02-workflow-spec.md#d3-task-package-contract)).
- A3.2 The Manager reviews every Executor change and runs verification directly. The Manager MUST NOT accept the Executor's self-report as verification. Acceptance MUST be based on a written verification record — the commands run verbatim, their exit codes, execution timestamps, test counts before and after, the diff's commit SHA, and the paths of key logs — and the acceptance statement MUST cite that record (format: [templates/verification-record.md](../templates/verification-record.md); fields per [D6.7](02-workflow-spec.md#d6-tiered-verification)). No record, no acceptance: an acceptance that cites no record is treated as not verified.
- A3.3 For UI changes, the Manager produces render previews from real code, self-checks the previews, and routes them for confirmation per the graded rule of [D8.4](02-workflow-spec.md#d8-rendering) — micro changes are self-checked; medium and large changes go to the Developer for approval (see [D8](02-workflow-spec.md#d8-rendering)). Boundary: Manager-produced render previews serve the Developer confirmation gate specifically; the Executor's build-time self-verification renders are not restricted by this clause (see [D8.5](02-workflow-spec.md#d8-rendering)).
- A3.4 The Manager monitors quota on all platforms, assigns Model Tiers and pacing per batch, and halts work with a [Status Summary](00-glossary.md#work-units-and-artifacts) when a [Quota Circuit Breaker](00-glossary.md#quota-and-verification) trips.
- A3.5 The Manager MUST NOT write code in the Executor's place. Manager-authored code eliminates independent review. The same prohibition covers media production: the Manager MUST NOT edit video or build 3D models in the Executor's place. For video and 3D work, the Manager's duties are Task Package authoring, cross-node relay, and acceptance — frame sampling for video, image review for 3D (see [C4.3](04-capabilities-and-extensions.md#c43-code-driven-video-pipeline) and [C4.4](04-capabilities-and-extensions.md#c44-3d-modeling-and-rendering-pipeline)).

## A4 Executor

- A4.1 The Executor implements Task Packages, runs builds, and delivers changes that meet the package's commit requirements.
- A4.2 The Executor is autonomous on approach and implementation. A Task Package constrains the goal, the acceptance criteria, and the No-Go Zones; the implementation path is the Executor's decision, including substitution of a better path, which MUST be stated in the report.
- A4.3 The Executor reports results with evidence (test output, build output). Unsubstantiated completion claims are non-conforming.
- A4.4 The Executor MUST raise an [Objection](00-glossary.md#work-units-and-artifacts) and halt when any of three conditions holds: (a) the Task Package is ambiguous; (b) execution risks breaking existing behavior; (c) a significantly simpler approach exists. When the Manager and Executor disagree, they MUST first negotiate internally to converge within at most **3 rounds** before escalating: factual disputes are settled by verifiable evidence (reproduction, primary documentation, measurements), pure preference disputes escalate directly to the Developer rather than looping, and risk disputes are bounded by the No-Go red lines ([D16](02-workflow-spec.md#d16-no-go-list)). Every round MUST introduce new evidence or a concrete revised proposal — repeating prior arguments does not count as progress. Once converged, the unified plan is executed or presented; if still unresolved after 3 rounds, the Manager escalates to the Developer with both sides' evidence.
- A4.5 The Executor's remit covers media and 3D production code as well: video project code and compositing scripts, modeling code, and render scripts. Before handoff, the Executor MUST complete the stack's local deterministic self-checks and attach the reproducible render command and checkpoints (see [D6.3](02-workflow-spec.md#d6-tiered-verification)).

## A5 Collaborators

The Collaborator inventory — each capability's function, example providers, free-tier limit, and the action on limit exhaustion — is maintained as a single registry in [08 Dependencies](08-dependencies.md), together with the current product mappings. It is not restated here: the figures and providers change faster than the architecture, and a second copy drifts. The onboarding rules below (A6) are the normative part.

## A6 Collaborator Onboarding Rules

- A6.1 Free tier first: a Collaborator MUST operate on its free tier before any paid tier is considered.
- A6.2 Quota MUST be read from the official API or page. Quota MUST NOT be estimated or reconstructed from a local ledger. If a reading cannot be obtained, the Manager states the failure and proceeds without the figure.
- A6.3 **Adoption and rejection criteria.** A new tool, model, or third-party skill pack is adopted only after a small-scale evaluation against the production chain it would join. It MUST NOT be adopted when any of the following holds: (a) it duplicates a chain already verified in production; (b) its output cannot be verified as a real artifact produced from real inputs (see [D8.2](02-workflow-spec.md#d8-rendering) for the rendering case); (c) it inflates the Always-on Rules, the skill inventory, or Session context beyond the budgets of [D7](02-workflow-spec.md#d7-always-on-rules-budget). Rejected candidates are recorded in local research notes, not in this playbook.
- A6.4 **Research coverage and open-source verification.** Any landscape survey or tool-selection study MUST cover the categories currently in production use first and explicitly state its coverage boundaries and blind spots whenever coverage is incomplete. Before citing or recommending any open-source project's capabilities, the agent MUST directly confirm that the repository exists and inspect its live README and Releases; if the repository cannot be verified, report it as unverified first rather than describing features from memory (see [L16](06-field-lessons.md#l16-verify-repositories-and-declare-research-scope)).

## A7 Collaboration Sequence

One release, end to end:

1. **Decision.** The Developer defines the release scope and the definition of done.
2. **Packaging.** The Manager converts the scope into Task Packages with reference points, affected tests, No-Go Zones, and a verification level, and issues the packages to the Executor.
3. **Construction.** The Executor works in one continuous Session, batch by batch: code, affected tests, commits per specification. Out-of-scope or ambiguous items halt the batch and are reported before further work.
4. **Verification.** The Manager reviews the changes, re-runs the tests, and renders previews for UI work. Failed items return to the Executor; only passing work proceeds.
5. **Packaging and device testing.** The release build is produced and tested per [D12.1](02-workflow-spec.md#d12-cloud-device-testing) (mandatory Smoke Round triggers) and [D12.2](02-workflow-spec.md#d12-cloud-device-testing) (substitution rules).
6. **Merge and acceptance.** Passing work merges with a pre-release tag per [D15.4](02-workflow-spec.md#d15-delivery), and the Manager delivers the [Delivery Set](00-glossary.md#work-units-and-artifacts) for Developer real-device acceptance (high-risk merge exceptions follow [D15.5](02-workflow-spec.md#d15-delivery)).

Media and 3D deliverables run this same sequence with their own acceptance gates (see [C4.3](04-capabilities-and-extensions.md#c43-code-driven-video-pipeline) and [C4.4](04-capabilities-and-extensions.md#c44-3d-modeling-and-rendering-pipeline)).

## A8 Boundary Rationale

Rationale: each handoff is an independent check. The Executor's tests, the Manager's review, and the Developer's acceptance examine the same code from three positions. Collapsing the three roles into one agent removes all independent checks; the coordination cost saved reappears as rework.

## A9 Environment Topology

The pipeline runs on a star topology of environments: one [Manager Environment](00-glossary.md#infrastructure-and-rules) as the hub, plus one or more [Worker Nodes](00-glossary.md#infrastructure-and-rules) as spokes that never connect to each other (see A9.7). A Worker Node is any environment attached to the hub that executes Heavy Jobs; each node declares capability tags (`executor`, `build`, `signing`, `video-render`, `3d-render`, `compute-relay`), and Heavy Work is placed by capability, not by machine identity (see A9.5). A deployment MAY consolidate every capability onto a single Worker Node or spread them across several; the rules of this section hold either way. Coordination runs only in the Manager Environment.

```mermaid
flowchart TB
    O["Manager Environment (Hub)<br/>Coordination · Canonical media store · Cross-node relay"]
    W1["Worker Node — capabilities: executor · build · signing<br/>Executor Sessions · Builds · Signing · 3D modeling front end"]
    W2["Worker Node — capabilities: video-render · 3d-render<br/>Video rendering · Keyframe stills · Compositing · Headless 3D rendering"]
    O <-->|"SSH or platform channel · Task Packages and artifacts"| W1
    O <-->|"SSH or platform channel · Per-job synced inputs and outputs"| W2
```

The two Worker Nodes drawn here are one possible grouping of capabilities, not a required count: a deployment may merge all capabilities onto one node or split them across more, subject to the isolation rules of A9.8 and [P3](05-platform-access-and-credentials.md#p3-storage-domains).

| Environment / Role | Properties | Runs Here | Must Not Run |
|---|---|---|---|
| Manager Environment | A temporary sandbox with constrained CPU, memory, and storage; no build toolchain is installed | The Manager: coordination, Task Package authoring, review, scheduling, reporting, cross-node relay, and custody of raw media originals | Builds, training runs, rendering, and custody of signing material |
| Worker Node (any) | Any environment attached to the hub with a persistent workspace; it declares its capability tags and holds only the credentials of the storage domain(s) assigned to it (see [P3](05-platform-access-and-credentials.md#p3-storage-domains)) | Heavy Jobs matching its declared capabilities | Direct connection to another Worker Node; custody of credentials from a domain not assigned to it |
| Build Machine (role: `executor` · `build` · `signing`) | A Worker Node with a persistent home directory; the toolchain (JDK, SDK) and the Executor are installed; build caches reside on a dedicated data volume (see A9.3) | Builds, signing, Executor Sessions, the 3D modeling front end, and relays for long compute jobs | Coordination duties of the Manager Environment; persistent custody of raw media originals (see A9.8) |
| Render capabilities (`video-render` · `3d-render`) | Placed on a dedicated zero-credential Worker Node, or in an isolated logical boundary on a shared node; render execution has zero access to the signing credential domain (see A9.8) | Code-driven video rendering, keyframe still production, and media compositing; headless 3D rendering — lighting, materials, and camera work — from models and scripts synced per job | Builds, signing, credential custody, and any direct connection to another Worker Node |

- A9.1 The Manager reaches each Worker Node over SSH or the platform's access channel, through thin wrapper scripts that expose three actions: execute, upload, and download. Every Heavy Job is dispatched through this channel.
- A9.2 Heavy Jobs on a Worker Node are serialized under the [Mutual-Exclusion Lock](00-glossary.md#infrastructure-and-rules) (see [scripts/heavy-lock.sh](../scripts/heavy-lock.sh)): at most one Heavy Job runs at any time on that node.
- A9.3 Daemon memory on a Worker Node MUST be capped. Build caches MUST reside on the data volume, separate from the system disk.
- A9.4 At the end of a job, daemons MUST be stopped and temporary files removed. Dependency caches are exempt from cleanup (see [D10.5](02-workflow-spec.md#d10-build-machine-builds)).
- A9.5 Placement by capability is mandatory and follows the capability placement table above; violating the "Runs Here" / "Must Not Run" boundaries — including placing signing material outside [P3](05-platform-access-and-credentials.md#p3-storage-domains) — is prohibited.
- A9.6 Final acceptance by the Developer takes place on the Developer's own device, outside all environments.
- A9.7 **Star topology and isolation.** Worker Nodes MUST NOT connect to each other directly and MUST NOT hold peer SSH keys or tunnels. The Manager Environment is the sole hub: every cross-node transfer relays through it.
- A9.8 **Single-Copy Rule.** Each class of artifact has exactly one canonical copy; other nodes hold per-job replicas only, removed when the job closes.
  - **Media custody and ephemeral sync.** Raw media originals are canonical in the Manager Environment only. They reach a Worker Node carrying the `video-render` or `3d-render` capability solely as ephemeral per-job copies listed in the Task Package's asset manifest and MUST be removed on job close; originals MUST NOT reside persistently on any Worker Node or occupy the persistent build-cache volume.
  - **Signing-domain isolation.** Render jobs MUST execute with zero access to the signing/release credential domain. In multi-node deployments, place `video-render` and `3d-render` on zero-credential Worker Nodes separate from signing; in single-node deployments, isolate rendering within a separate logical boundary (e.g., a container or an unprivileged user/workspace) with no read access to signing material.
  - **Build-disk and toolchain discipline.** Heavy rendering toolchains (headless browsers, media compositors, headless 3D suites) SHOULD be isolated from nodes carrying the `build` capability to protect build storage and daemon headroom. Where an adopter consolidates capabilities onto a single Worker Node, persistent build caches MUST remain on their dedicated volume and render scratch/outputs MUST remain ephemeral.

| Artifact Class | Canonical Copy | Elsewhere |
|---|---|---|
| Project source code | The Git remote; the working copy on the Worker Node carrying the `build` capability | Per-job synced replicas on other Worker Nodes |
| Raw media assets | The Manager Environment | Ephemeral per-job copies on a `video-render` / `3d-render` node only; MUST NOT persist on any Worker Node or on the persistent build-cache volume |
| Credentials and signing material | Per the storage domains of [P3](05-platform-access-and-credentials.md#p3-storage-domains) | Never on a node the domain is not assigned to; render execution has zero access to the signing domain |
| Render outputs | Relayed to the Manager Environment for verification and delivery | Ephemeral on the producing node; cleaned on job close |

## Cross-References

- [02 · Development Workflow Spec](02-workflow-spec.md)
- [05 · Platform Access and Credentials](05-platform-access-and-credentials.md)
- [09 · Worker Node Setup](09-worker-node-setup.md)
