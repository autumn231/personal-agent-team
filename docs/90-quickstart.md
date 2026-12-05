---
id: quickstart
scope: The two-hour on-ramp — smallest setup that runs one full cycle of the workflow
---

# Quickstart

## Scope

This is the on-ramp: the smallest subset of the playbook that runs one complete cycle end to end. Everything beyond this page is adopted later, on demand. The target is to go from an empty workspace to one finished cycle in **about two hours**. Terms follow the [Glossary](00-glossary.md).

An agent adopting this playbook end to end — environment inspection, seat mapping, credential gates, self-check — starts from [AGENT_BOOTSTRAP.md](../AGENT_BOOTSTRAP.md), which drives this quickstart as its instantiation step.

## Day One: Directories and Templates

Create the workspace layout and copy in the templates:

| Path | Contents |
|---|---|
| `docs/` | Your copy of the spec documents (00–08 plus this quickstart, 90, of this repository), pruned to what your stack needs |
| `templates/` | [task-package.md](../templates/task-package.md), [result-envelope.md](../templates/result-envelope.md), [session-handoff.md](../templates/session-handoff.md), [verification-record.md](../templates/verification-record.md), [release-checklist.md](../templates/release-checklist.md), [always-on-rules.md](../templates/always-on-rules.md) |
| `checklists/` | [quota-circuit-breaker.md](../checklists/quota-circuit-breaker.md), [release-gate.md](../checklists/release-gate.md), [rules-pruning.md](../checklists/rules-pruning.md), [adoption-self-check.md](../checklists/adoption-self-check.md) |
| `scripts/` | [check-references.py](../scripts/check-references.py), [validate-dispatch.py](../scripts/validate-dispatch.py), plus your quota snapshot hook (reference: [usage-snapshot-hook.sh](../scripts/usage-snapshot-hook.sh)) — the minimum subset; the remaining scripts (the lock, the smoke-round template, the cache configuration) are adopted with the clauses that use them (D10, D12) |

Fill in the Always-on Rules template first, under its 2,000-token budget: red lines and settled decisions only. Everything else stays on demand.

Sanity-check the copied corpus before the first cycle: `python3 scripts/check-references.py` must pass (links, anchors, clause citations), and `python3 scripts/validate-dispatch.py --self-test` must pass.

## The Minimum Set: Three Disciplines

Adopt exactly three clauses first. They are the load-bearing set: one governs how work is handed over, one governs the resource it burns, one governs how it is accepted.

1. **[D3](02-workflow-spec.md#d3-task-package-contract) — Task Packages.** No work changes hands as a chat message. Every assignment is a Task Package (Lite or Full) with a goal, No-Go Zones, and exact verification commands — because an unpackaged assignment cannot be verified, only discussed. Minimum practice: copy the template, fill the front matter, run `validate-dispatch.py` before dispatch (`python3 scripts/validate-dispatch.py <path-to-file.md>`).
2. **[D4](02-workflow-spec.md#d4-quota-discipline) — Quota Discipline.** Quota is read from the official source at three points only (start, Session switch, wrap-up) and never estimated — because every other rule in the system silently assumes the resource readings are true. Minimum practice: wire the snapshot hook (`USAGE_CMD=<your usage command> bash scripts/usage-snapshot-hook.sh`), set the circuit-breaker thresholds, run the quota checklist at the three points.
3. **[D15](02-workflow-spec.md#d15-delivery) — Delivery.** A release is done when its Delivery Set exists, not when the code compiles: the package and the notification push for every release; for large releases, the Changelog and the Acceptance Checklist merged into a single delivery document — because without a defined delivery, the first cycle has no acceptance standard and "done" means whatever the Executor says it means. Minimum practice: small releases ship the package, the push, and the three-line note; large releases use the release checklist template.

## The First Full Cycle

One cycle counts as **run through** when all five steps have happened once, in order, on a real (small) piece of work:

1. **Decide.** The Boss settles the direction; the Manager completes all research first and presents decision items one at a time (D0).
2. **Package.** The Manager writes a Task Package (D3), validates it, and dispatches it.
3. **Build.** The Executor implements the package in one Session (D2), self-checks, and reports against the acceptance criteria.
4. **Verify.** The Manager re-runs verification directly and writes a verification record; acceptance cites the record (A3.2, D6.7). The Executor's self-report alone does not pass this step.
5. **Accept.** The Boss performs final acceptance on the real target (device, site, artifact) against the Delivery Set (D15).

After the first cycle, add mechanisms in the order your failures demand them — rendering discipline (D8) when the first UI change lands, device testing (D12) at the first major release, the surge track ([07](07-dual-track-workflow.md)) at the first deadline that needs it.

## Distribution

The recommended adoption path is a **fork**: fork this repository, then replace the `docs/` contents with your own stack's clauses, keeping the clause-numbering discipline (stable IDs, merged clauses leave placeholders) and the templates. There is deliberately no one-shot installer — the value of the playbook is in clauses fitted to your team, and fitting them is the adoption work.

Syncing with upstream: the upstream documents evolve by dated revisions (see [CHANGELOG.md](../CHANGELOG.md)). To take in an upstream change, diff the upstream clause against your fork's corresponding clause ID and merge by hand; clause IDs are stable across revisions precisely so this diff stays clause-sized. Never overwrite a fork clause wholesale — your local amendments are the point of the fork.

## Cross-References

- [02 · Development Workflow Spec](02-workflow-spec.md)
- [07 · Dual-Track Workflow](07-dual-track-workflow.md)
