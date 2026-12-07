#!/usr/bin/env python3
"""verify-code.py - the book's code runs, and prints what the book says it prints.

Taken from *Python from Zero* and changed (../GATES.md section 4). It keeps that book's
two checks and gains a third, which is section 3.1 of this book's rules.

A snippet that does not run, or an output typed from memory, is the commonest way a
programming book is wrong. The last digit is exactly where a reader looks:

    >>> 0.1 + 0.2
    0.30000000000000004

THE THIRD CHECK, new here: A BLOCK THAT SHOWS A LAB PROGRAM OR ITS OUTPUT MATCHES THE
SAVED FILE. A chapter marks such a block with a comment line above it:

    <!-- lab: ch01/fit.py -->            then a ```text block: the saved output
    <!-- lab-source: ch01/fit.py -->     then a ```python block: the program itself
    (either may end  lines=3-9  to show part)

`tools/lab.py embed` fills these blocks. This gate fails when a block differs from the
file by one character, so a program changed after the chapter was written, or an output
"tidied" by hand, cannot stay in the book. The finished book's chapter 47 printed a
three-design program beside two-design output; this is the check that stops it.

**What it cannot see: a ```text block with NO marker.** A table worked by hand has none,
and should not. So an output pasted without a marker is not checked, and the review
brief tells the reviewer to run the lab's programs and compare.

**Run this in the labs environment**, because the book's samples import NumPy and
PyTorch:  uv run --project labs python tools/verify-code.py   (check-all.sh does).

WHAT IT RUNS, and it is deliberately narrow (the verify-arithmetic lesson: a gate that
cries wolf is a gate nobody reads):

  1. A ```python block that contains a `>>> ` prompt is a doctest. It is RUN, and every
     printed line must match. This is where the book makes its claims about what Python
     prints, so this is where a machine is worth having.
  2. Every other ```python block is COMPILED, never executed. A block can open a file,
     call a service or start a thread; running those is the lab's job, not a gate's.
     Compiling still catches the commonest defect in a typed-out sample: it is not valid
     Python.
  3. ```bash and the rest are not touched at all.

  Blocks within one chapter share a namespace, in document order, because that is how a
  reader meets them: a class defined in block 3 is still there in block 7.

HOW TO OPT OUT of running a block, when the output genuinely cannot be reproduced - a
timing, a path, a random value:

    ```python {.norun}

filter.lua reads the FIRST class, so the block is still highlighted as Python. Say in the
chapter why the output cannot be reproduced; an unexplained .norun is a defect a review
should catch.

Usage:
    python3 tools/verify-code.py                     # every chapter
    python3 tools/verify-code.py markdown/02-*.md    # one
"""
import doctest, glob, io, os, re, sys, traceback

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lab   # noqa: E402  (tools/lab.py: markers, and where saved output lives)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FENCE = re.compile(r"^```+\s*([^\s{]*)\s*(\{[^}]*\})?\s*$")


def blocks(path):
    """(start line, language, attributes, text) for every fenced block."""
    out, cur, lang, attrs, start = [], None, "", "", 0
    for i, ln in enumerate(open(path, encoding="utf-8").read().split("\n"), 1):
        m = FENCE.match(ln.strip()) if ln.lstrip().startswith("```") else None
        if m and cur is None:
            lang, attrs, cur, start = (m.group(1) or "").lower(), m.group(2) or "", [], i
            continue
        if ln.lstrip().startswith("```") and cur is not None:
            out.append((start, lang, attrs, "\n".join(cur)))
            cur = None
            continue
        if cur is not None:
            cur.append(ln)
    if cur is not None:
        out.append((start, lang, attrs, "\n".join(cur)))
    return out


