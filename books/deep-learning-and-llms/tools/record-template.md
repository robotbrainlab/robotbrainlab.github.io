# Chapter NN — record

Tick a box only with **evidence** after it: a command result, a count, a line number.
**Write the evidence after a dash**, like `- [x] Sources read … — Prince ch. 6, pp. 77–95`.
`chapter.py` refuses a ticked box with no dash, and no box below holds one of its own, so a
tick alone never passes. (The finished book's template had a dash inside nine of its nineteen
boxes, which let a bare tick through on those.)
`verify-record.py` fails on any `- [ ]`, on a missing review verdict, on a stale `sha256`,
on stages out of order, and **on an `absolutes:` number that does not match what
`verify-absolutes.py` counts**. `chapter.py reviewed` writes `sha256` last.

chapter: markdown/NN-slug.md
sources:
non-scope:
begun:
written:
reviewed:
absolutes:
new-terms:
covers-misses:
bank-questions:
sha256:

`bank-questions:` **lists this chapter's question numbers in `markdown/B-interview-bank.md`**,
found by searching the bank for the chapter number, never recalled: `12, 13 and 14`, or
`none` for a chapter the bank gives no question. `verify-bank.py` reads this field only.
`sources:` **names what was read before writing**: the original paper, or the chapter of a
standard book (`../GATES.md`, *Two smaller rules*). `absolutes:` **starts with the number**,
then says what was found, like `37 — tested; two softened`. The number is checked.

## Before writing

- [ ] `../LEDGER-TAUGHT.md` read: the mathematics table, **every "Do not" row**, and the rows of the chapters before this one. The opening claims nothing false about what came before
- [ ] The chapter's `../TOC.md` row read: its opening problem, its Covers list, its `Maths:` entry, and its rows in *Who owns what*
- [ ] **The chapter's non-scope declared** in the field above: what this chapter does not cover, so review has an edge and can terminate
- [ ] Sources read **in full, immediately before writing**: named in `sources:`, with what was read
- [ ] `../docs/LEDGER-DIGEST.md` §4 and §5 read, and each ledger entry that names this chapter read **at its source**
- [ ] **The chapter's questions in `markdown/B-interview-bank.md` read**: found by searching the bank for the chapter number, never recalled. Their numbers are in `bank-questions:` above

## The programs, before the words (`../GATES.md` §2)

- [ ] **Every lab program written and run with `tools/lab.py run` before the prose about it**: name each program and its run time
- [ ] **The worked example designed and run in a program before a word was written**, and shaped so it cannot teach the wrong lesson: say what wrong lesson it was shaped against
- [ ] **Every derivation checked by a program, two ways** (§3.4): the hand numbers against the program's by a different route, and the derived slope against a measured one. **Each check was seen to fail** on a wrong sign before it was trusted
- [ ] **Every result from a trained model is a range from several seeds** (§3.2), and the noise was measured before any sentence says which was better. Say how many seeds
- [ ] **Made-up data checked for what was not put there**, by the measure the program uses (ledger entry 47)

## While writing

- [ ] **Every number copied from a saved `.out` file**, through a `<!-- lab: -->` block or a `{.lab from=…}` span: say how many, and name any number that is not and why
- [ ] **Every claim about what a program does was written after reading the function that does it** (ledger entry 88)
- [ ] **Every absolute tested** against a counter-example *in the book*, not only in this chapter: `verify-absolutes.py` count, and what failed
- [ ] **Nothing used before it is taught**: `verify-inputs.py` result, each new term triaged
- [ ] Maths written as raw LaTeX spans and fences, never `$…$`. A derivation is one step on each line, the reason in words beside it, the same small numbers running beside the symbols (`../GATES.md` §6)
- [ ] The chapter holds the structure in `../modern-ai-engineering-from-zero/docs/BOOK-GUIDE.md` §5; the lab is isolated and safe; each lab step gives a range, a shape or an assertion, never a figure only this machine produces
- [ ] Where a well-known explanation is wrong, the book states the correct rule: and it is flagged in the report

## After writing

- [ ] `tools/lab.py embed` run, **and the prose beside every changed block read again** (ledger entry 63)
- [ ] `verify-render.py` · `verify-voice.py` · `verify-boundary.py` · `verify-code.py` · `verify-labs.py` · `verify-arithmetic.py`: all CLEAN, with each one's count of what it read
- [ ] `verify-coverage.py`: every miss triaged **one by one**, not counted
- [ ] Every index entry read: `grep -o '\\index{[^}]*}' chapters/NN-*.tex | sort -u`. Each is a term, not emphasis (ledger entry 33)
- [ ] `tools/citations.py NN` read: each chapter this one points at owns what it is credited with
- [ ] `\input{chapters/NN-slug}` uncommented in `book.tex`; `bash tools/build-probe.sh` → exit 0 · 0 overfull · 0 missing glyphs. **Every page of the chapter looked at**, plots included
- [ ] **Completeness review** launched with `../docs/briefs/completeness-review.md`
- [ ] Each finding **verified before accepting**: a finding that cites another chapter checked by opening that chapter (ledger entry 62)
- [ ] Each fix **swept book-wide for the number first, then the sentence; count before and after: zero, or it is not done**. Back matter first. In a lab the claim lives in six places (`BOOK-GUIDE.md` §14.2)
- [ ] **Fix-verification pass** launched with `../docs/briefs/fix-verification.md`, naming every changed passage. A section written to answer the review is named as **new**
- [ ] **The bank's questions for this chapter answered from the chapter alone** (`BOOK-GUIDE.md` §15)
- [ ] `../LEDGER-TAUGHT.md` row added, and its mathematics table corrected if this chapter moved a row
- [ ] `bash tools/check-all.sh 2>&1 | grep -E 'FAIL|GATES'` → `ALL GATES PASS` (never read through a `tail`: ledger entry 35)

## Reviews

completeness-review:
fix-verification:
