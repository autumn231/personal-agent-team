# Release Checklist Template

> Usage: One instance per large release (small releases use the three-line note of [D15.2](../docs/02-workflow-spec.md#d15-delivery) instead). The Manager assembles the Delivery Set and sends it to the Developer; the Developer executes every acceptance item on a real device. Acceptance gates the formal release; the merge to the main line follows Manager acceptance per D15.4, except for high-risk changes, which merge only after Developer acceptance (D15.5).

---

## Purpose and Trigger

- Purpose: carry one release from packaging to Developer acceptance as a single auditable document.
- Trigger: a release build exists and the Manager pre-package gate (Section A below) has passed.

## Required Sections

### Section A — Manager Pre-Package Gate (executed for every release; recorded in this document on large releases)

- [ ] All batches for this release are committed, with messages in the agreed format; no leftover debug code or temporary switches
- [ ] One full-suite run executed and green (the pre-release gate, [D6](../docs/02-workflow-spec.md#d6-tiered-verification)); test count reported by script, any net decrease explained
- [ ] UI changes (if any): render previews from real code, confirmed per the graded rule of [D8.4](../docs/02-workflow-spec.md#d8-rendering)
- [ ] Release package built on the Build Machine; signing material did not leave the Build Machine; version number monotonically increasing, small fixes on patch numbers only
- [ ] Device testing per [D12](../docs/02-workflow-spec.md#d12-cloud-device-testing): mandatory Smoke Round completed with run ID, verdict, evidence class (device type: physical cloud device / virtual device; input source: synthetic / real input), and failure screenshot locations recorded, within the day's reserved allocation ([AND4.1](../docs/03-android-profile.md#and4-pre-release-smoke-round), [D12.4](../docs/02-workflow-spec.md#d12-cloud-device-testing)); otherwise the D12.2 substitution evidence is on file
- [ ] Drift report passed (major releases, [D14.5](../docs/02-workflow-spec.md#d14-versions-and-changelog)); single distribution channel confirmed
- [ ] Launch & migration readiness verified ([D15.5](../docs/02-workflow-spec.md#d15-delivery), [D15.7](../docs/02-workflow-spec.md#d15-delivery), [D15.8](../docs/02-workflow-spec.md#d15-delivery)): rollback procedure confirmed, lockfile dependency audit clean of critical/high reachable vulnerabilities, production config/observability hooks in place, and any schema/interface migration verified through expand/contract stages

Any unchecked item blocks packaging; a failed Smoke Round blocks the release and returns it to development ([AND4.5](../docs/03-android-profile.md#and4-pre-release-smoke-round)).

### Version

- Version number: <derived from repository history>
- Release summary: <the main change, one line>

### Changelog

- <Change 1: location of the change and the observable effect>
- <Change 2>

### Delivery Set

- [ ] Release package (single channel; superseded versions removed)
- [ ] Changelog (the section above; README entries generated from the same source)
- [ ] Smoke Round result, where a round is mandatory under [D12](../docs/02-workflow-spec.md#d12-cloud-device-testing) (run ID: <run / matrix ID from the D12 smoke round>, verdict: <pass or fail>, evidence class: <physical cloud device | virtual device; synthetic | real input>); otherwise the D12.2 substitution evidence (local tests + rendering)
- [ ] This checklist

### Per-Change Acceptance (executed on a real device)

- [ ] <Acceptance action and expected result for change 1>
- [ ] <Acceptance action and expected result for change 2>

### Standing Regression Items

- [ ] Cold start completes without a crash
- [ ] Main screens open in sequence; layout and themes (light, dark) correct
- [ ] Core flows of the previous release function without regression
- [ ] Pre-existing data opens correctly after upgrade (if the release changes data)
- [ ] Lifecycle paths verified ([L14](../docs/06-field-lessons.md#l14-acceptance-includes-the-lifecycle)): imported/persisted data deletable at sane granularity; downloads, temp files, and update packages auto-cleaned with a cap

## Completion Criteria

- Verdict — pass: all items checked → the formal release proceeds; project documents are updated, superseded packages and stale previews removed. (The merge itself follows D15.4/D15.5 and is not gated by this verdict except for high-risk changes.)
- Verdict — fail: the failing item is recorded with symptom and location, returned for correction, and re-verified after the fix. A release with any unchecked acceptance item must not ship.
