#!/usr/bin/env python3
"""Reference-integrity check for this repository's Markdown corpus.

Zero-dependency (Python standard library only). Three checks over every
*.md file in the repository:

1. Local links resolve: every relative link target (file or directory)
   exists on disk.
2. Anchors exist: every `#fragment` matches a GitHub-style heading anchor
   (or an explicit HTML anchor) in the target file.
3. Clause IDs resolve: every clause ID cited in prose (A, D, AND, C, P, L
   series, up to three numeric levels, e.g. A3.2, D4.5, AND2, C4.3.2, L8)
   is defined somewhere in the corpus — in a heading or as a list-item
   definition.

Exit code 0 when clean, 1 when any problem is found.
"""

import os
import re
import sys
import urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

LINK_RE = re.compile(r"!?\[[^\]]*\]\(\s*([^)\s]+)(?:\s+[\"'][^\"']*[\"'])?\s*\)")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
HTML_ANCHOR_RE = re.compile(r"""<a\s+(?:id|name)=["']([^"']+)["']""")
ID_TOKEN = r"(?:AND\d+(?:\.\d+){0,2}|A\d+(?:\.\d+){0,2}|D\d+(?:\.\d+){0,2}|[CLP]\d+(?:\.\d+){0,2})"
ID_REF_RE = re.compile(r"(?<![A-Za-z0-9])(" + ID_TOKEN + r")(?![0-9A-Za-z])")
ID_HEAD_RE = re.compile(r"^(" + ID_TOKEN + r")\b")
ID_DEF_RE = re.compile(r"^\s*(?:[-*+]|\d+\.)\s+(" + ID_TOKEN + r")(?=[\s:*]|$)")
SCHEME_RE = re.compile(r"^[a-zA-Z][a-zA-Z0-9+.-]*:")


def github_anchor(heading_text):
    """Reproduce GitHub's heading-anchor slugification."""
    text = heading_text.strip().lower()
    text = re.sub(r"[^\w\s-]", "", text, flags=re.UNICODE)
    return text.replace(" ", "-")


def strip_code(text):
    """Remove fenced code blocks and inline code spans."""
    text = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
    text = re.sub(r"`[^`\n]*`", "", text)
    return text


def collect_markdown_files():
    out = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d != ".git"]
        for name in filenames:
            # CHANGELOG.md is a historical record: its links and clause
            # citations describe the corpus as it was at the time of the
            # entry, so they are exempt from resolution checks — otherwise
            # no clause or file could ever be deleted.
            if name.endswith(".md") and name != "CHANGELOG.md":
                out.append(os.path.join(dirpath, name))
    return sorted(out)


def heading_slugs(lines):
    """Ordered [(lineno, slug)] for all headings, GitHub de-duplication."""
    out = []
    seen = {}
    for lineno, line in enumerate(lines, 1):
        m = HEADING_RE.match(line)
        if m:
            slug = github_anchor(m.group(2))
            base, n = slug, 0
            while slug in seen:
                n += 1
                slug = "%s-%d" % (base, n)
            seen[slug] = True
            out.append((lineno, slug))
    return out


def anchors_of(lines):
    anchors = {}
    for _, slug in heading_slugs(lines):
        anchors[slug] = True
    for line in lines:
        for m in HTML_ANCHOR_RE.finditer(line):
            anchors[m.group(1)] = True
    return anchors


def analyze():
    """Run all checks. Returns (stats_line, problems)."""
    files = collect_markdown_files()
    texts = {}
    anchors = {}
    for path in files:
        with open(path, encoding="utf-8") as fh:
            lines = fh.read().splitlines()
        texts[path] = lines
        anchors[path] = anchors_of(lines)

    problems = []
    link_count = 0
    anchor_count = 0

    # Checks 1 & 2: links and anchors.
    for path in files:
        rel = os.path.relpath(path, ROOT)
        in_fence = False
        for lineno, line in enumerate(texts[path], 1):
            if line.strip().startswith("```"):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
            for m in LINK_RE.finditer(line):
                target = m.group(1)
                if SCHEME_RE.match(target):
                    continue
                link_count += 1
                raw_path, _, frag = target.partition("#")
                raw_path = urllib.parse.unquote(raw_path)
                frag = urllib.parse.unquote(frag)
                if raw_path:
                    dest = os.path.normpath(
                        os.path.join(os.path.dirname(path), raw_path)
                    )
                else:
                    dest = path
                if not os.path.exists(dest):
                    problems.append(
                        "%s:%d: link target does not exist: %s" % (rel, lineno, target)
                    )
                    continue
                if frag and os.path.isfile(dest) and dest.endswith(".md"):
                    anchor_count += 1
                    if frag not in anchors.get(dest, {}):
                        problems.append(
                            "%s:%d: anchor not found: %s" % (rel, lineno, target)
                        )

    # Check 3: clause IDs cited in prose must be defined in the corpus.
    defined = {}       # id -> (relpath, anchor)
    defined_rank = {}  # id -> 0 for a heading definition, 1 for a list item
    cited = {}     # id -> [(relpath, lineno)]

    def record_definition(cid, rel, anchor, rank):
        # A heading definition (the clause's own section, e.g. a merged
        # clause's placeholder in the spec) outranks a list-item mention
        # (e.g. a changelog entry recording the merge).
        if cid not in defined or rank < defined_rank[cid]:
            defined[cid] = (rel, anchor)
            defined_rank[cid] = rank
    for path in files:
        rel = os.path.relpath(path, ROOT)
        slugs = heading_slugs(texts[path])
        clean = strip_code("\n".join(texts[path]))
        current_anchor = ""
        slug_iter = iter(slugs)
        next_slug = next(slug_iter, None)
        for lineno, line in enumerate(clean.splitlines(), 1):
            while next_slug is not None and next_slug[0] <= lineno:
                current_anchor = next_slug[1]
                next_slug = next(slug_iter, None)
            hm = HEADING_RE.match(line)
            if hm:
                im = ID_HEAD_RE.match(hm.group(2).strip())
                if im:
                    record_definition(im.group(1), rel, current_anchor, 0)
            dm = ID_DEF_RE.match(line)
            if dm:
                record_definition(dm.group(1), rel, current_anchor, 1)
        for lineno, line in enumerate(clean.splitlines(), 1):
            # Link targets are covered by checks 1-2; strip them so that
            # anchor slugs are not mistaken for clause citations.
            line = LINK_RE.sub(lambda m: m.group(0).split("](")[0] + "]", line)
            for m in ID_REF_RE.finditer(line):
                cited.setdefault(m.group(1), []).append((rel, lineno))

    id_ref_count = sum(len(v) for v in cited.values())
    for cid in sorted(cited):
        if cid not in defined:
            where = ", ".join("%s:%d" % loc for loc in cited[cid][:3])
            problems.append("clause ID cited but never defined: %s (at %s)" % (cid, where))

    stats = (
        "checked %d markdown files, %d local links, %d anchors, "
        "%d clause-ID citations (%d defined IDs)"
        % (len(files), link_count, anchor_count, id_ref_count, len(defined))
    )
    return stats, problems


def main(argv):
    if "--help" in argv or "-h" in argv:
        print(__doc__.strip())
        return 0
    stats, problems = analyze()
    print(stats)
    if problems:
        print("\n%d problem(s):" % len(problems))
        for p in problems:
            print("  - " + p)
        return 1
    print("all references OK")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
