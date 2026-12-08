# Always-on Rules Pruning Checklist

> Usage: Executed at every review of the Always-on Rules or of the spec itself (see [D7](../docs/02-workflow-spec.md#d7-always-on-rules-budget)). Governing principle: prune before adding.

---

## Trigger and Owner

- Trigger: a rules review is scheduled, or an addition to the Always-on Rules is proposed.
- Owner: the Manager.

## Checks

### Measurement

- [ ] Current Always-on Rules total measured in tokens and compared against the 2,000-token budget ([D7.1](../docs/02-workflow-spec.md#d7-always-on-rules-budget)); the number recorded: <tokens>
- [ ] The three largest Always-on Rules files identified and reviewed first

### Item-by-Item Review

- [ ] Settled decisions that have expired (project ended, decision replaced) → deleted
- [ ] Content duplicated between the Always-on Rules and On-Demand Rules → reduced to a pointer in the Always-on Rules
- [ ] Procedural or tutorial content in the Always-on Rules → moved to an On-Demand Rules file
- [ ] Historical rationale in the Always-on Rules → deleted; the Always-on Rules state current requirements only
- [ ] Rules that have never fired → demoted to an On-Demand Rules file or deleted
- [ ] Executor skills that have gone low-frequency, specialized, or superseded → moved to the parking directory, each with its reactivation trigger recorded in the parking manifest ([D7.5](../docs/02-workflow-spec.md#d7-always-on-rules-budget))
- [ ] No-op instructions (already followed by default) or cached environment facts (readily available from configs/CLI) → deleted ([D7.6](../docs/02-workflow-spec.md#d7-always-on-rules-budget), *source: `matt/writing-for-agents`*)
- [ ] Weak context pointers or negation-only rules → sharpened with exact trigger branches and paired with positive target behaviors ([D7.6](../docs/02-workflow-spec.md#d7-always-on-rules-budget))

### Addition Gate

- [ ] For each proposed rule: violation causes immediate damage — answered yes or no; a "no" answer excludes the rule from the Always-on Rules
- [ ] Post-addition total at or below budget; if exceeded, an equal amount of existing content deleted first

## Escalation / Failure Action

- The total exceeds budget after the review → the review is not complete; pruning continues until the total is within budget.
- Review verdict recorded: deleted <count>, moved out <count>, added <count>; total changed from <before> to <after> tokens.
- The Always-on / On-Demand index is updated to match the review outcome.
