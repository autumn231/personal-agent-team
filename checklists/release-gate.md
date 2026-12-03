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
- [ ] Test count reported by script; any net decrease explained (increases and unchanged counts need no reconciliation)
- [ ] No leftover debug code; no temporary switches left enabled

### UI (applies if the release changes any UI)

- [ ] Render previews produced from real code (true initial state; both themes at the medium grade and above) and self-checked
- [ ] Confirmation per the graded rule of [D8.4](../docs/02-workflow-spec.md#d8-rendering): micro grade — Manager self-check recorded; medium and large grades — Boss approval recorded
- [ ] Division of judgment observed: rendering judged layout and theme; motion and native behavior reserved for the device

### Build and Smoke

- [ ] Release package built on the Build Machine; signing material did not leave the Build Machine
- [ ] Version number monotonically increasing; small fixes took patch numbers only
- [ ] Device testing per [D12](../docs/02-workflow-spec.md#d12-cloud-device-testing): where a Smoke Round is mandatory, one round completed with run ID, verdict, and failure screenshot locations recorded; otherwise the D12.2 substitution evidence (local tests + rendering) is on file
- [ ] Smoke Rounds consumed within the day's reserved allocation ([AND4.3](../docs/03-android-profile.md#and4-pre-release-smoke-round))

### Deliverables

- [ ] Changelog in place per [D14](../docs/02-workflow-spec.md#d14-versions-and-changelog) (auto-draft base; hand-polished for major releases) and checked against the actual diff; README entries generated from the same source; drift report passed
- [ ] Delivery per [D15](../docs/02-workflow-spec.md#d15-delivery): small release — three-line note; large release — Acceptance Checklist attached (per-change items plus standing regression items)
- [ ] Single distribution channel confirmed; superseded packages and stale previews listed for removal

## Escalation / Failure Action

- Any unchecked item → packaging does not proceed; the item is corrected and the affected section re-executed.
- A failed Smoke Round → the release is blocked; the failure is recorded in the Smoke Round result and the release returns to development ([AND4.5](../docs/03-android-profile.md#and4-pre-release-smoke-round)).
- Merge follows Manager acceptance (pre-release tag cut) per D15.4; Boss acceptance gates the formal release. After Boss acceptance passes → ship the release, remove superseded packages and stale previews; retain the current release and necessary archives.
