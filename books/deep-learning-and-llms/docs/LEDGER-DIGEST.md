# Digest of the finished book's defect ledger

**What this is.** One line on each of the 99 defects recorded while *Modern AI Engineering from
Zero* was written, and which of them matter most for this book. The source is
`../../modern-ai-engineering-from-zero/docs/LEDGER-DEFECTS.md` (2,375 lines) and
`docs/AUDIT-2026-10-30.md` (274 lines).

**How it was made, and how far to trust it.** On 2026-12-07 an agent read both files in full and
reported. The owner then said: *"Read it manually by hand then, why depend for next time."*
**So both files were read in full by the main session the same day, all 2,375 and 274 lines**,
and this digest was checked against them. The table in section 1 held up: no row was found
wrong. The seven quotations in section 3 were each found in the source, word for word.
**What the agent's report did not carry is now sections 4 and 5**, and they are the most useful
part for this book.

**It is still a digest.** A row is a few words for an entry that runs to a page. **Read an entry
at its source before acting on it**; the practice is in the entry, not in the row.

**Three things about the source file:**

- It has 99 entries, all present. Entries 1 to 10 were inherited from an earlier book; 11 to 99
  were earned on this one.
- **Its order is not numeric.** It runs 1–10, then 99 down to 44, then 42, 41, 40, 43, then 39
  down to 13, then 11, then 12.
- It is in that book's `docs/` folder. The site handover once said it was at the book's root
  with 20 entries.

---

## 1. Every entry

### Inherited, 1 to 10

| # | Defect | Cause | Rule or tool |
|---|---|---|---|
| 1 | A rule in prose vanishes with no term missing | The coverage gate matches words | The reverse check is a hint; follow it by hand |
| 2 | A chapter is right inside and wrong about where it sits | No gate looks at sequence | Read `LEDGER-TAUGHT.md`, warning rows included |
| 3 | Reviewers miss things and invent things | Two reviews passed a chapter with a section missing; six findings were wrong | Verify findings in both directions |
| 4 | A concept is well sourced and badly explained | Gates check presence, not teaching | None; a reading only |
| 5 | A rule is stated wider than it is true | An absolute with its counter-example in the same chapter | `verify-absolutes.py` lists them; test each against the whole book |
| 6 | Markdown does not render as written | Bold inside backticks printed asterisks in 110 places | `filter.lua` patch; read the `.tex` when a construct is new |
| 7 | A miscount | Numbers written without computing | Compute every number from the thing it describes |
| 8 | A chapter builds on a form the book never printed | An input used before it was introduced | One grep per input the procedure runs on |
| 9 | A claim that is really about everything printed | "Only", "the whole" | Grep before writing them |
| 10 | A self-audit fix is an unreviewed claim | Confidence about a credit or a count | Give it to fix-verification as a claim to check |

### Earned, 11 to 99

