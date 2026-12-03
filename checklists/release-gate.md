# Release Gate Checklist

> Usage: The Manager executes this list before packaging. Any unchecked item blocks the release. Companion template: [templates/release-checklist.md](../templates/release-checklist.md).

---

## Trigger and Owner

- Trigger: all batches of a release are complete and packaging is proposed.
- Owner: the Manager.

## Checks

### Code and Tests

- [ ] All batches for this release are committed, with messages in the agreed format
- [ ] One full-suite run executed and green (the pre-release gate, [D6](../docs/02-workflow-spec.md#d6-tiered-verification))
- [ ] Test total reconciled against the previous release; every change in count explained
- [ ] No leftover debug code; no temporary switches left enabled

### UI (applies if the release changes any UI)

- [ ] Render previews produced from real code (both themes, true initial state) and self-checked
- [ ] Boss approval of the previews recorded
- [ ] Division of judgment observed: rendering judged layout and theme; motion and native behavior reserved for the device

### Build and Smoke

- [ ] Release package built on the Build Machine; signing material did not leave the Build Machine
- [ ] Version number monotonically increasing; small fixes took patch numbers only
- [ ] One Smoke Round completed; run ID, verdict, and failure screenshot locations recorded
- [ ] Smoke Rounds consumed within the day's reserved allocation ([AND4.3](../docs/03-android-profile.md#and4-pre-release-smoke-round))

### Deliverables

- [ ] Changelog rewritten against the actual diff; README entries generated from the same source
- [ ] Acceptance Checklist attached (per-change items plus standing regression items)
- [ ] Single distribution channel confirmed; superseded packages and stale previews listed for removal

## Escalation / Failure Action

- Any unchecked item → packaging does not proceed; the item is corrected and the affected section re-executed.
- A failed Smoke Round → the release is blocked; the failure is recorded in the Smoke Round result and the release returns to development ([AND4.5](../docs/03-android-profile.md#and4-pre-release-smoke-round)).
- After Boss acceptance passes → merge to the main line, update project documents, remove superseded packages and stale previews; retain the current release and necessary archives.
