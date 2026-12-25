---
id: dual-track-workflow
scope: On-demand surge runbook — metered seats and cost control when a surge campaign opens
status: proven
---

# Dual-Track Workflow (Surge Runbook)

## Scope

This document is an **on-demand runbook**: load it when the Developer opens a surge campaign (a contest, a hard problem, a deadline). It is not part of the always-on core. Routine-track operation needs nothing here — packaging, coding, review, and delivery follow the [Workflow Spec](02-workflow-spec.md) unchanged, and the routine track's metered-seat call-outs are defined in [D1.6](02-workflow-spec.md#d1-model-tiering). What this runbook adds is only what surge changes: the metered seats, their division of labor, and the cost circuit breaker. Terms follow the [Glossary](00-glossary.md).

## Seats (Surge Only)

| Seat | Filled by | Buys |
|---|---|---|
| Main production | The Executor, on its subscription pool | Volume: implementation, tests, data work, long-context repository reading |
| Coding / rescue seat | A flagship metered model, called by API | The hardest core modules; rescue when the Executor is stuck |
| Review seat | A cost-effective metered model, called by API | A second, independent review of specifications and diffs |
| Consultation seat | A top-tier metered model, called by API | Adjudication on the hardest design questions only |

Which provider currently supplies the metered seats is a current selection, recorded in [08 Dependencies](08-dependencies.md) — seats are pluggable; replacing the provider changes connection configuration and credential storage only. One current selection under [D1.5](02-workflow-spec.md#d1-model-tiering): a model family bundled in the Executor's own subscription is not used inside the Executor, because its bundled quota is too small to be useful; the same family is called through the metered seats instead. Any third-party or aggregated metered API endpoint used for these seats is subject to the data-retention, training, and sanitization boundary of [P5.7](05-platform-access-and-credentials.md#p5-handling-prohibitions).

## Surge Track

Principle: the subscription pool carries the main production; metered seats buy only the ceiling — the hardest module, the strictest review, the rescue that unblocks the run. Time-boxed and cost-capped: the cap is fixed before work starts.

1. **Opening: fix three things.** The goal and its scoring criteria; the time box; the **cost cap**. No cap, no start ([D16.3](02-workflow-spec.md#d16-no-go-list)). (Lesson behind this rule: an early contest entry burned roughly 40% of a weekly quota pool in one run, before caps existed.)
2. **Design.** Dual drafts are produced only at architecture forks: the Executor and the coding seat each draft a design, and the Manager synthesizes and adjudicates. Ordinary design questions take a single draft plus cold review. The consultation seat is opened only for the genuinely hardest questions.
3. **Coding division of labor.** The Executor remains the main production capacity: volume implementation, parallel side packages, tests, data processing, long-context repository reading and problem digestion, run in an internal relay (a planning tier drafts, a fast tier executes). The coding seat takes only the hardest core modules and rescues; it never takes over the whole run.
4. **Follow-up review.** The review seat reviews the specification and *every* diff (diff only, never the whole repository). The coding seat performs a second review on critical paths and architecture changes, with the two reviewers dividing the angles (logic, boundaries, security). At most two review rounds; all findings pass through the Manager's filter before reaching the Executor. Cross-model reviews under this track follow [D6.15](02-workflow-spec.md#d6-tiered-verification): blind isolation, target-bar calibration, evidence-backed findings, advisory-only triage, and strict pacing within the campaign cost cap.
5. **Rescue triggers are mechanical.** They do not rely on a model asking for help — in practice, models do not escalate on their own. Escalation to the flagship metered seat is automatic when any of the following holds: the same root cause fails twice (Manager's judgment, per D3.6 tags); an interface behaves contrary to its documented contract; execution hits a design branch that was never decided. After the rescue, the work is handed back to the Executor.
6. **Circuit breaker.** At 70% of the cost cap, an alarm is raised. At the cap, the metered seats close and the run falls back to the routine track. When the time box expires, a wrap-up evaluation is mandatory, finished or not.
7. **Retrospective (deliberately downgraded).** Each surge run leaves exactly three lines in its delivery summary: the spend, the result, the biggest lesson. A lesson is written into the standing discipline files only when the same pit is hit a second time.

## Cost Calibration (the one D4.5 exception)

Actual spend is read from the provider's billing pages (the official source for metered seats, per [D4.5](02-workflow-spec.md#d4-quota-discipline)) and recalibrates the cap chosen for the next campaign. One bounded exception to D4.5 applies on this track: at the close of each surge run, exactly one local line — `quote / actual / delta%` — is recorded for that run. This record exists solely to calibrate the next campaign's cost cap; it MUST NOT be used to infer or reconstruct any platform quota, balance, or status, and every other local-ledger use remains prohibited by D4.5.

## Cross-References

- [02 · Development Workflow Spec](02-workflow-spec.md)
- [01 · Team Architecture](01-team-architecture.md)
- [08 · Dependencies](08-dependencies.md)