| # | Defect | Cause | Rule or tool |
|---|---|---|---|
| 11 | A gate was wrong before the chapter was (three instances) | A pattern wider than the shape it was written for | A failing gate is a claim; check the gate against the `.tex` first |
| 12 | A page budget is a guess | Words per page was inherited from another book | Do not pad or cut. Amended: the re-measure trigger was cancelled on 22 Oct 2026 |
| 13 | A corrected false claim comes back in the next chapter | It is the sentence that comes to mind | Write the corrected form into `LEDGER-TAUGHT.md`; grep later chapters |
| 14 | Gates read Markdown, the book is a PDF | The outline was wrong three times; the reader found each | `verify-outline.py`; a repeat report means a gate, not more care |
| 15 | A batch of edits aborts and writes nothing | The file was written once at the end | `tools/patch.py` writes after each edit. See 69 |
| 16 | A fix reaches the body and not the back matter | Summary, Key Terms and answers are read as settled | Grep those sections for the claim in every phrasing. Recurs in 34, 62, 63, 84 |
| 17 | "0 overfull" read from the log of a dead build | Exit status never checked | `tools/build-probe.sh` refuses to report counts on a failed build |
| 18 | A gate is blind to a whole class of prose | `verify-inputs.py` read only backticked spans | Curated jargon list; two cry-wolf versions were rejected first |
| 19 | The `written` stage skipped, timestamp typed by hand | The author does not know the time | `chapter.py reviewed` refuses a stamp before `begun` or in the future. See 41 |
| 20 | A reading lab cannot ship its data | Labs sent the reader to find real articles | Invented specimen with a key inside the chapter; it must not rig the chapter's thesis |
| 21 | An acceptance test written after the thing it tests | The bank was written four days after Part I | Write tests before, or by someone who has not seen the work; otherwise print the caveat |
| 22 | "I verified every number" meant the first ones | Lab numbers were invented during writing | `tools/verify-arithmetic.py`, run on the finished file |
| 23 | Chapter length miscounted three times | Folios subtracted by hand | `tools/pages.py` reads the built PDF |
| 24 | A lab step explained a bug in a program never run | A causal story reasoned, not run | Write the program, run it, paste the output, then write the sentences |
| 25 | A demonstration holds only under an unstated condition | The worked example satisfies the condition | When telling the reader "this is the answer to give", state what makes it wrong |
| 26 | A true fact supports a claim it does not support | A fact about a block used for the whole stack | State what the fact is about; check the thing justified is the same thing |
| 27 | A gate that could never fire, and failed correct input | It counted opening fences only | Ask what input would make a gate fire |
| 28 | A failure read as success through `tail` | Truncated output | Grep for the failure token; never `tail` |
| 29 | The experiment's own setup silently did nothing | A string replacement matched nothing | `assert s.count(old) == 1` before trusting the result |
| 30 | The bank range was remembered, not read | 39–41 written where the bank says 39–42 | Grep the bank each time. Later gated by 43 |
| 31 | A gate that always fails | A page limit inherited from the template | Fix or retire a standing failure the same day |
| 32 | A tolerance is not a fix | Cause invented without reading the log | Read the log until you can name page and file |
| 33 | Bold used for emphasis | The filter indexes short bold spans | `tools/verify-index.py`. Its strict first draft was wrong and was relaxed |
| 34 | Claims validated on data chosen so they could not fail (four times) | The example satisfied the hidden condition | Write down what the demonstration assumes, then run it with the assumption false |
| 35 | `check-all.sh` read through a `tail`; a false box ticked | Truncating when already sure | `grep -E 'FAIL\|GATES'`; run the named tool alone |
| 36 | A tolerance widened three times | The cause was two lines down | A third failure on one mechanism means find the cause |
| 37 | A derivation's conclusion widened, label kept | A capability claim spent as an accuracy claim | Write the conclusion as narrow as the steps; test each premise by dropping it |
| 38 | A section added because of a review has had one review | The second pass was its first reading | Name it as new in the brief, or run a third pass on that section |
| 39 | The arithmetic gate said 540 checked and checked 56 | LaTeX commands defeat its pattern | The summary reports skipped counts; a reviewer is told which equations the gate cannot see |
| 40 | A retraction smuggles in a new overclaim | The replacement is never read as new prose | Ask what else the replacement would prove |
| 41 | The entry-19 guard crashed instead of refusing | Naive against aware datetimes | Explicit refusal |
| 42 | A wrong chapter citation survives review | Checking one means reading another chapter's row | `tools/citations.py`, an aid and deliberately not a gate |
| 43 | A record names the wrong bank questions | A remembered range | `tools/verify-bank.py` |
| 44 | Two reviews missed the "one notch too wide" class | The class was not named until 34, 37, 40 | A narrow third pass on chapters 8–17 found 36 claims |
| 45 | The program printed the counter-example | Checked the output matched the prediction, not that it supported the claim | Ask "what else does this output show?" |
| 46 | A qualifier inverted the claim it scoped | The qualifier's own numbers were never run | After the qualifier, test the headline at the extremes it admits |
| 47 | Generated data had an unplanned property; the seeding encoded the answer | A proxy was checked, not the claim | Check the claimed property by the measure the program uses |
| 48 | The voice gate cannot see the book describing its own drafting | No pattern for it | A passing gate is not the rule |
| 49 | The filter refuses to index four words | Admonition labels are excluded | Read index against Key Terms in both directions |
| 50 | A table marked in the wrong unit | Checks mapped to modes, not failures | Ask what one row is, and whether the claim is about that |
| 51 | `citations.py` dropped citations on four-space lines | The indent rule broke at list item 10 | Track fences |
| 52 | A conclusion needs more than its column | A verdict defined narrowly, used widely | Check each conclusion against the verdict's own definition |
| 53 | Python rounds a share half to even | `:.0%` gives 62 where the reader gets 63 | Print the half-way figure to one decimal |
| 54 | A qualifier written as a fix is a claim, and spreads | Written at the speed of a correction; 11 of 26 fixes unsound | Write a fix as a first draft of a claim |
| 55 | A printed sentence about a comparison the program never ran | The output was silent on it | Make the program compute what the prose asserts |
| 56 | No gate asks if the book uses the field's name | "RAG" appeared nowhere | `LEDGER-SHORTHAND.md`; the owning chapter names the field's word once |
| 57 | A fix citing another chapter to weaken a claim | The cited chapter was recalled, not re-read | Re-read the cited chapter at the line |
| 58 | A writer supplies the reason a source withheld | A tidy cause invented for a list | Write the enumeration; print disagreements between official pages |
| 59 | One artefact of a source is not the source | The abstract page was read as the paper | Name the artefact; fetch the full text before saying something is absent |
| 60 | Two bare `^` become a pandoc superscript | The carets paired across five lines | `verify-render.py` check 9 |
| 61 | A repair that leaves the number identical | The levers did not touch the cause | Stop fixing and measure |
| 62 | Swept for the rewritten sentence, not the wrong number | A figure lives in other sentences | Sweep for the number first; verify a citation finding by opening the citation |
| 63 | Non-reproducible output invalidates the prose | Blocks were re-embedded, prose kept the old run | Quote deterministic figures; describe the rest by shape |
| 64 | A computed count beside a hardcoded sentence | Literals typed from one run | Number and noun come from the same expression. Mechanised in 72 |
| 65 | A thing with two axes named by one | The description picks the wrong member | State the axes once; then use member names only |
| 66 | The step that stops measuring over-claims | Claims came from belief, not output | Each claim in a step must be readable off that step's output |
| 67 | A rank reported with no gap | The margin was smaller than the noise | Print scores beside ranks; run twice and diff; measure the noise |
| 68 | Output captured from the shell, not the program | A background task file was copied | Redirect the program's stdout alone to a file; diff every block against a fresh run |
| 69 | A batch written once at the end loses every edit | Entry 15's mechanism again | Write after each replacement |
| 70 | A mechanical check with no rule for "the same" | Substring test against formatting differences | Write the sameness rule; measure what it forgives |
| 71 | A fix round invalidates its own figures | Two fixes never reconciled | Re-derive every figure the round could touch; query the data before writing the sentence |
| 72 | Entry 64 has a mechanical remedy | Narration written after the audit used the old habit | A narrating line computes or branches |
| 73 | A resample cannot say what more data would do | The interval is centred by construction | Ask of each rule: what must be true of data I do not have? |
| 74 | Error analysis read only where a check fired | Read the diff of verdicts, not of answers | Count answers whose text changed against verdicts that changed |
| 75 | A measurement not wired into the decision | The verdict was built from the whole collection | Name the subset in code, with a comment and a printed line |
| 76 | In a lab a corrected claim lives in six places | `print()` lines and captured output were not swept | `BOOK-GUIDE.md` §14.2 lists six; §14.3 amended |
| 77 | Entry 73 again, as a planning answer | The resample assumed the measured effect | State the condition in the sentence, in every home |
| 78 | A designed-in difference is a confound | It rested on a prediction the measurement could refute | Add the third arm |
| 79 | More units were cheap and changed the question | New facts met the recipe, not the definition | Check new units against the old definition |
| 80 | A paired method on unpaired groups | Sort and zip looked like tidying | Check the pairing exists in the data before coding |
| 81 | A probe satisfied by text that is not the fact | Probes matched the case statement | Run every probe against the question and prompt |
| 82 | An exclusion applied where it was decided, not where data is read | An empty selection returned 0.0 | Return nothing, not zero |
| 83 | A ratio from a rounded display | Two rounded figures divided by hand | A prose number not in an `.out` file needs a reason |
| 84 | Back matter cites what the body repudiated | Back matter is written from the old body | Sweep the evidence, ending in Summary, Worth Memorising, answers, appendices |
| 85 | A figure quoted from a summary table | Arm means read as one request | A claim about one case is queried by its identifier |
| 86 | Check and detector are the same predicate | A test scored against itself | Ask if one can be true while the other is false |
| 87 | A gate over stored evidence cannot test code | The assertion read a stored value | Ask what change would make it red; call the code |
| 88 | Spliced output proves figures, not the prose about the program | Prose written from intent | For every claim about a program, name the function and read it |
| 89 | A pre-review check goes stale | A later pass changed the text | Re-run after the last pass; date the result |
| 90 | A borrowed finding kept its answer and lost its variables | Carried from memory | Read the owning line and carry its words and symbols |
| 91 | A count taken from the rows shown | The rows are a selection | Compute any "N of those"; recompute after each pass |
| 92 | In a chapter of borrowed figures, the citation is the measurement | Recalled, not re-read | Check which quantity, arm, unit, and whether it was measured |
| 93 | A repair reasoned the way the book forbids | The book's rule was recalled | Hold a repair to the chapter's standard |
| 94 | A fix widens a claim; dependent sentences stay narrow | A finding names one sentence | Grep the narrow claim, not the new one |
| 95 | A fix that adds evidence adds unchecked counts | A count written from two lists, not their difference | Compute fix-round counts from the data |
| 96 | A figure right in one place, wrong in another | The source had two figures of one kind | Quote by qualifier |
| 97 | A pair of chapters contradict each other | Each disclaimed the other's half | Review the pair together |
| 98 | A count restated in apposition | The parallel phrase was written for rhythm | A quantity given twice is two claims |
| 99 | A term used outside its definition | The name carried authority | Re-read the definition row before shipping the sentence |

