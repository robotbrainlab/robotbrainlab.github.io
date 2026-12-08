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
| 1 | A function; a mean; a square; a subscript (`y_1`); the hat (`\hat{y}`) | mean squared error | |
| 2 | The derivative, from zero | derivative | `\frac{d`; `\lim` |
| 3 | Vectors, matrices, the dot product, the length of a vector, the transpose; the sum sign | dot product; transpose; matrix multiplication | `\mathbf`; `\begin{bmatrix}`; `\top`; `\lVert`; `\sum` |
| 4 | Partial derivatives; the gradient | partial derivative | `\partial`; `\nabla` |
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

- **The sum sign is given to chapter 3.** The first draft gave it to chapter 1, for mean
  squared error. Chapter 1 was then written without it: it writes the loss out with three
  dots, which a reader with school algebra can read, and keeps its new notation to a
  subscript and a hat. The sum sign arrives with the dot product, which is a sum.
  **Chapter 2 may not use it.**
- **The transpose is given to chapter 3.** The finished book used it before defining it (see
  *Do not*, below).
- **`\ln` and `\log` are one row.** The chapter that introduces the logarithm must choose one
  spelling and say that it has. See *Do not*.
- **Cosine has two rows**: the curve in chapter 17, and the pair with sine in chapter 36.
- **The word *gradient* is not looked for.** The first draft gave it to chapter 4. But
  `TOC.md` has chapter 2 teach *gradient descent* by that name, on one parameter, and a
  program cannot tell the name of the method from a use of the idea. Chapter 2 names the
  method and says that chapter 4 explains its first word. The reviewer checks that chapter
  2 and 3 do not use a gradient as a thing.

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

