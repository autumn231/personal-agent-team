---
id: android-profile
scope: Implementation layer of the workflow spec for Android (Kotlin/Jetpack Compose)
status: proven
---

# Android Profile

## Scope

This document implements the general layer ([02 · Development Workflow Spec](02-workflow-spec.md)) for Android: principally [D6](02-workflow-spec.md#d6-tiered-verification) (Tiered Verification), [D8](02-workflow-spec.md#d8-rendering) (Rendering), [D12](02-workflow-spec.md#d12-cloud-device-testing) (Cloud Device Testing), and [D14](02-workflow-spec.md#d14-versions-and-changelog) / [D15](02-workflow-spec.md#d15-delivery) (Versions, Changelog, and Delivery). Replacing the stack replaces this profile only. Terms follow the [Glossary](00-glossary.md).

## AND1 Render Acceptance

General rendering rules — including shipping-component fidelity, graded confirmation, and the division of judgment between rendering and device ([D8.6](02-workflow-spec.md#d8-rendering)) — are defined in [D8.1–D8.7](02-workflow-spec.md#d8-rendering) and are not restated here; only Android-specific increments follow.

- AND1.1 UI changes MUST be rendered off-screen from the real shipping components by screenshot tests and reviewed as images before packaging. The reference implementation is a Robolectric-based screenshot testing framework (e.g., Roborazzi).
- AND1.3 Each preview set MUST cover both light and dark themes, with toggleable visual effects (translucency, blur) rendered in the device's default runtime state.
- AND1.4 Review uses the actually usable viewport: the device viewport minus system bars and edge-to-edge safe areas — on a phone, the height left after the host app's top bar and bottom navigation take their share, not the nominal device resolution. The Manager checks alignment, layering and occlusion errors, and spacing against settled parameter values, in that order, before Developer review.
- AND1.5 Baseline images are recorded on the Build Machine and kept under version control. Each release runs verify-and-compare and produces side-by-side diffs; review examines diffs, not full screens.
- AND1.7 Framework selection criteria, in priority order: (a) compatibility with the unit-test runtime; (b) rendering fidelity for translucency and blur effects. A framework failing criterion (b) produces previews that disagree with device output and MUST NOT be adopted.

## AND2 Build Cache Configuration

- AND2.1 Two Gradle caches are mandatory on the Build Machine: the configuration cache (skips repeated configuration-phase work) and the local build cache (reuses task outputs for identical inputs). Parallel task execution (`org.gradle.parallel=true`) is fixed in the build script alongside the caches, never passed ad hoc per invocation; its measured tuning values are recorded with the cache configuration after the next measured build (see [D10.1](02-workflow-spec.md#d10-build-machine-builds) and Appendix A of the Workflow Spec). Configuration: [scripts/gradle-dual-cache.md](../scripts/gradle-dual-cache.md).
- AND2.2 Configuration cache rollout order: report mode (`problems=warn`) → clean report → enforced mode.
- AND2.3 Configuration-cache compatibility is a per-task property; no module-level exemption exists. A task incompatible with the configuration cache MUST declare `notCompatibleWithConfigurationCache`, or the invocation MUST pass `--no-configuration-cache`. Disabling the cache globally for one task is prohibited.
- AND2.4 Cache directories MUST reside on the Build Machine's persistent data disk. Cleanup removes build outputs and temporary files only; the dependency store and both caches MUST be retained.
- AND2.5 Daemon memory and parallel workers MUST be capped to the Build Machine's capacity, and the daemon MUST exit after an idle timeout. Numeric values are set in [scripts/gradle-dual-cache.md](../scripts/gradle-dual-cache.md).

## AND3 Remote Build Machine Operation

- AND3.2 The [Mutual-Exclusion Lock](00-glossary.md#infrastructure-and-rules) wraps the leaf-level heavy command only; nested lock invocation is prohibited and deadlocks (see [L7](06-field-lessons.md#l7-nested-lock-deadlock); skeleton: [scripts/heavy-lock.sh](../scripts/heavy-lock.sh)).
- AND3.6 Agent CLIs launched on the Build Machine through a non-TTY wrapper (an SSH wrapper, a relay script) MUST be started with standard input closed (e.g., `</dev/null`): a CLI that reads stdin to EOF before acting blocks silently when the wrapper holds the stream open — zero output, zero network traffic, indistinguishable from a remote hang. A zero-output hang is investigated at the launch conditions first; the link and the provider are suspected only after local causes are excluded (see [L9](06-field-lessons.md#l9-silent-hang-before-the-first-request)).

## AND4 Pre-Release Smoke Round

- AND4.1 [Smoke Round](00-glossary.md#quota-and-verification) triggers (including cloud-first smoke before delivering internal demos or acceptance APKs to the Developer within the remaining daily allowance), substitution rules, daily-allowance reserve (holding at least 2 daily physical runs for retests), and result-recording requirements follow [D12.1–D12.4](02-workflow-spec.md#d12-cloud-device-testing) (Firebase Test Lab call template: [scripts/testlab-smoke.sh](../scripts/testlab-smoke.sh); key screens SHOULD also carry directed test scripts beyond automatic crawl). Basic crash screening MUST NOT be offloaded to the Developer's phone when cloud physical-device capacity is available within the reserve rule.
- AND4.2 The device configuration is fixed for all releases: one mainstream model, the target OS version, portrait orientation, the target locale. Fixed configuration keeps results comparable across releases.
- AND4.5 A failed Smoke Round blocks the release. The Smoke Round supplements, and does not replace, Tiered Verification (D6).
- AND4.6 A passed Smoke Round is a necessary condition, not device acceptance: visual, OCR, and interaction behavior are settled on the Developer's real device with real input, and the report states the device type and input source behind every pass (see [L13](06-field-lessons.md#l13-cloud-pass-is-not-device-pass)).

## AND5 Release Discipline

- AND5.2 Small fixes take patch numbers. Major or minor version increments for minor changes are prohibited.
- AND5.4 Project documentation updates accompany the merge.
- AND5.5 The distribution channel is a project decision, subject to two constraints: exactly one canonical channel, and removal of superseded versions from that channel. Publication to a public app store is out of scope for this profile.
- AND5.6 A formal public release is published only after Developer real-device acceptance. Unaccepted test builds are delivered internally or marked draft/pre-release; publishing first and deleting the public tag afterwards pollutes the version history and is prohibited as a routine path.

## Cross-References

- [02 · Development Workflow Spec](02-workflow-spec.md)
- [templates/release-checklist.md](../templates/release-checklist.md)
