---
id: workflow-spec
scope: Stack-independent workflow rules for the pipeline (general layer)
status: proven
---

# Development Workflow Spec

## Scope

This document defines the general layer: rules that apply to every stack. A stack profile (e.g., [03 · Android Profile](03-android-profile.md)) implements these rules in concrete tooling; replacing the stack replaces the profile only. Clauses carry D-numbers so that Task Packages and reviews cite clauses directly. Terms follow the [Glossary](00-glossary.md).

## D0 Decisions First

- D0.1 For any item requiring a decision, the Manager MUST complete all exploration and research before presenting the item to the Boss.
- D0.2 The Manager presents decision items to the Boss one at a time. Partially researched options MUST NOT be presented.
- D0.3 Amendments to this spec follow the same procedure: research first, then confirmation clause by clause.

## D1 Model Tiering

- D1.1 Executor work is graded into three [Model Tiers](00-glossary.md#quota-and-verification). Assignment rule: the lowest tier that can pass verification; escalation requires recorded evidence of failure at the lower tier.

| Tier | Work Class | Assignment Rule |
|---|---|---|
| Tier-Low | Mechanical, fully specified batch work: bulk cleanup, mass replacement, formatting | On verification failure, retry once at Tier-Low before escalating |
| Tier-Mid | Default tier for routine development | Default assignment when no other tier is justified |
| Tier-High | Architecture, hard problems, work that failed after retries | The escalation reason MUST be recorded in the Task Package |

- D1.2 A tier above Tier-High, where the platform offers one, MUST NOT be used for routine work; use requires an explicit instruction from the Boss.
- Rationale: the Executor budget is a fixed subscription pool, not per-use billing. Quota not consumed remains available for subsequent work.

## D2 One Session per Job

- D2.1 All batches of one job MUST be fed, round by round, into a single continuous [Session](00-glossary.md#work-units-and-artifacts). A new Session starts when a new job starts. Cold-starting a Session per batch is prohibited: re-briefing consumes quota and discards settled decisions.
- D2.2 When a Session is replaced, the Manager writes a [Session Handoff](00-glossary.md#work-units-and-artifacts) as the opening brief of the successor Session.
- D2.3 Session replacement or compression into a Session Handoff is REQUIRED when any of the following conditions holds:
  - (a) the Session spans 2 or more unrelated modules;
  - (b) the same batch has been returned for rework 3 times;
  - (c) the Executor repeats an already-rejected approach;
  - (d) the Executor omits a decision recorded earlier in the Session.
- D2.4 Replacement cuts at a module boundary or at the second rework, proactively. Waiting for visible output degradation before cutting is non-conforming.

## D3 Task Package Contract

- D3.1 Every assignment to the Executor is a [Task Package](00-glossary.md#work-units-and-artifacts) with six mandatory parts; no part MAY be omitted:
  1. Goal and acceptance criteria, with outcome-level red lines stated explicitly.
  2. Definition points: target files and symbols, with definition locations.
  3. Reference points: every usage the Manager located by prior code search, marked as a floor, not the complete set.
  4. Affected tests and the verification level for the batch (see D6).
  5. No-Go Zones: files and behaviors that MUST NOT change, and settled decisions that MUST NOT be re-opened.
  6. Commit requirements: standalone commits, message conventions, and a test-count reconciliation.
- D3.2 Out-of-map references are graded before action:
  - Read-only evidence (inspection confirming no impact): the Executor MAY check directly and MUST note the check in the report.
  - Any reference requiring a coupled change: the Executor MUST halt, report, and wait for the Manager to update the Task Package.
- D3.3 The Executor MUST halt and raise an [Objection](00-glossary.md#work-units-and-artifacts) under the three conditions defined in [A4.4](01-team-architecture.md#a4-executor).
- D3.4 A Task Package constrains outcomes, not the implementation path. If the Executor identifies a better implementation path, the Executor takes that path and states the substitution in the report.

## D4 Quota Bookkeeping

- D4.1 Bookkeeping is snapshot-based. After each working Session with the Executor, the Manager pulls the official usage figures and stores one snapshot (see [scripts/usage-snapshot-hook.sh](../scripts/usage-snapshot-hook.sh)).
- D4.2 Per-call ledgers, pre-estimates, and variance reconciliation MUST NOT be maintained; the administrative cost exceeds the quota protected.
- D4.3 [Quota Circuit Breaker](00-glossary.md#quota-and-verification) decisions (D5) MUST rest on snapshot readings, not on estimates.

## D5 Quota Circuit Breakers

- D5.1 The Manager reads usage from the official source before starting work and between batches. All thresholds below apply to official readings only.

| Pool | Remaining | Required Action |
|---|---|---|
| Short Window | ≥ 25% | Start batches normally |
| Short Window | < 25% | Start no new batch; finish the running batch only |
| Short Window | < 15% | Stop immediately; write a Status Summary; wait for the refresh |
| Cycle Pool | ≥ 30% | Schedule work normally |
| Cycle Pool | < 30% AND refresh more than 2 days away | Small jobs only; queue large jobs until after the refresh |

- D5.2 Quota, balances, and status MUST be pulled from the official source and MUST NOT be estimated. If a figure cannot be read, the Manager states the failure explicitly.
- Rationale: reconstruction from a local ledger diverges from platform billing rules (e.g., failed-session billing, see [L2](06-field-lessons.md#l2-failed-session-billing)); decisions based on reconstructed figures are unreliable.
- D5.3 Operational checks are in [checklists/quota-circuit-breaker.md](../checklists/quota-circuit-breaker.md). Thresholds are defined in this clause only.

## D6 Tiered Verification

- D6.1 Test scope by stage:

| Stage | Required Test Scope |
|---|---|
| During development | Affected modules only; narrowing to individual classes is permitted |
| Batch close | Affected modules plus direct dependents |
| Job wrap-up | One full-suite run |
| Before release | One full-suite run |

- D6.2 The verification standard does not drop; only the timing of full runs is restricted.
- D6.3 Rework feedback consists of a trimmed failure summary plus the path to the full log. The full log MUST NOT be fed into the Session context.
- D6.4 Output truncation at the source: commands with heavy output (build stacks, full test output, large diffs) MUST redirect to a temporary log file or be tail-truncated by default. The Executor reads the failure summary and the report path; line-level log inspection occurs only when a specific detail is required.

## D7 Always-on Rules Budget

- D7.1 The [Always-on Rules](00-glossary.md#infrastructure-and-rules) MUST NOT exceed 2,000 tokens in total.
- D7.2 Content allocation:
  - Red lines (safety No-Go Zones, settled decisions, behavioral floors) reside in the Always-on Rules.
  - Detail rules reside in [On-Demand Rules](00-glossary.md#infrastructure-and-rules), read only when relevant.
- D7.3 Every rules review starts with deletion. Stale and oversized content MUST be removed before any addition is considered (see [checklists/rules-pruning.md](../checklists/rules-pruning.md)).

## D8 Failure Stop-Loss

- D8.1 The same command, or the same fix approach, MUST be retried at most 2 times. After 2 failures, the Executor stops, reads the actual error text, and changes approach.
- D8.2 The failure MUST be classified before further action: environment, resources, or code. Additional retries MUST NOT substitute for diagnosis.
- D8.3 No established gate (tests, locks, acceptance) MAY be bypassed to force a run through.

## D9 Render Acceptance

- D9.1 UI changes MUST pass Render Acceptance before packaging.
- D9.2 Previews MUST be rendered from real code: screenshot tests that render the actual shipping components off-screen. Hand-drawn mockups and imagined screenshots are not previews and MUST NOT be presented as previews.
- D9.3 Previews MUST show the complete screen structure, the true initial state, and both light and dark themes.
- D9.4 The Manager self-checks previews (alignment, layering, parameter values against settled decisions) before submission to the Boss. Packaging starts only after Boss approval.
- D9.5 Division of judgment: off-screen rendering judges layout and theme; the real device judges motion and native behavior. Passing Render Acceptance does not exempt a change from device acceptance.
- Rationale: off-screen rendering differs from hardware output in font detail, blur rendering, and system insets; each medium is authoritative only for its assigned properties.

## D10 Changelog and Delivery

- D10.1 Version numbers derive from repository history and MUST be monotonically increasing.
- D10.2 The [Changelog](00-glossary.md#work-units-and-artifacts) states concrete changes in plain language: the location of each change and the observable effect. Auto-generated drafts are reference material only and MUST be rewritten against the actual diff. Generic filler text is prohibited.
- D10.3 Every release ships with an [Acceptance Checklist](00-glossary.md#work-units-and-artifacts) covering the release's changes item by item plus the standing regression items.
- D10.4 Merge to the main line and project documentation updates occur only after Boss acceptance passes.
- D10.5 The [Delivery Set](00-glossary.md#work-units-and-artifacts) is stored in one location; superseded versions are removed, not accumulated.

## D11 No-Go List

The following are prohibited by default. Exceptions require the D0 procedure: a separate request and explicit Boss approval.

- D11.1 Bespoke agent configurations for routine work; the Executor runs in its default form.
- D11.2 Swarm-style parallel agents writing the same batch of code.
- D11.3 Upgrading a free-tier service to a paid tier, or attaching a payment method, without approval.
- D11.4 Signing and release material leaving the Build Machine: no export, no commit to a repository, no inclusion in backups.
- D11.5 UI previews produced by an environment that cannot render the target UI faithfully.

## Cross-References

- [00 · Glossary](00-glossary.md)
- [01 · Team Architecture](01-team-architecture.md)
- [03 · Android Profile](03-android-profile.md) (implementation layer for this spec)
- [06 · Field Lessons](06-field-lessons.md)
