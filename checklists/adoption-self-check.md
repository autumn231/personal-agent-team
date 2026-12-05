# Adoption Self-Check Checklist

> Usage: Executed once at the end of an [Agent Bootstrap](../AGENT_BOOTSTRAP.md) (Step 5), and again after any change of host, Executor, or credential set. Every item is checked with evidence or reported as failed with its blocker; a box is never checked on intention. Record the evidence inline after each item — a command's output reference, a timestamp, or an artifact path. This checklist verifies that the team can run — it does not repair anything by itself; failures are fixed inside the Manager's Class B authority or escalated to the Boss.

---

## Trigger and Owner

- Trigger: bootstrap Step 5, or a material change to the team's environment.
- Owner: the Manager.

## Checks

### Seats and Workspace

- [ ] Boss, Manager, and Executor seats are each mapped to a named person or agent; the Advisor seat is mapped or explicitly recorded as vacant; substitutions recorded ([AGENT_BOOTSTRAP.md](../AGENT_BOOTSTRAP.md) Step 2)
- [ ] Workspace layout matches the Quickstart Day One table; spec documents, templates, checklists, scripts, and root files copied in
- [ ] Always-on Rules filled from the Boss's stated red lines (placeholders left where the Boss has stated none — never invented) and within the 2,000-token budget ([D7.1](../docs/02-workflow-spec.md#d7-always-on-rules-budget))
- [ ] Version control initialized; the workspace's first commit exists

### Corpus Integrity

- [ ] `python3 scripts/check-references.py` passes on the copied corpus
- [ ] `python3 scripts/validate-dispatch.py --self-test` passes

### Quotas and Official Sources

- [ ] Each quota the team depends on was read once from its official source **before any Executor invocation**; value and timestamp recorded, plus the refresh date where the pool has one — metered seats record balance instead ([D4](../docs/02-workflow-spec.md#d4-quota-discipline))
- [ ] The quota snapshot hook (or its local equivalent) is wired and produced one snapshot

### Executor Reachability

- [ ] The Executor answers a trivial probe task in its real working environment (not a version printout — an actual invocation)
- [ ] The Executor can read and write the workspace it will work in
- [ ] The heavy-job lock or its local equivalent exists and a probe acquisition succeeds

### Verification Path

- [ ] If a target project is already assigned, its build or test command runs end to end on the build environment; if none is assigned yet, this item is deferred to the first cycle and recorded as deferred
- [ ] Device testing for the active stack profile (Cloud Device Testing on the Android profile): if adopted, one smoke run completed; if blocked or not adopted, its status is recorded as `reserved` with the reason
- [ ] One verification record was written from a real run ([templates/verification-record.md](../templates/verification-record.md))

### Communication and Recovery

- [ ] A test notification was sent through the team's real notification channel, with delivery evidence: the channel's delivery-status interface reports delivery, or the Boss confirms receipt
- [ ] A backup or sync of the workspace to the destination confirmed in bootstrap Step 4 completed once, and the copy was verified readable; no credential material is present in it in plaintext
- [ ] A Session Handoff for the bootstrap session was written and validated with `scripts/validate-dispatch.py`, its `negative_samples` covering the bootstrap's own failures and open items ([templates/session-handoff.md](../templates/session-handoff.md))

## Escalation / Failure Action

- An item fails on a credential, a payment, product direction, or an irreversible operation → stop that item and present it to the Boss as a Class A gate item ([D0](../docs/02-workflow-spec.md#d0-meta-rule)), one item at a time; continue with the remaining items.
- An item fails for any other reason → fix it inside the Manager's Class B authority and re-run **only the failed and affected items** (several checks have side effects — notifications, smoke runs — and are not re-fired wholesale); if an item fails twice with the same root cause, report it with the root cause named.
- The team is not declared operational while any item is unchecked, or failed without the Boss's acceptance (see [AGENT_BOOTSTRAP.md](../AGENT_BOOTSTRAP.md) Step 6).