---

## 2. The audit of 2026-10-30

**Why it ran.** The owner found that chapter 45 had lost a measurement. The reason given was
scope; the real reason was the page count.

**What it did.** One fresh agent per chapter, given only the chapter's path. It found the
chapter's own row in the contents, rated each promise as taught, merely mentioned or absent, and
recomputed every number in chapters with worked arithmetic.

**What it found.** 44 of 44 chapters audited, none rated thin, none with content removed for
length. No arithmetic error in the recomputed numbers of chapters 8 to 44. Two patterns:
evidence stated without a source, and corrections that reached the body and not the back matter.

**What changed.** Three fixes: chapter 20 (a false claim that ten later chapters cited for
method), chapter 16 (a title, summary and answer that asserted what the body refused), and
chapter 32.

**Its stated limits.** The agents are the same model family as the author, so a shared blind
spot stays hidden. And with no non-scope list, some reported gaps were correct deferrals.

---

## 3. The entries that matter most for this book

| Subject | Entries | The most useful sentence, as the agent quoted it |
|---|---|---|
| Invented or unchecked numbers and output | 7, 22, 24, 41, 47, 55, 64, 71, 83, 85, 91, 95 | *"It is a measurement, and it goes in the file only by being copied out of a terminal."* (24) |
| Code and saved output going stale | 63, 64, 68, 72, 76, 88, 89 | *"For a program whose output is not reproducible, split the figures in two before writing a word of prose."* (63) |
| A fix applied in one place and surviving in another | 13, 15, 16, 34, 54, 62, 63, 69, 76, 84, 94, 96 | *"A figure outlives the sentence it was written in."* (62) |
| Gates that lied, cried wolf or checked nothing | 11, 17, 18, 22, 27, 28, 31, 35, 39, 41, 43, 51, 60, 61, 86, 87 | *"Prove a new gate by breaking something it should catch, every time, before believing a single CLEAN it prints."* (22) |
| Reviews | 3, 10, 21, 25, 26, 28, 38, 39, 42, 44, 57, 62, 65, 97 | *"But a passage written in response to a review has had one adversarial reading, not two, and the arithmetic does not care that it arrived late."* (38) |
| Scope and the stopping rule | 12, 20, 23, 44, 71, 76 | *"Reading a round count as a verdict on scope is how a sound chapter gets cut."* (76) |
| Mathematics, notation and arithmetic | 7, 8, 22, 25, 26, 34, 37, 39, 46, 50, 53, 60, 73, 77, 80, 83, 93, 94, 98 | *"Each is off in the last digit, each is invisible on a read-through, and each tells a reader doing exactly what the chapter asked that their own correct arithmetic disagrees with the book."* (22) |

