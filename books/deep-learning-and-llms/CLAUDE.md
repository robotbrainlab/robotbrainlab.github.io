# Deep Learning and LLMs from Zero — session instructions

## This file can be out of date. The repository cannot.

Where this file and the actual state of the repository disagree, **the repository wins**. Check
what the files actually say before acting on an instruction here. Do not change the repository to
match this file. Say that this file looks out of date, and ask.

## What this is

One book in three stages: core deep learning, the bridge through language modelling, then LLMs.
It ends with the reader pretraining a small GPT on his own machine and then changing a published
one. **57 chapters in eight parts, approved on 2026-12-07.** `[2026-12-08]` **Chapters 1 and 2 are
written, reviewed twice and closed. Chapter 3 is next.**

**The book this one is modelled on is *Modern AI Engineering from Zero***, in
`../modern-ai-engineering-from-zero/`. The owner: *"I love the modern ai book. so keep that in
mind."* **When this file and `GATES.md` are silent, do what that book did**, and read how it did
it in its own `docs/` before deciding anything.

## First thing in every session

Read these, in this order:

| Read | For |
|---|---|
| `docs/HANDOVER.md` | **The state and the history.** What is done, what happened on 2026-12-07 and what each correction taught, the next actions with what is known about each, and what is still open |
| `GATES.md` | **The rules.** What is kept from the finished book, the first rule, the six new rules, and §4, which says what each tool checks and what no tool can check |
| `LEDGER-TAUGHT.md` | **What the reader has been given, and when.** A table of every piece of mathematics and every symbol with the chapter that introduces it, which a gate reads; and the "Do not" rows |
| `TOC.md` | The contents, approved. Its last three sections record two independent reviews and what each changed |
| `../future-books/README.md` | Every decision. **Decisions 25 to 40 are this book.** Its first section says which older decisions they reverse or narrow |
| `../modern-ai-engineering-from-zero/docs/BOOK-GUIDE.md` | The chapter shape (§5), the voice (§7), labs (§9), the loop and the gates (§14). `GATES.md` cites it and does not restate it |
| `../modern-ai-engineering-from-zero/markdown/01-what-a-model-is.md` | **The voice. Read the chapter, not a description of it** (decision 24) |
| `../modern-ai-engineering-from-zero/markdown/08-the-maths-this-book-uses.md` | How a formula is taught to a reader who stops at formulas |
| `docs/LEDGER-DIGEST.md` | One line on each of the finished book's 99 recorded defects. **Read sections 4 and 5 before writing any chapter**: where that book got deep learning itself wrong, and how a comparison of two models goes wrong |
| `../modern-ai-engineering-from-zero/docs/LEDGER-DEFECTS.md` | The source of that digest, 2,375 lines. **Read it in full yourself once, before chapter 1.** The owner asked for exactly that on 2026-12-07, and reading it found what a summary had not carried. `GATES.md` cites entries by number; read each here before acting on it |

## What the next session does

**`[2026-12-08]` Chapters 1 and 2 are closed, and the suite ends `ALL GATES PASS`.**
`docs/HANDOVER.md` §8 and §9 say how each was made and what it taught. **The next action is
chapter 3, *Vectors and Matrices*.**

**Before chapter 3, read chapters 1 and 2 themselves and their rows in `LEDGER-TAUGHT.md`,
"Do not" items included.** What they fix for chapter 3:

1. **The example so far is six taxi trips** in `labs/ch01/trips.py`. Chapter 2 moved one
   parameter, `w`, with the starting height held at 3.12, and told the reader that its test
   cannot be complete until both parameters move. **That debt is chapter 4's, not chapter
   3's.** Chapter 3 is the mathematics chapter between them.
2. **The sum sign arrives in chapter 3**, with the dot product. Chapters 1 and 2 wrote every
   sum out with three dots. Chapter 3 also owns the transpose, and two "Do not" rows wait
   for it: define the transpose before using it, and work matrix-times-vector with numbers.
3. **Chapter 3 is the first to use NumPy** (`TOC.md`: "NumPy arrays, shapes, and why the
   loop disappears"). It is already in `labs/pyproject.toml`. The lab pattern for a package
   is `uv run --with numpy==2.5.5 python <program>.py`, as chapters 1 and 2 did for
   Matplotlib.
4. **Every figure so far is exact, because no program draws a random number.**

**The reading that every session does first is in the table above. The finished book's defect
ledger was read in full on 2026-12-07 by the session that wrote chapter 1**; a later session
reads `docs/LEDGER-DIGEST.md` §4 and §5, and each entry it acts on at its source. **Read the
chapter's standard-book source before writing, and say in the record how it was read.**

**The loop, which is a driver and not a habit:**

```bash
python3 tools/chapter.py begin 03-vectors-and-matrices   # BEFORE the chapter file exists
python3 tools/lab.py run labs/ch03/<program>.py          # the program before the words
python3 tools/lab.py embed markdown/03-vectors-and-matrices.md
python3 tools/chapter.py written  03-vectors-and-matrices
python3 tools/chapter.py reviewed 03-vectors-and-matrices
python3 tools/glossary.py && python3 tools/cheatsheet.py           # after any change to a chapter
bash tools/check-all.sh 2>&1 | grep -E 'FAIL|GATES'                # never a tail
```

The record that `begin` opens is the checklist. `docs/briefs/` holds the two review briefs.
The chapter's file name must be the one `book.tex` already lists, commented out.

## The rules that are easy to break

- **The program before the words** (`GATES.md` §2). Every sentence about a result is written
  while looking at that result. This one rule is the cause the finished book gives for most of
  its rework.
- **A topic is taught. A short entry is the exception, and the owner rules on each by name**
  (decisions 32 and 36). There are ten, and `TOC.md` lists them. Do not add one.
- **The edge of the book is decision 33**: core deep learning, the bridge, LLMs. Do not widen
  it, and do not cut inside it.
- **Nothing is used before it is taught** (`GATES.md` §3.5). This book's reader has school
  algebra and nothing above it.
- **A trained model's result is a range, never one number** (`GATES.md` §3.2).
- **One chapter at a time. Never a part at a time.** The owner is not asked to approve each
  chapter.
- **Page counts never decide scope** (decision 14). `TOC.md` has no page column on purpose.
- **Read. Do not substitute a search, a pattern or a count for reading.**
  `../../.claude/CLAUDE.md` makes this a standing rule for the whole repository.
- **An edit that removes text quotes the text it removes.** Same file, same standing. Use the
  Edit tool or `tools/patch.py`. A hook refuses `sed -i` and a script that reads a file and
  writes it back. It stopped two such commands while the tools were being built; it was
  right both times.
- **The shared build in `../latex/` serves every book.** This book's style is
  `../latex/styles/deep-learning-and-llms.tex`. Add to that file. Do not edit `preamble.tex`.
- **The owner is never handed an unrecommended list.** Propose, with a reason for each item,
  and he rules.
- **The repository is public.** Scan for secrets before every commit. Push only through the
  `github-robotbrainlab` remote; never as the `dlakshmizlk` account.

## Two different styles. Do not mix them up

**The book's voice** is the finished book's chapter 1: plain, and allowed rhythm and one vivid
line where a mechanism needs one. `GATES.md` §6 has the one addition this book makes, for
derivations.

**Everything the owner reads from a session** — replies and questions — is plain, controlled
English, about 80% ASD-STE100. Short sentences. The answer first. **On 2026-12-07 he asked for
plain simple language four times in one sitting**, each time after an answer that used a term
he had not been given. Explain a term before using it, in a reply as in the book.
