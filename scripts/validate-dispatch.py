#!/usr/bin/env python3
"""Validate a Task Package, Session Handoff, or Result Envelope file.

Zero-dependency (Python standard library only). The templates carry
their machine-checkable fields as YAML front matter; this script checks
a completed instance:

- required fields are present, non-empty, and actually filled in
  (an unfilled `<placeholder>` counts as missing);
- `tier` of a Task Package is `lite` or `full`, and `model_tier` is
  explicitly declared (default `Tier-Mid`, D3.11);
- `status` of a Result Envelope is `complete`, `partial`, or `blocked`,
  and a `partial` or `blocked` envelope names at least one real
  remaining issue (D3.9);
- `negative_samples` of a Session Handoff is present and non-empty
  (D2.3: the field MUST NOT be omitted);
- a Task Package carries its numbered body sections (all eight sections
  1–8 for the Full tier; sections 1, 4, 5, 7, and 8 for the Lite tier —
  covering Quota Discipline in section 7 and Ownership Boundary and
  Isolation Mode in section 8 per D3.13 and the template's Completion
  Criteria);
- a `rework_summary` field, when present, does not exceed 8 KB (D6.4).

Every failure prints a copy-pasteable fix hint. Exit code 0 when valid,
1 when any check fails. Run with --self-test to verify the validator
against built-in valid and invalid samples.
"""

import os
import re
import sys
import tempfile

REWORK_CAP_BYTES = 8 * 1024

SECTION_RE = re.compile(r"^#{2,4}\s+(\d+)\.\s", re.MULTILINE)
PACKAGE_SECTIONS = {"full": [1, 2, 3, 4, 5, 6, 7, 8], "lite": [1, 4, 5, 7, 8]}

REQUIRED = {
    "task-package": {
        "scalars": ["tier", "model_tier", "job", "batch", "objective",
                    "verification_command", "root_cause_tag"],
        "lists": ["no_go_zones"],
    },
    "session-handoff": {
        "scalars": ["job"],
        "lists": ["completed_batches", "key_decisions", "open_questions",
                  "negative_samples"],
    },
    "result-envelope": {
        "scalars": ["job", "batch", "status", "root_cause_tag"],
        "lists": ["commits", "modified_files", "verification", "artifacts",
                  "remaining_issues"],
    },
}

FIX_HINTS = {
    "tier": "set `tier: lite` or `tier: full` in the front matter",
    "model_tier": "set `model_tier: Tier-Mid` (or another tier with its D1.2/D3.11 approval source) in the front matter",
    "job": "set `job: <job identifier>` in the front matter",
    "batch": "set `batch: <batch identifier>` in the front matter",
    "objective": "set `objective: <one sentence>` in the front matter",
    "verification_command": "set `verification_command: <exact command or reproduction input>`",
    "root_cause_tag": "set `root_cause_tag: <tag>` (D3.6)",
    "no_go_zones": "add at least one entry under `no_go_zones:` (files/behaviors that must not change)",
    "completed_batches": "add at least one entry under `completed_batches:`",
    "key_decisions": "add at least one entry under `key_decisions:`",
    "open_questions": "add at least one entry under `open_questions:` (write `none` as an entry if there are truly none)",
    "negative_samples": "add at least one entry under `negative_samples:` — this field is mandatory (D2.3)",
    "status": "set `status: complete`, `status: partial`, or `status: blocked` in the front matter (D3.9)",
    "commits": "add at least one entry under `commits:` (the batch's commit SHAs)",
    "modified_files": "add at least one entry under `modified_files:`",
    "verification": "add at least one entry under `verification:` (command — result, as executed)",
    "artifacts": "add at least one entry under `artifacts:` (path or link; write `none` if the batch produced none)",
    "remaining_issues": "add at least one entry under `remaining_issues:` (write `none` if there are none)",
    "rework_summary": "trim `rework_summary` to at most 8 KB, root-cause first (D6.4); reference the full log by path",
}


