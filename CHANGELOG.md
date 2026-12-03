# Changelog

All notable changes to this playbook are recorded here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/); entries are dated rather than versioned, matching how the playbook itself is maintained.

## [2026-12-03] — Post-audit simplification

Two full workflow audits (thirteen optimizations, thirteen small-team simplifications), three adoptions from an external fresh-context review methodology, and a seven-item spec slimming were folded into the spec in a single revision. The Workflow Spec is rewritten; clause numbering D0–D16 is unchanged, and merged clauses leave placeholders instead of renumbering.

### Added

- **Dual-track workflow** ([docs/07](docs/07-dual-track-workflow.md)): the routine track (metered seats closed by default, three named call-outs) and the surge track (metered seats buy the ceiling only; goal, time box, and cost cap fixed before start; alarm at 70% of the cap; at the cap the run falls back to the routine track; three-line retrospectives). The current metered-seat provider is named in that document; seats remain pluggable.
- **Spec review before packaging** (D3.1): architecture-level specifications are cold-reviewed by a fresh-context reviewer agent before a Task Package is written.
- **Lite package tier** (D3.2): routine changes carry a three-part Lite Task Package; the six-part Full tier is mandatory for cross-module work, public-contract changes, and new features.
- **Pre-authorized rescue calls** (07, routine track): a single rescue call at or below a small ceiling may be released by the Manager directly and reported after the fact.
- **Drift report** (D14.5): a documentation-versus-code drift check is part of the pre-release gate.
- **Graded render confirmation** (D8.4): micro changes are self-checked by the Manager and packaged directly; medium changes render both themes for Boss confirmation; large or new screens require Boss approval before packaging. The Executor self-checks its own render images for one round (D8.5).
- **Pending field tests** (02, Appendix A): unverified items moved out of the normative text into a single appendix.

### Changed

- **Meta-rule layered** (D0): product direction, spending, and irreversible changes still require full research and one-at-a-time confirmation; purely technical implementation choices are packaged as default-execution plans and reported after the fact.
- **Model tiering simplified** (D1): Tier-Mid is the flat default; the Executor self-escalates to Tier-High when stuck and notes it in the report. Prior failure-evidence filing is no longer required.
- **Reference-point rule reversed** (D3.4): the Executor sweeps the whole repository and closes the symbol-change loop itself, halting only at No-Go Zones and public contracts; the Manager's pre-searched list is a floor, not a ceiling.
- **Sessions split proactively** (D2.2): at 3–4 batches or half the context window. The Session Handoff gains a mandatory fourth field — negative samples (D2.3).
- **Quota checks reduced to three points** (D4.2): before work, at Session switches, at job wrap-up; per-batch reads resume only under stated exceptions; a passive alarm fires below 25%.
- **Cold review is on demand** (D6.6): no fixed trigger list; proactive triggers remain only for core state machines, concurrency, and data migrations. The whole-job style sweep (D6.5) targets semantic drift; mechanical style subsets move to static tooling.
- **Cloud Device Testing narrowed** (D12): mandatory only before major releases and for native-layer, permission, or vendor-ROM changes; medium changes substitute local tests, rendering, and real-device acceptance.
- **Delivery tiered by release size** (D15.2): small releases ship package + push + a three-line note; large releases merge the changelog and the Acceptance Checklist into one document.
- **Merge decoupled from release** (D15.4): merge and a pre-release tag follow Manager acceptance; Boss real-device acceptance gates the formal release only. High-risk changes are the exception (D15.5).
- **Changelog rule** (D14): the changelog is auto-drafted from commit history as its base text; the Manager hand-polishes major releases only. The rule now applies to all projects (a former single-project pilot limitation is removed).
- **No-Go List split in two** (D16): hard red lines still require the full decision procedure; engineering preferences may be broken once by the Manager with a stated reason, single-use.

### Merged

- D5 (Quota Circuit Breakers) into D4 (Quota Discipline).
- D9 (Render Acceptance) into D8 (Rendering).
- D11 (build orchestration) into D10 (Build-Machine Builds).
