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
- **Rule.** Before a long run: budget the full session duration at worst case, run a small trial first, and set checkpoints so a failure does not forfeit the entire session (see [C3.2](04-capabilities-and-extensions.md#c3-orchestration-of-remote-compute-jobs)).
- **Codified in:** D4.5

## L3 Delete and Query Errors Are Not Evidence

- **Phenomenon.** Two distinct forms. (a) A delete or query call returns an error (a system error code, a timeout) while the operation completes asynchronously in the background; the object is gone minutes later. (b) An operation has no API endpoint at all: the call returns HTTP 404 (observed for kernel deletion on a notebook compute platform, as of writing), and the operation exists only in the web UI.
- **Determination.** After any contested operation, re-fetch the complete list of objects from the official API and compare membership. The list is the verdict; the individual call's return code is not.
- **Rule.** Operation success or failure MUST be reported from a post-operation full-list check. A single call's error MUST NOT be reported as failure, and its success MUST NOT be reported as completion, without the list check.
- **Codified in:** —

## L4 Acceptance Is Not Execution

- **Phenomenon.** A dispatched background task reports an accepted or queued state while never starting execution (blocked at a sign-in page, an unmet precondition, a silent rejection). Recognizable feature: backend records for the task (device reservation records, run snapshots, output artifacts) show zero activity while the dispatch layer reports normal status.
- **Determination.** Progress is determined from backend execution records, not from the dispatch acknowledgement.
- **Rule.** Before reporting that a task is running, the Manager MUST verify at least one backend execution record. "Accepted" MUST NOT be reported as "running".
- **Codified in:** C3.4

## L5 Verify Every Stream of a Media Deliverable

- **Phenomenon.** A media container's format-level duration reflects the primary stream (video). A truncated secondary stream (audio) is masked: the format duration reads as full length while the audio stream ends early. Observed case: the format duration read as full length while the audio stream ended far earlier than the video stream.
- **Determination.** Probe every stream individually (e.g., `ffprobe` per-stream `duration` fields) and compare each against the expected duration.
- **Rule.** A media deliverable MUST NOT be delivered until every stream's duration has been checked. A format-level duration check alone is non-conforming.
- **Codified in:** C4.3

## L6 Long Random String Transcription

- **Phenomenon.** Long random strings (authorization codes, signed URLs) are corrupted by manual transcription with high probability: single-character substitution or mid-string character loss, with no visual signal at reading distance.
- **Determination.** Before use, verify the total character length against the expected length and decode the string (e.g., base64url) to confirm the decoded byte length and structure match the documented format.
- **Rule.** Long random strings MUST be transferred through a file or byte channel. Manual transcription is a fallback only, and a transcribed string MUST pass the length-and-structure check before use or distribution (see [P5.3](05-platform-access-and-credentials.md#p5-handling-prohibitions)).
- **Codified in:** P5.3

## L7 Nested Lock Deadlock

- **Phenomenon.** A Mutual-Exclusion Lock implemented with `flock` on a dedicated file descriptor is per-descriptor: a child process that opens a new descriptor on the same lock file blocks against the lock its own parent chain holds. Recognizable feature: the inner invocation waits at lock acquisition indefinitely, produces no error output, and consumes no CPU.
- **Determination.** If a locked command hangs at startup with zero CPU usage, inspect the process tree for an ancestor already running under the same lock before investigating the command itself.
- **Rule.** The lock wraps the leaf-level heavy command only; nested invocation is prohibited (see [AND3.2](03-android-profile.md#and3-remote-build-machine-operation) and [scripts/heavy-lock.sh](../scripts/heavy-lock.sh)).
- **Codified in:** AND3.2

## L8 Preview Provenance

- **Phenomenon.** A hand-drawn mockup presented as a UI preview is visually indistinguishable from a real render at review distance. Approval and rejection decisions are then made against an artifact that shares no code with the product, and discrepancies (misalignment, layering errors) surface only after packaging, where rework is most expensive.
- **Determination.** A preview is valid only if its provenance is a screenshot test executing the actual component code. Provenance is established by the generating test, not by the image.
- **Rule.** Previews MUST be produced by real-code rendering (see [D8.2](02-workflow-spec.md#d8-rendering) and [AND1](03-android-profile.md#and1-render-acceptance)). Hand-drawn images MUST NOT enter the review path.
- **Codified in:** D8.2

## L9 Silent Hang Before the First Request

- **Phenomenon.** Agent CLIs launched through a non-TTY wrapper (e.g., an SSH wrapper) can read standard input until EOF before doing anything else. When the wrapper holds stdin open indefinitely, the process blocks before issuing its first request: zero output, zero network traffic, zero CPU — indistinguishable from a remote gateway hang. Observed case: the hang was first attributed to the provider's gateway and escalated as a compatibility report, before packet capture showed the client had never sent a single packet.
- **Determination.** When a launched process hangs with zero output, inspect at the network layer (packet capture or the connection table). If no packet ever left the machine, the request was never sent and the fault lies in the launch conditions, not in the link or the provider.
- **Rule.** Agent CLIs launched through a non-TTY wrapper MUST be started with stdin closed (e.g., `</dev/null`). A zero-output hang is investigated at the launch conditions first; the link and the provider are suspected only after local causes are excluded.
- **Codified in:** AND3.6

## Cross-References

- [02 · Development Workflow Spec](02-workflow-spec.md)
- [05 · Platform Access and Credentials](05-platform-access-and-credentials.md)

