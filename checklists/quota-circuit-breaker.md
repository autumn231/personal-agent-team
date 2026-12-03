# Quota Circuit Breaker Checklist

> Usage: Executed at the three mandatory check points of [D4.2](../docs/02-workflow-spec.md#d4-quota-discipline) — before starting work, at every Session switch, and at job wrap-up — and per batch while a D4.3 exception holds. Threshold values are defined only in [D4](../docs/02-workflow-spec.md#d4-quota-discipline); this checklist records readings and verifies that the mandated action followed. Thresholds are not restated here.

---

## Trigger and Owner

- Trigger: a mandatory check point of D4.2 is reached, or a D4.3 exception is in force.
- Owner: the Manager.

## Checks

- [ ] Short Window remainder read from the official source; value and timestamp recorded: <value %, time>
- [ ] Cycle Pool remainder read from the official source; value, timestamp, and refresh date recorded: <value %, time, refresh date>
- [ ] Each reading compared against the thresholds in [D4.4](../docs/02-workflow-spec.md#d4-quota-discipline); the applicable row identified for each pool
- [ ] The action mandated by the applicable D4.4 row executed (start normally / finish running batch only / stop with Status Summary / small jobs only)
- [ ] Cloud Device Testing runs consumed today counted; retest reserve for the next release intact (allocation in [P1](../docs/05-platform-access-and-credentials.md#p1-access-inventory))
- [ ] CI minutes consumed this month counted; remaining minutes sufficient for the next full verification

## Escalation / Failure Action

- A reading cannot be obtained from the official source → state the failure to the Boss and start no batch that depends on that pool. Proceeding on a ledger estimate is prohibited ([D4.5](../docs/02-workflow-spec.md#d4-quota-discipline)).
- A stop threshold is met → execute the three steps in order: (1) write a Status Summary (template: [templates/session-handoff.md](../templates/session-handoff.md)); (2) report the stop reason and the expected resume time to the Boss; (3) after the refresh, resume from the Status Summary, not from memory.
