#!/usr/bin/env python3
"""Lightweight pre-delivery gate for release and artifact handoff (D6.14, D15).

Zero-dependency (Python standard library only). Checks three machine-decidable
items before the Manager delivers artifacts and a report to the Developer:

1. Attachments present and valid: at least one file is listed, every file
   exists on disk, its size is > 0 bytes, and its filename has a non-empty
   stem and extension without consecutive dots (`..`).
   Note: repeated same-extension filenames (e.g., client-specific double
   extension workarounds) are intentionally NOT rejected by this generic
   script; any transport-specific naming workaround belongs in local rules.
2. Three-part delivery report complete (D15.2): the report file exists and
   contains substantive content for all three baseline sections — Result,
   Key Numbers, and Next Step (tolerant of common English synonym headings).
3. Notification marker (D15.1): build-artifact release types (e.g., apk, ipa,
   aab, release, package, installer, build, app) require `--notified` (or
   `notified: yes` in a manifest); non-packaged deliveries skip this check.

Usage:
  validate-delivery.py <manifest-file>
  validate-delivery.py --files <path...> --report <path> [--type <kind>] [--notified]
  validate-delivery.py --self-test

Manifest format (key: value per line; lines starting with # are comments):
  type: apk
  notified: yes
  file: path/to/artifact.apk
  report: path/to/report.md

Exit code 0 when all checks pass, 1 when any check fails, 2 on CLI/input error.
"""

import argparse
import os
import re
import sys
import tempfile

SECTION_KEYS = {
    "Result": ["result", "conclusion", "outcome", "summary"],
    "Key Numbers": ["key numbers", "key metrics", "key figures", "metrics"],
    "Next Step": ["next step", "next steps", "follow-up", "follow-ups"],
}

ALL_SECTION_KEYS = [k for keys in SECTION_KEYS.values() for k in keys]

PACKAGED_TYPES = (
    "apk",
    "ipa",
    "aab",
    "release",
    "package",
    "installer",
    "build",
    "app",
)

HEADING_PREFIX_RE = re.compile(r"^\s*(?:#{1,6}\s+|[-*+]\s+|\*\*|__)*")


def suffix_problem(path):
    """Return a filename/extension problem string, or empty string if valid.

    Repeated same-suffix extensions are intentionally allowed here; any
    client-specific double-extension workaround or prohibition is a local
    deployment rule rather than a generic playbook constraint.
    """
    name = os.path.basename(path)
    if not name or "." not in name:
        return "%s: missing file extension" % (name or path)
    if ".." in name:
        return "%s: filename contains consecutive dots" % name
    stem, _, ext = name.rpartition(".")
    if not stem:
        return "%s: missing filename stem before extension" % name
    if not ext:
        return "%s: empty file extension" % name
    return ""


def check_files(files):
    if not files:
        return False, "no attachment files provided"
    problems = []
    for path in files:
        if not os.path.isfile(path):
            problems.append("%s: file does not exist (%s)"
                            % (os.path.basename(path) or path, path))
            continue
        if os.path.getsize(path) <= 0:
            problems.append("%s: file is empty (0 bytes)"
                            % os.path.basename(path))
            continue
        prob = suffix_problem(path)
        if prob:
            problems.append(prob)
    if problems:
        return False, "; ".join(problems)
    return True, ""


def _strip_heading_decor(line):
    cleaned = HEADING_PREFIX_RE.sub("", line).strip()
    return cleaned.strip("*_` ").lower()


def _is_section_heading(line):
    """Return True if line looks like any markdown heading or known section label."""
    stripped = line.strip()
    if stripped.startswith("#"):
        return True
    norm = _strip_heading_decor(stripped)
    for key in ALL_SECTION_KEYS:
        if norm == key or norm.startswith(key + ":") or norm.startswith(key + " -") or norm.startswith(key + " —"):
            return True
    return False


