#!/usr/bin/env python3
"""verify-voice.py - the book must contain the subject and nothing else.

It never mentions a website, a roadmap, a learning path, numbered steps or tracks, the
research it was planned from, its own build, or the person it was written for. A reader
finishes it without learning how it was made.

This gate exists because in the French book the coverage, scope and correctness gates
ALL passed a chapter that opened "Your first tutor opened the course...". Voice was
simply not being checked. Ported, with this book's own origins in the pattern list.

It also catches a repo-style reference printed in learner-facing prose: "Chapter 12:384"
is a line number, and a PDF has pages. The records may cite lines freely; the book may
not.

Usage: python3 tools/verify-voice.py [FILE ...]
"""
import glob, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# [2026-12-07] Reviewed once for *Deep Learning and LLMs from Zero*, as ../GATES.md
# section 4 asks. What changed from the finished book's list, and why:
#   * "the nine topics" is gone: that was the finished book's planning taxonomy.
#   * Decisions, review rounds and the nine sources read for this book's edge are added:
#     they are how THIS book was planned, and none of it may reach the text.
#   * GATES.md and CLAUDE.md are added to the build documents.
# What this list deliberately does NOT block, because the book does it on purpose:
#   * the titles of other books and papers. Chapter 57 names the standard books, and
#     every chapter may name the paper it rests on.
#   * "the published model" and "GPT-2": Part VII is built on it.
PATTERNS = [
    (r"\broadmap\b",                      "the roadmap this book was planned from"),
    (r"\bnumbered (?:path|step)s?\b",     "the roadmap's numbered steps"),
    (r"\bdecisions? \d+\b",               "a planning decision, by number"),
    (r"\b(?:first|second|third) (?:draft|review) of the contents\b", "the planning history"),
    (r"\bthe (?:nine|9) (?:sources|books and courses)\b", "the sources the edge was drawn from"),
    (r"\bshort entr(?:y|ies)\b",          "the planning word for a topic not taught"),
    (r"\bTowards Intelligence\b",         "the website"),
    (r"\brobotbrainlab\b",                "the website"),
    (r"\bdata-intelligence\b",            "a website path"),
    (r"\bthe (?:web)?site\b",             "the website"),
    (r"\bresearch notes\b",               "the material the book was planned from"),
    # Case-SENSITIVE: these are file names. Matching them case-insensitively made the gate
    # fail chapter 2 on the ordinary English word "handover" ("a handover to a human").
    (r"\bBOOK-GUIDE\b|\bTOC\.md\b|\bGATES\.md\b|\bCLAUDE\.md\b|\bHANDOVER\.md\b"
     r"|\bLEDGER-[A-Z]+\b", "a build document", 0),
    (r"\bthis book was (?:built|written|planned)\b", "an origin statement"),
    (r"\bwe (?:decided|chose|agreed)\b",  "an origin statement"),
    (r"\bthe owner\b|\bDeepak\b",         "the reader named as a person"),
    (r"\byour (?:tutor|instructor|class|course)\b", "attribution to a teacher"),
    (r"Chapter \d+:\d+",                  "a line number - the book has pages"),
    (r"\bas (?:I|we) (?:said|wrote) (?:earlier|above) in chat\b", "an origin statement"),
]
# A pattern may set its own flags; the default is case-insensitive.
COMPILED = [(re.compile(e[0], e[2] if len(e) > 2 else re.I), e[1]) for e in PATTERNS]


def check(path):
    out = []
    for i, ln in enumerate(open(path, encoding="utf-8"), 1):
        for rx, why in COMPILED:
            m = rx.search(ln)
            if m:
                out.append((i, why, m.group(0), ln.strip()[:70]))
    return out


def main():
    files = sys.argv[1:] or sorted(glob.glob(os.path.join(ROOT, "markdown", "*.md")))
    files = [f for f in files if not os.path.basename(f).startswith("_")]
    if not files:
        print("VACUOUS - no Markdown to read. This gate checked NOTHING.")
        sys.exit(2)
    total = 0
    for f in files:
        for ln, why, hit, txt in check(f):
            total += 1
            print(f"{os.path.basename(f)}:{ln}  {why}: {hit!r}\n      {txt}")
    print(f"\n{len(files)} file(s) read, {total} finding(s)")
    print("CLEAN - the book never refers to its own origins" if not total else "FAIL")
    sys.exit(1 if total else 0)


if __name__ == "__main__":
    main()
