# Release Checklist Template

> Usage: One instance per release. The Manager assembles the Delivery Set and sends it to the Boss; the Boss executes every acceptance item on a real device. Merge to the main line occurs only after acceptance passes (see [D10](../docs/02-workflow-spec.md#d10-changelog-and-delivery)).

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
- [ ] Smoke Round result (run ID: < >, verdict: <pass or fail>)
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

- Verdict — pass: all items checked → merge to the main line, update project documents, remove superseded packages and stale previews.
- Verdict — fail: the failing item is recorded with symptom and location, returned for correction, and re-verified after the fix. A release with any unchecked acceptance item must not merge.
