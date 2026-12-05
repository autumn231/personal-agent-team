---
id: capabilities-and-extensions
scope: Capabilities proven in practice and extension paths reserved but not enabled
status: proven
---

# Capabilities and Extensions

## Scope

This document records two disjoint sets: capabilities proven in practice (C1–C5, status: proven) and extension paths reserved in the structure but not enabled or tested (C6–C10, status: reserved). Reserved items MUST NOT be cited as capabilities. Terms follow the [Glossary](00-glossary.md).

## Proven Capabilities

### C1 Continuous Iteration and Release Pipeline

- C1.1 The full chain has been run repeatedly for real applications: requirements confirmation → Task Packaging → Executor implementation → Tiered Verification → Render Acceptance → Smoke Round → release delivery.
- C1.2 Human input in the chain is exactly two items: decisions at the start and final acceptance at the end.

### C2 Parallel Maintenance of Multiple Projects

- C2.1 The Manager schedules tasks, quota, and acceptance cadence across projects centrally; one project advances while others wait, without Boss context-switching.
- C2.2 Each project keeps separate Task Packages and Acceptance Checklists. The quota pool is shared; the Quota Circuit Breaker (D4) prevents a single project from exhausting the pool.

### C3 Orchestration of Remote Compute Jobs

Long-running jobs (e.g., GPU training, inference) run under four rule groups:

- C3.1 Queueing: Heavy Jobs are serialized by the Mutual-Exclusion Lock; jobs are scheduled against the Cycle Pool (e.g., a notebook GPU platform grants a weekly GPU-hour allowance — figures: see [08 Dependencies](08-dependencies.md); consult the official quota page).
- C3.2 Billing: quota is read from the official source before scheduling; the billing treatment of failed sessions is established before the run and budgeted at worst case (see [L2](06-field-lessons.md#l2-failed-session-billing)); duration guardrails are written into the job definition.
- C3.3 Checkpoints: long jobs persist state in stages; an interruption resumes from the last checkpoint, not from zero.
- C3.4 Acceptance: outputs are checked item by item against the criteria fixed before the run. A job's self-report is not acceptance evidence (see [L4](06-field-lessons.md#l4-acceptance-is-not-execution)).

### C4 Content Production Collaboration

- C4.1 Non-code output follows the same division of labor: the Manager decomposes structure and source materials; the Executor produces the draft; the Manager reviews; the Boss gives final approval.
- C4.2 Acceptance criteria for content replace tests with fact-checking and form review; all other gates are unchanged.

### C4.3 Code-Driven Video Pipeline

- C4.3.1 Division of labor: the Executor authors the video project (the reference implementation is a Remotion project) and the compositing scripts, and completes local deterministic self-checks (e.g., type checking) before handoff, attaching the render command and checkpoints (see [D6.3](02-workflow-spec.md#d6-tiered-verification)). The Manager reviews, relays the job through the Manager Environment to the [Editing Node](00-glossary.md#infrastructure-and-rules), and accepts by frame sampling.
- C4.3.2 Node and asset boundaries: video rendering toolchains (headless browsers, media compositing tools) are NOT installed on the Build Machine, and raw media originals MUST NOT reside there. Originals are canonical in the Manager Environment and reach the Editing Node per job, listed in the Task Package's asset manifest (see [D3.8](02-workflow-spec.md#d3-task-package-contract) and [A9.8](01-team-architecture.md#a9-environment-topology)).
- C4.3.3 Acceptance gates, in order: storyboard confirmation by the Boss → keyframe still review (stills are produced on the Editing Node) → full render → frame sampling and per-stream verification of the final media (see [L5](06-field-lessons.md#l5-verify-every-stream-of-a-media-deliverable)).

### C4.4 3D Modeling and Rendering Pipeline

- C4.4.1 Tool relay: modeling runs in a headless parametric modeling engine (the reference implementation is Forma, a Rust engine that evaluates modeling code to watertight meshes in milliseconds) and exports an interchange model (.glb). Lighting, materials, and camera work and the final render run in a headless 3D suite (the reference implementation is Blender) on the [Rendering Node](00-glossary.md#infrastructure-and-rules).
- C4.4.2 Division of labor: the Executor authors the modeling code and the render scripts and completes local deterministic self-checks (evaluation reports, script syntax checks) before handoff, attaching the render command and checkpoints. The Manager relays the job to the Rendering Node and accepts by image review.
- C4.4.3 The pipeline skill is maintained in two copies with identical normative content — one for the Manager, one for the Executor. The Executor's copy omits the cross-node transfer commands, which are the Manager's alone.
- C4.4.4 Acceptance gates, in order: specification confirmation → evaluation-report self-check → low-sample form render → full render → image review.

### C5 Unattended Routine Duty

- C5.1 Routine work runs unattended under a silence-by-default rule: scheduled inspections; state monitoring that reports on change and stays silent on no-change; incremental backups by scheduled mirroring (silent on success, alarm on failure); quota bookkeeping by snapshot after each use.
- C5.2 A duty automation MUST emit a message only when a defined trigger condition holds. Continuous notification output is non-conforming.

## Reserved Extension Paths

### C6 Additional Stack Profiles

- Status: reserved. The general layer is stack-independent; exactly one implementation profile (Android, [03](03-android-profile.md)) is proven. Profiles for web, backend services, and data pipelines occupy reserved slots (new numbered documents in `docs/`). Each profile MUST pass field testing on its own stack before its status changes to proven.

### C7 Multiple or Substituted Executors

- Status: reserved. Only a single Executor is proven. Parallel Executors and substitution of other coding agents are untested: the Task Package contract and the acceptance split are Executor-independent by design, but instruction-following, context management, and failure modes differ between agents. Any substitution MUST be trialed on small batches before scale-up.

### C8 Role Fission

- Status: reserved. At larger scale the Manager role splits into dedicated reviewer (review only, no packaging), dedicated tester (owns tests and baselines), and dedicated operator (owns machines and quota). The trigger condition is a review backlog that persists for two consecutive weeks, measured as Executor reports still awaiting Manager review at the close of each of those weeks. Below that trigger, fission is not cost-effective.

### C9 Paid-Tier Expansion

- Status: reserved. Each Collaborator has a predefined upgrade point (metered compute, a higher device-testing tier, CI minute packs, a larger Build Machine). Upgrade requires both conditions: (a) the free tier falls short in two consecutive weeks; (b) the bottleneck is confirmed at that Collaborator. Advance payment and payment methods kept on file are prohibited (see [D16.1](02-workflow-spec.md#d16-no-go-list)).

### C10 Deeper Automation

- Status: reserved. Full release automation (automatic merge and distribution after acceptance) and delivery to additional platforms are mechanical extensions of C1. One step is excluded from automation by decision: Boss final acceptance on a real device (see [A2.3](01-team-architecture.md#a2-boss)).

## Cross-References

- [01 · Team Architecture](01-team-architecture.md)
- [02 · Development Workflow Spec](02-workflow-spec.md)
