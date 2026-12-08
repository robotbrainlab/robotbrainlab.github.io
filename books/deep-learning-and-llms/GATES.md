# Deep Learning and LLMs from Zero — the rules, and what says a chapter is finished

**`[STATED 2026-12-07]` This file is the second of decision 8's two conditions.** The owner was
shown the proposal in plain words and answered: *"Yes! I love the modern ai book. so keep that in
mind."*

**Read that answer as two rulings, not one.** The rules below are agreed. And **the book this one
is modelled on is *Modern AI Engineering from Zero***, not *Python from Zero*. A first proposal
was built from the Python book's list of tools, and the owner stopped it: *"I would prefer you
looking at the Modern AI book, how it was built and stuff."* **Where this file is silent, do what
that book did.**

**What was read to write this**, so that a later session knows what it rests on:
`../modern-ai-engineering-from-zero/docs/BOOK-GUIDE.md` and `docs/HANDOVER.md` in full; its
chapters 1, 8 and 17 in full; its records for chapters 11 and 45; `../python/GATES.md` in full
and seven of the Python book's twenty tool files. **`docs/LEDGER-DEFECTS.md` (99 entries) and
`docs/AUDIT-2026-10-30.md` were read in full twice**: first by an agent, and then by the main
session, after the owner said *"Read it manually by hand then, why depend for next time."* The
second reading added the rules marked **`[from the ledger, read in full]`** below.
`docs/LEDGER-DIGEST.md` holds one line on every entry.

---

## 1. What is kept exactly as the finished book had it

Each of these survived 57 chapters. **They are stated in
`../modern-ai-engineering-from-zero/docs/BOOK-GUIDE.md` and are not restated here**: a rule may
be cited from several files and stated in only one.

| Kept | Where it is stated |
|---|---|
| The chapter shape | `BOOK-GUIDE.md` §5 |
| The voice, with chapter 1 as its reference | §7, and §6 of this file |
| Every mechanism chapter carries a worked numeric example small enough to check by hand | §6, last paragraph |
| Labs are isolated, pin their versions, and ship their data | §9 |
| Page counts never decide what goes in | §11, and decision 14 |
| The five-step loop, one chapter at a time | §14 |
| Every applied fix is a sweep, counted, back matter first | §14.2 |
| The stopping rule, with its 30 October amendment | §14.3 |
| The staged driver and the evidenced record, with non-scope declared before writing | §14.5 |
| The gates, and the three rules about gates | §14.6 |
| Correctness outranks the source | §14.7 |
| The interview bank's questions are the acceptance test | §15 |

**One rule added by the Python book is kept too**: a gate must prove it read something. Every
gate prints how many files it read, and a gate that read none fails (`../python/GATES.md` §3.2).

## 2. The first rule: the program before the words

**The program is written and run first. Every sentence about a result is written while looking
at that result.**

**Why this is first.** In the finished book eight chapters needed two to four review rounds
each, and its handover gives one cause for all of them: *"a prose claim about program output
written without querying the data first."* That book had eleven labs. This one has a lab in
every chapter.

**What it means when writing:**

- A number in the book is copied out of a program's saved output. It is never typed.
- A claim about one case is looked up by that case's own name, not read off a summary table
  (ledger entry 85).
- A claim about what a program *does* is written after reading the function that does it
  (entry 88).
- A `print()` line that states a count or a comparison computes it; it does not carry a number
  typed from an earlier run (entries 64 and 72).
- Numbers are printed the way a reader working by hand from the page would get them. Where
  rounding makes the last digit differ, the book says so and says why, as chapter 8 of the
  finished book does (entries 22, 53 and 83).

## 3. Six rules that are new

The finished book's ledger holds no direct lesson for these. Each is a thing that book did not
have to face. Where the ledger has a near lesson, the rule names the entry.

### 3.1 A lab program and its output cannot drift apart

The finished book kept its lab programs in a folder outside the repository, and its handover
says of re-running them: *"there is still no mechanism."* Its chapter 47 printed a three-design
program beside two-design output for that reason.

**The rule.** Every lab program lives in `labs/chNN/`, with its saved output beside it. A tool
copies the output into the chapter. **A gate fails when a program has changed since its output
was saved.**

**`[from the ledger, read in full]` Three practices that go with it:**

- **Save the program's own output and nothing else.** A long run sent to the background once
  had a setup command's message at the top of its file, and that message was pasted into a
  chapter as output (entry 68). Send only the program to the background, and write only its
  output to the file.
- **After output is saved again, read the prose again.** The saved block changes and the
  paragraph beside it does not (entry 63).
- **Search for the number, not the sentence**, when a figure changes, and with a pattern a line
  break cannot defeat (entries 62 and 63).

### 3.2 A trained model gives a different number on every run

