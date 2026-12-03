---
type: session-handoff
job: <job identifier>
completed_batches:
  - <batch identifier: verdict>
key_decisions:
  - <decision, with a one-line reason>
open_questions:
  - <question: blocked on what, awaiting whom>
negative_samples:
  - <approach proven not to work, and the evidence>
# rework_summary: <optional — include only when this handoff carries a rework summary; at most 8 KB, root-cause first (D6.4)>
---

# Session Handoff Template

> Usage: The Manager completes this summary when a Session is replaced or a large job pauses, and places it as the opening brief of the successor Session (see [D2](../docs/02-workflow-spec.md#d2-one-session-per-job)). The successor Session must be able to continue without reading the predecessor's history. The YAML front matter is the machine-checkable form of the D2.3 fields; validate a completed handoff with [scripts/validate-dispatch.py](../scripts/validate-dispatch.py) (example: `python3 scripts/validate-dispatch.py <path-to-file.md>`). When the handoff carries a rework summary, record it in the optional `rework_summary` front-matter field (capped at 8 KB, root-cause first; see [D6.4](../docs/02-workflow-spec.md#d6-tiered-verification)).

---

## Purpose and Trigger

- Purpose: transfer complete working state across a Session boundary.
- Trigger: the proactive split point of [D2.2](../docs/02-workflow-spec.md#d2-one-session-per-job) is reached (3–4 batches, or half the context window consumed), a large job pauses, or a Quota Circuit Breaker stops work.

## Required Sections

### Job Identity

- Goal: <one sentence>
- Current stage: <in progress / awaiting acceptance / wrapped up, awaiting release>

### Completed Work

- <Batch 1: work performed, verdict>
- <Batch 2: work performed, verdict>

### Settled Decisions (must not be re-opened)

- <Decision 1, with a one-line reason>
- <Decision 2, with a one-line reason>

### Open Questions

- <Question 1: blocked on what, awaiting whom>
- <Question 2>

### Negative Samples (mandatory; must not be omitted)

- <Approach proven not to work, and the evidence>
- <Environment trap discovered>
- <Implicit trade-off the successor Session must not re-litigate>

### Current State

- Code baseline (Git anchor): <current branch / latest commit hash / working tree clean: yes or no>
- Tests: <total count / latest full-suite result>
- Quota: <latest snapshot reading and timestamp>
- Build and release: <latest version number and status>

### Next Steps

- First action: verify the code baseline (branch, latest commit, working-tree state) against this summary. On mismatch: report first; do not start work.
- <First work item to pick up>
- <Notes and No-Go Zone reminders>

## Completion Criteria

- The Git anchor (branch, commit hash, working-tree state) is recorded.
- Every settled decision carries a one-line reason.
- The first next step is executable without further context.
