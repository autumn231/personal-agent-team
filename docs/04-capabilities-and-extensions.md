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
- C1.2 Beyond workflow design and architectural scoping, routine per-cycle human intervention concentrates at two control points: scoping decisions at the start and final acceptance at the end.

### C2 Parallel Maintenance of Multiple Projects

- C2.1 The Manager schedules tasks, quota, and acceptance cadence across projects centrally; one project advances while others wait, without Developer context-switching.
- C2.2 Each project keeps separate Task Packages and Acceptance Checklists. The quota pool is shared; the Quota Circuit Breaker (D4) prevents a single project from exhausting the pool.

### C3 Orchestration of Remote Compute Jobs

Long-running jobs (e.g., GPU training, inference) run under four rule groups:

- C3.1 Queueing: Heavy Jobs are serialized by the Mutual-Exclusion Lock; jobs are scheduled against the Cycle Pool (e.g., a notebook GPU platform grants a weekly GPU-hour allowance — figures: see [08 Dependencies](08-dependencies.md); consult the official quota page).
- C3.2 Billing: quota is read from the official source before scheduling; the billing treatment of failed sessions is established before the run and budgeted at worst case (see [L2](06-field-lessons.md#l2-failed-session-billing)); duration guardrails are written into the job definition.
- C3.3 Checkpoints: long jobs persist state in stages; an interruption resumes from the last checkpoint, not from zero.
- C3.4 Acceptance: outputs are checked item by item against the criteria fixed before the run. A job's self-report is not acceptance evidence (see [L4](06-field-lessons.md#l4-acceptance-is-not-execution)).
- C3.5 Direct node submission: remote compute jobs MAY be submitted directly from a Worker Node carrying the `compute-relay` capability using submission credentials in its Build-Machine-Only domain ([P3.2](05-platform-access-and-credentials.md#p3-storage-domains)) without routing job payloads through the Manager Environment. The Manager side retains at most read-only status and quota inspection access and MUST NOT duplicate job submission.

### C4 Content Production Collaboration

- C4.1 Non-code output follows the same division of labor: the Manager decomposes structure and source materials; the Executor produces the draft; the Manager reviews; the Developer gives final approval.
- C4.2 Acceptance criteria for content replace tests with fact-checking and form review; all other gates are unchanged.

### C4.3 Code-Driven Video Pipeline

*On-demand pipeline: load this section when a video job opens; it is not part of the always-on core.*

- C4.3.1 Division of labor: the Executor authors the video project (the reference implementation is a Remotion project) and the compositing scripts, and completes local deterministic self-checks (e.g., type checking) before handoff, attaching the render command and checkpoints (see [D6.3](02-workflow-spec.md#d6-tiered-verification)). The Manager reviews, relays the job through the Manager Environment to the Worker Node carrying the `video-render` capability, and accepts by frame sampling.
- C4.3.2 Node and asset boundaries: raw media originals are canonical in the Manager Environment only and reach the `video-render` node solely as ephemeral per-job copies listed in the Task Package's asset manifest; they MUST NOT persist on any Worker Node or on the persistent build-cache volume. Render jobs execute with zero access to the signing credential domain — on a dedicated zero-credential node, or in an isolated logical boundary on a shared node — and heavy rendering toolchains (headless browsers, media compositing tools) SHOULD be isolated from the `build` environment (see [D3.8](02-workflow-spec.md#d3-task-package-contract) and [A9.8](01-team-architecture.md#a9-environment-topology)).
- C4.3.3 Acceptance gates, in order: storyboard confirmation by the Developer → keyframe still review (stills are produced on the `video-render` node) → full render → frame sampling and per-stream verification of the final media (see [L5](06-field-lessons.md#l5-verify-every-stream-of-a-media-deliverable)).

### C4.4 3D Modeling and Rendering Pipeline

*On-demand pipeline: load this section when a 3D job opens; it is not part of the always-on core.*

- C4.4.1 Tool relay: modeling runs in a headless parametric modeling engine (the reference implementation is Forma, a Rust engine that evaluates modeling code to watertight meshes in milliseconds) and exports an interchange model (.glb). Lighting, materials, and camera work and the final render run in a headless 3D suite (the reference implementation is Blender) on the Worker Node carrying the `3d-render` capability.
- C4.4.2 Division of labor: the Executor authors the modeling code and the render scripts and completes local deterministic self-checks (evaluation reports, script syntax checks) before handoff, attaching the render command and checkpoints. The Manager relays the job to the `3d-render` node and accepts by image review.
- C4.4.3 The pipeline skill is maintained on one side only (the Executor side, without cross-node transfer commands); the Manager side keeps only a pointer to it and does not maintain a duplicate copy.
- C4.4.4 Acceptance gates, in order: specification confirmation → evaluation-report self-check → low-sample form render → full render → image review.

### C4.5 Fast-Lane Iteration Protocol

*On-demand protocol: load this section when a C4 creative-deliverable iteration round opens; it is not part of the always-on core.*

- C4.5.1 Scope and dual-track switching: iterative rounds for creative deliverables under the C4 pipelines run under the dual-track tag declared at the top of the [Task Package](00-glossary.md#work-units-and-artifacts) (tag positioning: see [D3.2](02-workflow-spec.md#d3-task-package-contract)). The Executor switches verification and acceptance depth automatically according to that tag without requesting separate confirmation.
- C4.5.2 Incremental Task Package: a `FAST-LANE` Task Package carries only the baseline-specification reference, the delta changes for the current round, the red lines, and the delivery path; it MUST NOT repeat the full baseline specification settled in the initial round.
- C4.5.3 Incremental reproduction and reuse: when the project supports per-segment caching, artifacts from unchanged segments are reused by default; only the modified segments are regenerated and recomposited.
- C4.5.4 Single-command machine self-check: after production, a single reusable check script runs once and reports deliverable existence, frame count, per-stream duration, resolution and codec, and audio-video duration delta, while automatically extracting one keyframe per segment (see [L5](06-field-lessons.md#l5-verify-every-stream-of-a-media-deliverable)).
- C4.5.5 Minimal evidence: iterative rounds retain only one keyframe per segment under `preview_frames/` in the delivery directory and skip cut-point comparisons, contact sheets, and zoom-in montages. The Executor visually spot-checks only the segments modified in the current round.
- C4.5.6 Acceptance division of labor: in a `FAST-LANE` round, the Manager performs a fast visual check of the final output and keyframes and ships directly. Full acceptance — red-line re-scan, checksum alignment, complete delivery report, and independent Manager re-verification — runs once at the `FINAL-GATE` round (tiered verification: see [D6](02-workflow-spec.md#d6-tiered-verification)).
- C4.5.7 Return format: `FAST-LANE` rounds follow the three-line return defined in [D3.2](02-workflow-spec.md#d3-task-package-contract).
- C4.5.8 Non-negotiable floors: iterative runs MUST NOT overwrite prior-version deliverables; credentials MUST NOT appear in deliverables or reports; media assets MUST remain lossless throughout the pipeline.

### C5 Unattended Routine Duty

- C5.1 Routine work runs unattended under a silence-by-default rule: scheduled inspections; state monitoring that reports on change and stays silent on no-change; incremental backups by scheduled mirroring (silent on success, alarm on failure); quota bookkeeping by snapshot after each official read.
- C5.2 A duty automation MUST emit a message only when a defined trigger condition holds. Continuous notification output is non-conforming.
- C5.3 **Active failure alarm — no silent continuation.** Whenever any scheduled inspection, backup, sync, or monitor encounters a connection failure, expired credential, or inability to obtain a real result, it MUST emit an active alarm immediately naming the fault and affected capability. Silently continuing or looping on stale state is prohibited (see [P6.6](05-platform-access-and-credentials.md#p6-maintenance-notes)).
- C5.4 **Stop on approval-gate rejection.** When an unattended or batched operation requires an explicit human approval gate (e.g., batch upload approval or a [D0.1](02-workflow-spec.md#d0-meta-rule) Class A gate) and the Developer rejects the prompt, execution MUST halt immediately. Retrying the rejected prompt or bypassing the gate through an alternate channel is prohibited; resume from the last checkpoint only after the Developer explicitly instructs to continue.

## Reserved Extension Paths

Reserved items MUST NOT be cited as capabilities. Each path below is recorded in one line: what it is, and what would have to be true before it is enabled.

### C6 Additional Stack Profiles

- Status: reserved. Only the Android profile ([03](03-android-profile.md)) is proven; web, backend, and data-pipeline profiles occupy reserved slots and must pass field testing on their own stack before their status changes.

### C7 Multiple or Substituted Executors

- Status: reserved. A single Executor is proven; substitution or parallelism is untested (instruction-following and failure modes differ per agent) and must be trialed on small batches before scale-up.

### C8 Role Fission

- Status: reserved. The Manager splits into dedicated reviewer, tester, and operator only when a review backlog persists for two consecutive weeks; below that trigger, fission is not cost-effective.

### C9 Paid-Tier Expansion

- Status: reserved. A Collaborator upgrades only when its free tier falls short in two consecutive weeks and the bottleneck is confirmed at that Collaborator; advance payment and payment methods on file are prohibited ([D16.1](02-workflow-spec.md#d16-no-go-list)).

### C10 Deeper Automation

- Status: reserved. Full release automation is a mechanical extension of C1; one step is excluded by decision and never automates: Developer final acceptance on a real device ([A2.3](01-team-architecture.md#a2-developer)).

## Cross-References

- [01 · Team Architecture](01-team-architecture.md)
- [02 · Development Workflow Spec](02-workflow-spec.md)
