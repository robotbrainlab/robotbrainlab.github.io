#!/usr/bin/env python3
"""verify-labs.py - a lab program and what the book says about it cannot drift apart.

New for this book (../GATES.md sections 3.1, 3.2 and 3.6). The finished book kept its
lab programs outside the repository and wrote of re-running them: "there is still no
mechanism." Its chapter 47 printed a three-design program beside two-design output for
that reason. This is the mechanism.

It checks three things, and each one is a verdict.

  1. FRESH. Every program under labs/ch*/ was last run by `tools/lab.py run`, and
     nothing has changed since: not the program, not a helper it depends on, not its
     saved output, not a plot it made, not the library versions the book fixes. A long
     run is NOT run again here (section 3.3); only a fingerprint is compared.

  2. SEEDED. A program that draws random numbers sets a seed (section 3.2). A seed makes
     a run repeatable. It does not make a result true - that is what a range from
     several seeds is for, and what a review reads for.

  3. QUOTED. A figure the chapter marks as coming from a program,
         [0.97]{.lab from="ch14/gap.py:test-accuracy"}
     is checked against the line that program printed:
         result test-accuracy: 0.9712 to 0.9756     -> every number in the span must lie
                                                       inside the range, to the decimals
                                                       the span prints
         result final-loss: 0.0312                  -> the number must be that figure,
                                                       rounded as a reader would round it

**What this gate cannot do, said plainly.** It checks a figure only where the chapter
MARKS it. A number typed into a sentence with no mark is not seen here, and nothing
mechanical can find it. The rule that every figure is copied from saved output
(section 2) is kept by the writer and checked by the reviewer, who is told to run the
programs and compare. And a range is only as honest as the seeds behind it: this gate
cannot tell five runs from one run printed as a range.

Usage: python3 tools/verify-labs.py
"""
import glob, os, re, sys
from decimal import Decimal, ROUND_HALF_UP, InvalidOperation

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lab   # noqa: E402  (tools/lab.py: the one definition of "fresh")

ROOT = lab.ROOT
SPAN = re.compile(r'\[([^\]\n]+)\]\{\.lab\s+from="([^":]+):([A-Za-z][\w-]*)"\}')
NUMBER = re.compile(r"(?<![\w.])-?\d[\d,]*(?:\.\d+)?")

RANDOM = re.compile(r"\bdefault_rng\(|\bnp\.random\.\w+\(|\brandom\.(?:random|randint|"
                    r"choice|shuffle|sample|gauss|uniform)\(|\btorch\.(?:rand|randn|"
                    r"randint|randperm|normal|multinomial)\(|\bnn\.(?:Linear|Conv\dd|"
                    r"Embedding|Dropout)\(|\bDataLoader\([^)]*shuffle\s*=\s*True")
SEEDED = re.compile(r"\bdefault_rng\(\s*[^)\s]|\bnp\.random\.seed\(|\brandom\.seed\(|"
                    r"\btorch\.manual_seed\(|\bGenerator\(\)\.manual_seed\(")


def seed_problem(path):
    text = open(path, encoding="utf-8").read()
    if re.search(r"^\s*#\s*lab-no-seed:\s*\S", text, re.M):
        return None                  # the program says why it needs none; a review reads it
    if re.search(r"\bdefault_rng\(\s*\)", text):
        return "calls default_rng() with no seed"
    if RANDOM.search(text) and not SEEDED.search(text):
        return "draws random numbers and never sets a seed"
    return None


def results(rel):
    """{name: (low, high)} from a program's saved output. A single figure is (v, v)."""
    out_path = os.path.join(lab.LABS, rel)[:-3] + ".out"
    if not os.path.exists(out_path):
        return None
    found = {}
    for name, lo, hi in lab.RESULT.findall(open(out_path, encoding="utf-8").read()):
        found[name] = (lo, hi or lo)
    return found


