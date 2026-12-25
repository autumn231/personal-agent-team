# Always-on Rules Template

> Usage: The Always-on Rules load into every Session; the total must not exceed 2,000 tokens (see [D7](../docs/02-workflow-spec.md#d7-always-on-rules-budget)). The template below the rule shows allocation principles and a sample structure. Detail rules belong in On-Demand Rules files.

---

## Purpose and Trigger

- Purpose: define the maximum content and the writing standard for a project's Always-on Rules file.
- Trigger: creation of a project rules file, and every rules review (see [checklists/rules-pruning.md](../checklists/rules-pruning.md)).

## Required Sections

### Writing Principles

1. Red lines only. A rule earns a permanent slot only if violating it causes damage: safety No-Go Zones, settled decisions, behavioral floors. One sentence per rule, phrased so that a violation is decidable.
2. No tutorials. Procedures, background, and tool instructions belong in On-Demand Rules; the Always-on Rules keep a one-line pointer.
3. No history. Rules state current requirements. Rationale is archived outside the Always-on Rules.
4. Prune before adding. Before any addition, identify one stale or mergeable existing rule. The default direction of the total is downward.
5. Agent-oriented phrasing ([D7.6](../docs/02-workflow-spec.md#d7-always-on-rules-budget), *source: `matt/writing-for-agents`*): sharpen every context pointer with exact distinct trigger branches; state target behaviors positively (pair hard prohibitions with the positive target); omit facts the environment already answers (configs, `--help`); delete no-op rules that merely restate model defaults.

### Sample Structure (adapt per project)

```markdown
# Always-on Rules

## Division of Labor
- The Manager packages, reviews, and verifies; the Manager does not write code in the Executor's place.
- The Executor is autonomous on implementation; Task Packages constrain outcomes only.

## Quota
- Read official usage at the check points (before starting work, at Session switches, at job wrap-up); on a tripped breaker, stop and write a Status Summary (thresholds: docs/02-workflow-spec.md, D4).
- Metered-seat rescue ceiling, pre-authorized: <figure set by the Boss> (see docs/07-dual-track-workflow.md).

## Acceptance
- UI changes pass Render Acceptance before packaging.
- The full test suite runs before release (and at job wrap-up only when the job ships a release); all other stages run the affected subset (plus dependents and smoke scope per D6.1).

## No-Go Zones
- Signing and release material stays on the Build Machine; never in a repository, never in a routine backup in plaintext. The only exception is the encrypted disaster-recovery archive (see P3.5), whose passphrase the Boss holds alone.
- No free-tier service is upgraded to a paid tier without Boss approval.

## Detail Index
- Task Package format: templates/task-package.md. Release flow: templates/release-checklist.md.
```

### Content Allocation

| Content | Destination | Criterion |
|---|---|---|
| Step-by-step procedures | On-Demand Rules | Not a red line; read when needed |
| A settled design decision | Always-on Rules | Violation causes rework; must be visible in every Session |
| Tool installation and troubleshooting notes | On-Demand Rules | Large; rarely used |
| Quota threshold values | Pointer only in Always-on Rules | Values change; the single source of truth is [D4](../docs/02-workflow-spec.md#d4-quota-discipline) |

## Completion Criteria

- Total size measured and at or below 2,000 tokens.
- Every rule is decidable in one sentence.
- Every detail topic appears as a pointer, not as body text.