def section_present(lines, keys):
    """Return True if any synonym key appears with substantive content."""
    for i, line in enumerate(lines):
        norm = _strip_heading_decor(line)
        for key in keys:
            if not (norm == key or norm.startswith(key + ":") or norm.startswith(key + " ") or norm.startswith(key + "—") or norm.startswith(key + "-")):
                continue
            rest = norm[len(key):].strip(": \t-—*`_")
            if len(rest) >= 2:
                return True
            for nxt in lines[i + 1:]:
                s = nxt.strip()
                if not s:
                    continue
                if _is_section_heading(nxt):
                    break
                if len(s.strip("-*+ ")) >= 2:
                    return True
                break
    return False


def check_report(report_path):
    if not report_path:
        return False, "no report file provided to verify three-part format"
    if not os.path.isfile(report_path):
        return False, "report file does not exist (%s)" % report_path
    with open(report_path, encoding="utf-8") as fh:
        lines = fh.read().splitlines()
    missing = [name for name, keys in SECTION_KEYS.items()
               if not section_present(lines, keys)]
    if missing:
        return False, "report missing required section(s): " + ", ".join(missing)
    return True, ""


def check_notification(dtype, notified):
    kind = (dtype or "").strip().lower()
    is_packaged = any(token in kind for token in PACKAGED_TYPES)
    if not is_packaged:
        return None, ""
    if notified:
        return True, ""
    return False, (
        "packaged release type %r requires notification push confirmation "
        "(missing --notified or `notified: yes`, D15.1)" % dtype
    )


def parse_manifest(path):
    data = {"type": "", "notified": False, "files": [], "report": ""}
    with open(path, encoding="utf-8") as fh:
        for raw in fh:
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            key, _, val = line.partition(":")
            key, val = key.strip().lower(), val.strip()
            if key == "file":
                data["files"].append(val)
            elif key == "report":
                data["report"] = val
            elif key == "type":
                data["type"] = val
            elif key in ("notified", "notification-pushed", "notification_pushed"):
                data["notified"] = val.lower() in ("yes", "true", "1", "y")
    return data


def evaluate(files, report, dtype, notified):
    """Run all three checks and return [(name, status_or_None, hint), ...]."""
    return [
        ("Attachments", *check_files(files)),
        ("Three-part report", *check_report(report)),
        ("Notification marker", *check_notification(dtype, notified)),
    ]


