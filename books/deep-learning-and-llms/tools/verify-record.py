#!/usr/bin/env python3
"""verify-record.py - the checklist gate: complete, evidenced, fresh, and in order.

Every chapter in markdown/ must have a record in records/ that is fully ticked, carries
both review verdicts, and whose sha256 still matches the chapter. A record written after
the chapter, or a chapter edited after its record, both fail.

Why a gate and not a habit: the project the finished book's loop came from built
nineteen chapters with the checklist as prose. Prose is what gets skipped.

This is the finished book's gate with one thing added from *Python from Zero*: the
record's `absolutes:` field must START with the number `verify-absolutes.py` counts. In
the finished book that number was a statement and nothing compared it; here it is a
measurement.

**Not taken from the Python book**: its `files-read-back:` field and the edit log behind
it. That book's patch.py writes the log; this book's patch.py is the finished book's and
writes none. The standing rule still holds without a gate: after an edit that removes
text, read the whole file (../../.claude/CLAUDE.md).

Usage: python3 tools/verify-record.py
"""
import glob, hashlib, importlib.util, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

FIELDS = ("sources", "non-scope", "begun", "written", "reviewed", "absolutes",
          "new-terms", "covers-misses", "bank-questions", "sha256",
          "completeness-review", "fix-verification")


def _absolutes():
    """Import verify-absolutes.py by path: its name has a hyphen, so `import` cannot."""
    spec = importlib.util.spec_from_file_location(
        "verify_absolutes", os.path.join(ROOT, "tools", "verify-absolutes.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


ABS = _absolutes()


def field(text, name):
    # [^\S\n]* and not \s* : \s matches newlines, so an EMPTY field read the next
    # line's content and looked filled (ledger entry 11, third instance).
    m = re.search(rf"^{name}:[^\S\n]*(.*)$", text, re.M)
    return (m.group(1).strip() if m else "")


def main():
    # A chapter is a NUMBERED markdown file. "_" drafts, the preface, and the appendices
    # are not chapters and have no hand-written record.
    chapters = sorted(f for f in glob.glob(os.path.join(ROOT, "markdown", "*.md"))
                      if re.match(r"\d+-", os.path.basename(f))
                      and not os.path.basename(f).startswith("00-"))
    problems = []
    for ch in chapters:
        stem = os.path.basename(ch)[:-3]
        rec = os.path.join(ROOT, "records", f"{stem}.md")
        if not os.path.exists(rec):
            problems.append(f"{stem}: NO RECORD")
            continue
        text = open(rec, encoding="utf-8").read()
        open_boxes = re.findall(r"^- \[ \] (.+)$", text, re.M)
        if open_boxes:
            problems.append(f"{stem}: {len(open_boxes)} unticked box(es), first: "
                            f"{open_boxes[0][:60]}")
        for name in FIELDS:
            if not field(text, name):
                problems.append(f"{stem}: `{name}:` is empty")
        begun, written, reviewed = (field(text, k) for k in ("begun", "written", "reviewed"))
        if begun and written and reviewed and not (begun <= written <= reviewed):
            problems.append(f"{stem}: stages out of order ({begun} / {written} / {reviewed})")
        # An `amended:` field is how a closed chapter records a later change
        # (tools/chapter.py amend). Each entry must be dated and reasoned, and dated at
        # or after the review it comes after.
        if re.search(r"(?m)^amended:", text):
            entries = re.findall(r"(?m)^  - (\S+): (.+)$", text)
            block = re.search(r"(?m)^amended:(.*(?:\n  - .*)*)", text).group(1)
            if not entries:
                problems.append(f"{stem}: `amended:` has no dated entries")
            if len([l for l in block.splitlines() if l.strip()]) != len(entries):
                problems.append(f"{stem}: `amended:` has a line that is not "
                                f"'  - <timestamp>: <reason>'")
            for when, why in entries:
                if len(why.strip()) < 15:
                    problems.append(f"{stem}: amendment {when} has no real reason")
                if reviewed and when < reviewed:
                    problems.append(f"{stem}: amendment {when} predates "
                                    f"`reviewed:` ({reviewed})")

        said = field(text, "absolutes")
        if said:
            m = re.match(r"(\d+)", said.strip())
            if not m:
                problems.append(f"{stem}: `absolutes:` must START with the number tested, "
                                f"not {said[:30]!r}")
            else:
                real = ABS.count(ch)
                if int(m.group(1)) != real:
                    problems.append(f"{stem}: record says absolutes: {m.group(1)}, "
                                    f"the gate counts {real}")

        want = field(text, "sha256")
        if want:
            got = hashlib.sha256(open(ch, "rb").read()).hexdigest()
            if got != want:
                problems.append(f"{stem}: STALE - the chapter changed after it was reviewed")
    for p in problems:
        print(f"  {p}")
    print(f"\n{len(chapters)} chapter(s) read, {len(problems)} problem(s)")
    if not chapters:
        print("VACUOUS - no chapters exist yet, so this gate checked NOTHING")
        sys.exit(2)
    print("CLEAN - every chapter recorded, evidenced and fresh" if not problems else "FAIL")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
