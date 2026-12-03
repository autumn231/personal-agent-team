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
- A2.2 The Boss approves decision items one at a time. The Manager MUST complete research before presenting an item (see [D0](02-workflow-spec.md#d0-decisions-first)).
- A2.3 The Boss performs final acceptance on a real device against the [Acceptance Checklist](00-glossary.md#work-units-and-artifacts).
- A2.4 The Boss MUST NOT write code, modify implementation details, or perform the Manager's scheduling. Boss time is the scarcest resource in the system.

## A3 Manager

- A3.1 The Manager decomposes the Boss's direction into [Task Packages](00-glossary.md#work-units-and-artifacts), each independently verifiable (see [D3](02-workflow-spec.md#d3-task-package-contract)).
- A3.2 The Manager reviews every Executor change and runs verification directly. The Manager MUST NOT accept the Executor's self-report as verification.
- A3.3 For UI changes, the Manager produces render previews from real code, self-checks the previews, and submits the previews to the Boss for approval (see [D9](02-workflow-spec.md#d9-render-acceptance)).
- A3.4 The Manager monitors quota on all platforms, assigns Model Tiers and pacing per batch, and halts work with a [Status Summary](00-glossary.md#work-units-and-artifacts) when a [Quota Circuit Breaker](00-glossary.md#quota-and-verification) trips.
- A3.5 The Manager MUST NOT write code in the Executor's place. Manager-authored code eliminates independent review.

## A4 Executor

- A4.1 The Executor implements Task Packages, runs builds, and delivers changes that meet the package's commit requirements.
- A4.2 The Executor is autonomous on approach and implementation. A Task Package constrains the goal, the acceptance criteria, and the No-Go Zones; the implementation path is the Executor's decision, including substitution of a better path, which MUST be stated in the report.
- A4.3 The Executor reports results with evidence (test output, build output). Unsubstantiated completion claims are non-conforming.
- A4.4 The Executor MUST raise an [Objection](00-glossary.md#work-units-and-artifacts) and halt when any of three conditions holds: (a) the Task Package is ambiguous; (b) execution risks breaking existing behavior; (c) a significantly simpler approach exists. The Manager answers Objections; unresolved disputes escalate to the Boss.

## A5 Collaborators

Each Collaborator has one defined function and one defined free-tier limit. The action on limit exhaustion MUST be decided before onboarding, not after. Free-tier figures are orders of magnitude as of writing; consult the official source for current values.

| Function | Capability | Example Providers | Free-Tier Limit | Action on Exhaustion |
|---|---|---|---|---|
| Build hosting | Hosts the Executor and all builds; custodies signing material | A self-owned idle machine; a small cloud instance | N/A (owned hardware) or one small instance | Queue Heavy Jobs serially under the Mutual-Exclusion Lock |
| Coordination | Manager Environment for coordination, documents, light scripting | The sandbox bundled with the AI assistant | Included with the subscription | Keep light work only; builds and training run on the Build Machine |
| Training and stress compute | GPU/TPU training, bulk stress tests, short heavy jobs | Notebook GPU platforms (e.g., Kaggle) | 30 GPU-hours and 20 TPU-hours per week | Schedule within the weekly window; split long jobs |
| Overflow compute | Overflow when free-tier compute capacity is exhausted | Serverless GPU platforms | USD 30 of free credit per month | State purpose and expected cost; spend only after Boss approval |
| Code hosting | Version control, collaboration, CI | GitHub | 2,000 CI minutes per month | Reserve CI minutes for full test suites and bulk rendering |
| Device verification | Pre-release Smoke Rounds on physical hardware | Cloud Device Testing (e.g., Firebase Test Lab) | 5 physical-device and 10 virtual-device runs per day | One fixed Smoke Round per release; hold the remainder for retests |
| Deployment | Publishing of web projects | Edge hosting platforms (e.g., EdgeOne Pages) | Sufficient for small projects | Evaluate a paid tier only after traffic or build counts exceed the free tier |
| Notification | Delivery and decision notices to the Boss | Instant-messaging push services | 300 messages per day | Send deliveries and decision points only |
| Backup | Scheduled mirroring of the workspace | Cloud-drive mirror sync | Sufficient for documents and configuration | Silent on success; alarm on failure; secrets MUST NOT enter the backup |

## A6 Collaborator Onboarding Rules

- A6.1 Free tier first: a Collaborator MUST operate on its free tier before any paid tier is considered.
- A6.2 Quota MUST be read from the official API or page. Quota MUST NOT be estimated or reconstructed from a local ledger. If a reading cannot be obtained, the Manager states the failure and proceeds without the figure.

## A7 Collaboration Sequence

One release, end to end:

1. **Decision.** The Boss defines the release scope and the definition of done.
2. **Packaging.** The Manager converts the scope into Task Packages with reference points, affected tests, No-Go Zones, and a verification level, and issues the packages to the Executor.
3. **Construction.** The Executor works in one continuous Session, batch by batch: code, affected tests, commits per specification. Out-of-scope or ambiguous items halt the batch and are reported before further work.
4. **Verification.** The Manager reviews the changes, re-runs the tests, and renders previews for UI work. Failed items return to the Executor; only passing work proceeds.
5. **Packaging and Smoke Round.** The release build is produced and passes one Smoke Round on a Cloud Device Testing service.
6. **Acceptance.** The Manager delivers the [Delivery Set](00-glossary.md#work-units-and-artifacts). The Boss executes the Acceptance Checklist on a real device. Merge to the main line and documentation updates occur only after acceptance passes.

## A8 Boundary Rationale

Rationale: each handoff is an independent check. The Executor's tests, the Manager's review, and the Boss's acceptance examine the same code from three positions. Collapsing the three roles into one agent removes all independent checks; the coordination cost saved reappears as rework.

## Cross-References

- [02 · Development Workflow Spec](02-workflow-spec.md)
- [05 · Platform Access and Credentials](05-platform-access-and-credentials.md)