- Every run sets a seed.
- **A result is a range from several runs, never one number.** Chapter 14 of this book teaches
  the method; every later chapter uses it.
- The reader's expected result in a lab step is a range, or a shape, or an assertion that must
  pass. It is never an exact figure that only this machine produces.
- A sentence may quote an exact figure only when the program is deterministic. Everything else
  is described by its range (entry 63).

**`[from the ledger, read in full]` Four more, each paid for once already:**

- **A result must hold across seeds, not for one.** In the finished book a program's starting
  points gave away the answer it claimed to find; started at random, it succeeded in 0 of 10
  tries (entry 47). A seed makes a run repeatable. It does not make a result true.
- **Check made-up data for what you did not put there.** The same entry: data meant to hold
  twenty groups held about eleven, and only the wrong thing was checked.
- **A difference is reported against the spread.** A win smaller than the run-to-run noise is
  not a result (entry 67). Measure the noise before writing which model was better.
- **A comparison changes one thing.** A difference built in because it was expected not to
  matter is a confound, and it needs a third arm (entry 78).

### 3.3 Some runs are long

**Most labs finish in about ten minutes on the owner's machine.** The long ones are named
exceptions, and each says how long it takes: pretraining (chapter 41), the comparison across
sizes (43), and the fine-tuning chapters of Part VII.

**A long run is not re-run on every gate.** The gate in §3.1 compares the program against the
one its output was saved from, and only a changed program needs its run again.

### 3.4 A derivation can be wrong and still read well

No tool can check a line of algebra. So **every derivation is checked by a program, two ways**:

1. The numbers worked by hand in the chapter against the same numbers from the program.
2. The slope the derivation gives against a slope measured directly. This is the numerical
   check that chapter 7 of this book teaches the reader.

The review agent is also told to work each derivation with a calculator, because the arithmetic
gate cannot read a display equation (entry 39).

**`[from the ledger, read in full]` Three limits on those checks:**

- **A check must be able to fail.** Break the derivation on purpose — a wrong sign — and watch
  the check go red before trusting it when it is green (entries 22 and 87).
- **An exact agreement is a warning, not a result.** *"Two procedures that match to three
  decimals are usually one procedure"* (entry 34). The hand numbers and the program must reach
  the answer by different routes, or their agreement shows nothing. The same holds where
  chapter 13 sets the NumPy network beside the PyTorch one.
- **A mechanism supports what a model can do. Whether it does better needs a measurement**
  (entry 37). A derivation's conclusion is written as narrowly as its steps. If it holds a word
  such as *better*, *worse* or *faster*, it is a claim about an outcome and needs a run.

### 3.5 Nothing is used before it is taught

`TOC.md` states the rule: *"no chapter may use a piece of mathematics that no earlier row
names."* Two reviews found it broken in the contents list itself.

**The mechanism: one table for the whole book**, `LEDGER-TAUGHT.md`, holding every symbol and
every piece of mathematics with the chapter that introduces it. A gate fails a chapter that
uses one earlier. This is the finished book's `verify-inputs.py` with a list made for this
book, and it covers notation, which that book's audit found uneven and no gate watched.

### 3.6 Plots

- Every plot is made by a lab program and saved beside it. None is drawn by hand.
- The words about a plot are written while looking at it.
- A plot is covered by §3.1: a changed program means a new plot.

**`[2026-12-07]` Proven.** The shared build places a picture on a page: a plot saved by
`labs/ch00-build-proof/plot.py` is on the proof page, `markdown/_build-proof.md`, with its
caption. A chapter names a plot as `![caption](../labs/chNN/name.pdf)`, a path from
`markdown/`. The plot is a PDF, so it is drawn as lines and not as dots, and the program
saves the same bytes on every run.

### Two smaller rules

- **One set of software versions for the whole book**, recorded in one file. The book names the
  machine its figures came from.
- **Each chapter's record names what was read before writing it**: the original paper, or the
  chapter of a standard book. The finished book's syllabus came from the owner's research
  notes; this book's does not, so the source of each chapter has to be named.

## 4. The checks

**`[2026-12-07]` Built: 22 tools in `tools/`, each read in full before it was copied, and
each gate proven by breaking something it should catch.** The table below was the plan and
is now what was done. *What the build changed, and what the proving found* follows it.
The finished book's suite was the starting point; three tools come from the Python book.