| Ch | Taught, in the words used | A later chapter must NOT |
|---|---|---|
| 1 | **The example**: six taxi trips, distance in and fare out, in `labs/ch01/trips.py`. **Terms**: example, input, label, supervised learning, function, model, parameter, slope, starting height, prediction, error (prediction minus label), square, mean, loss, mean squared error (MSE), training (also *fitting*), linear regression. **Symbols**: `x` input, `y` label, `ŷ` prediction, `w` slope, `b` starting height, `n` the number of examples, `L` the loss, a subscript for "which example". **The loss is written out with three dots, with no sum sign and no factor of 1/2.** **Found**: line A (0, 11) loss 21.99; line B (2, 3) loss 0.0567; best of 241,001 lines tried: slope 1.97, height 3.12, loss 0.0508. **The search is "trying values"**: the chapter never says how to find the bottom any other way. It shows the loss against the slope as a bowl, with the height held still | **Do not** say the search found *the* best line or *the* lowest loss: it found the best of the lines tried, and the chapter says so four times. **Do not** say the examples alone chose the numbers: the step of the search chose among them too. **Do not** call 2 and 3 the answer the search should have reached: the data were made from 2 and 3 and the best line found is not that one. **Do not** re-teach the mean, the square or the loss. **Do not** assume the reader has seen the sum sign, the word *weight* explained, the word *bias*, or a loss with 1/2 in it: chapter 1 promised chapter 5 for the first two. **Do not** say squared error is the only loss: chapter 1 names the absolute error in one sentence and points at chapter 10 |
| 2 | **The example**: chapter 1's six trips, with **the starting height held at 3.12 throughout**; only `w` moves. **Terms**: derivative, gradient descent, learning rate, update, converge, diverge. **Symbols**: `h` a small step, `dy/dx` and `dL/dw` ("d y by d x", stacked or on one line), `e` the error of one trip, `η` the learning rate, `w_new`. **The derivative is taught as the number a table of smaller steps settles on. There is no limit sign.** **Derived by multiplying out a square, with no chain rule**: the slope of `x²` is `2x`; the slope of one trip's squared error as `w` changes is `2ex`; the slope of the loss is the mean of those. **The loss still has no 1/2 and no sum sign.** **Found**: slope of the loss at `w = 1` is −42.0067 (measured −42.0045 at `h = 0.0001`); one update at a rate of 0.01 takes `w` from 1 to 1.4201; 20 updates end at 1.9694 from 1 and from 3. **Four rates on this bowl**: 0.001 slow, 0.01 arrives, 0.04 crosses the bottom every step and converges, 0.05 diverges. **The stopping rule is a fixed number of updates.** The lab's programs call `w` `w`; chapter 1's `loss.py` still calls it `slope` | **Do not** say gradient descent found the lowest loss of the line: it found, to four places, the bottom of one curve with the height held, and the chapter shows the loss falling again when the height is nudged. **Do not** say a zero or small slope proves a bottom: true of this bowl only, and the chapter points at chapter 18. **Do not** say the walk stopped because the ground was flat: it was told to take 20 updates. **Do not** quote 0.04 or 0.05 as good or bad learning rates in general: they belong to this bowl. **Do not** say what decides the threshold beyond "how quickly the slope grows away from the bottom, about 43 for each 1 of `w`": the second derivative is chapter 18's. **Do not** use *gradient* as a thing before chapter 4 gives it; chapter 2 gave only the method's name. **Do not** assume the chain rule, the limit sign, or any rule of differentiation beyond the square. **Do not** re-teach the derivative; chapter 4 builds the partial derivative on it. **Chapter 4 owes the reader**: both parameters moving at once, which chapter 2 said its test cannot be complete without |
| 3 | **The example**: the six trips again, now as arrays; and a second input, minutes (3, 5, 8, 10, 14, 20), in a 6 × 2 matrix `X` with prices `w = (1.5, 0.2)` and 2 to get in. Small matrices `A` (2 × 3), `B` (3 × 2), `C` and `D` (2 × 2). **Terms**: scalar, vector, elementwise, dot product, weighted sum, length, matrix, shape, transpose, matrix multiplication, NumPy, array, broadcasting. **Symbols**: bold lower case for a vector, bold capital for a matrix, `x_i` and `X_ij` (row then column), the dot, the sum sign with its three parts read aloud, double bars for length, a raised T for the transpose. **Conventions fixed for the book**: each row of a matrix is one example and each column one input; a vector beside a matrix is a column; the error is still prediction minus label. **Written as dot products**: chapter 1's loss is `e·e / n` and chapter 2's slope is `2(e·x)/n`; the model for every trip is `ŷ = Xw + b`. **Found**: `e·x = −126.02` at `w = 1`; length of line B's error vector 0.5831; `Xᵀe = (−23.7, −59.5)`, computed and named but not used. **Shape rule**: inside numbers match, outside numbers are the answer's shape. **Order**: shown to matter both where the shape changes (`AB` 2 × 2, `BA` 3 × 3) and where it does not (`CD` ≠ `DC`). **NumPy**: `*` is elementwise, `@` is the dot product and matrix product, `.T`, `.shape`; a vector's shape is `(6,)`, neither row nor column; broadcasting in two cases only, a scalar with an array and a vector across the rows of a matrix. **Timing**: one NumPy line against a plain Python loop over two lists, a million numbers, tens of times faster on one machine, given as a range | **Do not** quote a speed-up for NumPy as a fixed figure or as hundreds of times: the measured range was tens of times, for one machine and one way of writing the loop. **Do not** say broadcasting was taught as a rule: two cases were shown. **Do not** treat a NumPy vector of shape `(6,)` as a column; the chapter says it is not, and a later chapter that needs `(6, 1)` must say so. **Do not** say squared error is what training always shortens: the chapter says *with this loss*. **Do not** use the identity matrix, the inverse, the angle between vectors, the cosine, or any norm but the usual length as if given. **Do not** re-teach the dot product or the shape rule; point here. **Do not** call `ŷ = Xw + b` the same model as chapter 1's: it has a second input. **Chapter 4 owes the reader**: what `Xᵀe` is for |
