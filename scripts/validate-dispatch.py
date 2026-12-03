#!/usr/bin/env python3
"""Validate a Task Package or Session Handoff file before dispatch.

Zero-dependency (Python standard library only). The two templates carry
their machine-checkable fields as YAML front matter; this script checks a
completed instance:

- required fields are present, non-empty, and actually filled in
  (an unfilled `<placeholder>` counts as missing);
- `tier` of a Task Package is `lite` or `full`;
- `negative_samples` of a Session Handoff is present and non-empty
  (D2.3: the field MUST NOT be omitted);
- a Task Package carries its numbered body sections (all six for the
  Full tier; sections 1, 4, and 5 for the Lite tier — the template's
  Completion Criteria);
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
PACKAGE_SECTIONS = {"full": [1, 2, 3, 4, 5, 6], "lite": [1, 4, 5]}

REQUIRED = {
    "task-package": {
        "scalars": ["tier", "job", "batch", "objective", "verification_command",
                    "root_cause_tag"],
        "lists": ["no_go_zones"],
    },
    "session-handoff": {
        "scalars": ["job"],
        "lists": ["completed_batches", "key_decisions", "open_questions",
                  "negative_samples"],
    },
}

FIX_HINTS = {
    "tier": "set `tier: lite` or `tier: full` in the front matter",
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
                "session-handoff.md": "session-handoff"}.get(base, "")
    if kind not in REQUIRED:
        return ["cannot determine document type — set `type: task-package` "
                "or `type: session-handoff` in the front matter"]
    spec = REQUIRED[kind]
    for key in spec["scalars"] + spec["lists"]:
        if not is_filled(fields.get(key)):
            errors.append("missing or unfilled field `%s` — fix: %s"
                          % (key, FIX_HINTS[key]))
    if kind == "task-package" and is_filled(fields.get("tier")):
        if fields["tier"] not in ("lite", "full"):
            errors.append("field `tier` must be `lite` or `full`, got %r — fix: %s"
                          % (fields["tier"], FIX_HINTS["tier"]))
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


def self_test():
    cases = [
        ("valid task package", VALID_PACKAGE, True),
        ("valid session handoff", VALID_HANDOFF, True),
        ("invalid task package (bad tier, placeholder, missing fields)",
         INVALID_PACKAGE, False),
        ("invalid task package (full tier, body sections missing)",
         INVALID_PACKAGE_NO_SECTIONS, False),
        ("invalid session handoff (negative_samples empty)",
         INVALID_HANDOFF, False),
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
