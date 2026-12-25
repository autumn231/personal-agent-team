---
type: task-package
tier: <lite | full>
model_tier: Tier-Mid
# track_tag: <FAST-LANE | FINAL-GATE>  # optional dual-track tag for iterative rounds (D3.2)
job: <job identifier>
batch: <batch identifier>
objective: <one sentence>
no_go_zones:
  - <file or behavior that must not change>
verification_command: <exact command or reproduction input>
root_cause_tag: <tag>
---

# Task Package Template

> Usage: The Manager copies this whole file — including the YAML front matter at the top — and completes it when assigning work. The front matter is the machine-checkable form of [D3](../docs/02-workflow-spec.md#d3-task-package-contract); validate a completed package with [scripts/validate-dispatch.py](../scripts/validate-dispatch.py) before dispatch (example: `python3 scripts/validate-dispatch.py <path-to-file.md>`). The front matter is the machine-checked source of truth; the body sections expand it, and on any conflict the front matter governs until the package is reissued. Acceptance criteria live in section 1, not in the front matter; budget is a track-level quantity (see [07](../docs/07-dual-track-workflow.md)) and is deliberately not a package field. Two tiers exist (see [D3](../docs/02-workflow-spec.md#d3-task-package-contract)): the **Lite tier** completes sections 1, 4 (verification commands), 5, 7, and 8; the **Full tier** completes all eight sections (1–8), and is mandatory for cross-module work, public-contract changes, and new features. Every package declares `model_tier` in the front matter (default `Tier-Mid`, per [D3.11](../docs/02-workflow-spec.md#d3-task-package-contract)); iterative rounds may additionally carry a dual-track tag (`FAST-LANE` or `FINAL-GATE`, per [D3.2](../docs/02-workflow-spec.md#d3-task-package-contract)). The Executor's return format is the Result Envelope ([result-envelope.md](result-envelope.md), [D3.9](../docs/02-workflow-spec.md#d3-task-package-contract)). The Executor is autonomous on implementation; red lines constrain outcomes only.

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

> Full tier only. The Manager pre-searches the full repository; this map is a floor, not the complete set. By default the Executor sweeps the repository itself and closes the symbol-change loop; it halts and reports only when a reference hits a No-Go Zone or requires changing a public contract (see [D3.4](../docs/02-workflow-spec.md#d3-task-package-contract)).

| Reference | Location | Notes |
|---|---|---|
| <referencing symbol> | <file path:line> | |

### 4. Affected Tests and Verification Level

- Affected tests: <test classes or modules>
- Verification command: <exact command or reproduction input>
- Verification level for this batch: <during development / batch close / job wrap-up, per [D6](../docs/02-workflow-spec.md#d6-tiered-verification)>

### 5. No-Go Zones

- Files and behaviors that must not change: <list>
- Settled decisions that must not be re-opened: <list>

### 6. Commit Requirements

- Standalone commits; message format: <agreed prefix and style>
- Test counts are reported automatically by script; a net decrease in the test count is flagged to the Manager (see [D3.5](../docs/02-workflow-spec.md#d3-task-package-contract)). No manual reconciliation.
- Root-cause tag for this batch: <tag, or `none` for a first-attempt package (see [D3.6](../docs/02-workflow-spec.md#d3-task-package-contract))>

### 7. Quota Discipline

> Both tiers. Quota is charged on agent work (chiefly reading and tool calls), not on prompt count; this section prices the batch before it runs.

- Read scope for this batch: <files and directories the Executor is expected to read; widening beyond this scope is noted in the report>
- Batch commands into as few tool calls as practical: every tool call passes a model-backed safety review, so call count itself is consumption.
- Subagent models: <tier for any subagents this batch spawns; default one tier below the main agent — never inherit the top tier silently>

### 8. Ownership Boundary and Isolation Mode

> All tiers, including `FAST-LANE` and short hotfixes (see [D3.13](../docs/02-workflow-spec.md#d3-task-package-contract)). For single-agent non-parallel batches, writing `N/A` explicitly for non-applicable lines is valid; leaving this section missing or blank fails validation.

- Files and deliverables this batch owns and may modify: <list; complement of the No-Go Zones in section 5>
- Isolation mode: <shared workspace | isolated copy (checkout/worktree/branch name)>
- Parallel batches running concurrently and their ownership boundaries: <list, or `N/A` / `none`; boundaries MUST NOT overlap>

## Completion Criteria

- Full tier: all eight mandatory sections (1–8) are present and filled. Lite tier (including `FAST-LANE`): sections 1, 5, 7, and 8 plus the exact verification commands of section 4 are present and filled.
- Machine validation (`validate-dispatch.py`) covers the front matter (including optional `track_tag` enum `FAST-LANE` | `FINAL-GATE`), the presence of the required section headings, and non-empty substantive content in every required section; semantic completeness is confirmed at Manager review.
- Every acceptance criterion is checkable as stated.
- The verification level names a stage defined in [D6](../docs/02-workflow-spec.md#d6-tiered-verification).
