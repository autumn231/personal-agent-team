---
id: worker-node-setup
scope: Generic, provider-neutral onboarding guide for attaching a Worker Node to the Manager Environment
status: proven
---

# Worker Node Setup

## Scope

This guide provides the generic, provider-neutral onboarding procedure for attaching any [Worker Node](00-glossary.md#infrastructure-and-rules) — a free-tier cloud development VM, a container, or a self-owned idle machine — as a spoke to the [Manager Environment](00-glossary.md#infrastructure-and-rules) hub. It covers node requirements, Executor CLI installation and sign-in, skill-set activation, dispatch channel wiring, official quota pulling, and verification receipts. Machine names, providers, prices, accounts, network addresses, internal codenames, and concrete secret paths are intentionally excluded. Terms follow the [Glossary](00-glossary.md).

---

## 1. Node Requirements

1. **Declare capability tags before placing work.** Assign explicit capability tags (`executor`, `build`, `signing`, `video-render`, `3d-render`, `compute-relay`) matching what the node will host; a deployment MAY consolidate capabilities onto one node or split them across several ([A9](01-team-architecture.md#a9-environment-topology), [A9.5](01-team-architecture.md#a9-environment-topology)).
2. **Persistent storage and cache separation.** Provision a persistent home/workspace directory for repositories and toolchains. Place persistent build and dependency caches on a dedicated data volume separate from the system disk, and cap build-daemon memory and parallel workers to the host's capacity ([A9.3](01-team-architecture.md#a9-environment-topology), [D10.1](02-workflow-spec.md#d10-build-machine-builds)).
3. **Star-topology and credential-domain isolation.**
   - A Worker Node connects **only** to the Manager Environment hub; Worker Nodes MUST NOT connect directly to each other or hold peer SSH keys or tunnels ([A9.7](01-team-architecture.md#a9-environment-topology)).
   - Hold only credentials belonging to the storage domain assigned to the node ([P3](05-platform-access-and-credentials.md#p3-storage-domains)). Signing keys and release keystores reside in the Build-Machine-Only domain on a single designated node only and MUST NEVER leave in plaintext ([P3.2](05-platform-access-and-credentials.md#p3-storage-domains), [D16.2](02-workflow-spec.md#d16-no-go-list)).
   - Render capabilities (`video-render`, `3d-render`) MUST execute with zero access to the signing domain — either on a dedicated zero-credential node or inside an isolated logical boundary (container or unprivileged workspace) on a shared node — and keep raw media only as ephemeral per-job copies ([A9.8](01-team-architecture.md#a9-environment-topology)).
4. **Heavy-job serialization and keep-alive.** Install the blocking [Mutual-Exclusion Lock](../scripts/heavy-lock.sh) to serialize Heavy Jobs FIFO on the node; wrap leaf-level commands only and never nest locks ([A9.2](01-team-architecture.md#a9-environment-topology), [AND3.2](03-android-profile.md#and3-remote-build-machine-operation), [L7](06-field-lessons.md#l7-nested-lock-deadlock)). For hosted machines that sleep when idle, maintain periodic keep-alive activity during active runs and structure long jobs with per-batch checkpoints ([D10.2](02-workflow-spec.md#d10-build-machine-builds), [D10.4](02-workflow-spec.md#d10-build-machine-builds)).
5. **Baseline runtime tooling.** Ensure a standard POSIX shell, Git, Python 3 (for local corpus or dispatch validation when needed), and the stack profile's required build/test toolchains (e.g., [03 · Android Profile](03-android-profile.md)).
6. **Standing noreply Git identity.** Configure Git `user.email` on the Worker Node (and inside any public repository) to the hosting platform's privacy-preserving noreply address by default so personal email addresses never enter commit author/committer metadata ([P5.5](05-platform-access-and-credentials.md#p5-handling-prohibitions), [L15](06-field-lessons.md#l15-opening-a-private-repository-starts-with-history)).

---

## 2. Executor CLI Installation and Sign-In

1. **Install via the official channel.** On a Worker Node carrying the `executor` capability, install the Executor CLI through its official distribution method. A free, reversible local tool install is Class B; creating an account, authorizing OAuth consent, or minting a credential is a Class A Developer gate ([D0.1](02-workflow-spec.md#d0-meta-rule), [AGENT_BOOTSTRAP.md](../AGENT_BOOTSTRAP.md)).
2. **Authenticate cleanly.** Sign in with the subscription account through the tool's official OAuth flow ([P1](05-platform-access-and-credentials.md#p1-access-inventory), [P2.1](05-platform-access-and-credentials.md#p2-acquisition-rules)). Keep the runtime OAuth token cache strictly inside the node's Build-Machine-Only storage domain; never copy token caches across nodes, commit them to version control, or include them in plaintext routine backups ([P3.2](05-platform-access-and-credentials.md#p3-storage-domains), [P3.4](05-platform-access-and-credentials.md#p3-storage-domains)).
3. **Bind default model tiers.** Configure the default execution tier to `Tier-Mid` ([D1.1](02-workflow-spec.md#d1-model-tiering)), allow documented self-escalation to `Tier-High` ([D1.2](02-workflow-spec.md#d1-model-tiering)), and keep tiers above `Tier-High` and excluded bundled-quota pools disabled unless explicitly instructed by the Developer ([D1.3](02-workflow-spec.md#d1-model-tiering), [D1.5](02-workflow-spec.md#d1-model-tiering), [08 Dependencies](08-dependencies.md#current-product-mapping--executor-model-tiers)).
4. **Close stdin in non-TTY wrappers.** When invoking the Executor CLI through a non-interactive SSH or relay wrapper, close standard input (for example, `</dev/null`) so the CLI does not block indefinitely waiting for stdin EOF before sending its first request ([AND3.6](03-android-profile.md#and3-remote-build-machine-operation), [L9](06-field-lessons.md#l9-silent-hang-before-the-first-request)).
5. **Verify with a real probe task.** Confirm readiness by running one trivial real task that reads and writes inside a scratch workspace — never rely on a version flag or status probe alone ([L1](06-field-lessons.md#l1-status-probes-are-not-evidence)).

---

## 3. Skill-Set Activation and Parking

1. **Separate Manager and Executor inventories.** Manager-side coordination/review skills (task decomposition, verification, reporting discipline, research orchestration) and Executor-side execution skills (domain engineering, builds, rendering) MUST be maintained as strictly separate inventories and MUST NOT be mixed across environments; classify every candidate skill as Manager or Executor before installing it anywhere. The suite-parking mechanism below governs Executor Worker Nodes, while the Manager keeps only its lean coordination set ([D7.8](02-workflow-spec.md#d7-always-on-rules-budget)).
2. **Enforce the Always-on Rules budget.** Load only the system rule tier and the current job's project tier into a Session, keeping total Always-on Rules at or below 2,000 tokens ([D7.1](02-workflow-spec.md#d7-always-on-rules-budget), [D7.7](02-workflow-spec.md#d7-always-on-rules-budget)). Keep detailed procedures in On-Demand skills rather than resident rules.
3. **Keep canonical suites in a dedicated parking store.** Organize Executor skills into named domain suites by job type (e.g., web, UI/motion, mobile app, video, 3D, infrastructure, ML, academic/research) and store their canonical copies inside a dedicated parking store accompanied by a manifest listing each suite, its member skills, and its reactivation triggers ([D7.5](02-workflow-spec.md#d7-always-on-rules-budget), [D7.8](02-workflow-spec.md#d7-always-on-rules-budget)). The Executor's active skill directory holds activated copies only and may be cleared cleanly when switching domains.
4. **Scan parking and activate composable suites before dispatch.** Before dispatching any Task Package, the Manager MUST scan the parking manifest for skills relevant to the task and activate only the required suite(s) on the target Worker Node — never load the full inventory. Complementary suites MAY be stacked together for cross-domain work (for example, web plus motion, or ML plus research) and deactivated when moving to an unrelated job ([D7.8](02-workflow-spec.md#d7-always-on-rules-budget)).
5. **Announce installs beforehand and verify on disk.** Announce every skill installation to the Developer beforehand — naming which skill(s), their role/suite classification, and the target node ([D7.8](02-workflow-spec.md#d7-always-on-rules-budget)) — and confirm the active skill directory on disk after activation or installation rather than trusting manifest entries alone ([L11](06-field-lessons.md#l11-ledgers-need-physical-receipts)).

---

## 4. Dispatch Channel and Star-Topology Wiring

1. **Expose three wrapper primitives.** Connect the Manager Environment to each Worker Node over SSH or the hosting platform's native access channel through thin wrapper scripts exposing exactly three actions: **execute**, **upload**, and **download** ([A9.1](01-team-architecture.md#a9-environment-topology)). Keep the Manager-side access key or platform credential strictly at the Manager's point of use ([P1](05-platform-access-and-credentials.md#p1-access-inventory)).
2. **Validate every Task Package before dispatch.** Every assignment crossing the channel is a [Task Package](../templates/task-package.md) carrying an explicit `model_tier` line, ownership boundary, isolation mode (shared workspace or isolated checkout/worktree/branch), and No-Go Zones ([D3.2](02-workflow-spec.md#d3-task-package-contract), [D3.11](02-workflow-spec.md#d3-task-package-contract), [D3.13](02-workflow-spec.md#d3-task-package-contract)). Validate it with `python3 scripts/validate-dispatch.py <package.md>` before sending, and never drop the `model_tier` line when relaying.
3. **Record launch commands and wait safely.** Log the exact Executor launch command (including tier parameters) in the batch report or log so the active tier remains auditable after the fact ([D3.11](02-workflow-spec.md#d3-task-package-contract)). For background or long-running jobs, wait on the specific PID exiting together with a completion marker in the job log — never use pattern-matching process waits such as `pgrep -f` ([L12](06-field-lessons.md#l12-waiting-on-background-processes)) — and verify actual execution records rather than dispatch acknowledgement alone ([L4](06-field-lessons.md#l4-acceptance-is-not-execution)). A Manager Environment (control-plane) restart, session disconnect, or wrapper timeout does not terminate an already-running process on the Worker Node: after reconnecting, settle job status strictly from the target node's PID and log completion marker, never treating control-plane disconnect as job failure or launching a blind re-run ([L12](06-field-lessons.md#l12-waiting-on-background-processes)).
4. **Relay all cross-node artifacts through the hub.** If multiple Worker Nodes exist (for example, build and render capabilities split across nodes), every file transfer passes through the Manager Environment; never create peer-to-peer links between Worker Nodes ([A9.7](01-team-architecture.md#a9-environment-topology), [A9.8](01-team-architecture.md#a9-environment-topology)).

---

## 5. Official Quota Pulling

1. **Read official sources only.** Pull subscription usage, refresh windows, and any metered-seat balances solely from the provider's official CLI command, API, or billing page — never estimate or reconstruct quota from a local ledger ([D4.5](02-workflow-spec.md#d4-quota-discipline), [A6.2](01-team-architecture.md#a6-collaborator-onboarding-rules), [L2](06-field-lessons.md#l2-failed-session-billing)).
2. **Wire the snapshot hook and paired view sync.** Bind the node's official usage command to [scripts/usage-snapshot-hook.sh](../scripts/usage-snapshot-hook.sh) (via `USAGE_CMD`) so reading official usage, appending one timestamped snapshot, and syncing it to the shared usage view run as a single paired action on **every** official pull — not only at batch wrap-up ([D4.1](02-workflow-spec.md#d4-quota-discipline), [D3.11](02-workflow-spec.md#d3-task-package-contract)). Before publishing, validate snapshot freshness (e.g., age ≤ 10 minutes) and verify all required reading fields are present; fail non-zero and refresh if stale or incomplete.
3. **Evaluate thresholds at the three checkpoints.** Pull usage before starting work, at every Session switch, and at job wrap-up (plus per batch under [D4.3](02-workflow-spec.md#d4-quota-discipline) exceptions), syncing every read per D4.1 and applying the [D4.4](02-workflow-spec.md#d4-quota-discipline) Quota Circuit Breakers immediately at read time. If an official reading fails, report the read failure explicitly without fabricating figures.

---

## 6. Verification and Result Receipt

1. **Return a validated Result Envelope.** Upon finishing a batch (unless waived under `FAST-LANE`, [D3.2](02-workflow-spec.md#d3-task-package-contract)), the Executor returns a [Result Envelope](../templates/result-envelope.md) validated by [scripts/validate-dispatch.py](../scripts/validate-dispatch.py) — containing job and batch identifiers, root-cause tag, status (`complete`, `partial`, or `blocked`), commit SHAs, modified files, verification commands with outcomes, artifact paths, and any Objections or remaining issues ([D3.9](02-workflow-spec.md#d3-task-package-contract), [D3.11](02-workflow-spec.md#d3-task-package-contract)).
2. **Run independent Manager verification.** The Manager MUST NOT accept the Executor's self-report alone. Over the dispatch channel, the Manager inspects the diff (including the [D6.10](02-workflow-spec.md#d6-tiered-verification) anti-downgrade check), re-runs verification directly, and writes a [Verification Record](../templates/verification-record.md) citing verbatim commands, exit codes, timestamps, test counts, diff SHA, and log paths ([A3.2](01-team-architecture.md#a3-manager), [D6.7](02-workflow-spec.md#d6-tiered-verification)). Any device or render pass states its evidence class explicitly ([D12.4](02-workflow-spec.md#d12-cloud-device-testing), [L13](06-field-lessons.md#l13-cloud-pass-is-not-device-pass)).
3. **Close cleanly and hand off.** At job close, stop build daemons and remove temporary or ephemeral files while retaining persistent dependency caches ([A9.4](01-team-architecture.md#a9-environment-topology), [D10.5](02-workflow-spec.md#d10-build-machine-builds)); publish the closing usage snapshot ([D4.1](02-workflow-spec.md#d4-quota-discipline)); write a validated [Session Handoff](../templates/session-handoff.md) when rotating Sessions ([D2.3](02-workflow-spec.md#d2-one-session-per-job)); and deliver release packages to the Developer for real-device final acceptance ([A9.6](01-team-architecture.md#a9-environment-topology), [D15.4](02-workflow-spec.md#d15-delivery)).

---

## Onboarding Verification Checklist

Before marking a newly attached Worker Node `proven` (see [AGENT_BOOTSTRAP.md](../AGENT_BOOTSTRAP.md)), confirm every item with real execution evidence:

- [ ] Capability tags declared; star-topology isolation, credential-domain boundaries, and standing noreply Git `user.email` confirmed (no peer links; signing domain isolated)
- [ ] Persistent cache volume mounted and daemon caps configured; [scripts/heavy-lock.sh](../scripts/heavy-lock.sh) probe acquisition succeeded
- [ ] Executor CLI authenticated via official sign-in and answered a trivial real probe task over the non-TTY dispatch wrapper with stdin closed (`</dev/null`)
- [ ] Always-on Rules within 2,000 tokens; job-type skill set activated and verified on disk; Manager/Executor inventories kept separate
- [ ] Official usage command wired to [scripts/usage-snapshot-hook.sh](../scripts/usage-snapshot-hook.sh) and produced one real snapshot
- [ ] One end-to-end sample cycle completed: validated Task Package dispatched, validated Result Envelope returned, independent Verification Record written, and temporary files cleaned

---

## Cross-References

- [01 · Team Architecture](01-team-architecture.md#a9-environment-topology)
- [02 · Development Workflow Spec](02-workflow-spec.md)
- [05 · Platform Access and Credentials](05-platform-access-and-credentials.md)
- [06 · Field Lessons](06-field-lessons.md)
- [08 · Dependencies](08-dependencies.md)
- [90 · Quickstart](90-quickstart.md)
- [AGENT_BOOTSTRAP.md](../AGENT_BOOTSTRAP.md)
