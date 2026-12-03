# Verification Record Template

> Usage: The Manager completes one record per verified batch and cites it in the acceptance statement (see [A3.2](../docs/01-team-architecture.md#a3-manager) and [D6](../docs/02-workflow-spec.md#d6-tiered-verification)). An acceptance that cites no record is treated as not verified.

---

## Purpose and Trigger

- Purpose: make verification an artifact, not a claim — the evidence the Manager's acceptance stands on, in one citable place.
- Trigger: every batch acceptance, without exception.

## Record

- Job: <job identifier>
- Batch: <batch identifier and Task Package reference>
- Commands run (verbatim): <the exact commands executed for verification, in order>
- Exit codes: <exit code per command, aligned with the list above>
- Executed at: <timestamp(s), with timezone>
- Test counts: <count before the change → count after the change, as reported by script>
- Diff SHA: <commit SHA of the change under verification>
- Key log paths: <paths of the logs and outputs the verdict rests on; excerpts by reference, not pasted in full>

## Example (filled, generic values)

- Job: example-app
- Batch: batch-3 (Task Package tp-2026-001)
- Commands run (verbatim): `./gradlew :app:testDebugUnitTest`; `python3 scripts/check-references.py`
- Exit codes: 0; 0
- Executed at: 2026-01-01 10:00–10:04 (UTC+8)
- Test counts: 212 → 218 (as reported by script)
- Diff SHA: 0123abc
- Key log paths: build/reports/tests/index.html; logs/verify-batch-3.log

## Completion Criteria

- All six evidence fields (Commands run, Exit codes, Executed at, Test counts, Diff SHA, Key log paths) are filled; the Job and Batch lines identify the record. An empty field voids the record.
- The acceptance statement names this record's location.
