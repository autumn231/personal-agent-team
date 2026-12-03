# Release Checklist Template

> Usage: One instance per large release (small releases use the three-line note of [D15.2](../docs/02-workflow-spec.md#d15-delivery) instead). The Manager assembles the Delivery Set and sends it to the Boss; the Boss executes every acceptance item on a real device. Acceptance gates the formal release; the merge to the main line follows Manager acceptance per D15.4, except for high-risk changes, which merge only after Boss acceptance (D15.5).

---

## Purpose and Trigger

- Purpose: carry one release from packaging to Boss acceptance as a single auditable document.
- Trigger: a release build exists and the release gate (see [checklists/release-gate.md](../checklists/release-gate.md)) has passed.

## Required Sections

### Version

- Version number: <derived from repository history>
- Release summary: <the main change, one line>

### Changelog

- <Change 1: location of the change and the observable effect>
- <Change 2>

### Delivery Set

- [ ] Release package (single channel; superseded versions removed)
- [ ] Changelog (the section above; README entries generated from the same source)
- [ ] Smoke Round result, where a round is mandatory under [D12](../docs/02-workflow-spec.md#d12-cloud-device-testing) (run ID: <run / matrix ID from the D12 smoke round>, verdict: <pass or fail>); otherwise the D12.2 substitution evidence (local tests + rendering)
- [ ] This checklist

### Per-Change Acceptance (executed on a real device)

- [ ] <Acceptance action and expected result for change 1>
- [ ] <Acceptance action and expected result for change 2>

### Standing Regression Items

- [ ] Cold start completes without a crash
- [ ] Main screens open in sequence; layout and themes (light, dark) correct
- [ ] Core flows of the previous release function without regression
- [ ] Pre-existing data opens correctly after upgrade (if the release changes data)

## Completion Criteria

- Verdict — pass: all items checked → the formal release proceeds; project documents are updated, superseded packages and stale previews removed. (The merge itself follows D15.4/D15.5 and is not gated by this verdict except for high-risk changes.)
- Verdict — fail: the failing item is recorded with symptom and location, returned for correction, and re-verified after the fix. A release with any unchecked acceptance item must not ship.