**Three notes:**

- **Entry 63 is the closest lesson to this book's training labs**, and entry 67 adds: run twice
  and compare before writing.
- **Entry 39 matters most for a mathematics book**: the arithmetic gate skips every display
  equation, and reading LaTeX in the gate was considered and rejected.
- **Entries 25, 26 and 37 are about derivations**: an unstated condition, a fact wired to the
  wrong conclusion, and a conclusion wider than its steps.

---

## 4. Entries whose own example is a thing this book will teach

**Found by reading the ledger, not by the agent's report.** In each of these the finished book
got a point of deep learning wrong, or nearly wrong, and wrote down how. This book teaches the
same points at greater depth, so each is a mistake already made once on this exact ground.

| Entry | What went wrong there | Where this book meets it |
|---|---|---|
| 25 | "Attention is blind to word order" was proved by a swap that works only if the last position is left alone. And *"neither can anything built out of attention alone"* is false: the causal mask is defined by position, so masked attention is not order-blind | Chapter 36. Its row already says *"shown without the mask"*; the chapter must also state the last-position condition |
| 26 | *"Without the activation the stack collapses into one matrix."* The fact is true of two matrix multiplications. A transformer stack is not that: attention has a softmax in it. Doubling the input does not double the output | Chapter 5 teaches *"stacking lines gives only a line"*, which is true of the network there. **Chapter 37 must not carry that sentence over to the transformer block** |
| 37, 44 | "Writing out the steps works *because* the output is the model's scratchpad." The mechanism supports a claim about what the model *can* do. It does not support a claim that accuracy improves; that needs a measurement. The audit found the same claim asserted in a title, a summary and an answer after the body had refused it | Chapter 54, *Writing Out the Steps*. Its row measures the difference, which is the right design. The mechanism and the measurement must be kept as two claims |
| 34, and the audit's fix to chapter 20 | Four statistical claims were tested on data that could not refute them. *"Repeats never narrow the interval"* was false and ten chapters had cited it. And: *"two procedures that match to three decimals are usually one procedure"* | Chapter 14 owns seeds and spread, and every later comparison leans on it. **It is this book's chapter 20**: an error there is inherited by every lab |
| 46 | The key-value cache was said to cost nearly five times the model's weights. With keys and values shared across heads, as real systems do, it costs less than the weights. The qualifier added to protect the claim refuted it | Chapter 46 calculates the cache's memory. State the configuration the figure holds for |
| 47 | Generated data had a structure nobody put there (11 clusters, not 20), and the program's starting points gave away the answer it claimed to discover: seeded at random, it succeeded in 0 of 10 trials | Every lab on made-up data, and every lab with a seed: chapters 1, 4, 5, 14, 29, 33, 54 |
| 22, 53, 83 | Products of rounded figures printed with the unrounded answer; Python rounding 62.5 to 62; a ratio taken from two displayed figures | Every worked example. Part I is nothing else |
| The audit, chapter 8 | Cosine's range was stated as −1 to 1 and every vector in the chapter was non-negative, so −1 was never seen. *Transpose* was used before it was defined. One chapter wrote `ln` and a later one wrote `log` and called it the same thing. Matrix-times-vector was never worked, and a later chapter relied on it | Chapters 3, 10 and 29. Each of the four is a row for `LEDGER-TAUGHT.md` before chapter 3 is written |
| The audit, chapter 12 | The worked example used a middle layer twice the width, against the chapter's own stated range of two and a half to four times, which made a table row false of the example. A parameter share was given with no note that most current models use a different form of the layer | Chapter 37, which counts the block's parameters and names the two current variants |