def check(path):
    """(problems, ran, compiled, skipped) for one chapter."""
    problems, ran, compiled, skipped = [], 0, 0, 0
    name = os.path.basename(path)
    shared = {"__name__": "__chapter__"}
    parser = doctest.DocTestParser()
    # A block under a `lab-source` marker is a copy of a program that `lab.py run` has
    # already run, and check_markers() proves the copy exact. It is not compiled here:
    # `lines=12-30` shows part of a program, and part of a program need not compile.
    _lines, found = lab.markers(path)
    from_lab = {s + 1 for _i, kind, _r, _a, _b, s, _e in found
                if kind == "lab-source" and s is not None}
    for start, lang, attrs, text in blocks(path):
        if lang not in ("python", "py", "python3"):
            continue
        if start in from_lab:
            continue
        if ".norun" in attrs:
            skipped += 1
            continue
        if ">>>" in text:
            try:
                test = parser.get_doctest(text + "\n", shared, name, path, start)
            except ValueError as e:
                problems.append(f"{name}:{start}  not a readable doctest: {e}")
                continue
            if not test.examples:
                problems.append(f"{name}:{start}  has a >>> prompt but no example to run")
                continue
            out = io.StringIO()
            runner = doctest.DocTestRunner(verbose=False,
                                           optionflags=doctest.IGNORE_EXCEPTION_DETAIL)
            try:
                runner.run(test, out=out.write)
            except Exception:
                problems.append(f"{name}:{start}  raised while running:\n"
                                + "      " + traceback.format_exc().strip().replace("\n", "\n      "))
                continue
            ran += 1
            if runner.failures:
                detail = out.getvalue().strip().replace("\n", "\n      ")
                problems.append(f"{name}:{start}  the book prints something this code does "
                                f"not:\n      {detail}")
        else:
            try:
                compile(text, f"{name}:{start}", "exec")
                compiled += 1
            except SyntaxError as e:
                problems.append(f"{name}:{start}  is not valid Python: line {e.lineno}, {e.msg}")
    return problems, ran, compiled, skipped


def check_markers(path):
    """(problems, count) for the blocks this chapter says come from a lab."""
    problems, name = [], os.path.basename(path)
    lines, found = lab.markers(path)
    for i, kind, rel, a, b, start, end in found:
        where = f"{name}:{i + 1}"
        if start is None:
            problems.append(f"{where}  a `{kind}` marker with no fenced block after it")
            continue
        want = "python" if kind == "lab-source" else "text"
        lang = lines[start].lstrip()[3:].strip()
        if lang != want:
            problems.append(f"{where}  a `{kind}` marker needs a ```{want} block; this "
                            f"one is ```{lang}")
            continue
        body, src = lab.saved(kind, rel, a, b)
        if body is None:
            problems.append(f"{where}  {rel}: nothing saved to compare with ({src})")
            continue
        if lines[start + 1:end] != body:
            what = "the program" if kind == "lab-source" else "its saved output"
            problems.append(f"{where}  the block does not match {what} for {rel}. "
                            f"Run `tools/lab.py embed`, then read the prose beside it")
    return problems, len(found)


def main():
    files = sys.argv[1:] or sorted(glob.glob(os.path.join(ROOT, "markdown", "*.md")))
    files = [f for f in files if not os.path.basename(f).startswith("_")]
    if not files:
        print("VACUOUS - no Markdown to read. This gate checked NOTHING.")
        sys.exit(2)
    allp, ran, comp, skip, marked = [], 0, 0, 0, 0
    for f in files:
        p, r, c, s = check(f)
        allp += p
        ran += r
        comp += c
        skip += s
        p, m = check_markers(f)
        allp += p
        marked += m
    for p in allp:
        print(f"  {p}")
    print(f"\n{len(files)} file(s) read, {ran} doctest block(s) run, "
          f"{comp} block(s) compiled, {skip} marked .norun, "
          f"{marked} lab block(s) compared with saved files, {len(allp)} problem(s)")
    if allp:
        print("FAIL - run it and paste what it actually printed. Never type the output.")
        sys.exit(1)
    if ran == 0 and comp == 0 and marked == 0:
        print("CLEAN - but no Python was found to run. That is correct only before "
              "chapter 1 exists.")
        sys.exit(0)
    print("CLEAN - every runnable sample runs and prints what the book says")


if __name__ == "__main__":
    main()
