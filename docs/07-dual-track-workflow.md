---
id: dual-track-workflow
scope: The two operating modes of the pipeline — seats, metered-seat triggers, and cost control
status: proven
---

# Dual-Track Workflow

## Normative Summary

- On the routine track, metered seats MUST stay closed except for the three call-outs defined below.
- A surge run MUST NOT start without a goal, a time box, and a cost cap fixed in advance.
- At 70% of the cost cap an alarm MUST be raised; at the cap, metered seats MUST close and the run MUST fall back to the routine track.
- On the surge track the Executor MUST remain the main production capacity; metered seats MUST NOT take over the whole run.
- Rescue escalation MUST follow the mechanical triggers; it MUST NOT wait for a model to ask for help.
- Each surge run MUST leave exactly three retrospective lines: the spend, the result, the biggest lesson.

This summary is a reading aid only: in any conflict, the section text below prevails.

## Scope

The [Workflow Spec](02-workflow-spec.md) governs how a single batch of work is executed. This document governs the layer above it: **seats and cost modes**. The pipeline runs in one of two tracks. The **routine track** is the default and keeps metered (pay-per-use) models out of the cost base. The **surge track** is entered for contests, hard problems, and deadlines, and admits metered seats under a hard cost cap. Everything not restated here — Task Packages, verification tiers, rendering, delivery — follows the Workflow Spec unchanged in both tracks; the tracks differ only in seats and triggers. Terms follow the [Glossary](00-glossary.md).

## Seats

| Seat | Filled by | Buys |
|---|---|---|
| Main production | The Executor, on its subscription pool | Volume: implementation, tests, data work, long-context repository reading |
| Coding / rescue seat | A flagship metered model, called by API | The hardest core modules; rescue when the Executor is stuck |
| Review seat | A cost-effective metered model, called by API | A second, independent review of specifications and diffs |
| Consultation seat | A top-tier metered model, called by API | Adjudication on the hardest design questions only |

## Routine Track (Default)

Principle: metered models are not a fixed cost of development. On this track the metered seats are closed, and the normal cost of the paid seats is zero.

1. **Packaging.** The Manager decomposes the work into Task Packages ([D3](02-workflow-spec.md#d3-task-package-contract), Lite or Full tier). Architecture-level specifications pass the fresh-context spec review of D3.1 first — that review runs on the subscription pool, not on a metered seat.
2. **Coding.** The Executor works in one continuous Session ([D2](02-workflow-spec.md#d2-one-session-per-job)) under the tier agreement of [D1](02-workflow-spec.md#d1-model-tiering): Tier-Mid by default, self-escalation to Tier-High with a note in the report. Repository exploration runs on Tier-Low sub-agents.
3. **Self-check.** The Executor runs the affected tests itself and states its verification basis honestly — measured, unit-tested only, or inferred from source. Inflated completion language is non-conforming.
4. **Review.** Deterministic checks (lint, types, tests) run first; models review semantics only ([D6](02-workflow-spec.md#d6-tiered-verification)). The Manager's diff review is the primary review. Cold review has no fixed trigger list: the Manager calls it on demand, and proactively only for core state machines, concurrency, and data migrations (D6.6). Review input is the diff plus the change intent, never the whole repository.
5. **UI and release.** Rendering follows the graded confirmation of [D8](02-workflow-spec.md#d8-rendering); device testing follows [D12](02-workflow-spec.md#d12-cloud-device-testing); merge and release follow the decoupled rule of [D15](02-workflow-spec.md#d15-delivery).
6. **Metered-seat call-outs (closed by default).** A metered seat opens in exactly three situations:
   - The Boss names it.
   - **Rescue:** the Executor fails repeatedly on the *same root cause* (counted per root cause via the tags of D3.6). A single rescue call at or below a small pre-authorized spending ceiling (a standing figure the Boss fixes in advance in the Always-on Rules; see [templates/always-on-rules.md](../templates/always-on-rules.md)) MAY be released by the Manager directly and reported after the fact; anything above the ceiling is quoted first and spent only after approval.
   - **Pre-release architecture review** for a major version: quoted first, spent only after approval.

## Surge Track (Contests, Hard Problems, Deadlines)

Principle: the subscription pool carries the main production; metered seats buy only the ceiling — the hardest module, the strictest review, the rescue that unblocks the run. Time-boxed and cost-capped: the cap is fixed before work starts.

1. **Opening: fix three things.** The goal and its scoring criteria; the time box; the **cost cap**. No cap, no start. (Lesson behind this rule: an early contest entry burned roughly 40% of a weekly quota pool in one run, before caps existed.)
2. **Design.** Dual drafts are produced only at architecture forks: the Executor and the coding seat each draft a design, and the Manager synthesizes and adjudicates. Ordinary design questions take a single draft plus cold review. The consultation seat is opened only for the genuinely hardest questions.
3. **Coding division of labor.** The Executor remains the main production capacity: volume implementation, parallel side packages, tests, data processing, long-context repository reading and problem digestion, run in an internal relay (a planning tier drafts, a fast tier executes). (The tiers in this relay follow the current product mapping in the [Glossary](00-glossary.md#current-product-mapping--executor-model-tiers).) The coding seat takes only the hardest core modules and rescues; it never takes over the whole run.
4. **Follow-up review.** The review seat reviews the specification and *every* diff (diff only, never the whole repository). The coding seat performs a second review on critical paths and architecture changes, with the two reviewers dividing the angles (logic, boundaries, security). At most two review rounds; all findings pass through the Manager's filter before reaching the Executor.
5. **Rescue triggers are mechanical.** They do not rely on a model asking for help — in practice, models do not escalate on their own. Escalation to the flagship metered seat is automatic when any of the following holds: the same root cause fails twice (Manager's judgment, per D3.6 tags); an interface behaves contrary to its documented contract; execution hits a design branch that was never decided. After the rescue, the work is handed back to the Executor.
6. **Circuit breaker.** At 70% of the cost cap, an alarm is raised. At the cap, the metered seats close and the run falls back to the routine track. When the time box expires, a wrap-up evaluation is mandatory, finished or not.
7. **Retrospective (deliberately downgraded).** Each surge run leaves exactly three lines in its delivery summary: the spend, the result, the biggest lesson. A lesson is written into the standing discipline files only when the same pit is hit a second time.

## Current Metered-Seat Provider

All metered seats are currently supplied by **Haoyong API (hhyapi.cc)**, a relay offering OpenAI-compatible and Anthropic-native endpoints. This is a current choice, not a structural dependency: seats are pluggable by design — replacing the provider changes connection configuration and credential storage only, and no clause of the workflow changes (see *Capabilities are pluggable* in the README).

Current selection under [D1.5](02-workflow-spec.md#d1-model-tiering): one model family bundled in the Executor's own subscription is not used inside the Executor, because its bundled quota is too small to be useful; the same family is called through the metered seats above instead.

Paid seats are metered per token; on the routine track they stay closed, and on the surge track a cost cap is set before each campaign and enforced by the circuit breaker above. Actual spend is read from the provider's billing pages (the official source for metered seats, per [D4.5](02-workflow-spec.md#d4-quota-discipline)) and recalibrates the cap chosen for the next campaign. One bounded exception to D4.5 applies here: at the close of each surge run, exactly one local line — `quote / actual / delta%` — is recorded for that run. This record exists solely to calibrate the next campaign's cost cap; it MUST NOT be used to infer or reconstruct any platform quota, balance, or status, and every other local-ledger use remains prohibited by D4.5.

## Cross-References

- [02 · Development Workflow Spec](02-workflow-spec.md)
- [01 · Team Architecture](01-team-architecture.md)