## 5. Comparing two trained models: the entries on experiments

**Also found by reading.** The second half of the finished book measured things, and a dozen
entries are about how a measurement goes wrong while every number in it is real. This book
compares models in nearly every chapter from 14 onward.

| Entry | The lesson, in one line |
|---|---|
| 67 | A rank or a win whose margin is smaller than the run-to-run noise is not a result. Measure the noise first; print the scores beside the verdict |
| 78 | A difference you built in because you predicted it would not matter is a confound. If your reason is something the measurement could refute, add the third arm |
| 80 | A paired method needs a pairing that exists in the data. Sorting two groups and zipping them made an interval five times too narrow |
| 73, 77 | Resampling the data you have cannot say what more data would show. State the condition in the sentence, not in a note |
| 79 | More units are often cheap. But units added by the same recipe may not meet the definition the first ones met |
| 34 | Write down what a demonstration assumes, then run it with the assumption false |
| 86 | If the check and the thing it is scored against are the same test, the score is a definition |
| 87 | Ask of every assertion: what change would make it fail? If the answer is "none", it is not a test |
| 93 | A repair is held to the chapter's own standard. One repair of a statistical over-reach was itself one |
| 82 | An empty selection must return nothing, not 0.0. A zero that means "no data" looks like a measured zero |
| 45, 55, 66 | A program must compute the thing the sentence asserts. Ask of each strong sentence: which printed line is this? |

