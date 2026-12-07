# Brief — fix verification (step 5 of the chapter loop)

**A different agent from the one that did step 3.** Fill this in and give it to them. Do
not rewrite it. Replace every `<…>`.

Taken from `../../../python/docs/briefs/fix-verification.md` and rewritten for this book
(`../../GATES.md` §5).

---

## Why this pass exists

The recurring defect is not writing a chapter badly. **It is fixing a claim where you are
looking and missing it where you are not.** In the project this loop came from, this pass
caught between four and thirteen survivors per chapter, every chapter, with no exception.

## The task

**Chapter:** `<path>`
**Its lab folder:** `<books/deep-learning-and-llms/labs/chNN/>`

**Read ONLY these passages. They are the ones that changed.**

`<list every changed passage: section name and line range, one per line. An agent told
only "look at the chapter" re-reads everything and finds what step 3 already found.>`

**These passages are NEW. They were written to answer the first review, so this is their
first reading. Read each as a first draft, not as a correction:**

`<list them, or write "none". A section written to answer a review has had one review,
not two.>`

**The findings these changes were meant to fix:**

`<paste each finding from step 3, and the fix that was applied for it>`

## What to check, in this order

1. **Did the fix land?** For each finding, does the changed passage now say the right
   thing?
2. **Did the fix break the sentence around it?** A corrected clause in a paragraph written
   for the old claim is a new defect. **A fix that widens a claim leaves narrow sentences
   that depended on the old one**: search for the old, narrow claim, not the new one.
3. **Did the fix survive everywhere?** **Search for the number first, then the sentence.** A
   figure lives in sentences other than the one that was rewritten. Search the whole chapter
   for every phrasing of the old claim, with a pattern that a line break cannot defeat.
   **Report the count you found.**
   **Look in the back matter first.** The survivor is usually in a Summary, a Key Terms
   row, a Worth Memorising row or a Review Answer.
4. **In a lab, one corrected claim lives in six places**: the program's `print()` lines,
   that program's saved output, the body, the Summary, the Worth Memorising table, and the
   Review Answers. **The saved output is the one that gets missed.** Check that
   `python3 tools/lab.py status` shows every program of this chapter as fresh, and that
   `uv run --project labs python tools/verify-code.py <chapter>` is clean. Then **read the
   prose beside every block that changed**: the block was replaced by a tool, and the
   sentences about it were not.
5. **Did a fix add a new number?** A count or a figure written during a fix round is an
   unchecked claim. Find the line of saved output it came from. If there is none, report it.
6. **Does a replacement prove more than it should?** A sentence written to retract a claim
   is new prose. Ask what else it would prove.
7. **Did the fix round introduce anything new?** A fix round that touched more than a
   handful of passages is a draft, not an edit. Treat it as one.

## How to answer

- One line per changed passage: landed · did not land · landed and broke something.
- Then the survivors, with line numbers and the count.
- **If unsure, say so rather than asserting.**

## Stopping rule

Stop when every listed passage has a verdict and every search has a count. Do not open
another chapter, **unless this chapter is one of a pair written together** (38 and 39,
40 and 41, 54 and 55): then read the other one's matching passage, because two chapters
can each be sound and together give the reader opposite instructions.