def parse_front_matter(text):
    """Parse the small YAML subset the templates use: top-level scalar
    keys and top-level lists of scalars. Returns a dict or None."""
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---", 4)
    if end == -1:
        return None
    fields = {}
    current_list = None
    for line in text[4:end].splitlines():
        if not line.strip():
            continue
        m = re.match(r"^([A-Za-z_][A-Za-z0-9_]*):\s*(.*)$", line)
        if m:
            key, value = m.group(1), m.group(2).strip()
            if value:
                fields[key] = value
                current_list = None
            else:
                fields[key] = []
                current_list = key
            continue
        m = re.match(r"^\s+-\s+(.*)$", line)
        if m and current_list is not None:
            fields[current_list].append(m.group(1).strip())
            continue
        if line.startswith(" ") and current_list is not None:
            # Continuation of the previous list item or scalar value.
            if isinstance(fields.get(current_list), list) and fields[current_list]:
                fields[current_list][-1] += " " + line.strip()
    return fields


def is_filled(value):
    if value is None:
        return False
    if isinstance(value, list):
        return any(is_filled(v) for v in value)
    v = value.strip()
    return bool(v) and not (v.startswith("<") and v.endswith(">"))


def validate(path, text):
    errors = []
    fields = parse_front_matter(text)
    if fields is None:
        return ["no YAML front matter found — copy the front-matter block "
                "from the template and fill every field"]
    kind = fields.get("type", "")
    if kind not in REQUIRED:
        base = os.path.basename(path)
        kind = {"task-package.md": "task-package",
                "session-handoff.md": "session-handoff",
                "result-envelope.md": "result-envelope"}.get(base, "")
    if kind not in REQUIRED:
        return ["cannot determine document type — set `type: task-package`, "
                "`type: session-handoff`, or `type: result-envelope` in the "
                "front matter"]
    spec = REQUIRED[kind]
    for key in spec["scalars"] + spec["lists"]:
        if not is_filled(fields.get(key)):
            errors.append("missing or unfilled field `%s` — fix: %s"
                          % (key, FIX_HINTS[key]))
    if kind == "task-package" and is_filled(fields.get("tier")):
        if fields["tier"] not in ("lite", "full"):
            errors.append("field `tier` must be `lite` or `full`, got %r — fix: %s"
                          % (fields["tier"], FIX_HINTS["tier"]))
    if kind == "result-envelope" and is_filled(fields.get("status")):
        if fields["status"] not in ("complete", "partial", "blocked"):
            errors.append("field `status` must be `complete`, `partial`, or "
                          "`blocked`, got %r — fix: %s"
                          % (fields["status"], FIX_HINTS["status"]))
        elif fields["status"] in ("partial", "blocked"):
            issues = fields.get("remaining_issues")
            named = [v for v in issues if isinstance(v, str)
                     and v.strip().lower() != "none"] \
                if isinstance(issues, list) else []
            if not named:
                errors.append("`status` is %r but `remaining_issues` names no "
                              "issue — fix: name the blocker or gap under "
                              "`remaining_issues:` (D3.9)" % fields["status"])
    if kind == "session-handoff" and not is_filled(fields.get("negative_samples")):
        if not any("negative_samples" in e for e in errors):
            errors.append("field `negative_samples` is empty — fix: %s"
                          % FIX_HINTS["negative_samples"])
    if kind == "task-package":
        tier = fields.get("tier")
        if tier in PACKAGE_SECTIONS:
            present = {int(n) for n in SECTION_RE.findall(text)}
            missing = [n for n in PACKAGE_SECTIONS[tier] if n not in present]
            if missing:
                errors.append(
                    "body section(s) %s missing — fix: keep the numbered "
                    "section headings of the template (### N. ...) and "
                    "complete the sections the %s tier requires"
                    % (", ".join(str(n) for n in missing), tier))
    summary = fields.get("rework_summary")
    if isinstance(summary, str) and len(summary.encode("utf-8")) > REWORK_CAP_BYTES:
        errors.append("`rework_summary` is %d bytes, over the 8 KB cap — fix: %s"
                      % (len(summary.encode("utf-8")), FIX_HINTS["rework_summary"]))
    return errors


