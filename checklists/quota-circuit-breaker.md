# Quota Circuit Breaker Checklist

> Usage: Executed before starting work and between batches. Threshold values are defined only in [D5](../docs/02-workflow-spec.md#d5-quota-circuit-breakers); this checklist records readings and verifies that the mandated action followed. Thresholds are not restated here.

---

## Trigger and Owner

- Trigger: before the first batch of a Session, and at every batch boundary.
- Owner: the Manager.

## Checks

- [ ] Short Window remainder read from the official source; value and timestamp recorded: <value %, time>
- [ ] Cycle Pool remainder read from the official source; value, timestamp, and refresh date recorded: <value %, time, refresh date>
- [ ] Each reading compared against the thresholds in [D5.1](../docs/02-workflow-spec.md#d5-quota-circuit-breakers); the applicable row identified for each pool
- [ ] The action mandated by the applicable D5 row executed (start normally / finish running batch only / stop with Status Summary / small jobs only)
- [ ] Cloud Device Testing runs consumed today counted; retest reserve for the next release intact (allocation in [P1](../docs/05-platform-access-and-credentials.md#p1-access-inventory))
- [ ] CI minutes consumed this month counted; remaining minutes sufficient for the next full verification

## Escalation / Failure Action

- A reading cannot be obtained from the official source → state the failure to the Boss and start no batch that depends on that pool. Proceeding on a ledger estimate is prohibited ([D5.2](../docs/02-workflow-spec.md#d5-quota-circuit-breakers)).
- A stop threshold is met → execute the three steps in order: (1) write a Status Summary (template: [templates/session-handoff.md](../templates/session-handoff.md)); (2) report the stop reason and the expected resume time to the Boss; (3) after the refresh, resume from the Status Summary, not from memory.
