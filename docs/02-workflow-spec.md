---
id: workflow-spec
scope: Stack-independent workflow rules for the pipeline (general layer); stack-specific implementation lives in the stack profiles
status: proven
---

# Development Workflow Spec

## Scope

This document defines the general layer of the workflow: the rules that apply to every stack. Stack-specific implementation — tooling, build configuration, device testing detail — lives in the stack profiles (Android: [03 · Android Profile](03-android-profile.md)); this spec keeps only the stack-independent statements of those clauses, as one-liners with pointers. Clauses carry D-numbers (D0–D16) so that Task Packages and reviews cite clauses directly; numbering is stable. Gaps in clause numbering reflect historically retired clauses and are never backfilled; citations always refer to the active clause numbers. This spec governs how a single batch of work is executed. Seats and cost modes are defined in [07 · Dual-Track Workflow](07-dual-track-workflow.md), which is an on-demand runbook: it is loaded when a surge campaign opens, not part of the always-on core. Terms follow the [Glossary](00-glossary.md). Revision history is in [CHANGELOG.md](../CHANGELOG.md).

---

## General Layer

## D0 Meta-Rule

Decisions are divided into two classes, handled by two different procedures.

- D0.1 **Class A — product direction, spending, irreversible changes.** The Manager MUST complete all exploration and research before presenting an item, and MUST present items to the Boss one at a time. Presenting partially researched options, or dribbling decisions out one fragment at a time, is prohibited. Exploration starts with an inventory of what already exists — connected APIs, saved sessions, recently proven flows ([L10](06-field-lessons.md#l10-inventory-before-work)).
- D0.2 **Class B — purely technical implementation choices.** The Manager packages the choice as a default-execution plan, executes it, and reports it after the fact. Class B work runs on an isolated branch; if the direction proves wrong, the branch is discarded or reverted wholesale.
- D0.3 When the class of an item is ambiguous, it MUST be treated as Class A. (Amendments to this spec follow the same split.)

## D1 Model Tiering

- D1.1 The default assignment is [Tier-Mid](00-glossary.md#quota-and-verification). Work is not pre-graded into finer tiers batch by batch.
- D1.2 **Escalation by agreement.** When the Executor cannot get through a problem at the default tier, it MAY escalate itself to Tier-High and MUST note the escalation in its report. No prior failure-evidence filing is required.
- D1.3 Tiers above Tier-High, and specialty model pools, MUST NOT be used for routine work; use requires an explicit instruction from the Boss.
- D1.4 Repository reading and exploration SHOULD run on Tier-Low sub-agents where the platform supports them, reserving the main Session's context for implementation.
- D1.5 **Bundled-quota seats.** A model seat whose bundled quota is clearly insufficient for production use is not used by default. The principle is provider-neutral; which seats it currently applies to is a current selection, recorded in [08](08-dependencies.md), not in this spec. A seat excluded under this clause inside one tool MAY still be called through another channel (e.g., metered API seats) where the quota logic differs.
- D1.6 **Metered-seat call-outs (routine track).** Metered seats stay closed on the routine track except in three situations: (a) the Boss names one; (b) rescue — the Executor fails twice on the same root cause (counted per D3.6 tags): a single call at or below the Boss's pre-authorized ceiling recorded in the Always-on Rules MAY be released by the Manager directly and reported after the fact, anything above the ceiling is quoted first and spent only after approval; (c) a pre-release architecture review for a major version, quoted first and spent only after approval. The surge track is governed by [07](07-dual-track-workflow.md).

The current product mapping of the tiers above — which named models and effort levels each Tier currently corresponds to — is recorded in [08 Dependencies](08-dependencies.md); that mapping is informative, the Tier names in this clause are normative.

## D2 One Session per Job

- D2.1 All batches of one job MUST be fed, round by round, into a single continuous [Session](00-glossary.md#work-units-and-artifacts). A new Session starts when a new job starts. Cold-starting a Session per batch is prohibited: re-briefing consumes quota and discards settled decisions.
- D2.2 **Proactive splitting.** The Manager closes a Session and opens a successor at 3–4 batches, or when half the context window is consumed — proactively, before any degradation signal. Rationale: past that point the Executor measurably forgets early No-Go Zones, reuses stale symbols, and loops on the same error.
- D2.3 When a Session is replaced, the Manager writes a [Session Handoff](00-glossary.md#work-units-and-artifacts) as the opening brief of the successor Session, with four mandatory fields:
  1. Batches completed.
  2. Key decisions.
  3. Open questions.
  4. **Negative samples**: approaches proven not to work, environment traps, and implicit trade-offs. This field MUST NOT be omitted; it is the easiest information to lose in a handoff and the most expensive to rediscover.

  The machine-checkable form of these fields is the front matter of [templates/session-handoff.md](../templates/session-handoff.md); completeness is validated by [scripts/validate-dispatch.py](../scripts/validate-dispatch.py) before the successor Session opens.

- D2.4 **Session decay threshold; pointers, not copies.** A Session has a decay threshold: past it, stale instructions conflict with current goals and compaction silently drops detail, so quality falls before any explicit error. The Manager MUST open a fresh Session — rather than steering a decayed one — when any of these holds: the job changes, the D2.2 split point is reached, or output quality visibly degrades (repeated settled-decision violations, stale symbols, error loops). Handoffs and briefs pass pointers, not copies: file paths, links, and commit SHAs the successor reads on demand, never pasted full text. Context is a budget, not a warehouse; every copied document is spent twice — once to carry it, once in diluted attention.

## D3 Task Package Contract

- D3.1 **Pre-step: spec review before packaging (architecture-level work only).** Before a Task Package is written for an architecture-level or large change, the Manager drafts a specification and has it cold-reviewed for blind spots by a fresh-context reviewer agent (the reference implementation is the reviewer pack of the EGM methodology). A human decides on the findings; only then is the work packaged. Large specifications are written in one pass under D0 and reviewed whole at the end; section-by-section confirmation is reserved for lite revisions.
- D3.2 **Two package tiers.**
  - **Lite tier** (routine small and medium changes) carries exactly three parts: (1) the goal and acceptance criteria; (2) the No-Go Zones; (3) the exact verification commands or reproduction inputs.
  - **Full tier** carries six parts: (1) goal and acceptance criteria, with outcome-level red lines stated explicitly; (2) definition points — target files and symbols with definition locations; (3) reference points (see D3.4); (4) affected tests and the verification level for the batch (see D6); (5) No-Go Zones — files and behaviors that MUST NOT change, and settled decisions (including Boss-selected designs) that MUST NOT be re-opened; (6) commit requirements.
  - **FAST-LANE (iterative sub-mode of Lite).** Retains the three-part Lite skeleton while marking iterative rounds with dual-track tags (`FAST-LANE` vs. `FINAL-GATE`), waiving the Result Envelope (D3.9) in favor of a three-line return (result, key numbers, next step). Full-tier and `FINAL-GATE` packages keep the six-part contract plus the Result Envelope, validated by [scripts/validate-dispatch.py](../scripts/validate-dispatch.py); local pre-dispatch linting (`taskbook_lint.py`) checks the five-section layout (including the track tag) before dispatch.
- D3.3 The Full tier is mandatory for three classes of work: cross-module changes, changes to a public contract, and new features. These MUST NOT be packaged as Lite.
- D3.4 **Reference points (reversed rule).** By default the Executor sweeps the whole repository itself and closes the symbol-change loop on its own. It halts and reports only when it hits a No-Go Zone or must change a public contract. In a Full-tier package, the Manager's pre-searched reference list is supplied as a floor — a minimum reference set — not as a ceiling on what the Executor may inspect or change.
- D3.5 **Commit requirements.** Commits are standalone, with conventional message prefixes. Test counts are reported automatically by script; the Manager is alerted only when the test count decreases net. Manual test-count reconciliation is abolished. **Per-group commits:** each batch group is committed as soon as the Manager accepts it; carrying uncommitted changes across batch groups is prohibited — No-Go Zone lists are not a substitute for a commit boundary. Version numbers are bumped only at release time (see [D14](#d14-versions-and-changelog)), never per group.
- D3.6 **Root-cause tags.** A rework Task Package MUST carry a root-cause tag, so that repeated failures are counted per root cause rather than per attempt; the tag feeds the rescue triggers of D1.6 and the surge track (see [07](07-dual-track-workflow.md)). A first-attempt package carries the tag value `none` — no failure has occurred yet, and inventing one is non-conforming.
- D3.7 A Task Package constrains outcomes, not the implementation path. If the Executor identifies a better implementation path, the Executor takes that path and states the substitution in the report. The Executor MUST halt and raise an [Objection](00-glossary.md#work-units-and-artifacts) under the conditions defined in [A4.4](01-team-architecture.md#a4-executor).
- D3.8 **Asset manifest for cross-node media and 3D packages.** A Task Package that sends media or 3D work to a render node MUST attach an asset manifest: the assets by relative path, with format specifications (resolution, frame rate, duration, sampling). Raw media originals are canonical in the Manager Environment, reach a `video-render` / `3d-render` Worker Node only as ephemeral per-job copies, and MUST NOT be persisted on any Worker Node or on the persistent build-cache volume (see [A9.8](01-team-architecture.md#a9-environment-topology) and [C4.3.2](04-capabilities-and-extensions.md#c43-code-driven-video-pipeline)).
- D3.9 **Result Envelope.** Every Executor return MUST be delivered as a Result Envelope (template: [templates/result-envelope.md](../templates/result-envelope.md)), the machine-checkable mirror of the Task Package: job and batch identifiers, the package's root-cause tag, a status of `complete`, `partial`, or `blocked`, commit SHAs, modified files, verification commands with their results, artifact locations, and remaining issues. The envelope is validated with the same validator as the package before the Manager reviews the work. An unstructured chat reply is not a delivery. Objections (D3.7) travel inside the envelope, in its Remaining Issues section.

  The machine-checkable forms of this contract are the front matter of [templates/task-package.md](../templates/task-package.md) (dispatch) and [templates/result-envelope.md](../templates/result-envelope.md) (return, D3.9); field completeness is validated by [scripts/validate-dispatch.py](../scripts/validate-dispatch.py) before dispatch and again before review.

- D3.10 **Quantified red lines; no preset root cause.**
  - Acceptance criteria MUST state measurable thresholds — counts, frame times, durations, sizes — wherever the accepted property is measurable. Delegating a measurable threshold to the Executor's judgment ("you decide") is prohibited: an unquantified criterion is an unfinished package, and it predictably costs an extra tuning round after the first render.
  - A decision that is genuinely a matter of taste MAY be delegated to the Executor, and MUST be marked as a taste decision in the package.
  - A diagnosis package MUST NOT preset a root cause. It states the reproduction steps and the evidence required; the root cause is a finding of the diagnosis, never an input to it.
- D3.11 **Fixed closing clauses.** Every Task Package closes with the same four requirements:
  1. **One report.** The Result Envelope (D3.9) is the single delivery record — conclusion, key numbers, evidence paths. Long-form reports duplicated across channels (a report file plus the same content repeated in console output or follow-up messages) are prohibited.
  2. **Usage snapshot.** Executor usage is pulled from the official source and published as one snapshot in the same closing action (see [D4.1](#d4-quota-discipline)); a batch that consumed Executor quota MUST NOT close without it.
  3. **No card tokens.** Reports MUST NOT embed interactive card or widget tokens; they cite artifact paths instead, and attach only the key artifacts the Boss must see.
  4. **Tier line and launch record.** Every Task Package MUST carry an explicit model-tier line naming the tier the Executor session runs at: the default of [D1.1](#d1-model-tiering) (Tier-Mid), unless the package states a different tier and names its approval source — a Boss instruction, or an Executor self-escalation under D1.2 recorded as such. A package transcribed or relayed onward for the Executor MUST NOT drop the tier line. The command that launches the Executor session, including its tier parameters, MUST be recorded in the batch's report or log, so the setting remains verifiable after the fact. A report that mentions the tier MUST cite that record; an unattributed tier claim (for example, that a tier was "set by the user" with no record behind it) is prohibited.

- D3.12 **Discussion round before packaging (architecture-level changes).** Before an architecture-level or cross-cutting change is packaged, the Manager SHOULD first run a discussion round with the Executor: the Executor reads the affected corpus and returns options, risks, and open questions, without changing anything. The discussion output is advisory — it informs the specification and the Task Package; it decides nothing. Decisions follow [D0](#d0-meta-rule): the Manager decides technical implementation choices, and product direction, spending, and irreversible changes go to the Boss one at a time. The discussion round is distinct from the cold review of D3.1: discussion explores the change with the Executor who will build it; review examines a drafted specification with fresh eyes.

- D3.13 **Ownership boundary and isolation mode.** Every Task Package MUST state two fields beyond the D3.2 skeleton: (1) **ownership boundary** — the files and deliverables this batch owns and may modify, complementing the No-Go Zones (D3.2) which state what it must not touch; (2) **isolation mode** — shared workspace, or an isolated copy (separate checkout/worktree/branch). Parallel batches MUST NOT share an ownership boundary: sub-tasks whose files or interfaces overlap are serialized, or isolated and merged only after per-batch review. The split unit is an independently verifiable deliverable, not an even slice of steps. Most cross-agent conflicts trace to unclear ownership, not to model quality; an unstated boundary is an unfinished package. The machine-checkable form is section 8 of [templates/task-package.md](../templates/task-package.md).
- D3.14 **Correction absorption.** When a Task Package corrects a previous version or an earlier instruction in the same job, the correction is a closed loop on three sides. Dispatch: corrections are listed at the top of the package and overwrite the conflicting text in place — a package MUST NOT keep the old requirement in the body with the correction appended at the end; a correction discovered after the Executor has started is issued as a new, separately numbered package, never a hot edit of the running one. Execution: before landing changes, the Executor restates each correction (old rule → new rule → where it lands) in its log or opening confirmation, and its final report opens with per-correction landing evidence. Acceptance: the Manager checks the corrections first, against the real artifacts (source, configuration, manifest), not test totals; any unlanded correction returns the batch before new features are reviewed.

## D4 Quota Discipline

This clause unifies bookkeeping and circuit breakers into a single quota discipline.

- D4.1 **Bookkeeping.** Bookkeeping is snapshot-based. After each working Session with the Executor, the Manager pulls the official usage figures once and stores one snapshot; pulling the figures and publishing the snapshot to the usage page are a single closing action (the hook performs the pull and the snapshot append — see [scripts/usage-snapshot-hook.sh](../scripts/usage-snapshot-hook.sh); publishing is the closing step of the same action). Per-call ledgers, pre-estimates, and variance reconciliation MUST NOT be maintained; the administrative cost exceeds the quota protected.
- D4.2 **Check cadence.** Mandatory usage reads occur at exactly three points: before starting work, at every Session switch, and at job wrap-up — roughly once every 3–4 batches. Each read is judged against the thresholds of D4.4 at read time and recorded.
- D4.3 Per-batch reads resume only under an exception: remaining quota below 40% at the start of work; escalation to Tier-High or above; or the surge track being active (see [07](07-dual-track-workflow.md)). A passive script alarm fires only when a pool drops below 25%.
- D4.4 **[Quota Circuit Breaker](00-glossary.md#quota-and-verification) thresholds.** All thresholds apply to official readings only.

| Pool | Remaining | Required Action |
|---|---|---|
| Short Window | ≥ 25% | Start batches normally |
| Short Window | < 25% | Start no new batch; finish the running batch only |
| Short Window | < 15% | Stop immediately; write a Status Summary; wait for the refresh |
| Cycle Pool | ≥ 30% | Schedule work normally |
| Cycle Pool | < 30% AND refresh more than 2 days away | Small jobs only; queue large jobs until after the refresh |

- D4.5 Quota, balances, and status MUST be pulled from the official source and MUST NOT be estimated or reconstructed from a local ledger — reconstruction diverges from platform billing rules (e.g., failed-session billing, see [L2](06-field-lessons.md#l2-failed-session-billing)). For metered (pay-per-use) seats, the metered provider's billing pages count as the official source for that seat's charges. If a figure cannot be read, the Manager states the failure explicitly.
- D4.6 **Generation-heavy work is paced by the Short Window.** Bulk synthesis (training-data generation, batch content production) burns Executor quota on the agent side even when training or building runs on external compute. Before dispatch, the Manager states qualitatively where the quota goes — which part is agent-side generation, which part is external compute — and splits the job into sub-batches paced across Short Windows; this is attribution and pacing, not the per-call estimation D4.1 prohibits. Official readings are pulled between sub-batches, and the D4.4 thresholds apply at every sub-batch boundary: a generation job MUST NOT be packaged as one uninterruptible loop that can fall from a safe level to zero in a single run.

## D6 Tiered Verification

- D6.1 Test scope by stage:

| Stage | Required Test Scope |
|---|---|
| During development | Affected modules only; narrowing to individual classes is permitted |
| Batch close | Affected modules plus direct dependents |
| Job wrap-up | Affected modules plus direct dependents, plus the smoke scope of D6.8; a full-suite run at wrap-up is required only when the job ships a release |
| Before release | One full-suite run |

- D6.2 The verification standard does not drop; only the timing of full runs is restricted. The full runs of D6.1 are the gate for merging to the main line.
- D6.3 **Deterministic checks first.** Lint, type checks, and tests run before any model review; models review semantic questions only. Review input is the diff plus the change intent — never the whole repository. For media and 3D work, the Executor MUST complete the stack's local deterministic self-checks before handoff — type checks for video projects, syntax checks for render scripts, geometry evaluation reports for models — and MUST attach the reproducible render command and the checkpoints reached. The Manager relays only self-checked work to the render nodes (see [C4.3](04-capabilities-and-extensions.md#c43-code-driven-video-pipeline) and [C4.4](04-capabilities-and-extensions.md#c44-3d-modeling-and-rendering-pipeline)).
- D6.4 **Rework feedback is root-cause anchored.** A rework summary is capped at 8 KB and is composed stack-top first: the top 15–30 lines at the root cause, the exact single-test command that reproduces the failure, and an expected-versus-actual diff. UI and render failures attach the screenshot path or a view-tree dump. The full log is referenced by path and MUST NOT be pasted into the Session context.
- D6.6 **Cold review is on demand.** There is no fixed cold-review trigger list. The Manager calls a cold review while reviewing diffs when the change warrants it; cold review is proactively triggered only for core state machines, concurrency, and data migrations. A whole-job semantic style sweep (naming splits, duplicated helpers, inconsistent state handling) MAY be called at job wrap-up for multi-batch refactors and new features; style subsets a machine can check (formatting, import order, naming case) MUST be delegated to static tooling (e.g., detekt, ktlint) and MUST NOT consume review rounds.
- D6.7 **Verification record.** Every verification under this clause is written up as a verification record — commands verbatim, exit codes, execution timestamps, test counts before and after, diff SHA, key log paths — using [templates/verification-record.md](../templates/verification-record.md); the Manager's acceptance MUST cite the record (see [A3.2](01-team-architecture.md#a3-manager)).
- D6.8 **Shared-layer smoke scope.** A change to a shared layer — the root shell, a core module, or a public component — MUST include the downstream core smoke tests in its batch-close scope: the critical-path cases of direct dependents (for example, cold-start deep-link handling). Running only the changed module's own tests is a failed verification for such a change, however green they are: cross-module side effects surface downstream first, and deferring their discovery to the release batch concentrates the rework there.
- D6.9 **Single-class regression comparison.** When a failure is suspected to be a regression, the comparison run MUST be the single affected test class, executed against a clean baseline checkout where needed. Re-running the full suite to serve as the comparison is prohibited; the full suite runs at the stages of [D6.1](#d6-tiered-verification) only.
- D6.10 **Anti-downgrade diff check** *(source: `addy/constraint-driven-development`)*. Before closing a batch or accepting a diff, `git diff` MUST be checked against five silent quality-bar weakenings: (a) lowered thresholds or removed checks in constraint, lint, or CI configs; (b) skipped or deleted tests, or stripped assertions without explicit written rationale; (c) newly added suppression directives (`@ts-ignore`, `eslint-disable`, `# noqa`, `nosemgrep`, `gitleaks:allow`, or coverage/mutation ignores); (d) unfinished shipping paths (empty `catch` blocks, `NotImplemented` stubs, placeholder `TODO`s); (e) unapproved exception entries. Tightening a bar passes silently; any weakening MUST fail verification unless explicitly approved in the Task Package.
- D6.11 **Deep-module interface & seam self-check** *(source: `matt/codebase-design`)*. During architecture review or pre-delivery self-check, new or refactored modules SHOULD satisfy three checks: (a) **deletion test** — if deleting a module or wrapper makes complexity vanish rather than reappear across callers, remove the pass-through layer; (b) **interface as test surface** — keep public interfaces narrow (few methods, simple parameters), accept dependencies and return values rather than mutating shared state, and test behavior across the public interface instead of reaching past it; (c) **seam discipline** — introduce a seam/abstraction only when at least two concrete adapters vary across it (a single adapter is a hypothetical seam).
- D6.12 **Two-axis & evidence-driven pre-delivery review** *(source: `matt/code-review`, `addy/code-review-and-quality`)*. Pre-delivery self-checks and diff reviews MUST evaluate changes along two separate, unmerged axes so one cannot mask the other: (a) **Standards axis** — check documented repository standards first (repo rules override baseline heuristics), flag structural or readability smells as labeled judgment calls while skipping checks static tooling already enforces, and pair each structural finding with a concrete remedy; (b) **Spec axis** — verify every Task Package or specification requirement is satisfied, reporting missing/partial items, wrong implementations, and unrequested scope creep with the exact spec line quoted. Every finding MUST cite concrete evidence (file/hunk, test output, or spec line); refactoring diffs SHOULD be kept separate from feature diffs; oversized files or diffs (~300+ changed lines or ~1,000-line files) SHOULD be decomposed before piling on more logic; approve when the change clearly improves code health rather than blocking on stylistic preference.
- D6.13 **Security review & hardening discipline** *(source: `cloudflare/security-audit`, `addy/security-and-hardening`)*.
  - **Audit methodology** *(source: `cloudflare/security-audit`)*: (a) **Finder ≠ Validator** — candidate security findings MUST be independently challenged by a fresh-context validator session; self-confirmation by the finder is prohibited; (b) **Three-state verdict discipline** — every candidate MUST close strictly as `confirmed`, `needs_validation`, or `rejected`, and items in `needs_validation` MUST NOT be assigned a severity rating or presented as low-confidence confirmed vulnerabilities; (c) **Trust-boundary evidence chain** — every `confirmed` finding MUST name the low-privilege actor, the crossed control/trust boundary, the concrete observable impact, and the minimal fix point. (For major public releases or high-risk backends requiring a full audit, the Manager MAY orchestrate staged serial sessions and run deterministic schema/coverage validators rather than parallel sub-agents.)
  - **Routine hardening floor** *(source: `addy/security-and-hardening`)*: (a) map trust boundaries before coding and validate all external inputs (requests, third-party APIs, LLM output, untrusted local paths/env) with strict allowlist schemas; (b) parameterize all queries and commands, enforce resource-level authorization (not authentication alone), keep secrets out of code/logs/VCS, and strip internal fields and stack traces from user-facing responses; (c) for destructive operations on derived paths, resolve symlinks and verify the target sits below an allowlisted root with ownership evidence; for server-side URL fetches, allowlist scheme/host and reject private or reserved IPs; (d) run the native lockfile dependency audit before release (triage by reachability; never auto-force upgrades across declared ranges), and minimize personal-data collection with explicit retention and deletion paths.

- D6.14 **Acceptance as hooks, not goodwill.** Every acceptance check that a machine can decide — formatting, secret leakage, required fields and sections, lint, tests, anti-downgrade diffs (D6.10) — MUST be implemented as an automatic gate (lifecycle hook, pre-dispatch validator, CI check) that fires without relying on the Executor remembering it. A check that exists only as prose in a Task Package is a request, not a gate. The Manager's review is reserved for judgment items machines cannot decide: semantic correctness, taste, spec fidelity. When a prose check fails twice, it MUST be promoted to a gate or deleted; keeping it as prose after two failures is prohibited.

## D7 Always-on Rules Budget

- D7.1 The [Always-on Rules](00-glossary.md#infrastructure-and-rules) MUST NOT exceed 2,000 tokens in total.
- D7.2 Content allocation:
  - Red lines (safety No-Go Zones, settled decisions, behavioral floors) reside in the Always-on Rules.
  - Detail rules reside in [On-Demand Rules](00-glossary.md#infrastructure-and-rules), read only when relevant.
- D7.3 Every review of the Always-on Rules or of this spec starts with deletion: stale rules and oversized files are hunted and removed before any addition is considered (see [checklists/rules-pruning.md](../checklists/rules-pruning.md)). Pruning precedes adding, always.
- D7.4 **Rule-reading cost.** Reading the rule corpus is itself quota spend. This spec is kept short enough to read directly; stack profiles and runbooks are read on demand, when the work touches them.
- D7.5 **Skill parking.** The budget principle of this clause extends to the Executor's skill inventory. A skill that is low-frequency, specialized to a stack not currently in production, or superseded MUST be moved out of the resident set into a parking directory. The parking directory carries a manifest stating, for each parked skill, the condition that reactivates it; when a job needs a parked skill, the Manager restores it for that job. Parked skills consume no Session context; the resident set is what loads by default.
- D7.6 **Agent-oriented rule & skill authoring** *(source: `matt/writing-for-agents`)*. Every rule file, always-on instruction, or skill MUST pass four authoring checks: (a) **sharp context pointers** — each always-loaded pointer states what the target contains and the exact distinct branch(es) that trigger reading it, collapsing synonymous triggers; (b) **progressive disclosure & co-location** — keep universal steps and red lines inline, push branch-specific reference behind pointers, co-locate a concept's rules and caveats under one heading (single source of truth), and do not cache facts the environment already answers via config or CLI; (c) **checkable completion criteria** — end procedural steps on verifiable, exhaustive bounds rather than vague states; (d) **positive phrasing & no-op pruning** — state target behaviors positively (pair unavoidable prohibitions with the positive target) and delete no-op sentences that merely restate model defaults.

- D7.7 **Rule/skill layering; three rule tiers.** Resident context carries only short mandatory constraints (rules); long procedures load on demand (skills). A rule is paid for every round, so it states only what must always hold, phrased as the target behavior; a skill may be long and detailed because its cost is paid only when triggered. The same instruction given twice MUST be codified as a skill file (trigger, steps, example, verification) instead of being re-typed. Rules are governed in three tiers, and a rule lives in exactly one: (1) **system tier** — binding on the Manager and every Executor; (2) **project tier** — travels with the repository or Task Package; (3) **personal tier** — per-operator or per-agent preferences. Loading all three tiers into every Session is prohibited; a Session loads the system tier plus the project tier of its current job. Rarely triggered skills are parked per D7.5 — an over-broad trigger that loads a skill unneeded is a budget leak of the same kind as an over-long rule.

- D7.8 **Skill sets activated per job; role-split inventories.** Executor skills are organized into named sets by job type (web, app, video, infra, …); before dispatch, the Manager scans the parking manifest and activates only the set(s) the job needs — never the whole inventory (extends D7.5). Installing a skill is announced before it happens: which skills, and onto which machine. Manager-side skills (splitting work, acceptance, reporting discipline) and Executor-side skills (doing the work) are separate inventories and MUST NOT be mixed across machines; a new skill is classified manager or executor before it is installed anywhere.

## D14 Versions and Changelog

- D14.1 Version numbers derive from repository history (e.g., commit count), are monotonically increasing, and make every build unique and traceable. If the numbering scheme changes, alignment is performed once, manually, in that release.
- D14.2 The [Changelog](00-glossary.md#work-units-and-artifacts) is auto-drafted from the commit history as its base text. The Manager hand-polishes only major releases; for small releases the draft ships after a Manager read-through. No standardized changelog format is imposed.
- D14.3 Changelog content states concrete changes in plain language: which places changed, and the observable effect. Generic filler text is prohibited.
- D14.4 README release entries MUST be generated from the same source as the Changelog.
- D14.5 **Drift report.** Before a major release, documentation-versus-code drift is checked once; the check is part of the pre-release gate in D15. Small releases skip it (see D15.2).
- D14.6 **Thin-slice delivery & primary-source verification** *(source: `addy/incremental-implementation`, `addy/source-driven-development`)*. Multi-file changes MUST be delivered in thin, end-to-end verifiable slices (implement → test → verify → commit), tackling highest-risk or contract slices first so the repository remains working after every slice. Framework- or library-specific implementation choices MUST detect exact versions from project manifests and verify APIs against official primary documentation or changelogs (not training memory or third-party blogs), treating fetched documentation as untrusted data.

## D15 Delivery

- D15.1 **Standing set, every release:** Here "release" means a build-artifact release (packaged application artifact); non-packaged deliveries do not mandate a notification push. Every build-artifact release includes: (a) the release package, delivered as a chat attachment carrying its full file name and extension; (b) a push through the notification channel, sent without exception. (A file-bridge delivery channel was retired and MUST NOT be reinstated.)
- D15.2 **Tiered by release size.**
  - **Unified baseline (every release):** a three-part report (result, key numbers, next step) in chat, alongside the standing set of D15.1. For a **small release** (patch or minor fix), this baseline is complete — no separate changelog document or Acceptance Checklist is produced.
  - **Large release (additive layer):** in addition to the three-part baseline, the Changelog (D14) and the [Acceptance Checklist](00-glossary.md#work-units-and-artifacts) are merged into a single delivery document, and push delivery status is verified against the channel's status interface.
- D15.3 **Pre-release check.** The drift report (D14.5) MUST pass before a major release.
- D15.4 **Merge and release are decoupled.** Once Manager testing and Render Acceptance pass, the change merges to the main line and a pre-release tag is cut. Boss real-device acceptance gates only the formal release and external distribution — not the merge.
- D15.5 **Exception & zero-downtime migration** *(migration rule source: `addy/deprecation-and-migration`)*. High-risk changes — native layer, permissions, data migrations — merge only after Boss real-device acceptance. Production schema, storage, or public-interface migrations MUST follow the zero-downtime expand/contract sequence: (1) expand (add new structure alongside old, dual-write/backfill), (2) verify and switch readers to the new path, (3) contract (remove the deprecated path only after verification and with a proven replacement in place), preserving a working rollback path at each stage.
- D15.6 Superseded packages are removed, not accumulated; the current release and necessary archives are retained.
- D15.7 **Observability readiness** *(source: `addy/observability-and-instrumentation`)*. Production features that add I/O, retries, background jobs, or external integrations MUST ship with instrumentation designed around 2–4 concrete operational diagnostic questions: structured event logs (no PII or secrets), consistent severity levels, correlation IDs propagated across boundaries, and explicit entry-point tags wherever multiple callers share one log sink.
- D15.8 **Launch & rollback readiness** *(source: `addy/shipping-and-launch`)*. Before shipping a major or risky release, the pre-launch check MUST confirm: (a) a documented, executable rollback procedure; (b) native lockfile dependency audit free of unaddressed critical/high reachable vulnerabilities; (c) production runtime configuration, environment variables, and health checks verified; (d) staged rollout or feature-flag gating enabled where gradual exposure is applicable.

## D16 No-Go List

The No-Go List is divided into two classes with different exception procedures.

**Hard red lines.** An exception requires the Class A procedure of D0: a separate request and explicit Boss approval.

- D16.1 Upgrading a free-tier service to a paid tier, or linking a billing account to any account or cloud project — including the cloud project that hosts free-tier Cloud Device Testing (linking billing changes its plan and can activate trial credit the operator intends to avoid).
- D16.2 Signing and release material leaving the Build Machine in plaintext: no export, no commit to a repository, no inclusion in routine backups. The sole exception is the encrypted disaster-recovery archive of [P3.5](05-platform-access-and-credentials.md#p3-storage-domains), whose passphrase is held by the Boss alone.
- D16.3 Exceeding a surge-track cost cap (see [07](07-dual-track-workflow.md)).

**Engineering preferences.** The Manager MAY break one of these once, stating the reason in the report. The exception is single-use, MUST NOT be written into standing configuration, and stops immediately if it does not work.

- D16.4 Coding runs through the Executor's default agent form only; bespoke agent configurations are not built for routine work. (The fresh-context spec review of D3.1 MAY use a reviewer agent; that is not an exception to this clause, which governs coding.)
- D16.5 No swarm-style parallel agents writing code in routine work.
- D16.6 No reinstatement of retired device-testing routes. (The rendering red line is D8.2, a hard rule, and is deliberately not listed among these breakable preferences.)

---

## Stack-Independent Statements of the Profile Clauses

The clauses below state only what holds for every stack. All implementation detail — tooling, configuration, operating procedure — lives in the stack profile (Android: [03 · Android Profile](03-android-profile.md), clauses AND1–AND5). Replacing the stack replaces the profile; these statements remain.

## D8 Rendering

- D8.1 Previews are produced by tooling that renders the actual shipping components off-screen, never by replica or mockup; the profile defines the tooling and baseline procedure (Android: [AND1](03-android-profile.md#and1-render-acceptance)).
- D8.2 **Red line.** UI changes MUST pass render review before packaging, and previews MUST be rendered from real code. Hand-drawn mockups and imagined screenshots are not previews and MUST NOT be presented as previews.
- D8.3 Previews MUST show the complete real screen structure — including persistent elements — in the true initial state, with toggleable visual effects in the state the device runs by default (profile detail: AND1.3).
- D8.4 **Graded confirmation.** Micro changes: the Manager self-checks the render and packages directly. Medium: Manager review, then Boss confirmation. Large or new screens: full-structure renders, Boss approval before packaging.
- D8.5 For UI batches, the render images are fed to the Executor for one self-review round; the Manager re-checks only what the Executor did not fix. Boundary: design previews presented for Boss sign-off are produced by the Manager; self-verification renders during the build process are performed by the Executor (see [A3.3](01-team-architecture.md#a3-manager)).
- D8.6 Division of judgment: off-screen rendering judges layout and theme; the real device judges motion and native behavior. Passing render review does not exempt a change from device acceptance.
- D8.7 **Symmetric-state acceptance.** Acceptance of an animation or a stateful UI element MUST cover both directions of every state transition — enter and exit, expand and collapse, show and hide — with frame or pixel evidence captured for each direction. One-direction verification is a failed acceptance, however clean the verified direction looks: the two directions typically share one animation spec, and a tail or residue in the unverified direction stays invisible until the real device.

## D10 Build-Machine Builds

- D10.1 Persistent build caches and fixed parallel-execution settings are mandatory on the Build Machine: cache directories MUST reside on its persistent volume (exempt from routine cleanup), and parallelism MUST be fixed in the build configuration rather than passed ad hoc per invocation. Stack-specific cache layout, tuning values, and configuration files live in the stack profile (Android: [AND2](03-android-profile.md#and2-build-cache-configuration); measured values tracked in Appendix A).
- D10.2 Hosted Build Machines sleep when idle; while the pipeline runs, the machine MUST be kept awake by periodic activity.
- D10.3 **Serialization.** Heavy Jobs queue first-in-first-out under the [Mutual-Exclusion Lock](00-glossary.md#infrastructure-and-rules) (see [scripts/heavy-lock.sh](../scripts/heavy-lock.sh)): rendering, builds, and heavy Executor work share one queue.
- D10.4 **Checkpoints.** Long jobs MUST carry per-batch checkpoints; a job cut off by host cooling resumes from the last checkpoint, not from zero.
- D10.5 Between batches of one job, build daemons and the Session MUST be kept alive; a cold restart requires a stated reason in the batch report. At the end of a job, daemons MUST be stopped and temporary files removed. Dependency caches are exempt from cleanup.

## D12 Cloud Device Testing

- D12.1 **Mandatory in exactly two cases:** (a) one full round before a major release; (b) changes touching the native layer, permissions, or vendor-ROM behavior.
- D12.2 **Substitution for everything else.** Medium changes to pure business logic or UI are covered by local unit tests, render review (D8), and Boss real-device acceptance instead. Low-risk patches run on virtual devices only, or skip device testing.
- D12.3 **Standard configuration.** One fixed device configuration for all rounds, so results stay comparable across releases. Of the free tier's daily physical-device runs (allowance recorded in [08 Dependencies](08-dependencies.md)), at least 2 MUST be held in reserve for retests; consuming the daily allocation for debugging is prohibited (profile detail: [AND4](03-android-profile.md#and4-pre-release-smoke-round)).
- D12.4 Directed test scripts for key screens SHOULD accompany the platform's automatic crawl test. The run ID, the verdict, and failure screenshot locations MUST be recorded in the delivery report, together with the evidence class: device type (physical cloud device / virtual device) and input source (synthetic / real). A virtual-device fallback after the physical allowance runs out MUST be reported as such, never as a physical-device pass (see [L13](06-field-lessons.md#l13-cloud-pass-is-not-device-pass)).
- D12.5 **Shutdown and replacement.** The reference service has an announced shutdown date, recorded with its replacement-evaluation deadline in [08 Dependencies](08-dependencies.md). A replacement MUST be evaluated before that deadline. Candidate replacement tooling is recorded on the pending-test list (Appendix A) and MUST NOT be enabled meanwhile; enabling a candidate MUST NOT link billing to the free-tier cloud project (D16.1).

---

## Appendix A: Pending Field Tests

Items below are recorded here, outside the normative text, per the slimming decision of 2026-12-03. An item leaves this list only by being verified (and, where relevant, enabled) or by being struck.

- Session-compaction quality on the current Executor version (D2): the command itself is available and verified (2026-12-21); post-compaction quality is still unmeasured.
- The quality floor of Tier-Low on deletion-class work (D1).
- CI rendering feasibility — the prerequisite for a CI-split clause; the clause stays disabled until the test passes (see the GitHub row in [08 Dependencies](08-dependencies.md)).
- The effect of Always-on Rules size on compliance and quota spend (D7): a current size baseline is recorded locally (2026-12-21); the A/B measurement is still pending.
- Quota cost and quality floor of the Lite package tier (D3): headless availability of the fresh-context reviewer route is verified in routine use (2026-12-21); the Lite-tier numbers are still pending.
- Candidate Cloud Device Testing replacements for the D12.5 shutdown, to be evaluated before mid-2027.
- Measured Gradle tuning values for parallel execution on the Build Machine (D10.1); the mandate is in force, the numbers are backfilled after the next measured build.

## Cross-References

- [00 · Glossary](00-glossary.md)
- [01 · Team Architecture](01-team-architecture.md)
- [03 · Android Profile](03-android-profile.md) (implementation layer for this spec)
- [06 · Field Lessons](06-field-lessons.md)
- [07 · Dual-Track Workflow](07-dual-track-workflow.md) (on-demand surge runbook; seats and cost modes)
