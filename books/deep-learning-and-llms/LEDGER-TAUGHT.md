# Ledger — what the reader has been given, and when

**Read this before writing any chapter. Search it for "Do not" and read every hit.**

It has three jobs, and a gate reads the first of them:

1. **Mathematics and symbols**: every piece of mathematics and every symbol, with the chapter
   that introduces it. `tools/verify-inputs.py` reads this table and fails a chapter that uses
   one earlier (`GATES.md` §3.5).
2. **Do not**: sentences a chapter must not write. Each one is a mistake the finished book
   already made on this same ground.
3. **What each finished chapter taught**: one row per closed chapter. Empty until chapter 1
   closes.

**Who teaches which concept is not restated here.** `TOC.md`, *Who owns what*, is the one
place that says it.

---

## Mathematics and symbols

**This is a first draft, made on 2026-12-07 from the `Maths:` entries in `TOC.md`, before any
chapter was written.** `GATES.md` §8 asks for exactly that. A chapter that needs a row changed
changes it here, says why in its record, and never works round the gate.

**How the gate reads a row.** The first column is the chapter that introduces the item. The
third column holds words, separated by `;`. The fourth holds LaTeX commands, each in
backticks, separated by `;`. A chapter with a smaller number than the first column fails if
it uses a word in its prose or a command in its mathematics.

**One exemption, and it is narrow.** A paragraph that names the owning chapter — *"chapter 7
gives the formula"* — is pointing forward, not using the thing, and passes.

**What is not in the third column, on purpose.** A word with an ordinary English meaning
cannot be checked by a program: *mean*, *function*, *square*, *slope*, *rank*, *normal*,
*independent*, *expected*. Those are in the second column only, and the completeness review
is what checks them. A gate that cries wolf is a gate nobody reads.

| Ch | What | Words the gate looks for | Commands the gate looks for |
|---|---|---|---|
| 1 | A function; a mean; a square; the sum sign | mean squared error | `\sum` |
| 2 | The derivative, from zero | derivative | `\frac{d`; `\lim` |
| 3 | Vectors, matrices, the dot product, the length of a vector, the transpose | dot product; transpose; matrix multiplication | `\mathbf`; `\begin{bmatrix}`; `\top`; `\lVert` |
| 4 | Partial derivatives; the gradient | partial derivative; gradient | `\partial`; `\nabla` |
| 5 | The exponential and the number e | exponential; sigmoid; tanh | `\exp`; `e^{`; `\tanh` |
| 7 | The chain rule; the derivative of the exponential | chain rule | |
| 9 | Probability, a distribution, expectation, independence | probability distribution; expectation; expected value; softmax | `\mathbb{E}`; `\Pr` |
| 10 | The logarithm and its derivative; likelihood; cross-entropy | logarithm; likelihood; cross-entropy | `\log`; `\ln` |
| 14 | Variance | variance | `\operatorname{Var}`; `\mathrm{Var}` |
| 16 | The standard deviation; the variance of a sum and of a product; the normal distribution | standard deviation; normal distribution | `\mathcal{N}`; `\sigma^2` |
| 17 | The cosine curve | cosine | `\cos` |
| 18 | The second derivative, curvature, convexity | second derivative; curvature; convex; convexity | `\frac{d^2` |
| 28 | Conditional probability; the probability of a sequence as a product | conditional probability; perplexity | `\mid`; `\prod` |
| 29 | The angle between two vectors | cosine similarity | |
| 36 | Sine and cosine as a pair; rotation | sine; rotation matrix | `\sin` |
| 43 | Power laws; logarithmic axes | power law; logarithmic axis; log-log | |
| 51 | The rank of a matrix | low-rank; rank of a matrix | `\operatorname{rank}` |
| 52 | The probability that one of two things is preferred; a distance between two distributions | KL divergence; Kullback | `D_{\mathrm{KL}}` |

**Four choices in that table are mine, and `TOC.md` does not make them:**

- **The sum sign is given to chapter 1.** Mean squared error needs it, and school algebra does
  not include it.
- **The transpose is given to chapter 3.** The finished book used it before defining it (see
  *Do not*, below).
- **`\ln` and `\log` are one row.** The chapter that introduces the logarithm must choose one
  spelling and say that it has. See *Do not*.
- **Cosine has two rows**: the curve in chapter 17, and the pair with sine in chapter 36.

---

## Do not

Each row comes from the finished book's defect ledger or its audit, read in full on
2026-12-07. `docs/LEDGER-DIGEST.md` §4 has the entry numbers; read the entry itself before
acting on a row.

| Chapter | Do not | Why |
|---|---|---|
| 3 | **Do not** use the transpose before the sentence that defines it | The finished book's chapter 8 did (the audit) |
| 3 | **Do not** leave matrix-times-vector unworked. Work it with numbers | A later chapter of the finished book relied on it and it had never been shown (the audit) |
| 3, 29 | **Do not** state a range the examples never reach. If cosine runs from −1 to 1, show a vector pair that gives a negative value | Every vector in the finished book's chapter was non-negative, so −1 was never seen (the audit) |
| 10 | **Do not** write `ln` in one chapter and `log` in another and call them the same thing. Choose one and say so | The audit |
| 5, 37 | **Do not** carry *"stacking lines gives only a line"* to the transformer block. It is true of chapter 5's network. Attention has a softmax in it | Ledger entry 26 |
| 36 | **Do not** say attention is blind to word order without the two conditions: the mask is off, and the claim is about each word's own output | Ledger entry 25. Masked attention is not order-blind |
| 14 | **Do not** state a rule about seeds or spread that was only run on data which could not refute it | Ledger entry 34. Ten chapters of the finished book cited a false one |
| 37 | **Do not** let the worked example break the chapter's own stated range for the feed-forward width | The audit, chapter 12 |
| 46 | **Do not** give the cache's memory without the configuration it holds for | Ledger entry 46: the qualifier refuted the claim |
| 54 | **Do not** write that writing out the steps *improves accuracy because* the output is a scratchpad. The mechanism says what the model can do. The improvement is a measurement | Ledger entries 37 and 44 |
| every lab on made-up data | **Do not** trust generated data to hold the structure you meant. Check it by the measure the program uses | Ledger entry 47 |
| every worked example | **Do not** print a product of rounded figures with the unrounded answer | Ledger entries 22, 53 and 83 |

---

## What each finished chapter taught

**Empty.** No chapter is written. The first row is added when chapter 1 closes.

| Ch | Taught, in the words used | A later chapter must NOT |
|---|---|---|
