# Task Package Template

> Usage: The Manager copies the body below the rule and completes sections 1–6 when assigning work; no mandatory section may be omitted (see [D3](../docs/02-workflow-spec.md#d3-task-package-contract)). Section 7 defines the format of the Executor's return report and is completed by the Executor. The Executor is autonomous on implementation; red lines constrain outcomes only.

---

## Purpose and Trigger

- Purpose: define one batch of Executor work completely enough that the batch is independently verifiable.
- Trigger: every assignment from the Manager to the Executor, without exception.

## Required Sections

### 1. Goal and Acceptance Criteria

- Batch objective: <one sentence>
- Definition of done: <checkable outcome description>
- Outcome red lines: <user-facing behaviors that must not regress>

### 2. Definition Points

| Target Symbol or File | Defined At |
|---|---|
| <symbol> | <file path:line> |

### 3. Reference Points

> The Manager pre-searches the full repository. This map is a floor, not the complete set. On finding a reference outside the map: read-only evidence may be checked directly and noted in the report; anything requiring a coupled change halts the batch and is reported first (see [D3.2](../docs/02-workflow-spec.md#d3-task-package-contract)).

| Reference | Location | Notes |
|---|---|---|
| <referencing symbol> | <file path:line> | |

### 4. Affected Tests and Verification Level

- Affected tests: <test classes or modules>
- Verification level for this batch: <during development / batch close / job wrap-up, per [D6](../docs/02-workflow-spec.md#d6-tiered-verification)>

### 5. No-Go Zones

- Files and behaviors that must not change: <list>
- Settled decisions that must not be re-opened: <list>

### 6. Commit Requirements

- Standalone commits; message format: <agreed prefix and style>
- Test-count reconciliation: the Executor reports the test total before committing, compares it with the previous batch, and explains any change.

### 7. Executor Report Format

- Completion reported against the acceptance criteria, item by item, with evidence (test results, build output).
- Out-of-map references: read-only evidence checked directly; coupled changes awaiting confirmation.
- Objections (ambiguous package / risk to existing behavior / significantly simpler approach): stated in the report; silent execution under an Objection condition is prohibited.

## Completion Criteria

- All six mandatory sections (1–6) are present and filled.
- Every acceptance criterion is checkable as stated.
- The verification level names a stage defined in [D6](../docs/02-workflow-spec.md#d6-tiered-verification).