VALID_PACKAGE = """---
type: task-package
tier: lite
model_tier: Tier-Mid
job: demo-job
batch: batch-1
objective: Fix the export crash on empty lists
no_go_zones:
  - src/export/api.py public signatures
verification_command: pytest tests/test_export.py -q
root_cause_tag: empty-input
---

# Task Package

### 1. Goal and Acceptance Criteria

- Batch objective: Fix the export crash on empty lists

### 4. Affected Tests and Verification Level

- Verification command: pytest tests/test_export.py -q

### 5. No-Go Zones

- src/export/api.py public signatures

### 7. Quota Discipline

- Read scope: src/export/ and tests/test_export.py
- Subagent models: Tier-Low

### 8. Ownership Boundary and Isolation Mode

- Files owned: src/export/writer.py, tests/test_export.py
- Isolation mode: isolated copy (branch fix/export-empty)
- Parallel batches: none
"""

VALID_PACKAGE_FULL = """---
type: task-package
tier: full
model_tier: Tier-Mid
job: demo-job
batch: batch-2
objective: Add streaming export mode for large datasets
no_go_zones:
  - src/export/legacy.py
verification_command: pytest tests/test_export.py -q
root_cause_tag: none
---

# Task Package

### 1. Goal and Acceptance Criteria

- Batch objective: Add streaming export mode

### 2. Definition Points

- src/export/stream.py:1

### 3. Reference Points

- src/export/api.py:42

### 4. Affected Tests and Verification Level

- Verification command: pytest tests/test_export.py -q

### 5. No-Go Zones

- src/export/legacy.py

### 6. Commit Requirements

- Standalone commit with feat(export): prefix

### 7. Quota Discipline

- Read scope: src/export/ and tests/
- Subagent models: Tier-Low

### 8. Ownership Boundary and Isolation Mode

- Files owned: src/export/stream.py, tests/test_export.py
- Isolation mode: isolated copy (branch feat/streaming-export)
- Parallel batches: none
"""

INVALID_PACKAGE_MISSING_7_8 = """---
type: task-package
tier: lite
model_tier: Tier-Mid
job: demo-job
batch: batch-1
objective: Fix the export crash on empty lists
no_go_zones:
  - src/export/api.py public signatures
verification_command: pytest tests/test_export.py -q
root_cause_tag: empty-input
---

# Task Package

### 1. Goal and Acceptance Criteria

- Batch objective: Fix the export crash on empty lists

### 4. Affected Tests and Verification Level

- Verification command: pytest tests/test_export.py -q

### 5. No-Go Zones

- src/export/api.py public signatures
"""

INVALID_PACKAGE_NO_SECTIONS = """---
type: task-package
tier: full
model_tier: Tier-Mid
job: demo-job
batch: batch-1
objective: Fix the export crash on empty lists
no_go_zones:
  - src/export/api.py public signatures
verification_command: pytest tests/test_export.py -q
root_cause_tag: empty-input
---

# Task Package
"""

VALID_HANDOFF = """---
type: session-handoff
job: demo-job
completed_batches:
  - batch-1: accepted
key_decisions:
  - Keep the old parser as fallback, for compatibility
open_questions:
  - none
negative_samples:
  - Streaming export OOMs on large lists; evidence in run log 2026-12-01
---

# Session Handoff
"""

INVALID_PACKAGE = """---
type: task-package
tier: medium
job: demo-job
objective: <one sentence>
---

# Task Package
"""

INVALID_HANDOFF = """---
type: session-handoff
job: demo-job
completed_batches:
  - batch-1: accepted
key_decisions:
  - Keep the old parser
open_questions:
  - none
negative_samples:
---

# Session Handoff
"""