| Tool | What happens to it |
|---|---|
| `chapter.py`, `patch.py`, `build-probe.sh`, `glossary.py`, `cheatsheet.py`, `verify-record.py`, `verify-absolutes.py`, `verify-render.py`, `verify-index.py`, `verify-coverage.py`, `citations.py`, `check-all.sh`, `check.sh` | **Kept.** Paths, part numbers and the chapter range change to this book's |
| `verify-arithmetic.py` | **Kept.** The Python book dropped it; this book is full of printed sums. It cannot read a display equation, and the review brief says so (entry 39) |
| `verify-bank.py` | **Kept.** This book writes the bank's questions first, as the finished book did |
| `verify-voice.py` | **Kept**, with its word list reviewed once for this book |
| `verify-inputs.py` | **Kept, with a new list**: this book's terms, symbols and mathematics, each with its owning chapter (§3.5) |
| `verify-boundary.py` | **Kept, turned round.** The finished book forbade deep-learning theory. This book forbids only the ten short entries of decision 36, and chapter 56 is exempt |
| `verify-code.py` | **From the Python book, and changed.** It runs a block with a `>>>` prompt and compiles the rest. It gains §3.1: a lab program must match the one its output was saved from |
| `verify-contents.py` | **From the Python book**, with this book's eight part names |
| `verify-outline.py`, `pages.py` | **Not kept.** The first cannot run on the shared build (`../python/GATES.md` §2.5). The second reads a page column that `TOC.md` does not have, on purpose |
| **New: a lab gate** | §3.1 and §3.2: saved output is fresh, and a figure quoted in the chapter lies inside its saved range. Built as `lab.py` and `verify-labs.py` |

**Every gate is proven before it is trusted**: break something it should catch and watch it
fail (`BOOK-GUIDE.md` §14.6, rule 2).

### What the build changed, and what the proving found

**Where the build differs from the table above**, each for a reason:

- **The new lab gate is two files**: `tools/lab.py` runs a program, saves its output and
  copies it into a chapter; `tools/verify-labs.py` is the gate. `verify-code.py` checks the
  chapter's side: a block under a `<!-- lab: … -->` comment must equal the saved file.
- **`verify-inputs.py` reads its mathematics list from `LEDGER-TAUGHT.md`**, as §3.5 says,
  and keeps the finished book's jargon check with a list made for this book.
- **Five tools are taken in the Python book's form and not the finished book's**:
  `verify-absolutes.py`, `verify-render.py`, `verify-coverage.py`, `verify-voice.py` and
  `check.sh`. Each is the finished book's tool plus a fix that this book needs: a count of
  the files read, the width rule that matches the shared build, a contents list of four
  columns, and no page window.
- **`verify-record.py` checks the `absolutes:` number**, which the finished book only
  described. It does **not** take the Python book's edit log.
- **A record has one new field, `bank-questions:`**, and `verify-bank.py` reads only it.
- **Every Python gate runs in the labs environment**, through `check-all.sh`, because the
  book's samples import NumPy and PyTorch.

**The proving: 36 deliberate breaks, made on a throwaway chapter that was deleted afterwards.
34 were caught the first time. Two were not, and both gaps came with the copied tools.**
Three more changes that should *not* fail were tried, and did not. Each gate was also run on
an empty book: all eleven said they had read nothing and none printed a pass.

| Gap | What it let through | The fix |
|---|---|---|
| `verify-arithmetic.py` tested for an operator on the raw text | Any sum written with `\times`. `2 \times 3 = 7` was reported clean. This book writes most inline sums that way | Both of its tests now read the same plain form. Run on the finished book's 58 chapter files, it checks 64 statements where the old one checked 62, and reports no false alarm |
| `verify-bank.py` read the whole record | Any number anywhere counted as naming a question: the 12 of a timestamp, the 1 of `new-terms: 1`. A record that named no question passed | It reads the `bank-questions:` field only |

**One more thing the proving found, in the record template.** `chapter.py` refuses a ticked
box with no evidence, and it tests for evidence by looking for a dash. Nine of the
nineteen boxes in the finished book's template hold a dash of their own, so a bare tick on
those nine passed. **This book's
template has no dash inside a box.**

**`[2026-12-07]` Two more gates were wrong, and chapter 1 found them by being the first real
input.** Both came from the Python book, which has no mathematics and no appendix yet:

| Gate | What it did | The fix |
|---|---|---|
| `verify-render.py` | Counted a display formula as code, and failed chapter 1's first formula for being 91 characters wide in the source | A `{=latex}` block is typeset, so its source width is not checked |
| `verify-contents.py` | Failed a correct book when the appendices were switched on, because the style adds an "Appendices" line at the level of a part | A last "Appendices" line is allowed, and only last |

Each fix was proven: the gate passes the correct input, and still fails a real break. **Expect
a third.**

**`[2026-12-08]` The third came with chapter 2, in a gate written new for this book.**
`verify-labs.py` compares a marked figure in the chapter with the line a program printed.
The book prints a negative number with the true minus sign; a program prints a hyphen. The
gate read `−42.0067` as 42.0067 and failed two correct figures. It now reads the true minus
sign as a minus. Proven both ways: the correct figures pass, and the same figure with its
sign dropped fails. A gate that fails is a claim, and the first question is whether the gate or the
text is wrong (ledger entry 11).

**What no tool here can do, stated once so that a pass is not read as more than it is:**