---

## 6. What that book tried and gave up, or found wrong

- **Page budgets as triggers** (12). Cancelled by the owner.
- **The stopping rule as first written** (76). "Errors in round 2 mean the chapter is too big"
  mis-fired on chapter 46. The findings must be sorted first.
- **Two reviews as always enough** (38, 44). A third, narrow pass was added for one class.
- **A gate on chapter citations** (42). It flagged 18 and all 18 were correct. It stays an aid.
- **Reading `\frac` in the arithmetic gate** (39). Rejected.
- **A word list derived from the contents** (18). Thirty false alarms.
- **A tolerance in place of a cause** (32, 36). Built on a wrong diagnosis, twice.
- **Batch edits written at the end** (15, 69). Replaced by `patch.py`, and it still recurred
  once.
- **Quoting exact output from a program that is not reproducible** (63).
- **Hand-written timestamps and hand page counts** (19, 23, 41).
- **Labs that sent the reader to find real articles** (20).

---

## 7. What the ledger has no lesson for, or only a near one

These are the things this book faces that the finished one did not. `../GATES.md` §3 gives a
rule for the first six.

- **Plots.** Nothing on a figure as evidence: where it came from, a stale plot after a re-run,
  a plot that disagrees with the prose.
- **Results that differ from run to run because a model was trained.** There are near lessons
  and no direct one. Entry 63 covers variance from calling a hosted model; entry 24's second
  instance says *"a seeded draw is not something you can reason your way to"*; entry 47 shows a
  starting point giving the answer away; entry 67 measures noise before quoting a margin.
  Nothing covers processor against graphics processor, or the reader's machine differing from
  the author's.
- **Long runs.** Entry 76 says a corrected program must be run again, and assumes a run is
  cheap.
- **Derivations.** No tool checks a line of algebra, a sign or an index. The only defence on
  record is a reviewer with a calculator (39).
- **Notation across chapters.** No entry and no gate. The audit found three cases and fixed
  none.
- **The order in which symbols and mathematics are introduced.** Entry 8 gives one grep per
  input and nothing more.
- **A sentence about how long a run takes**, or what hardware it needs.
- **The software environment**: library versions, and whether a data set can still be fetched.
- **A lab that sometimes fails to learn**: a loss that explodes, or a result of "not a number".
- **Whether the lab's own code is correct**: a check of a gradient, or a NumPy version agreeing
  with a PyTorch one.
- **Printed precision that differs between machines.**
- **The boundary gate is the other way round.** The finished book forbade deep-learning theory
  and gated on it. This book teaches it.