VALID_ENVELOPE = """---
type: result-envelope
job: demo-job
batch: batch-1
status: complete
root_cause_tag: empty-input
commits:
  - 0123abc
modified_files:
  - src/export/api.py
verification:
  - pytest tests/test_export.py -q — exit 0: 42 passed
artifacts:
  - build/export-fix.zip
remaining_issues:
  - none
---

# Result Envelope
"""

INVALID_ENVELOPE_BLOCKED = """---
type: result-envelope
job: demo-job
batch: batch-1
status: blocked
root_cause_tag: empty-input
commits:
  - none
modified_files:
  - none
verification:
  - none
artifacts:
  - none
remaining_issues:
  - none
---

# Result Envelope
"""

INVALID_ENVELOPE = """---
type: result-envelope
job: demo-job
batch: batch-1
status: done
root_cause_tag: empty-input
commits:
  - 0123abc
modified_files:
  - src/export/api.py
verification:
  - pytest tests/test_export.py -q — 42 passed
artifacts:
remaining_issues:
  - none
---

# Result Envelope
"""


def self_test():
    cases = [
        ("valid task package (lite, sections 1/4/5/7/8)", VALID_PACKAGE, True),
        ("valid task package (full, sections 1-8)", VALID_PACKAGE_FULL, True),
        ("valid session handoff", VALID_HANDOFF, True),
        ("valid result envelope", VALID_ENVELOPE, True),
        ("invalid task package (bad tier, placeholder, missing fields)",
         INVALID_PACKAGE, False),
        ("invalid task package (lite tier, sections 7/8 missing)",
         INVALID_PACKAGE_MISSING_7_8, False),
        ("invalid task package (full tier, body sections missing)",
         INVALID_PACKAGE_NO_SECTIONS, False),
        ("invalid session handoff (negative_samples empty)",
         INVALID_HANDOFF, False),
        ("invalid result envelope (bad status, artifacts empty)",
         INVALID_ENVELOPE, False),
        ("invalid result envelope (blocked, no issue named)",
         INVALID_ENVELOPE_BLOCKED, False),
    ]
    failed = 0
    with tempfile.TemporaryDirectory() as tmp:
        for name, text, expect_valid in cases:
            path = os.path.join(tmp, "sample.md")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(text)
            errors = validate(path, text)
            ok = (not errors) == expect_valid
            print("self-test %-55s %s" % (name, "PASS" if ok else "FAIL"))
            if not ok:
                failed += 1
                for e in errors:
                    print("    " + e)
    if failed:
        print("self-test: %d case(s) failed" % failed)
        return 1
    print("self-test: all cases pass")
    return 0


def main(argv):
    if "--self-test" in argv:
        return self_test()
    if "--help" in argv or "-h" in argv:
        print(__doc__.strip())
        print("usage: validate-dispatch.py <file.md> [more files...] | --self-test")
        return 0
    unknown = [a for a in argv if a.startswith("--")]
    if unknown:
        print("unknown option(s): %s" % ", ".join(unknown))
        print("usage: validate-dispatch.py <file.md> [more files...] | --self-test")
        return 2
    paths = [a for a in argv if not a.startswith("-")]
    if not paths:
        print(__doc__.strip().splitlines()[0])
        print("usage: validate-dispatch.py <file.md> [more files...] | --self-test")
        return 2
    status = 0
    for path in paths:
        try:
            with open(path, encoding="utf-8") as fh:
                text = fh.read()
        except OSError as exc:
            status = 1
            print("%s: ERROR — cannot read file (%s)"
                  % (path, exc.strerror or exc))
            continue
        errors = validate(path, text)
        if errors:
            status = 1
            print("%s: INVALID (%d problem(s))" % (path, len(errors)))
            for e in errors:
                print("  - " + e)
        else:
            print("%s: OK" % path)
    return status


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