- A figure the chapter does not mark with `{.lab from=…}` is not compared with any output.
- A display equation and a line of a derivation are not evaluated (ledger entry 39).
- A subject taught without its name, or mathematics used without its word or its command,
  passes `verify-boundary.py` and `verify-inputs.py`.
- A range printed by a program is not checked to be from more than one run.

The first review brief tells the reviewer to check each of these four by hand.

## 5. The two reviews

A review is an agent and a brief. Both briefs are taken from `../python/docs/briefs/`, which
were themselves taken from the finished book's §14.4, and are rewritten for this book. They
are in `docs/briefs/`.

**The mode to look hardest for stays the same**: a claim stated wider than its support. In the
finished book a pass briefed on that one mode found 36 such claims in ten chapters that had
passed two reviews (entry 44).

**Three things are added to the first brief for this book:**

1. Work every derivation with a calculator, and say which lines you could not check.
2. Run the lab's programs and compare what they print with what the chapter prints.
3. Name anything the chapter uses that `LEDGER-TAUGHT.md` does not show an earlier chapter
   giving the reader.

**`[from the ledger, read in full]` Three rules about the reviews themselves:**

- **A section written to answer a review has had one review, not two.** Name it as new in the
  second brief, or give that section a short third reading (entry 38).
- **A narrow pass for the one mode, once per part.** When a part is finished, one pass over it
  briefed on *a claim wider than its support* and nothing else. The finished book found the mode
  easier to see later than earlier, and its summaries, key terms and answers held most of the
  cases (entry 44).
- **Chapters written as a pair are reviewed as a pair.** Two chapters can each be sound and
  together give the reader opposite instructions (entry 97). In this book: 38 and 39, 40 and
  41, 54 and 55.

**And one about findings**: a finding that cites another chapter is checked by opening that
chapter. A correct classification was once replaced by a wrong one on a reviewer's unread
citation (entry 62).

## 6. The language

**The voice is *Modern AI Engineering from Zero*, chapter 1** — decision 24, and
`BOOK-GUIDE.md` §7. **Read that chapter before writing, not a summary of it.** The owner on
2026-12-07: *"I love the modern ai book."* **So its style is kept as it is, house style
included.**

**One thing is added, because that book never needed it.** It teaches mathematics as notation
to read; its chapter 8 calls itself a vocabulary list. This book derives. **A derivation is
written like this:**

- one step on each line;
- the reason for the step in words beside it;
- the same small numbers running beside the symbols, so that every line can be checked.

**Chapter 8 of the finished book is the reference for how a formula is read**: name every
symbol, say what shape each one is, read outward from the innermost brackets, put in the
smallest numbers that could work.

**Two notes, which are not new rules.** I put three changes to the owner; he answered that he
loves that book, so the two that would change its style were dropped. What is left of them:

- The closing line *"That is the whole of it"*, in several forms, appears four times in that
  book's chapters 1 and 8. Over a long book it is heard.
- **Bold has a rule in that book, and it is kept** (entry 33). A bold phrase of four words or
  fewer, with no full stop, **is a new term** and goes into the index automatically. Emphasis
  goes in a bold sentence that ends in a full stop, which the index skips, or in italics. My
  first note here called bold emphasis a weakness of that book; reading the ledger showed the
  book already has the rule and a gate for it, `verify-index.py`.

## 7. How the book gets written, and who is asked what

**One chapter at a time, finished completely, before the next one starts.** Research, the
programs, the writing, both reviews, the fixes and the gates all happen inside one chapter.

**The owner is not asked to approve each chapter.** He ruled this for the Python book on
2026-11-13 and agreed to the same method here on 2026-12-07. The reviews, the gates and the
record do that work.

**Each part is delivered as its own PDF when it is finished** (decision 26).

**Edits quote the text they remove.** `../../.claude/CLAUDE.md` makes this a standing rule for
the whole repository and says why.

## 8. Before chapter 1

Decision 8's two conditions are met: the contents are approved (decision 39) and the rules are
this file. **Four things stood between the rules and chapter 1. `[2026-12-07]` All four are
done**, the same day, and `docs/HANDOVER.md` §4 says what each one found:

1. **The tools in §4 are built**, and each gate is proven.
2. **The build is set up**: `book.tex` and `book-meta.tex`. A picture is placed (§3.6) and
   mathematics typesets, through `../latex/styles/deep-learning-and-llms.tex`.
3. **The software versions are fixed**, in `labs/pyproject.toml`. This machine runs Python
   3.15, and the libraries this book needs support it.
4. **The two labs `TOC.md` names were tried**: the deeper network that trains worse, and the
   larger model that does better on new data. Both appear, so neither row changes.
   `docs/trials/README.md` has the figures.

**The bank's questions are written from `TOC.md`. Chapter 1 is next.**
