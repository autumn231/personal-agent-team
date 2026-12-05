---
id: team-architecture
scope: Role definitions, collaborator inventory, and the collaboration sequence
status: proven
---

# Team Architecture

## Scope

This document defines the four roles of the pipeline, the responsibilities and prohibitions of each role, the [Collaborator](00-glossary.md#roles) inventory, and the fixed collaboration sequence. Terms follow the [Glossary](00-glossary.md).

## A1 Role Model

- A1.1 The pipeline consists of four roles: [Boss](00-glossary.md#roles), [Manager](00-glossary.md#roles), [Executor](00-glossary.md#roles), and [Collaborators](00-glossary.md#roles). All four roles MUST be filled; no role MAY absorb another role's verification duty.
- A1.2 The collaboration sequence is fixed: the Boss decides → the Manager packages → the Executor builds → the Manager verifies → the Boss accepts.

## A2 Boss

- A2.1 The Boss sets direction: scope, exclusions, and priority order.
- A2.2 The Boss approves decision items one at a time. The Manager MUST complete research before presenting an item (see [D0](02-workflow-spec.md#d0-meta-rule)).
- A2.3 The Boss performs final acceptance on a real device against the [Acceptance Checklist](00-glossary.md#work-units-and-artifacts).
- A2.4 The Boss MUST NOT write code, modify implementation details, or perform the Manager's scheduling. Boss time is the scarcest resource in the system.

## A3 Manager

- A3.1 The Manager decomposes the Boss's direction into [Task Packages](00-glossary.md#work-units-and-artifacts), each independently verifiable (see [D3](02-workflow-spec.md#d3-task-package-contract)).
- A3.2 The Manager reviews every Executor change and runs verification directly. The Manager MUST NOT accept the Executor's self-report as verification. Acceptance MUST be based on a written verification record — the commands run verbatim, their exit codes, execution timestamps, test counts before and after, the diff's commit SHA, and the paths of key logs — and the acceptance statement MUST cite that record (format: [templates/verification-record.md](../templates/verification-record.md); fields per [D6.7](02-workflow-spec.md#d6-tiered-verification)). No record, no acceptance: an acceptance that cites no record is treated as not verified.
- A3.3 For UI changes, the Manager produces render previews from real code, self-checks the previews, and routes them for confirmation per the graded rule of [D8.4](02-workflow-spec.md#d8-rendering) — micro changes are self-checked; medium and large changes go to the Boss for approval (see [D8](02-workflow-spec.md#d8-rendering)).
- A3.4 The Manager monitors quota on all platforms, assigns Model Tiers and pacing per batch, and halts work with a [Status Summary](00-glossary.md#work-units-and-artifacts) when a [Quota Circuit Breaker](00-glossary.md#quota-and-verification) trips.
- A3.5 The Manager MUST NOT write code in the Executor's place. Manager-authored code eliminates independent review. The same prohibition covers media production: the Manager MUST NOT edit video or build 3D models in the Executor's place. For video and 3D work, the Manager's duties are Task Package authoring, cross-node relay, and acceptance — frame sampling for video, image review for 3D (see [C4.3](04-capabilities-and-extensions.md#c43-code-driven-video-pipeline) and [C4.4](04-capabilities-and-extensions.md#c44-3d-modeling-and-rendering-pipeline)).

## A4 Executor

- A4.1 The Executor implements Task Packages, runs builds, and delivers changes that meet the package's commit requirements.
- A4.2 The Executor is autonomous on approach and implementation. A Task Package constrains the goal, the acceptance criteria, and the No-Go Zones; the implementation path is the Executor's decision, including substitution of a better path, which MUST be stated in the report.
- A4.3 The Executor reports results with evidence (test output, build output). Unsubstantiated completion claims are non-conforming.
- A4.4 The Executor MUST raise an [Objection](00-glossary.md#work-units-and-artifacts) and halt when any of three conditions holds: (a) the Task Package is ambiguous; (b) execution risks breaking existing behavior; (c) a significantly simpler approach exists. The Manager answers Objections; unresolved disputes escalate to the Boss.
- A4.5 The Executor's remit covers media and 3D production code as well: video project code and compositing scripts, modeling code, and render scripts. Before handoff, the Executor MUST complete the stack's local deterministic self-checks and attach the reproducible render command and checkpoints (see [D6.3](02-workflow-spec.md#d6-tiered-verification)).

## A5 Collaborators

Each Collaborator has one defined function and one defined free-tier limit. The action on limit exhaustion MUST be decided before onboarding, not after. Free-tier figures are maintained only in [08 Dependencies](08-dependencies.md); consult the official source for current values.

| Function | Capability | Example Providers | Free-Tier Limit | Action on Exhaustion |
|---|---|---|---|---|
| Build hosting | Hosts the Executor, all builds, and the 3D modeling front end; custodies signing material; long-term online, sleeps when idle | A self-owned idle machine; a free-tier cloud development machine (e.g., InstaBox) | N/A (owned hardware) or one free-tier instance | Queue Heavy Jobs serially under the Mutual-Exclusion Lock |
| Video rendering | Renders code-driven video projects, produces keyframe stills, and composites final media on a dedicated node | Free-tier sandbox servers | One free-tier instance — see [08 Dependencies](08-dependencies.md) | Jobs are synced per task and cleaned on close |
| 3D rendering | Headless rendering of models with lighting, materials, and camera work on a dedicated node | Free-tier container hosts | One free-tier instance — see [08 Dependencies](08-dependencies.md) | Jobs are synced per task and cleaned on close |
| Coordination | Manager Environment for coordination, documents, light scripting | The sandbox bundled with the AI assistant | Included with the subscription | Keep light work only; builds and training run on the Build Machine |
| Training and stress compute | GPU/TPU training, bulk stress tests, short heavy jobs | Notebook GPU platforms (e.g., Kaggle) | Weekly GPU/TPU hours — see [08 Dependencies](08-dependencies.md) | Schedule within the weekly window; split long jobs |
| Training compute (fallback) | GPU notebook sessions held as a fallback access point | Notebook GPU platforms (e.g., Google Colab) | Free tier available | Available on demand; currently idle |
| Overflow compute | Overflow when free-tier compute capacity is exhausted | Serverless GPU platforms | Monthly free credit — see [08 Dependencies](08-dependencies.md) | State purpose and expected cost; spend only after Boss approval |
| Code hosting | Version control, collaboration, CI | GitHub | Monthly CI minutes — see [08 Dependencies](08-dependencies.md) | Reserve CI minutes for full test suites and bulk rendering |
| Device verification | Pre-release Smoke Rounds on physical hardware | Cloud Device Testing (e.g., Firebase Test Lab) | Daily device runs — see [08 Dependencies](08-dependencies.md) | One fixed Smoke Round per release; hold the retest reserve of D12.3 for retests |
| Deployment | Publishing of web projects | Edge hosting platforms (e.g., EdgeOne Pages) | Sufficient for small projects | Evaluate a paid tier only after traffic or build counts exceed the free tier |
| Platform services and documentation | Official documentation retrieval and platform resource management through the provider API | Developer platforms (e.g., Cloudflare) | Included with the account | API write operations follow the standard approval path for external changes |
| Web retrieval | Web search, page fetch, and typed web decisions through the provider's hosted MCP server | Web-retrieval MCP services (e.g., Parallel) | Anonymous tier; no account | Functions gated behind sign-in (e.g., deep research) are not onboarded |
| Network egress | Proxy egress through a distributed provider network | Egress networks (e.g., URNetwork) | Daily free-tier traffic — see [08 Dependencies](08-dependencies.md) | Defer non-essential proxied traffic until the daily reset |
| Notification | Delivery and decision notices to the Boss | Instant-messaging push services | Daily message allowance — see [08 Dependencies](08-dependencies.md) | Send deliveries and decision points only |
| Content production | Source-grounded notebooks for research material and drafting support | Notebook services (e.g., NotebookLM) | Free during the API public preview | The API surface is partial (see P1 in the Platform Access document); functions outside the API are performed in the web interface or not at all |
| Metered model seats | Pay-per-use flagship, review, and consultation models called by API; they fill the paid seats of the dual-track workflow | Metered API relays (e.g., Haoyong API, hhyapi.cc) | None (per-token billing) | Closed by default on the routine track; on the surge track, spend runs under a hard cost cap fixed before the run (see [07](07-dual-track-workflow.md)) |
| Backup | Scheduled mirroring of the workspace | Cloud-drive mirror sync | Sufficient for documents and configuration | Silent on success; alarm on failure; plaintext secrets MUST NOT enter the backup; encrypted disaster-recovery archives follow [P3.5](05-platform-access-and-credentials.md#p3-storage-domains) |

## A6 Collaborator Onboarding Rules

- A6.1 Free tier first: a Collaborator MUST operate on its free tier before any paid tier is considered.
- A6.2 Quota MUST be read from the official API or page. Quota MUST NOT be estimated or reconstructed from a local ledger. If a reading cannot be obtained, the Manager states the failure and proceeds without the figure.
- A6.3 **Adoption and rejection criteria.** A new tool, model, or third-party skill pack is adopted only after a small-scale evaluation against the production chain it would join. It MUST NOT be adopted when any of the following holds: (a) it duplicates a chain already verified in production; (b) its output cannot be verified as a real artifact produced from real inputs (see [D8.2](02-workflow-spec.md#d8-rendering) for the rendering case); (c) it inflates the Always-on Rules, the skill inventory, or Session context beyond the budgets of [D7](02-workflow-spec.md#d7-always-on-rules-budget). Rejected candidates are recorded in local research notes, not in this playbook.

## A7 Collaboration Sequence

One release, end to end:

1. **Decision.** The Boss defines the release scope and the definition of done.
2. **Packaging.** The Manager converts the scope into Task Packages with reference points, affected tests, No-Go Zones, and a verification level, and issues the packages to the Executor.
3. **Construction.** The Executor works in one continuous Session, batch by batch: code, affected tests, commits per specification. Out-of-scope or ambiguous items halt the batch and are reported before further work.
4. **Verification.** The Manager reviews the changes, re-runs the tests, and renders previews for UI work. Failed items return to the Executor; only passing work proceeds.
5. **Packaging and device testing.** The release build is produced. A Smoke Round on a Cloud Device Testing service is mandatory before a major release and for changes touching the native layer, permissions, or vendor-ROM behavior (the two cases of D12.1); other changes follow the substitution rules of [D12](02-workflow-spec.md#d12-cloud-device-testing).
6. **Merge and acceptance.** Once Manager verification passes, the change merges to the main line and a pre-release tag is cut (see [D15](02-workflow-spec.md#d15-delivery)). The Manager delivers the [Delivery Set](00-glossary.md#work-units-and-artifacts); the Boss executes the Acceptance Checklist on a real device, and that acceptance gates the formal release — not the merge. High-risk changes (native layer, permissions, data migrations) are the exception: they merge only after Boss acceptance.

Media and 3D deliverables run this same sequence with their own acceptance gates (see [C4.3](04-capabilities-and-extensions.md#c43-code-driven-video-pipeline) and [C4.4](04-capabilities-and-extensions.md#c44-3d-modeling-and-rendering-pipeline)).

## A8 Boundary Rationale

Rationale: each handoff is an independent check. The Executor's tests, the Manager's review, and the Boss's acceptance examine the same code from three positions. Collapsing the three roles into one agent removes all independent checks; the coordination cost saved reappears as rework.

## A9 Environment Topology

The pipeline runs on four environments in a star topology. The [Manager Environment](00-glossary.md#infrastructure-and-rules) is the hub; the [Build Machine](00-glossary.md#infrastructure-and-rules), the [Editing Node](00-glossary.md#infrastructure-and-rules), and the [Rendering Node](00-glossary.md#infrastructure-and-rules) are spokes that never connect to each other (see A9.7). Heavy work is placed by function (see A9.5); coordination runs only in the Manager Environment.

```mermaid
flowchart TB
    O["Manager Environment (Office · Hub)<br/>Coordination · Canonical media store · Cross-node relay"]
    B["Build Machine (Work Machine)<br/>Executor Sessions · Builds · Signing · 3D modeling front end"]
    E["Editing Node<br/>Video rendering · Keyframe stills · Compositing"]
    R["Rendering Node<br/>Headless 3D rendering · Lighting · Materials · Camera"]
    O <-->|"SSH · Task Packages and artifacts"| B
    O <-->|"SSH · Synced inputs, stills and renders"| E
    O <-->|"SSH · Synced models, scripts and renders"| R
```

| Environment | Properties | Runs Here | Must Not Run |
|---|---|---|---|
| Manager Environment | A temporary sandbox with constrained CPU, memory, and storage; no build toolchain is installed. In the reference deployment it is called "the Office" | The Manager: coordination, Task Package authoring, review, scheduling, reporting, cross-node relay, and custody of raw media originals | Builds, training runs, rendering, and custody of signing material |
| Build Machine | The reference deployment is one free-tier cloud development machine (e.g., InstaBox) with 4 vCPUs and 8 GB of RAM, as of writing; it has a persistent home directory, the toolchain (JDK, SDK) and the Executor are installed, and it sleeps when idle and wakes on demand. In the reference deployment it is called "the Work Machine" | Builds, signing, Executor Sessions, the 3D modeling front end, and relays for long compute jobs | Coordination duties of the Manager Environment; video rendering toolchains (headless browsers, media compositing tools) and custody of raw media originals — its disk is reserved for builds |
| Editing Node | A free-tier cloud sandbox server of roughly 1 vCPU and 4 GB of RAM, as of writing; online on demand; holds no credentials | Code-driven video rendering, keyframe still production, and media compositing | Builds, signing, credential custody, and any direct connection to another spoke |
| Rendering Node | A free-tier cloud container of 2 vCPUs and 6 GB of RAM, as of writing; online on demand; holds no credentials | Headless 3D rendering — lighting, materials, and camera work — from models and scripts synced per job | Builds, signing, credential custody, and any direct connection to another spoke |

- A9.1 The Manager reaches each spoke over SSH through thin wrapper scripts that expose three actions: execute, upload, and download. Every Heavy Job is dispatched through this channel.
- A9.2 Heavy Jobs on the Build Machine are globally serialized under the [Mutual-Exclusion Lock](00-glossary.md#infrastructure-and-rules) (see [scripts/heavy-lock.sh](../scripts/heavy-lock.sh)): at most one Heavy Job runs at any time.
- A9.3 Daemon memory on the Build Machine MUST be capped. Build caches MUST reside on the data volume, separate from the system disk.
- A9.4 At the end of a job, daemons MUST be stopped and temporary files removed. Dependency caches are exempt from cleanup (see [D10.5](02-workflow-spec.md#d10-build-machine-builds)).
- A9.5 Placement is mandatory, by function: builds, signing, Executor coding Sessions, the 3D modeling front end, and long compute jobs MUST run on the Build Machine; video rendering and compositing MUST run on the Editing Node; 3D rendering MUST run on the Rendering Node. The Manager Environment MUST NOT execute builds, training, or rendering and MUST NOT hold signing material (see [P3](05-platform-access-and-credentials.md#p3-storage-domains) and [P4](05-platform-access-and-credentials.md#p4-storage-rationale)).
- A9.6 Final acceptance by the Boss takes place on the Boss's own device, outside all environments.
- A9.7 **Star topology and isolation.** The three spokes MUST NOT connect to each other directly and MUST NOT hold peer SSH keys or tunnels. The Manager Environment is the sole hub: every cross-node transfer relays through it.
- A9.8 **Single-Copy Rule.** Each class of artifact has exactly one canonical copy; other nodes hold per-job replicas only, removed when the job closes.

| Artifact Class | Canonical Copy | Elsewhere |
|---|---|---|
| Project source code | The Git remote; the working copy on the Build Machine | Per-job synced replicas on the Editing and Rendering Nodes |
| Raw media assets | The Manager Environment | Synced to the Editing Node per job; MUST NOT reside on the Build Machine |
| Credentials and signing material | Per the storage domains of [P3](05-platform-access-and-credentials.md#p3-storage-domains) | Never on the Editing or Rendering Nodes |
| Render outputs | Relayed to the Manager Environment for verification and delivery | Ephemeral on the producing node; cleaned on job close |

## Cross-References

- [02 · Development Workflow Spec](02-workflow-spec.md)
- [05 · Platform Access and Credentials](05-platform-access-and-credentials.md)
