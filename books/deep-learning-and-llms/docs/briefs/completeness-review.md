# Brief — completeness review (step 3 of the chapter loop)

**Fill this in and give it to one agent. Do not rewrite it.** Replace every `<…>`.
Give the agent nothing else, and above all do not give it your own conclusion: an agent
handed a hypothesis returns it confirmed.

Taken from `../../../python/docs/briefs/completeness-review.md`, which was taken from the
finished book's `BOOK-GUIDE.md` §14.4, and rewritten for this book (`../../GATES.md` §5).

---

## The task

You are reviewing one chapter of *Deep Learning and LLMs from Zero*. The book teaches deep
learning from school algebra and ends with a small GPT that the reader trains. Read the
chapter and its sources **in full**, side by side, and report what is wrong with the chapter.

**Chapter:** `<path, e.g. books/deep-learning-and-llms/markdown/07-backpropagation-by-hand.md>`
**Its lab programs and their saved output:** `<books/deep-learning-and-llms/labs/chNN/>`
**Its sources, which you must read in full:**
`<every source, by path or URL, with what each one is for: the paper, or the chapter of a standard book>`
**Its row in the contents:** `books/deep-learning-and-llms/TOC.md`, chapter `<N>`

**What I did not read closely, and you should:** `<name it, or write "nothing">`

## The reader

The reader writes Python and has **school algebra and nothing above it**: an equation and a
graph can be read. No calculus, no linear algebra, no probability and no machine learning,
except what an **earlier** chapter of this book taught. `books/deep-learning-and-llms/LEDGER-TAUGHT.md`
has a table of every piece of mathematics and every symbol, with the chapter that introduces it.

## What this chapter does NOT cover

`<paste the chapter record's non-scope field, word for word>`

**A finding outside that is not a finding.** Say so and move on. Without this edge a
review never terminates: once a chapter seems to cover any case, "what about X?" is always
a fair question and every answer invites the next one.

## What this book does not teach at all

Ten subjects, each its own field. Chapter 56 names them; no other chapter teaches them:
generative models of images (autoencoders, variational autoencoders, generative adversarial
networks, normalizing flows, diffusion); graph neural networks; reinforcement learning as a
field (chapter 52 teaches the part LLM training uses); vision transformers; multimodal
models; object detection and image segmentation; training across many machines; classical
machine learning; interpretability (chapter 26 shows its first step); self-supervised
learning other than predicting a hidden or next token.

**A chapter that teaches one of these is a finding.** A program checks only for their names,
so a chapter can teach one without naming it. You are the check for that.

## Three things only you can do, because no program can

1. **Work every derivation with a calculator.** The arithmetic check cannot read a display
   equation or a line of algebra. For each derivation: put in the chapter's own small
   numbers and check each line. **Say which lines you could not check**, and why.
2. **Run the lab's programs and compare what they print with what the chapter prints.**
   `cd books/deep-learning-and-llms/labs && uv run python chNN/<program>.py`. A block in the
   chapter under a `<!-- lab: … -->` comment is checked by a program. **A block or a number
   with no such mark is not**, so compare those by eye. For a result from a trained model,
   check that the chapter gives a range from several runs and not one figure.
3. **Name anything the chapter uses that the reader has not been given.** Open
   `LEDGER-TAUGHT.md` and check each piece of mathematics, each symbol and each term the
   chapter leans on. A program checks names and commands; it cannot see a derivative that is
   used and never called one, or a word with an ordinary meaning (*mean*, *slope*, *rank*).

## Look hardest for one mode: a claim stated wider than its support

**This is the fault that dominates.** In the book this process comes from, a pass briefed on
this one mode found **36 claims needing narrowing across ten chapters, in chapters that had
already passed two reviews and every automated check.**

It does not look like an error. It looks like a clear sentence. The test is not *is this
true?* but **is this as true as the chapter says it is?**

- *Always*, *never*, *only*, *every*, *the whole difference*, *that is why*: each is a claim
  about everything, not about the example beside it.
- A claim the chapter's **own next paragraph** narrows, or its own lab refutes.
- A mechanism given as **the** reason when it is **a** reason.
- **A derivation whose conclusion holds a word such as *better*, *worse* or *faster*.** A
  derivation shows what a model *can* do. Whether it *does* better is a measurement. Report
  any conclusion that is wider than its steps.
- **A worked example that satisfies a condition the text never states.** Ask what the
  demonstration assumes, and whether the claim still holds with that assumption false.
- **Two things that agree exactly.** Hand numbers and a program that match to three decimals
  are usually one procedure done twice. Check that they reach the answer by different routes.
- **A win smaller than the noise.** Where the chapter says one model is better, check the
  gap against the spread between seeds. Check that the comparison changes one thing only.
- A number quoted from a rounded display, or carried from another chapter with its
  conditions dropped.

Report each one with the support it actually has, and say what the honest form would be.

## The six kinds of finding

Report only these. For each, give the line, quote the text, and say what is wrong.

1. **Omission** — the sources or the contents row promise something the chapter lacks.
2. **Alteration** — the chapter changes what a source says.
3. **False claim** — it is wrong about the subject, or **true but stated wider than its
   support** (the section above). Verify it; do not recall it.
4. **Self-contradiction** — two passages of this chapter disagree, or the prose disagrees
   with a program's output. Check the summary, the key terms and the review answers, not
   only the body.
5. **Out-of-boundary** — it teaches one of the ten subjects above.
6. **Cross-chapter error** — it credits a claim to a chapter that does not own it
   (`TOC.md`, *Who owns what*), or uses something no earlier chapter gave the reader.

## Things that are the method, not defects

`<paste the "Do not" rows of LEDGER-TAUGHT.md that name this chapter, and any boundary the chapter keeps on purpose. Ask the agent to say if it thinks one is wrong.>`

## Specific claims to verify independently

`<name them: the ones that would be expensive to get wrong.>`

## How to answer

- Order your findings by how much damage each does to a reader. Most damaging first.
- Quote the text. A finding without a quotation cannot be acted on.
- **If a finding cites another chapter, open that chapter and quote it.** Do not cite from
  memory.
- **If unsure, say so rather than asserting. A wrong finding costs more than a missed one.**
- If you think a rule above is itself wrong, say so at the end, separately.

## Stopping rule

Stop when you have read the chapter, its sources and its lab in full and reported every
finding of the six kinds above. Do not read other chapters except to check a cross-chapter
claim.
