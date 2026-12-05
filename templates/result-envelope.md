---
type: result-envelope
job: <job identifier>
batch: <batch identifier>
status: <complete | partial | blocked>
root_cause_tag: <tag, copied from the Task Package>
commits:
  - <commit SHA, or "none">
modified_files:
  - <file path, or "none">
verification:
  - <command — exit <code>: <short result>, or "none">
artifacts:
  - <artifact path or link, or "none">
remaining_issues:
  - <issue or objection, or "none">
---

# Result Envelope Template

> Usage: The Executor returns every batch as a Result Envelope — this file, completed — never as an unstructured chat reply. It is the machine-checkable mirror of the [Task Package](task-package.md) and implements [D3.9](../docs/02-workflow-spec.md#d3-task-package-contract). Validate the completed envelope with [scripts/validate-dispatch.py](../scripts/validate-dispatch.py) before handoff (example: `python3 scripts/validate-dispatch.py <path-to-file.md>`), using the copy of the scripts in the team's workspace; the Manager re-validates on receipt. The front matter is the machine-checked source of truth; the body sections carry the evidence behind it.
>
> Field conventions: every list field takes the single entry `none` when it has no entries (a batch blocked before any edit has `commits: none`). `status` is `complete` only when every acceptance criterion of the package is met. It is `blocked` when work stops at a No-Go Zone, a public contract, an Objection condition ([D3.7](../docs/02-workflow-spec.md#d3-task-package-contract)), a quota circuit breaker ([D4.4](../docs/02-workflow-spec.md#d4-quota-discipline)), a Class A gate, or a missing input — with the blocker named under Remaining Issues. Everything in between is `partial`. A `partial` or `blocked` envelope MUST name at least one real remaining issue; the validator enforces this.

---

## Purpose and Trigger

- Purpose: return one batch's outcome in a form the Manager can verify without re-reading the Executor's session.
- Trigger: every batch completion, blockage, or partial stop, without exception.

## Required Sections

### 1. Acceptance Criteria, Item by Item

Criteria are cited by the numbering and short label they carry in the Task Package — never paraphrased or re-copied in full.

| Criterion (number and label, from the Task Package) | Verdict | Evidence |
|---|---|---|
| <criterion> | <met / not met> | <test result, build output, or artifact> |

### 2. Changes

- Commits: <SHA list, matching the front matter>
- Modified files: <path list, matching the front matter>
- Implementation-path substitutions (per [D3.7](../docs/02-workflow-spec.md#d3-task-package-contract)): <what was done differently from the package's implied path, and why — or "none">
- Tier self-escalations (per [D1.2](../docs/02-workflow-spec.md#d1-model-tiering)), if any occurred: <from-tier → to-tier, and the reason — or "none">

### 3. Verification Evidence

- Commands run, in the front-matter format `<command> — exit <code>: <short result>`: <matching the front matter>
- Test count movement: <reported by script; a net decrease is flagged, per [D3.5](../docs/02-workflow-spec.md#d3-task-package-contract)>
- When a separate Verification Record was written for this batch ([D6.7](../docs/02-workflow-spec.md#d6-tiered-verification)), its path is listed under Artifacts; this section summarizes, the record is the evidence.

### 4. Artifacts

- Deliverables produced and where they live: <path or link, matching the front matter>

### 5. Remaining Issues and Objections

- Remaining issues and Objections, mirroring the front matter list: <issue list; Objections (ambiguous package / risk to existing behavior / significantly simpler approach) are stated here and in the front matter — silent execution under an Objection condition is prohibited, per [D3.7](../docs/02-workflow-spec.md#d3-task-package-contract)>

## Completion Criteria

- **Validator-enforced** (validate-dispatch.py): all front-matter fields present and filled; `status` one of `complete | partial | blocked`; a `partial` or `blocked` envelope names at least one remaining issue other than `none`.
- **Manager-verified at review** (not machine-checked): every acceptance criterion of the Task Package appears in section 1 with a verdict and evidence; the commit SHAs resolve in the repository and the modified-file list matches the commits (both vacuous when the field is `none`); body sections match the front matter they mirror.
- A `blocked` or `partial` envelope names its blocker or gap in section 5; the Manager never has to ask what is missing.