def places(s):
    return len(s.split(".")[1]) if "." in s else 0


def rounded(value, n):
    """Round the way a reader with a calculator does: a half goes up (ledger entry 53)."""
    q = Decimal(1).scaleb(-n)
    return Decimal(value).quantize(q, rounding=ROUND_HALF_UP)


def quoted_problems(chapter):
    """Marked figures in one chapter that disagree with saved output."""
    problems, n = [], 0
    for i, ln in enumerate(open(chapter, encoding="utf-8"), 1):
        for text, rel, name in SPAN.findall(ln):
            n += 1
            where = f"{os.path.basename(chapter)}:{i}"
            found = results(rel)
            if found is None:
                problems.append(f"{where}  quotes {rel}, which has no saved output")
                continue
            if name not in found:
                problems.append(f"{where}  quotes `{name}` from {rel}, and its saved "
                                f"output has no `result {name}:` line")
                continue
            lo, hi = found[name]
            # [2026-12-08] The book prints a negative number with the true minus sign,
            # U+2212, which is not the hyphen a program prints. Before this line the gate
            # read "−42.0067" as 42.0067 and failed a correct figure in chapter 2. A
            # figure with its sign dropped still fails, which is the case that matters.
            text = text.replace("−", "-")
            nums = [x.replace(",", "") for x in NUMBER.findall(text)]
            if not nums:
                problems.append(f"{where}  the marked span {text!r} holds no number")
                continue
            for x in nums:
                try:
                    d = places(x)
                    low, high = rounded(lo, d), rounded(hi, d)
                    if not (min(low, high) <= Decimal(x) <= max(low, high)):
                        saved = lo if lo == hi else f"{lo} to {hi}"
                        problems.append(f"{where}  the book says {x}; {rel} saved "
                                        f"`{name}` as {saved}")
                except InvalidOperation:
                    problems.append(f"{where}  cannot read {x!r} as a number")
    return problems, n


def main():
    progs = lab.programs()
    chapters = sorted(f for f in glob.glob(os.path.join(ROOT, "markdown", "*.md"))
                      if re.match(r"\d+-", os.path.basename(f))
                      and not os.path.basename(f).startswith("00-"))
    problems = []

    for p in progs:
        rel = os.path.relpath(p, lab.LABS)
        for why in lab.stale(p):
            problems.append(f"{rel}  STALE - {why}")
        why = seed_problem(p)
        if why:
            problems.append(f"{rel}  {why}. Set one, or say why not on a "
                            f"`# lab-no-seed: <reason>` line")

    quoted = 0
    for ch in chapters:
        found, n = quoted_problems(ch)
        problems += found
        quoted += n

    # Every chapter in Parts I to VII has a lab (TOC.md). A chapter with no lab folder
    # is a chapter whose figures came from nowhere.
    for ch in chapters:
        num = int(re.match(r"(\d+)-", os.path.basename(ch)).group(1))
        if num <= 55 and not any(os.path.basename(os.path.dirname(p)) == f"ch{num:02d}"
                                 for p in progs):
            problems.append(f"{os.path.basename(ch)}  has no program in labs/ch{num:02d}/")

    for p in problems:
        print(f"  {p}")
    print(f"\n{len(progs)} program(s) read, {len(chapters)} chapter(s) read, "
          f"{quoted} marked figure(s) checked, {len(problems)} problem(s)")
    if not progs:
        # ../GATES.md section 1: a gate must prove it read something.
        print("VACUOUS - no lab program exists, so this gate checked NOTHING")
        sys.exit(2)
    if problems:
        print("FAIL - run the program again with `tools/lab.py run`, then `tools/lab.py "
              "embed` the chapter, then read the prose beside it")
        sys.exit(1)
    print("CLEAN - every program matches its saved output, and every marked figure "
          "matches its program")
    print("NOT checked here: a figure the chapter does not mark. That is the reviewer's.")


if __name__ == "__main__":
    main()
