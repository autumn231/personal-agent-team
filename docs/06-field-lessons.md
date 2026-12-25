---
id: field-lessons
scope: Field-verified failure patterns, each stated as phenomenon, determination method, and rule
status: proven
---

# Field Lessons

## Scope

Each lesson follows a fixed format: **Phenomenon** (with the recognizable features of the failure), **Determination** (the method that settles the question), **Rule** (the standing requirement that follows). Lessons state public product behavior and environment-independent failure patterns. Terms follow the [Glossary](00-glossary.md).

## L1 Status Probes Are Not Evidence

- **Phenomenon.** Permission and status probe APIs can return empty or negative results for resources that are in fact granted. Recognizable case: a cloud IAM permission-test call returns an empty granted-permission set for `storage.objects.*` while operations using those exact permissions succeed.
- **Determination.** Readiness is determined by one real operation against the resource (a real test run, a real list, a real write), never by the probe result.
- **Rule.** Probes MAY be used for diagnostics. A probe result MUST NOT be reported as readiness or as absence of permission.
- **Codified in:** —

## L2 Failed-Session Billing

- **Phenomenon.** On notebook-style compute platforms, a failed session is billed for its full elapsed duration, identical to a successful session; queue time is not billed. A failed long run therefore consumes the same weekly quota as a successful one.
- **Determination.** The platform's official usage page after the run is the only reliable account; pre-run estimates do not predict the charge of a failed run.
- **Rule.** See [D4.5](02-workflow-spec.md#d4-quota-discipline) (and [C3.2](04-capabilities-and-extensions.md#c3-orchestration-of-remote-compute-jobs) for pre-run budgeting and checkpoints).
- **Codified in:** D4.5

## L3 Delete and Query Errors Are Not Evidence

- **Phenomenon.** Two distinct forms. (a) A delete or query call returns an error (a system error code, a timeout) while the operation completes asynchronously in the background; the object is gone minutes later. (b) An operation has no API endpoint at all: the call returns HTTP 404 (observed for kernel deletion on a notebook compute platform, as of writing), and the operation exists only in the web UI.
- **Determination.** After any contested operation, re-fetch the complete list of objects from the official API and compare membership. The list is the verdict; the individual call's return code is not.
- **Rule.** Operation success or failure MUST be reported from a post-operation full-list check. A single call's error MUST NOT be reported as failure, and its success MUST NOT be reported as completion, without the list check.
- **Codified in:** —

## L4 Acceptance Is Not Execution

- **Phenomenon.** A dispatched background task reports an accepted or queued state while never starting execution (blocked at a sign-in page, an unmet precondition, a silent rejection). Recognizable feature: backend records for the task (device reservation records, run snapshots, output artifacts) show zero activity while the dispatch layer reports normal status.
- **Determination.** Progress is determined from backend execution records, not from the dispatch acknowledgement.
- **Rule.** See [C3.4](04-capabilities-and-extensions.md#c3-orchestration-of-remote-compute-jobs).
- **Codified in:** C3.4

## L5 Verify Every Stream of a Media Deliverable

- **Phenomenon.** A media container's format-level duration reflects the primary stream (video). A truncated secondary stream (audio) is masked: the format duration reads as full length while the audio stream ends early. Observed case: the format duration read as full length while the audio stream ended far earlier than the video stream.
- **Determination.** Probe every stream individually (e.g., `ffprobe` per-stream `duration` fields) and compare each against the expected duration.
- **Rule.** See [C4.3](04-capabilities-and-extensions.md#c43-code-driven-video-pipeline).
- **Codified in:** C4.3

## L6 Long Random String Transcription

- **Phenomenon.** Long random strings (authorization codes, signed URLs) are corrupted by manual transcription with high probability: single-character substitution or mid-string character loss, with no visual signal at reading distance.
- **Determination.** Before use, verify the total character length against the expected length and decode the string (e.g., base64url) to confirm the decoded byte length and structure match the documented format.
- **Rule.** See [P5.3](05-platform-access-and-credentials.md#p5-handling-prohibitions).
- **Codified in:** P5.3

## L7 Nested Lock Deadlock

- **Phenomenon.** A Mutual-Exclusion Lock implemented with `flock` on a dedicated file descriptor is per-descriptor: a child process that opens a new descriptor on the same lock file blocks against the lock its own parent chain holds. Recognizable feature: the inner invocation waits at lock acquisition indefinitely, produces no error output, and consumes no CPU.
- **Determination.** If a locked command hangs at startup with zero CPU usage, inspect the process tree for an ancestor already running under the same lock before investigating the command itself.
- **Rule.** See [AND3.2](03-android-profile.md#and3-remote-build-machine-operation) (skeleton: [scripts/heavy-lock.sh](../scripts/heavy-lock.sh)).
- **Codified in:** AND3.2

## L8 Preview Provenance

- **Phenomenon.** A hand-drawn mockup presented as a UI preview is visually indistinguishable from a real render at review distance. Approval and rejection decisions are then made against an artifact that shares no code with the product, and discrepancies (misalignment, layering errors) surface only after packaging, where rework is most expensive.
- **Determination.** A preview is valid only if its provenance is a screenshot test executing the actual component code. Provenance is established by the generating test, not by the image.
- **Rule.** See [D8.2](02-workflow-spec.md#d8-rendering) and [AND1](03-android-profile.md#and1-render-acceptance).
- **Codified in:** D8.2

## L9 Silent Hang Before the First Request

- **Phenomenon.** Agent CLIs launched through a non-TTY wrapper (e.g., an SSH wrapper) can read standard input until EOF before doing anything else. When the wrapper holds stdin open indefinitely, the process blocks before issuing its first request: zero output, zero network traffic, zero CPU — indistinguishable from a remote gateway hang. Observed case: the hang was first attributed to the provider's gateway and escalated as a compatibility report, before packet capture showed the client had never sent a single packet.
- **Determination.** When a launched process hangs with zero output, inspect at the network layer (packet capture or the connection table). If no packet ever left the machine, the request was never sent and the fault lies in the launch conditions, not in the link or the provider.
- **Rule.** See [AND3.6](03-android-profile.md#and3-remote-build-machine-operation).
- **Codified in:** AND3.6

## L10 Inventory Before Work

- **Phenomenon.** A job starts from a blank slate — a browser opened, a login re-done, a flow re-derived — while a connected API, a saved session, or a flow proven earlier the same week already covers it. Recognizable feature: the first step of the job re-asks a question the environment already answered.
- **Determination.** Before starting, inventory three things: connected connectors/APIs, saved logins and sessions, and recently proven flows. A connector documented as "untested" is tested, not assumed unusable.
- **Rule.** Work MUST NOT default to the browser, or be handed back to the Developer, before that inventory is checked. A proven flow is reused as-is; re-deriving it is rework.
- **Codified in:** D0.1

## L11 Ledgers Need Physical Receipts

- **Phenomenon.** A ledger entry — uploaded, completed, counted, hashed — is written from the expectation that the work finished, and later decisions cite the entry as fact while the artifact was never there, or drifted (a manifest still reporting N items after item N+1 was installed).
- **Determination.** Every ledger entry is settled by a post-hoc list or direct inspection of the artifact itself. Before citing an old entry, re-verify the artifact; on mismatch the artifact wins and the entry is corrected on the spot.
- **Rule.** No ledger entry without a physical receipt. Reports MUST NOT copy "next steps" or status wording from stale plan text without checking current state first.
- **Codified in:** —

## L12 Waiting on Background Processes

- **Phenomenon.** Two related traps: (a) a wait loop keyed on `pgrep -f <pattern>` matches the waiting shell's own command line, or an unrelated process carrying the pattern in its arguments, so the wait ends instantly or never — while the real job's state goes unchecked; (b) a Manager Environment (control-plane) restart, session drop, or wrapper `exec` timeout severs the waiting connection while the build or background job continues running normally on the Worker Node, causing a false failure report or a blind duplicate re-run.
- **Determination.** Completion is determined by two conditions together on the target Worker Node: the specific PID has exited, and the job's log carries its completion marker. Mid-wait or after any control-plane disconnect/restart, inspect the target Worker Node's actual PID and job log directly rather than trusting the interrupted control-plane exit status.
- **Rule.** Pattern-matching process waits are prohibited as a completion condition, and a control-plane disconnect or restart MUST NOT be treated as job failure or trigger a blind re-run. PID disappearance plus the Worker Node's log completion marker is the only accepted status pair.
- **Codified in:** docs/09-worker-node-setup.md

## L13 Cloud Pass Is Not Device Pass

- **Phenomenon.** A release passes every cloud-device run, then fails on the Developer's real phone: dark-mode screenshots of real chat history read badly through OCR that scored clean on synthetic samples, and on a heavy day the free physical-device allowance runs out and the round silently falls back to virtual devices while the report still says "cloud device testing passed".
- **Determination.** Off-screen rendering, virtual devices, physical cloud devices, and synthetic inputs are necessary conditions, never sufficient ones. Visual, OCR, system-share/interaction, dark-mode, and vendor-ROM behavior are settled only by the Developer's real device with real input (see D8.6). Every verification report names its evidence class explicitly: device type (physical cloud device / virtual device / Developer's device) and input source (synthetic / real).
- **Rule.** A cloud or virtual pass MUST NOT be reported as device acceptance, and a virtual-device fallback MUST NOT be worded as a physical-device pass. Limits of the evidence used are stated in the same report that claims the pass.
- **Codified in:** D12.4, AND4.6

## L14 Acceptance Includes the Lifecycle

- **Phenomenon.** A feature ships verified on the write path only: imported records cannot be deleted except by wiping everything, and the in-app update package stays in cache after installing. Storage grows without bound and the Developer finds the gap in acceptance, not the test suite.
- **Determination.** Acceptance covers storage growth and cleanup, in two classes: user-persisted data (imports, history, offline packs) needs a deletion entry at a sane granularity (single item / per group), never uninstall-or-wipe as the only path; runtime artifacts (downloads, extracted temp files, update packages, render intermediates) need a deterministic auto-cleanup trigger (delete on install/verify-complete, plus a startup sweep) and a size or count cap. Deliberately immutable audit logs are the exception, accepted by cap and rotation instead of a delete button.
- **Rule.** A feature without its deletion or cleanup path is unfinished, however green its functional tests are.
- **Codified in:** templates/release-checklist.md

## L15 Opening a Private Repository Starts with History

- **Phenomenon.** A private repository is flipped public with its history intact — or commits accumulate under a personal Git email address — so old commits, tags, commit author/committer metadata, and orphan blobs carry credentials, real screenshots, private repository names, and personal email addresses that the current tree no longer shows.
- **Determination.** Publication is a history operation, not a visibility toggle: rebuild a clean history when needed, audit every object (`git rev-list --all --objects`) for secrets and personal material, and audit all commit author/committer metadata (`git log --all --format="%ae %ce"`) for non-noreply personal addresses. If any personal email or leaked artifact is found, scrub it with a history-rewriting tool; after pushing, re-scan the public remote a second time. Both scans at zero hits close the job. Signing keys never leave the Build Machine — never committed, never attached to a release (D16.2, P3.2); signed binaries and large assets such as model weights ship as release attachments, not in the repository.
- **Rule.** Configure Git `user.email` to the hosting platform's noreply address as standing hygiene on every Worker Node and public repository. No repository goes public on an unaudited history, and no real user material (screenshots, chat records) or personal email metadata enters a public repository at any point.
- **Codified in:** P5.5

## L16 Verify Repositories and Declare Research Scope

- **Phenomenon.** Two recurring research-reporting failures: (a) an open-source repository is cited or recommended with detailed feature claims from memory while the repository does not exist, has been renamed/archived, or lacks those features; (b) a "landscape" or comparative survey omits categories the team actually uses in production or presents a partial sample as exhaustive coverage.
- **Determination.** For any cited open-source project, directly open the live repository page and inspect its README and Releases before summarizing capabilities; if unreachable or unfound, report it as unverified first without detailing features. For any survey, inventory currently used production categories first and state explicitly which categories were surveyed and which remain out of scope.
- **Rule.** Confirm an open-source repository really exists before reporting its features, and cover currently used categories first while declaring coverage bounds whenever a survey is incomplete.
- **Codified in:** A6.4

## Cross-References

- [02 · Development Workflow Spec](02-workflow-spec.md)
- [05 · Platform Access and Credentials](05-platform-access-and-credentials.md)

