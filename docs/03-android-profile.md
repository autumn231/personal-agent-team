---
id: android-profile
scope: Implementation layer of the workflow spec for Android (Kotlin/Jetpack Compose)
status: proven
---

# Android Profile

## Scope

This document implements the general layer ([02 · Development Workflow Spec](02-workflow-spec.md)) for Android: principally [D6](02-workflow-spec.md#d6-tiered-verification) (Tiered Verification), [D8](02-workflow-spec.md#d8-rendering) (Rendering), [D12](02-workflow-spec.md#d12-cloud-device-testing) (Cloud Device Testing), and [D14](02-workflow-spec.md#d14-versions-and-changelog) / [D15](02-workflow-spec.md#d15-delivery) (Versions, Changelog, and Delivery). Replacing the stack replaces this profile only. Terms follow the [Glossary](00-glossary.md).

## AND1 Render Acceptance

- AND1.1 UI changes MUST be rendered off-screen from the real shipping components by screenshot tests and reviewed as images before packaging. The reference implementation is a Robolectric-based screenshot testing framework (e.g., Roborazzi).
- AND1.2 The rendered object MUST be the component that ships. Mockups and replicas are prohibited (see [D8.2](02-workflow-spec.md#d8-rendering)).
- AND1.3 Each preview set MUST include: the complete screen structure including persistent fixed elements; the true initial state; light and dark themes. Toggleable visual effects (translucency, blur) MUST be rendered in the state the device runs by default.
- AND1.4 Review uses the actually usable viewport: the device viewport minus system bars and edge-to-edge safe areas. The Manager checks alignment, layering and occlusion errors, and spacing against settled parameter values, in that order, before Boss review.
- AND1.5 Baseline images are recorded on the Build Machine and kept under version control. Each release runs verify-and-compare and produces side-by-side diffs; review examines diffs, not full screens.
- AND1.6 Order constraint: render review under the graded confirmation of [D8.4](02-workflow-spec.md#d8-rendering) precedes packaging; at the medium and large grades, Boss approval precedes packaging.
- AND1.7 Framework selection criteria, in priority order: (a) compatibility with the unit-test runtime; (b) rendering fidelity for translucency and blur effects. A framework failing criterion (b) produces previews that disagree with device output and MUST NOT be adopted.
- AND1.8 The division of judgment between rendering and device is defined in [D8.6](02-workflow-spec.md#d8-rendering) and is not restated here.

## AND2 Build Cache Configuration

- AND2.1 Two Gradle caches are mandatory on the Build Machine: the configuration cache (skips repeated configuration-phase work) and the local build cache (reuses task outputs for identical inputs). Parallel task execution (`org.gradle.parallel=true`) is fixed in the build script alongside the caches, never passed ad hoc per invocation; its measured tuning values are recorded with the cache configuration after the next measured build (see [D10.1](02-workflow-spec.md#d10-build-machine-builds) and Appendix A of the Workflow Spec). Configuration: [scripts/gradle-dual-cache.md](../scripts/gradle-dual-cache.md).
- AND2.2 Configuration cache rollout order: report mode (`problems=warn`) → clean report → enforced mode.
- AND2.3 Configuration-cache compatibility is a per-task property; no module-level exemption exists. A task incompatible with the configuration cache MUST declare `notCompatibleWithConfigurationCache`, or the invocation MUST pass `--no-configuration-cache`. Disabling the cache globally for one task is prohibited.
- AND2.4 Cache directories MUST reside on the Build Machine's persistent data disk. Cleanup removes build outputs and temporary files only; the dependency store and both caches MUST be retained.
- AND2.5 Daemon memory and parallel workers MUST be capped to the Build Machine's capacity, and the daemon MUST exit after an idle timeout. Numeric values are set in [scripts/gradle-dual-cache.md](../scripts/gradle-dual-cache.md).

## AND3 Remote Build Machine Operation

- AND3.1 The Executor and all builds run on the Build Machine. The Manager Environment performs coordination only.
- AND3.2 Heavy Jobs MUST be serialized by the [Mutual-Exclusion Lock](00-glossary.md#infrastructure-and-rules): exactly one Heavy Job runs at a time. The lock wraps the leaf-level heavy command only; nested lock invocation deadlocks (see [L7](06-field-lessons.md#l7-nested-lock-deadlock)). Skeleton: [scripts/heavy-lock.sh](../scripts/heavy-lock.sh).
- AND3.3 Hosted small machines MAY sleep when idle or cap session length. While the pipeline runs, the machine is kept awake by periodic activity; long tasks MUST checkpoint per batch so an interruption resumes from the last checkpoint.
- AND3.4 At job end: stop daemons, remove temporary files, retain caches (per AND2.4). Between batches of one job, daemons stay alive; a cold restart requires a stated reason in the batch report (see [D10.5](02-workflow-spec.md#d10-build-machine-builds)).
- AND3.5 Signing and release material resides on the Build Machine only (red line: [D16.2](02-workflow-spec.md#d16-no-go-list); storage domains and the one encrypted-archive exception: [P3](05-platform-access-and-credentials.md#p3-storage-domains)).
- AND3.6 Agent CLIs launched on the Build Machine through a non-TTY wrapper (an SSH wrapper, a relay script) MUST be started with standard input closed (e.g., `</dev/null`): a CLI that reads stdin to EOF before acting blocks silently when the wrapper holds the stream open — zero output, zero network traffic, indistinguishable from a remote hang. A zero-output hang is investigated at the launch conditions first; the link and the provider are suspected only after local causes are excluded (see [L9](06-field-lessons.md#l9-silent-hang-before-the-first-request)).

## AND4 Pre-Release Smoke Round

- AND4.1 A [Smoke Round](00-glossary.md#quota-and-verification) on a Cloud Device Testing service (e.g., Firebase Test Lab) is mandatory before a major release and for changes touching the native layer, permissions, or vendor-ROM behavior; all other changes follow the substitution rules of [D12](02-workflow-spec.md#d12-cloud-device-testing). Call template: [scripts/testlab-smoke.sh](../scripts/testlab-smoke.sh).
- AND4.2 The device configuration is fixed for all releases: one mainstream model, the target OS version, portrait orientation, the target locale. Fixed configuration keeps results comparable across releases.
- AND4.3 Free-tier physical-device runs are limited by a daily allowance (figures: see [08 Dependencies](08-dependencies.md)); consult the official quota. Mandatory rounds follow D12.1; the remaining runs are held as the retest reserve of [D12.3](02-workflow-spec.md#d12-cloud-device-testing). Consuming the daily allocation for debugging is prohibited.
- AND4.4 In addition to the platform's automatic crawl test, key screens SHOULD carry directed test scripts. The run ID, the verdict, and failure screenshot locations MUST be recorded in the Smoke Round result included in the Delivery Set.
- AND4.5 A failed Smoke Round blocks the release. The Smoke Round supplements, and does not replace, Tiered Verification (D6).

## AND5 Release Discipline

- AND5.1 Version numbers MUST be monotonically increasing and derived from repository history (e.g., commit count), so every build is unique and traceable. If the scheme changes, alignment is performed once, manually, in that release.
- AND5.2 Small fixes take patch numbers. Major or minor version increments for minor changes are prohibited.
- AND5.3 Changelog content follows [D14](02-workflow-spec.md#d14-versions-and-changelog). README release entries MUST be generated from the same source as the Changelog.
- AND5.4 Merge order: Delivery Set complete → Manager testing and render acceptance pass → merge to the main line with a pre-release tag → Boss real-device acceptance gates the formal release ([D15.4](02-workflow-spec.md#d15-delivery)); high-risk changes merge only after Boss acceptance (D15.5). Project documentation updates accompany the merge. After release, superseded packages and stale previews are removed; the current release and necessary archives are retained.
- AND5.5 The distribution channel is a project decision, subject to two constraints: exactly one canonical channel, and removal of superseded versions from that channel. Publication to a public app store is out of scope for this profile.

## Cross-References

- [02 · Development Workflow Spec](02-workflow-spec.md)
- [templates/release-checklist.md](../templates/release-checklist.md)