def self_test():
    valid_report_text = (
        "# Delivery Report\n\n"
        "## Result\n"
        "Shipped v1.2.3 release build after verification.\n\n"
        "## Key Numbers\n"
        "- Tests: 42 passed, 0 failed\n"
        "- Size: 12.4 MB\n\n"
        "## Next Step\n"
        "Developer real-device acceptance against the release checklist.\n"
    )
    missing_section_report = (
        "Result: Build finished.\n"
        "Key Numbers: 10 passed.\n"
    )
    empty_heading_report = (
        "## Result\n"
        "## Key Numbers\n"
        "10 passed.\n"
        "## Next Step\n"
        "Verify on device.\n"
    )

    failed = 0
    with tempfile.TemporaryDirectory() as tmp:
        good_apk = os.path.join(tmp, "app-release.apk")
        double_ext_apk = os.path.join(tmp, "app-release.apk.apk")
        empty_file = os.path.join(tmp, "empty.apk")
        no_ext_file = os.path.join(tmp, "README")
        dots_file = os.path.join(tmp, "app..apk")
        missing_file = os.path.join(tmp, "missing.apk")
        good_report = os.path.join(tmp, "good-report.md")
        bad_report_missing = os.path.join(tmp, "missing-section.md")
        bad_report_empty = os.path.join(tmp, "empty-heading.md")
        manifest_path = os.path.join(tmp, "delivery.manifest")

        for p, content in [
            (good_apk, b"PK\x03\x04demo"),
            (double_ext_apk, b"PK\x03\x04demo"),
            (empty_file, b""),
            (no_ext_file, b"text"),
            (dots_file, b"PK\x03\x04demo"),
        ]:
            with open(p, "wb") as fh:
                fh.write(content)

        for p, text in [
            (good_report, valid_report_text),
            (bad_report_missing, missing_section_report),
            (bad_report_empty, empty_heading_report),
        ]:
            with open(p, "w", encoding="utf-8") as fh:
                fh.write(text)

        with open(manifest_path, "w", encoding="utf-8") as fh:
            fh.write(
                "# Sample delivery manifest\n"
                "type: apk\n"
                "notified: yes\n"
                "file: %s\n"
                "report: %s\n" % (good_apk, good_report)
            )

        m = parse_manifest(manifest_path)

        cases = [
            ("valid packaged delivery (CLI args)",
             ([good_apk], good_report, "apk", True), True),
            ("valid packaged delivery (manifest)",
             (m["files"], m["report"], m["type"], m["notified"]), True),
            ("valid non-packaged delivery (notification skipped)",
             ([good_apk], good_report, "docs", False), True),
            ("valid repeated extension (allowed by generic script)",
             ([double_ext_apk], good_report, "apk", True), True),
            ("invalid missing attachment",
             ([missing_file], good_report, "docs", False), False),
            ("invalid zero-byte attachment",
             ([empty_file], good_report, "docs", False), False),
            ("invalid extensionless attachment",
             ([no_ext_file], good_report, "docs", False), False),
            ("invalid consecutive dots in attachment name",
             ([dots_file], good_report, "docs", False), False),
            ("invalid report missing Next Step section",
             ([good_apk], bad_report_missing, "docs", False), False),
            ("invalid report with empty Result heading",
             ([good_apk], bad_report_empty, "docs", False), False),
            ("invalid packaged delivery without --notified",
             ([good_apk], good_report, "apk", False), False),
        ]

        for name, args_tuple, expect_valid in cases:
            results = evaluate(*args_tuple)
            all_ok = all(ok is not False for _, ok, _ in results)
            passed = (all_ok == expect_valid)
            print("self-test %-55s %s" % (name, "PASS" if passed else "FAIL"))
            if not passed:
                failed += 1
                for check_name, ok, hint in results:
                    if ok is False:
                        print("    FAIL %s: %s" % (check_name, hint))

    if failed:
        print("self-test: %d case(s) failed" % failed)
        return 1
    print("self-test: all cases pass")
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(
        description="Lightweight pre-delivery gate (D6.14, D15.1-D15.2)"
    )
    ap.add_argument("manifest", nargs="?",
                    help="Delivery manifest file (alternative to CLI flags)")
    ap.add_argument("--files", nargs="*", default=[],
                    help="Attachment file path(s)")
    ap.add_argument("--report", default="",
                    help="Delivery report text/Markdown file path")
    ap.add_argument("--type", default="",
                    help="Delivery type (e.g., apk, release, docs, video)")
    ap.add_argument("--notified", action="store_true",
                    help="Confirm notification channel push was sent (D15.1)")
    ap.add_argument("--self-test", action="store_true",
                    help="Run built-in valid and invalid test cases")
    args = ap.parse_args(argv)

    if args.self_test:
        return self_test()

    files = list(args.files)
    report = args.report
    dtype = args.type
    notified = args.notified

    if args.manifest:
        if not os.path.isfile(args.manifest):
            print("error: manifest file not found: %s" % args.manifest,
                  file=sys.stderr)
            return 2
        m = parse_manifest(args.manifest)
        files = files or m["files"]
        report = report or m["report"]
        dtype = dtype or m["type"]
        notified = notified or m["notified"]

    if not files and not report and not args.manifest:
        ap.print_usage(sys.stderr)
        return 2

    results = evaluate(files, report, dtype, notified)
    failed = []
    for name, ok, hint in results:
        if ok is None:
            print("SKIP  %s (non-packaged delivery)" % name)
        elif ok:
            print("PASS  %s" % name)
        else:
            print("FAIL  %s -- %s" % (name, hint))
            failed.append(name)

    if failed:
        print("\nBLOCKED: %d check(s) failed (%s)." % (len(failed), ", ".join(failed)))
        return 1
    print("\nOK: all delivery checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
