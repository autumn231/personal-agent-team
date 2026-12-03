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

## Completion Criteria

- All six evidence fields are filled; an empty field voids the record.
- The acceptance statement names this record's location.
