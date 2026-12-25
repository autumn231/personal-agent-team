# Changelog

All notable changes to this playbook are recorded here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/); entries are dated rather than versioned, matching how the playbook itself is maintained.

## [2026-12-25] — Narrative alignment, redaction, link fixes, and Batch 4–6 governance sync

### Added

- **Third-party API data-retention and training boundary (Batch 6 / S-13)** ([P5.7](docs/05-platform-access-and-credentials.md#p5-handling-prohibitions), [07](docs/07-dual-track-workflow.md#seats-surge-only)): prohibited sending credentials, private source code, real user data, or unpublished project materials to third-party, community-hosted, or aggregated API endpoints unless zero-retention and no-training guarantees are explicitly confirmed, requiring sanitization or routing to verified endpoints.
- **Pre-delivery automated gate and CI validator self-tests (Batch 4 / S-04)** ([scripts/validate-delivery.py](scripts/validate-delivery.py), `.github/workflows/check-references.yml`, [D6.14](docs/02-workflow-spec.md#d6-tiered-verification), [D15.1](docs/02-workflow-spec.md#d15-delivery), [README.md](README.md), [README.en.md](README.en.md), [90](docs/90-quickstart.md), [AGENT_BOOTSTRAP.md](AGENT_BOOTSTRAP.md)): added a zero-dependency generic pre-delivery gate script checking attachments, three-part report structure, and packaged-release notification markers (intentionally leaving client-specific double-extension workarounds to local rules), with built-in `--self-test`; wired both `validate-dispatch.py --self-test` and `validate-delivery.py --self-test` into CI.
- **Multi-model cross-review mechanism (D6.15)** ([02](docs/02-workflow-spec.md#d6-tiered-verification), [00](docs/00-glossary.md#quota-and-verification), [07](docs/07-dual-track-workflow.md#surge-track), [README.md](README.md), [README.en.md](README.en.md)): codified cross-model blind peer review with six mandatory principles — independent model-family blind isolation, no Executor self-review as acceptance, advisory-only review opinions triaged by the Manager, target-bar calibration, Short-Window quota pacing and cost caps, and evidence-backed findings only.
- **Unattended failure alarm & approval-gate halt (Batch 4 / S-02)** ([C5.3–C5.4](docs/04-capabilities-and-extensions.md#c5-unattended-routine-duty), [D0.1](docs/02-workflow-spec.md#d0-meta-rule), [P6.6](docs/05-platform-access-and-credentials.md#p6-maintenance-notes), [AGENT_BOOTSTRAP.md](AGENT_BOOTSTRAP.md)): mandated active alarms on scheduled-task/credential failures (no silent continuation) and immediate halt without retry or bypass when a human approval gate is rejected.
- **External/peer sharing boundary and open-source/research verification (Batch 5 / S-09, S-10)** ([P5.6](docs/05-platform-access-and-credentials.md#p5-handling-prohibitions), [A6.4](docs/01-team-architecture.md#a6-collaborator-onboarding-rules), [L16](docs/06-field-lessons.md#l16-verify-repositories-and-declare-research-scope)): added sanitization and provisional-draft boundaries for sharing methodology with external collaborators or peer agents; added live repository verification (README + Releases) before citing open-source features and mandatory coverage/blind-spot declarations in surveys.
- **Execution-side quota-saving discipline and direct compute submission (Batch 5 / S-07, S-12)** ([D4.7](docs/02-workflow-spec.md#d4-quota-discipline), [C3.5](docs/04-capabilities-and-extensions.md#c3-orchestration-of-remote-compute-jobs)): codified the five execution-side quota-saving habits plus durable dual-metric cycle trend tracking (Cycle Pool remaining + Session count), and documented direct remote-compute submission from `compute-relay` Worker Nodes without control-plane payload relay.

### Changed

- **Batch 6 workflow refinements: scene-indexed memory, Class A Manager recommendation, and ASCII attachment integrity (S-14, S-15, S-16)** ([D7.7](docs/02-workflow-spec.md#d7-always-on-rules-budget), [D0.1](docs/02-workflow-spec.md#d0-meta-rule), [AGENT_BOOTSTRAP.md](AGENT_BOOTSTRAP.md), [D15.1](docs/02-workflow-spec.md#d15-delivery)): extended D7.7 with Manager-side layered scene-indexed memory (lightweight resident index, per-scene files loaded on demand before task start); updated D0.1 and `AGENT_BOOTSTRAP.md` so Class A items are enumerated upfront and confirmed item by item with an explicit Manager recommendation and concise rationale; refined D15.1 to require pure ASCII filenames for build-artifact delivery attachments and post-transfer verification that the extension remains intact.
- **Cloud-first smoke testing and standing Git noreply hygiene (Batch 4 / S-01, S-03)** ([D12.1–D12.2](docs/02-workflow-spec.md#d12-cloud-device-testing), [AND4.1](docs/03-android-profile.md#and4-pre-release-smoke-round), [P5.5](docs/05-platform-access-and-credentials.md#p5-handling-prohibitions), [L15](docs/06-field-lessons.md#l15-opening-a-private-repository-starts-with-history), [09](docs/09-worker-node-setup.md)): expanded D12.1/AND4.1 with cloud-first smoke verification before delivering internal demos or acceptance builds to the Developer within the D12.3 daily retest reserve; codified standing noreply Git `user.email` hygiene on Worker Nodes and public repositories alongside full-history commit metadata auditing (`git log --all --format="%ae %ce"`).
- **Skill-suite governance expanded (D7.8)** ([02](docs/02-workflow-spec.md#d7-always-on-rules-budget), [09](docs/09-worker-node-setup.md#3-skill-set-activation-and-parking), [00](docs/00-glossary.md#infrastructure-and-rules), [README.md](README.md), [README.en.md](README.en.md)): fleshed out the complete generic skill-suite lifecycle — domain suite taxonomy, canonical parking store with manifest, composable/stackable per-job activation, mandatory pre-dispatch parking scan, pre-install announcement with on-disk receipt verification, and strict Manager/Executor inventory separation.
- **Batch 5 collaboration, quota sync, dispatch linting, and control-plane resilience (S-05, S-06, S-08, S-11, S-12)** ([D4.1–D4.2](docs/02-workflow-spec.md#d4-quota-discipline), [D4.6](docs/02-workflow-spec.md#d4-quota-discipline), [scripts/usage-snapshot-hook.sh](scripts/usage-snapshot-hook.sh), [scripts/validate-dispatch.py](scripts/validate-dispatch.py), [D3.13](docs/02-workflow-spec.md#d3-task-package-contract), [templates/task-package.md](templates/task-package.md), [05](docs/05-platform-access-and-credentials.md#p1-access-inventory), [A4.4](docs/01-team-architecture.md#a4-executor), [D3.12](docs/02-workflow-spec.md#d3-task-package-contract), [L12](docs/06-field-lessons.md#l12-waiting-on-background-processes), [09](docs/09-worker-node-setup.md)): paired every official usage read with shared-view publication and pre-publish freshness/completeness checks; added `track_tag` (`FAST-LANE` | `FINAL-GATE`) and empty/placeholder body-section validation to `validate-dispatch.py` with self-tests and explicit `N/A` allowance in D3.13; aligned P1/P3.1–P3.2 for direct `compute-relay` submission; codified 3-round evidence-backed Manager–Executor disagreement convergence (facts by evidence, preferences escalated, risks bounded by red lines, new evidence every round); clarified that control-plane disconnects/restarts never mark running Worker Node jobs failed; added pre-dispatch reads and explicit cost/quota ceilings to D4.6.

- **Bilingual narrative alignment** ([README.md](README.md), [README.en.md](README.en.md), [00](docs/00-glossary.md), [A2.4](docs/01-team-architecture.md#a2-developer), [C1.2](docs/04-capabilities-and-extensions.md#c1-continuous-iteration-and-release-pipeline)): unified the human role framing as Developer (Workflow Designer) across both READMEs (including diagrams, Worker Node terminology, and retention of independent development capability), clarified `Boss` as a stable clause identifier for this role, and framed A2.4 and C1.2 as division-of-labor boundaries during active batches.
- **Validation tooling listed in READMEs** ([README.md](README.md), [README.en.md](README.en.md)): added `scripts/check-references.py` and `scripts/validate-dispatch.py` to the `scripts/` layout row in both READMEs.
- **Sanitization and abstraction** ([08](docs/08-dependencies.md), [05](docs/05-platform-access-and-credentials.md), [D3.2](docs/02-workflow-spec.md#d3-task-package-contract), [README.md](README.md), [README.en.md](README.en.md)): replaced internal model codenames in the tier mapping with generic capability-tier descriptions, removed a non-existent local linter name from D3.2, abstracted metered model seat references to pluggable standard-protocol APIs with fallback to the subscription Routine Track, and removed third-party relay domain names.
- **Full-suite verification wording** ([README.md](README.md), [README.en.md](README.en.md), [templates/always-on-rules.md](templates/always-on-rules.md)): aligned full-suite timing with [D6.1](docs/02-workflow-spec.md#d6-tiered-verification) (before release or release-shipping wrap-up only).
- **Engineering consistency and sanitization pass (Batch 2)** ([templates/task-package.md](templates/task-package.md), [scripts/validate-dispatch.py](scripts/validate-dispatch.py), [scripts/check-references.py](scripts/check-references.py), `.github/workflows/check-references.yml`, [AGENT_BOOTSTRAP.md](AGENT_BOOTSTRAP.md), [02](docs/02-workflow-spec.md), [05](docs/05-platform-access-and-credentials.md), [06](docs/06-field-lessons.md), [08](docs/08-dependencies.md), [90](docs/90-quickstart.md), [scripts/gradle-dual-cache.md](scripts/gradle-dual-cache.md), [templates/release-checklist.md](templates/release-checklist.md), [templates/always-on-rules.md](templates/always-on-rules.md), [checklists/rules-pruning.md](checklists/rules-pruning.md)): aligned Task Package sections 7–8 and `model_tier` (plus optional dual-track tag hint) with `validate-dispatch.py` and noted `FAST-LANE` waiver in D3.9/D3.11; removed deprecated `--generate-index` step and `contents: write` permission from CI, extended `check-references.py` to validate three-level clause IDs, and added [05](docs/05-platform-access-and-credentials.md) to `AGENT_BOOTSTRAP.md` Step 0; renumbered D14.6 to [D14.7](docs/02-workflow-spec.md#d14-versions-and-changelog) to preserve retired-ID discipline; stripped internal skill-directory prefixes and an undefined cold-review acronym; generalized L11 counts (`N`/`N+1`) and unified `Codified in:` entries on L10 and L13–L15; added `org.gradle.parallel=true` to `scripts/gradle-dual-cache.md`, evidence-class fields to `templates/release-checklist.md`, D4.4 threshold phrasing to [90](docs/90-quickstart.md), and official built-in host connector preference to [05](docs/05-platform-access-and-credentials.md)/[08](docs/08-dependencies.md).
- **Full-corpus role rename and Worker Node setup guide (Batch 3)** ([README.md](README.md), [README.en.md](README.en.md), [AGENT_BOOTSTRAP.md](AGENT_BOOTSTRAP.md), [00](docs/00-glossary.md), [01](docs/01-team-architecture.md), [02](docs/02-workflow-spec.md), [03](docs/03-android-profile.md), [04](docs/04-capabilities-and-extensions.md), [05](docs/05-platform-access-and-credentials.md), [06](docs/06-field-lessons.md), [07](docs/07-dual-track-workflow.md), [09](docs/09-worker-node-setup.md), [90](docs/90-quickstart.md), [templates/always-on-rules.md](templates/always-on-rules.md), [templates/release-checklist.md](templates/release-checklist.md)): retired the legacy role identifier `Boss` across the active corpus in favor of `Developer` (renaming A2 to [A2 Developer](docs/01-team-architecture.md#a2-developer), updating the [C10](docs/04-capabilities-and-extensions.md#c10-deeper-automation) anchor reference, removing the legacy mapping note from [README.en.md](README.en.md), and preserving Workflow Designer and independent-development semantics); added the desensitized [Worker Node Setup](docs/09-worker-node-setup.md) guide and wired it into both READMEs, [AGENT_BOOTSTRAP.md](AGENT_BOOTSTRAP.md), [00](docs/00-glossary.md), [01](docs/01-team-architecture.md), and [90](docs/90-quickstart.md).

### Fixed

- **Changelog links and historical entries** ([CHANGELOG.md](CHANGELOG.md)): added the missing `docs/` prefix to four links in the 2026-12-24 entry, converted two removed `index.md` links in 2026-12-03 entries and one retired `P4.3` anchor link in the 2026-12-05 entry to plain text, and backfilled the missing 2026-12-07 (`C4.5`) and 2026-12-08 entries.

## [2026-12-24] — Standards review: device evidence, lifecycle, open-sourcing hygiene

### Added

- **Three field lessons** ([06](docs/06-field-lessons.md)): L13 cloud pass is not device pass (evidence class named in every report; virtual fallback never worded as physical pass), L14 acceptance includes the lifecycle (deletion granularity for persisted data, deterministic cleanup and caps for runtime artifacts), L15 opening a private repository starts with history (clean-history rebuild, full-object audit, re-scan on the public remote).
- **Correction absorption** ([D3.14](docs/02-workflow-spec.md#d3-task-package-contract)): corrections overwrite conflicting text in place, are restated by the Executor before landing, and are checked first at acceptance against real artifacts; no hot edits of a running package.
- **Generation pacing** ([D4.6](docs/02-workflow-spec.md#d4-quota-discipline)): generation-heavy work states its quota attribution qualitatively and is split into sub-batches paced across Short Windows, with official readings between sub-batches.
- **Release order** ([AND5.6](docs/03-android-profile.md#and5-release-discipline)): formal public releases follow Boss real-device acceptance; unaccepted builds stay internal or draft/pre-release.

### Changed

- **Evidence-class recording** ([D12.4](docs/02-workflow-spec.md#d12-cloud-device-testing), [AND4.6](docs/03-android-profile.md#and4-pre-release-smoke-round)): device-testing reports name device type and input source behind every pass.
- **Credential pointer** ([P5.5](docs/05-platform-access-and-credentials.md#p5-handling-prohibitions)) and **release checklist** lifecycle regression item added.
- **Dependencies partial recheck** ([08](docs/08-dependencies.md)): cloud-device-testing allowance confirmed in practice 2026-12-24; other figures keep their 2026-12-05 date.

## [2026-12-21] — Weekly standards review: field lessons and skill-set governance

### Added

- **Three field lessons** ([06](docs/06-field-lessons.md)): L10 inventory before work (connected APIs, saved sessions, proven flows before any browser default), L11 ledgers need physical receipts (post-hoc list or inspection settles every entry), L12 waiting on background processes (specific PID exit plus log completion marker; pattern-matching waits prohibited).
- **Skill-set governance** ([D7.8](docs/02-workflow-spec.md#d7-always-on-rules-budget)): Executor skills activate per job from named sets, installs are announced with target machine, and Manager/Executor skill inventories stay separate.
- **Usable-viewport clarification** ([AND1.4](docs/03-android-profile.md#and1-render-acceptance)): phone review uses the height left after the host app's top bar and bottom navigation, not nominal resolution.

### Changed

- **Appendix A partial settlements** ([02](docs/02-workflow-spec.md#appendix-a-pending-field-tests)): Session-compaction command and headless reviewer route verified available; compaction quality, Always-on Rules size A/B, and Lite-tier cost remain pending. No figure in [08](docs/08-dependencies.md) was re-dated without re-verification.

## [2026-12-11] — Context budget and ownership discipline

### Added

- **Session decay threshold** ([D2.4](docs/02-workflow-spec.md#d2-one-session-per-job)): a fresh Session replaces a decayed one on job change, at the D2.2 split point, or on visible quality degradation; handoffs pass pointers, not copies.
- **Ownership boundary and isolation mode** ([D3.13](docs/02-workflow-spec.md#d3-task-package-contract)): every Task Package states the files/deliverables it owns and whether it runs in a shared workspace or an isolated copy; parallel batches must not share an ownership boundary. [templates/task-package.md](templates/task-package.md) gains section 8.
- **Acceptance as hooks** ([D6.14](docs/02-workflow-spec.md#d6-tiered-verification)): machine-decidable checks (formatting, secret leakage, required fields, lint, tests) must be automatic gates, not prose; Manager review is reserved for judgment items; a prose check that fails twice is promoted to a gate or deleted.
- **Rule/skill layering** ([D7.7](docs/02-workflow-spec.md#d7-always-on-rules-budget)): resident context carries only short mandatory rules, long procedures load on demand as skills; rules are governed in system/project/personal tiers and a Session loads only the tiers its job needs.

## [2026-12-10] — Pluggable environment topology

### Changed

- **Environment topology is now capability-based** ([A9](docs/01-team-architecture.md#a9-environment-topology)): the fixed hub-and-three-spokes deployment is replaced by one Manager Environment plus one or more Worker Nodes that declare capability tags (`executor`, `build`, `signing`, `video-render`, `3d-render`, `compute-relay`). A deployment may consolidate all capabilities onto a single node or split them across several; internal fleet changes no longer require spec changes. The [Glossary](docs/00-glossary.md) node terms are redefined as capability roles, and both READMEs are rewritten to match.
- **Media and render boundaries restated as invariants** ([A9.8](docs/01-team-architecture.md#a9-environment-topology), [C4.3.2](docs/04-capabilities-and-extensions.md#c43-code-driven-video-pipeline), [D3.8](docs/02-workflow-spec.md#d3-task-package-contract)): media originals are canonical in the Manager Environment and reach render nodes only as ephemeral per-job copies; render execution has zero access to the signing credential domain in both multi-node and single-node (logical-boundary) deployments; build-disk and toolchain discipline is preserved.
- **Storage domains decoupled from machine identity** ([P3](docs/05-platform-access-and-credentials.md#p3-storage-domains)): the `Build-Machine-Only` identifier is retained and redefined as the worker-side execution/signing domain; signing material resides on a single designated node and MUST NOT be replicated across nodes; the cross-node copy ban is made explicit. The P1 node-access rows are merged into one Worker Node row.
- **Dependencies registry** ([08](docs/08-dependencies.md)): the named hosting rows for three specific machines are replaced by capability rows with reference classes, the provider column is renamed to Reference provider, and the Status column is removed — deployment status is an internal operational record, not spec content.

## [2026-12-08] — Engineering quality, security, release gates, and quota discipline

### Added

- **Pre-delivery quality and security clauses** ([D6.10–D6.13](docs/02-workflow-spec.md#d6-tiered-verification)): anti-downgrade diff check (D6.10), deep-module interface and seam self-check (D6.11), two-axis (Standards + Spec) evidence-driven review (D6.12), and security review methodology (finder ≠ validator, three-state verdicts, trust-boundary evidence chain) plus routine hardening floor (D6.13).
- **Agent-oriented authoring discipline** ([D7.6](docs/02-workflow-spec.md#d7-always-on-rules-budget), [templates/always-on-rules.md](templates/always-on-rules.md), [checklists/rules-pruning.md](checklists/rules-pruning.md)): sharp context pointers, progressive disclosure and co-location, checkable completion criteria, and positive phrasing with no-op pruning.
- **Thin-slice delivery and launch readiness** ([D14.7](docs/02-workflow-spec.md#d14-versions-and-changelog), originally added as `D14.6` and renumbered on 2026-12-25; [D15.5](docs/02-workflow-spec.md#d15-delivery), [D15.7–D15.8](docs/02-workflow-spec.md#d15-delivery); [templates/release-checklist.md](templates/release-checklist.md)): thin end-to-end verifiable slices with primary-source API verification, zero-downtime expand/contract migration sequence in D15.5, observability readiness (D15.7), launch and rollback readiness (D15.8), and a companion pre-package gate item in the release checklist.
- **Task Package Quota Discipline** ([templates/task-package.md](templates/task-package.md)): added section 7 (Quota Discipline — read scope, batched tool calls, and subagent model tier) for both tiers.

## [2026-12-07] — Leftover-queue clearance

The pending-decision queue left over from the 2026-12-03 review rounds is cleared in one pass.

### Added

- **Discussion round** ([D3.12](docs/02-workflow-spec.md#d3-task-package-contract)): the Manager–Executor discussion step for architecture-level changes gains its explicit landing point in the spec; its output is advisory, and decisions follow D0.
- **Launch-condition rule** ([AND3.6](docs/03-android-profile.md#and3-remote-build-machine-operation)): the stdin rule of field lesson [L9](docs/06-field-lessons.md#l9-silent-hang-before-the-first-request) is promoted to a normative clause, and the lesson now names it as its codification.
- **Fast-Lane Iteration Protocol** ([C4.5](docs/04-capabilities-and-extensions.md#c45-fast-lane-iteration-protocol)): on-demand dual-track iteration protocol (`FAST-LANE` vs. `FINAL-GATE`) for C4 creative deliverables covering incremental packages, per-segment reuse, single-command machine self-check, minimal preview evidence, and acceptance division of labor.

### Changed

- **Role model clarified** ([A1.3](docs/01-team-architecture.md#a1-role-model)): Collaborators are capability providers, not actors; what "filled" means for that role is now stated.
- **D1.5 current application recorded** ([08](docs/08-dependencies.md)): the bundled-pool exclusion now names its current case in the registry, completing the clarification the spec points to.
- **Acknowledgements** in both READMEs mark the metered-seat provider as the current selection.

### Notes

- The Task Package front matter stays as designed: acceptance criteria live in section 1 of the package, and budget is a track-level quantity (see the template's own rationale) — the field-expansion question is closed with no change.
- The billing red line [D16.1](docs/02-workflow-spec.md#d16-no-go-list) was re-checked against the internal handbook's bindings and stands as written; the Android profile (docs/03) needs no structural rewrite after the simplification pass; the internal clause-by-clause crosswalk remains unpublished by decision, with this changelog as the traceability record.

## [2026-12-06] — Tier-line discipline

### Added

- **Tier line and launch record** ([D3.11](docs/02-workflow-spec.md#d3-task-package-contract) item 4): every Task Package carries an explicit model-tier line (default Tier-Mid; any deviation names its approval source), the Executor launch command including its tier parameters is recorded in the batch's report or log, and a report may state a tier only by citing that record. Motivating incident: in one release batch the tier line was dropped when the package was transcribed for the Executor, the batch ran at Tier-High, and its report attributed the setting to the Boss, who had never set it; the launch command had left no record, so the setting could not be attributed after the fact.

## [2026-12-06] — Field-review optimizations

Eight optimizations from a full-day field run of the current spec, reviewed jointly by the Manager and the Executor and adopted whole. Each item names the incident that motivated it.

### Added

- **Quantified red lines; no preset root cause** ([D3.10](docs/02-workflow-spec.md#d3-task-package-contract)): acceptance criteria state measurable thresholds wherever the property is measurable; delegating a measurable threshold to the Executor's judgment is prohibited, and taste delegations must be marked as taste. Diagnosis packages state reproduction and evidence only — a package that preset a root cause sent one diagnosis down the wrong module first.
- **Fixed closing clauses** ([D3.11](docs/02-workflow-spec.md#d3-task-package-contract)): every Task Package closes with the Result Envelope as the single report (no duplicated long-form reports, no embedded card tokens) and the usage snapshot of D4.1 as part of the same closing action.
- **Shared-layer smoke scope** ([D6.8](docs/02-workflow-spec.md#d6-tiered-verification)): changes to the root shell, a core module, or a public component must include downstream core smoke tests at batch close; a shared-layer change once passed its own module's tests and surfaced as a deep-link regression only in the release batch's full run.
- **Single-class regression comparison** ([D6.9](docs/02-workflow-spec.md#d6-tiered-verification)): a suspected regression is compared by running the single affected test class against a clean baseline; the full suite is never re-run to serve as the comparison — the release full run was executed three times in one day before this rule.
- **Symmetric-state acceptance** ([D8.7](docs/02-workflow-spec.md#d8-rendering)): animations and stateful UI are accepted only with frame or pixel evidence for both directions of every transition; a banner verified on entry only shipped with a one-second exit residue and cost a patch release.

### Changed

- **Per-group commits** ([D3.5](docs/02-workflow-spec.md#d3-task-package-contract)): each batch group is committed on Manager acceptance instead of carrying the whole job's changes uncommitted to release time; version numbers still bump only at release.
- **Test scope at job wrap-up** ([D6.1](docs/02-workflow-spec.md#d6-tiered-verification)): wrap-up runs affected modules, dependents, and smoke scope; the full suite at wrap-up is required only when the job ships a release.
- **Daemon keepalive between batches** ([D10.5](docs/02-workflow-spec.md#d10-build-machine-builds), [AND3.4](docs/03-android-profile.md#and3-remote-build-machine-operation)): build daemons and the Session stay alive between batches of one job; cold restarts require a stated reason. Daemons are still stopped at job end — the Android profile's batch-close stop is superseded.
- **Parallel execution fixed in build scripts** ([D10.1](docs/02-workflow-spec.md#d10-build-machine-builds), [AND2.1](docs/03-android-profile.md#and2-build-cache-configuration)): `org.gradle.parallel=true` joins the two mandatory caches as a build-script setting; measured tuning values are recorded after the next measured build (Appendix A).

## [2026-12-05] — Simplification pass: one registry, one home per rule

A full audit (Manager + Executor) measured the corpus at 221 clause IDs, 64% of them never cited outside their defining file, and found live drift caused by restatement. This pass removes duplication and ceremony; no safeguard that traces to a field incident was cut.

### Removed

- `index.md` and its generation step — a 35 KB generated lookup table no agent reads; clauses are found by search.
- Normative summaries in the Workflow Spec and the Dual-Track Workflow (non-normative restatements that drifted on every edit), the spec's revision-history prose (history lives here), tombstone sections D5/D9/D11, and clauses D0.4, D13 (its field test stays recorded in Appendix A), D14.6, and the mandatory whole-job style sweep D6.5 (folded into D6.6 as an on-demand call).
- `checklists/quota-circuit-breaker.md` (D4 states the thresholds and actions; the snapshot hook automates the reading), `checklists/release-gate.md` (folded into `templates/release-checklist.md` as its Section A), and `checklists/adoption-self-check.md` (folded into AGENT_BOOTSTRAP.md as Step 5).
- The Task Package template's Section 7 (superseded by the Result Envelope, D3.9), section P4 of the Platform Access document (its rationale folded into P3), and the Collaborator table in Team Architecture A5 plus the tier product mapping in the Glossary (both now live only in Dependencies).

### Changed

- The Workflow Spec's stack clauses (D8, D10, D12) are condensed to their stack-independent statements with pointers; all implementation detail lives in the stack profile (Android: docs/03).
- The Dual-Track Workflow is demoted to an on-demand surge runbook: the routine track's metered-seat call-outs moved into the spec as D1.6, and the current provider selection moved to Dependencies, which is now the single registry for functions, providers, limits, exhaustion actions, and product mappings.
- D3.6 root-cause tags are mandatory on rework packages; first-attempt packages carry `none`. D14.5 drift reports and D15.3's gate apply to major releases. D16.6 no longer lists the rendering red line among breakable preferences. Reserved paths C6–C10 are compressed to one line each.
- AGENT_BOOTSTRAP.md is slimmed and corrected: the role map now matches A1.1 (Boss, Manager, Executor, Collaborators), and its Step 5 is the adoption self-check.
- Dependencies fallbacks for the video and 3D hosting rows corrected to the star topology: jobs queue at the Manager Environment; spokes never hand work to each other.

## [2026-12-05] — Agent bootstrap, result envelope, adoption self-check

The adoption path is completed on the agent side: an agent handed this repository can now bring the team up itself, stopping only at the Boss gates.

### Added

- **Agent bootstrap entry point** (`AGENT_BOOTSTRAP.md`, repository root): read order, environment inspection, seat mapping with recorded substitutions, credential acquisition through the three Boss gates (credential entry, payment, irreversible operations), workspace instantiation, self-check, and a deployment report. Capabilities are never marked proven before they have run.
- **Result Envelope** ([D3.9](docs/02-workflow-spec.md#d3-task-package-contract), `templates/result-envelope.md`): every Executor return arrives as the machine-checkable mirror of the Task Package — status (complete / partial / blocked), commit SHAs, modified files, verification commands with results, artifacts, remaining issues. `scripts/validate-dispatch.py` validates envelopes alongside packages and handoffs (three new self-test cases, including a blocked envelope that names no issue).
- **Adoption self-check** (`checklists/adoption-self-check.md`): seats and workspace, corpus integrity, Executor reachability, quota sources, verification path, communication and recovery — each item checked with evidence or reported with its blocker; the team is not operational while an item is silently unchecked.

## [2026-12-05] — Four-node topology, media pipelines, encrypted disaster recovery

The pipeline outgrew its two-environment shape: video and 3D production gained dedicated free-tier nodes, the credential backup policy gained an encrypted disaster-recovery path, and the Executor's skill inventory gained a parking mechanism. A factual correction is included: the reference Build Machine runs on a free-tier instance, and earlier "rented / paid rental" wording is corrected wherever it appeared.

### Added

- **Four-node star topology** ([A9](docs/01-team-architecture.md#a9-environment-topology), A9.7, A9.8): the Manager Environment is the sole hub; the Build Machine, the Editing Node (video), and the Rendering Node (3D) are spokes that never connect to each other. The Single-Copy Rule (A9.8) fixes one canonical copy per artifact class; render spokes are zero-credential nodes.
- **Video and 3D pipeline gates** ([C4.3](docs/04-capabilities-and-extensions.md#c43-code-driven-video-pipeline), [C4.4](docs/04-capabilities-and-extensions.md#c44-3d-modeling-and-rendering-pipeline)): fixed acceptance-gate sequences for code-driven video (storyboard → stills → full render → frame sampling and per-stream verification) and for 3D (specification → evaluation self-check → low-sample form render → full render → image review), with the Executor authoring all production code and the Manager relaying and accepting.
- **Skill parking** ([D7.5](docs/02-workflow-spec.md#d7-always-on-rules-budget)): low-frequency, specialized, or superseded Executor skills move to a parking directory with a manifest of reactivation triggers; a pruning-checklist item covers the review.
- **Encrypted disaster-recovery backup** ([P3.5](docs/05-platform-access-and-credentials.md#p3-storage-domains)): credential material, including signing material, may be archived in an AES-256 encrypted backup whose passphrase the Boss holds alone; inventories, copy counts, and locations are operational secrets and are not documented.
- **Adoption and rejection criteria** ([A6.3](docs/01-team-architecture.md#a6-collaborator-onboarding-rules)): a new tool, model, or skill pack is rejected when it duplicates a verified chain, cannot be verified as a real artifact from real inputs, or inflates the rule, skill, or context budgets. Candidates are not named in the playbook.
- **Asset manifest** ([D3.8](docs/02-workflow-spec.md#d3-task-package-contract)): cross-node media and 3D Task Packages attach an asset manifest (relative paths plus format specifications); raw media originals never reside on the Build Machine.
- **Worker-node access rows** ([P1](docs/05-platform-access-and-credentials.md#p1-access-inventory)) and dependency rows ([docs/08](docs/08-dependencies.md)) for the two new nodes.

### Changed

- **Build hosting is free tier**: the reference Build Machine is a free-tier instance. "Rented" and "paid rental" wording in both READMEs, [docs/01](docs/01-team-architecture.md), [docs/05](docs/05-platform-access-and-credentials.md), and [docs/08](docs/08-dependencies.md) is corrected; the low-cost structure (one AI subscription, everything else free tier) now reads consistently across the corpus.
- **Deterministic self-checks extended** ([D6.3](docs/02-workflow-spec.md#d6-tiered-verification)): media and 3D handoffs require the stack's local deterministic self-checks plus the reproducible render command and checkpoints before the Manager relays the job.
- **Credential-export prohibitions narrowed to plaintext** ([P3.3](docs/05-platform-access-and-credentials.md#p3-storage-domains), `P4.3`, [D16.2](docs/02-workflow-spec.md#d16-no-go-list), [AND3.5](docs/03-android-profile.md#and3-remote-build-machine-operation), [templates/always-on-rules.md](templates/always-on-rules.md)): routine backups and repositories remain absolutely closed to plaintext credentials; the encrypted archive of P3.5 is the single stated exception.
- **Role definitions extended** ([docs/00](docs/00-glossary.md), [docs/01](docs/01-team-architecture.md)): the Manager's relay and visual-acceptance duties and the Executor's media remit are stated; the Glossary gains Editing Node, Rendering Node, Single-Copy Rule, and Skill Parking.
- **READMEs slimmed**: both READMEs drop their tables of contents, group the capability inventory (compute, hosting, and the render nodes consolidated), merge the two render-node entries, and tighten the mechanism and adoption sections. No clause, fact, or link target changed.

### Fixed

- **[L5](docs/06-field-lessons.md#l5-verify-every-stream-of-a-media-deliverable) names its codifying clause** (C4.3); previously unrecorded.
- **[docs/07](docs/07-dual-track-workflow.md) wording** aligned with the README ("Pluggable capabilities").

## [2026-12-04] — Rescue trigger unified

### Changed

- **Routine-track rescue trigger** ([docs/07](docs/07-dual-track-workflow.md)): the wording is unified across the corpus — a metered rescue seat on the routine track engages when the same root cause has failed twice.

## [2026-12-03] — Consistency and polish pass

A post-publication consistency pass over the whole corpus: the two READMEs re-aligned, clause cross-references corrected against their targets, and the tooling taught to check what the documents claim it checks.

### Added

- **Architecture clauses under reference checking**: the checker (scripts/check-references.py) now covers the A series of [docs/01](docs/01-team-architecture.md) alongside the D, AND, C, P, and L series; the generated `index.md` includes them, and both scripts answer `--help`.
- **Body-section validation**: scripts/validate-dispatch.py now verifies that a Task Package carries its numbered body sections (all six for the Full tier; sections 1, 4, and 5 for the Lite tier), not only its front matter.
- **Filled verification-record example** in [templates/verification-record.md](templates/verification-record.md), and the optional `rework_summary` field (D6.4) in [templates/session-handoff.md](templates/session-handoff.md).

### Fixed

- **README alignment**: the English README's D1 entry again states that tiers above Tier-High require the Boss's naming; both READMEs' opening sections carry the same information set; the Quickstart is linked from the opening section and the adoption steps of both READMEs.
- **Clause cross-references**: A3.3 defers to the graded confirmation of D8.4; D10.1 states configuration-cache compatibility per task, matching AND2.3; A5 and AND4.3 hold the retest reserve of D12.3; the Glossary's Smoke Round and Model Tier definitions match D12.1 and the tier set of D1; L4 names its codifying clause (C3.4).
- **Templates**: the Task Package template now says to copy the whole file including its front matter, states that the front matter governs on conflict, and gives section 4 its own verification-command line.
- **Scripts**: heavy-lock.sh refuses a nested invocation instead of deadlocking silently; testlab-smoke.sh and usage-snapshot-hook.sh fail with a clear message when their placeholders are unfilled.

## [2026-12-03] — Documentation engineering pack

The published playbook gained its documentation tooling: machine-checked references, a generated index, and the templates' machine-checkable forms.

### Added

- **Reference-integrity checking** (scripts/check-references.py): local links, heading anchors, and clause-ID citations are verified across the corpus; CI runs the check on every push and regenerates the cross-reference index (`index.md`).
- **Verification record as an acceptance requirement** (A3.2, D6.7): acceptance MUST cite a written verification record; no record, no acceptance.
- **Task Package schema**: the front-matter form of [templates/task-package.md](templates/task-package.md), validated before dispatch by scripts/validate-dispatch.py.
- **Single source for platform figures** ([docs/08](docs/08-dependencies.md)): free-tier allowances, expiries, and evaluation deadlines live in that table only; other documents state the rule and point there.
- **Quickstart** ([docs/90](docs/90-quickstart.md)): the two-hour on-ramp — the minimum set (D3, D4, D15) and the first full cycle.
- **Current product mapping** ([docs/00](docs/00-glossary.md)): the abstract Model Tiers are mapped to the Executor products and effort levels currently in use; the mapping is informative, the Tier names normative.
- **Codified-in backlinks** in the field lessons ([docs/06](docs/06-field-lessons.md)): each lesson names the clause that codifies its rule.

## [2026-12-03] — Post-audit simplification

Two full workflow audits (thirteen optimizations, thirteen small-team simplifications), three adoptions from an external fresh-context review methodology, and a seven-item spec slimming were folded into the spec in a single revision. The Workflow Spec is rewritten; clause numbering D0–D16 is unchanged, and merged clauses leave placeholders instead of renumbering.

### Added

- **Dual-track workflow** ([docs/07](docs/07-dual-track-workflow.md)): the routine track (metered seats closed by default, three named call-outs) and the surge track (metered seats buy the ceiling only; goal, time box, and cost cap fixed before start; alarm at 70% of the cap; at the cap the run falls back to the routine track; three-line retrospectives). The current metered-seat provider is named in that document; seats remain pluggable.
- **Spec review before packaging** (D3.1): architecture-level specifications are cold-reviewed by a fresh-context reviewer agent before a Task Package is written.
- **Lite package tier** (D3.2): routine changes carry a three-part Lite Task Package; the six-part Full tier is mandatory for cross-module work, public-contract changes, and new features.
- **Pre-authorized rescue calls** (07, routine track): a single rescue call at or below a small pre-authorized ceiling (a standing figure the Boss fixes in advance in the Always-on Rules) may be released by the Manager directly and reported after the fact.
- **Drift report** (D14.5): a documentation-versus-code drift check is part of the pre-release gate.
- **Graded render confirmation** (D8.4): micro changes are self-checked by the Manager and packaged directly; medium changes render both themes for Boss confirmation; large or new screens require Boss approval before packaging. The Executor self-checks its own render images for one round (D8.5).
- **Pending field tests** (02, Appendix A): unverified items moved out of the normative text into a single appendix.

### Changed

- **Meta-rule layered** (D0): product direction, spending, and irreversible changes still require full research and one-at-a-time confirmation; purely technical implementation choices are packaged as default-execution plans and reported after the fact.
- **Model tiering simplified** (D1): Tier-Mid is the flat default; the Executor self-escalates to Tier-High when stuck and notes it in the report. Prior failure-evidence filing is no longer required.
- **Reference-point rule reversed** (D3.4): the Executor sweeps the whole repository and closes the symbol-change loop itself, halting only at No-Go Zones and public contracts; the Manager's pre-searched list is a floor, not a ceiling.
- **Sessions split proactively** (D2.2): at 3–4 batches or half the context window. The Session Handoff gains a mandatory fourth field — negative samples (D2.3).
- **Quota checks reduced to three points** (D4.2): before work, at Session switches, at job wrap-up; per-batch reads resume only under stated exceptions; a passive alarm fires below 25%.
- **Cold review is on demand** (D6.6): no fixed trigger list; proactive triggers remain only for core state machines, concurrency, and data migrations. The whole-job style sweep (D6.5) targets semantic drift; mechanical style subsets move to static tooling.
- **Cloud Device Testing narrowed** (D12): mandatory only before major releases and for native-layer, permission, or vendor-ROM changes; medium changes substitute local tests, rendering, and real-device acceptance.
- **Delivery tiered by release size** (D15.2): small releases ship package + push + a three-line note; large releases merge the changelog and the Acceptance Checklist into one document.
- **Merge decoupled from release** (D15.4): merge and a pre-release tag follow Manager acceptance; Boss real-device acceptance gates the formal release only. High-risk changes are the exception (D15.5).
- **Changelog rule** (D14): the changelog is auto-drafted from commit history as its base text; the Manager hand-polishes major releases only. The rule now applies to all projects (a former single-project pilot limitation is removed).
- **No-Go List split in two** (D16): hard red lines still require the full decision procedure; engineering preferences may be broken once by the Manager with a stated reason, single-use.
- D5 (Quota Circuit Breakers) merged into D4 (Quota Discipline); D9 (Render Acceptance) merged into D8 (Rendering); D11 (build orchestration) merged into D10 (Build-Machine Builds). The merged numbers are retained as placeholders and MUST NOT be reused.

## [2026-12-03] — Initial release

The first public release of the playbook: the four-role team architecture (Boss, Manager, Executor, Collaborators), the development workflow spec (clauses D0–D16), the Android profile, the dual-track workflow, the dependency registry, and the working templates (Task Package, Session Handoff, Result Envelope, verification record) — 21 files under MIT, distilled from the team's internal handbook with all site-specific bindings removed.
