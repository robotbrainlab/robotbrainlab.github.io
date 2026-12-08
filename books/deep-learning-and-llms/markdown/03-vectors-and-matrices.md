# Vectors and Matrices

This chapter is a vocabulary lesson, and it pays for itself at once. Chapters 1 and 2 did
their sums one trip at a time, inside a loop. Here the same sums are done on all six trips
in one line, and by the end you will be able to read a formula with bold letters in it, say
what shape each letter is, and work it out by hand.

*The problem.* The formulas I meet are full of bold letters and grids of numbers, and that
is where I stop reading.

*The question.* What are the bold letters and the grids, and which few operations on them
is everything else built from?

## The Short Answer

In this book, and in most textbooks, a bold lower-case letter is a list of numbers treated
as one thing. It is called a *vector*. A bold capital letter is a grid of numbers. It is called a *matrix*.

Three operations carry most of the arithmetic in this book.

1. Do the same thing to every number in a list.
2. Multiply two lists slot by slot and add up the results. This is the *dot product*.
3. Take a dot product for every row of a grid. This is a matrix times a vector, the
   simplest case of *matrix multiplication*.

You have done the first two already. Chapter 1's loss and chapter 2's slope were both built
from them, one trip at a time. This chapter gives them their names and their notation, and
then a tool that does each of them in a single line.

## A Vector Is a List of Numbers

Chapter 1 had six trips. Their distances are six numbers:

```{=latex}
\[ \mathbf{x} = (1,\ 2,\ 3,\ 4,\ 6,\ 8) \]
```

Put those six numbers in a fixed order, treat them as one thing, and you have a
**vector**. The bold letter `\(\mathbf{x}\)`{=latex} is the whole list. A single number in
it is written without the bold, with a small number below the line to say which one:
`\(x_1 = 1\)`{=latex} and `\(x_5 = 6\)`{=latex}. That small number is the same subscript
chapter 1 used for "which trip".

A plain single number, to tell it apart from a vector, is called a **scalar**. The slope
`\(w\)`{=latex} and the starting height `\(b\)`{=latex} are scalars. So is
`\(x_5\)`{=latex}.

Two things about a vector matter everywhere.

**The order is fixed, and it carries the meaning.** The third distance belongs with the
third fare. Shuffle one list and not the other and every sum that pairs them goes wrong.

**Two vectors can only be combined slot by slot if they have the same number of slots.**
Six distances go with six fares. They do not go with five.

The fares make a second vector, and its letter is `\(\mathbf{y}\)`{=latex}:

```{=latex}
\[ \mathbf{y} = (5.2,\ 6.8,\ 9.1,\ 11.3,\ 14.6,\ 19.0) \]
```

> **Note:** You will hear a vector of six numbers called *six-dimensional*. That word
> suggests six directions in space, which nobody can picture. Here it means six slots in a list and
> nothing more. A model said to work "in 768 dimensions" is handling lists of 768 numbers.

## The Same Thing to Every Number

The first operation is the simplest. A scalar times a vector multiplies every slot. A
scalar added to a vector is added to every slot. One vector minus another subtracts slot by
slot.

That is enough to write chapter 1's whole model for all six trips at once. Line B was "2
for each kilometre, plus 3":

```{=latex}
\[ \hat{\mathbf{y}} = 2\mathbf{x} + 3 \qquad\qquad \mathbf{e} = \hat{\mathbf{y}} - \mathbf{y} \]
```

Read the first as: double every distance, then add 3 to each. `\(\hat{\mathbf{y}}\)`{=latex}
is bold because it is now six predictions, not one. Read the second as: take each fare away
from its prediction. `\(\mathbf{e}\)`{=latex} is the vector of six errors.

Here it is with the numbers, as the lab's first program prints it. Each line is one vector.

<!-- lab: ch03/vectors.py lines=3-8 -->
```text
km                1.00    2.00    3.00    4.00    6.00    8.00
2 x km            2.00    4.00    6.00    8.00   12.00   16.00
2 x km + 3        5.00    7.00    9.00   11.00   15.00   19.00
fare              5.20    6.80    9.10   11.30   14.60   19.00
error            -0.20    0.20   -0.10   -0.30    0.40    0.00
error x error     0.04    0.04    0.01    0.09    0.16    0.00
```

This is chapter 1's table for line B, turned on its side. Each column of that table is a
row here. The last row multiplies the error vector by itself, slot by slot, which squares
every error.

An operation that works slot by slot like this is called **elementwise**. Adding,
subtracting and multiplying by a scalar are all elementwise. So is the last row, which
multiplies the error vector by itself one slot at a time. Each gives back a vector of the
same size. Formulas have no single agreed sign for multiplying two vectors slot by slot,
so this book says it in words when it needs it.

## The Dot Product

The second operation takes two vectors and gives back *one number*. Multiply them slot by
slot, as before, and then add up the results. That is the **dot product**, written with a
dot between the two letters: `\(\mathbf{a} \cdot \mathbf{b}\)`{=latex}.

You have already computed one. Chapter 2's slope of the loss needed "the error times the
distance" for each trip, added up. Here it is again at `\(w = 1\)`{=latex}, with the
starting height at 3.12:

<!-- lab: ch03/vectors.py lines=15-17 -->
```text
error at w = 1   -1.08   -1.68   -2.98   -4.18   -5.48   -7.88
error x km       -1.08   -3.36   -8.94  -16.72  -32.88  -63.04
error . km         = -126.02
```

The second line is the elementwise product. Adding its six numbers gives
[−126.02]{.lab from="ch03/vectors.py:dot-e-km"}, and that one number is
`\(\mathbf{e} \cdot \mathbf{x}\)`{=latex}.

### The Sum Sign

Until now this book has written a sum out with three dots in the middle. There is a symbol
that says the same thing, and from here on the book uses it:

```{=latex}
\[ \mathbf{a} \cdot \mathbf{b} = a_1b_1 + a_2b_2 + \dots + a_nb_n = \sum_{i=1}^{n} a_i b_i \]
```

The symbol `\(\sum\)`{=latex} is a capital Greek S, for *sum*. It is four instructions in
one mark.

- The symbol itself says: add up.
- Below it, `\(i = 1\)`{=latex} says: start a counter `\(i\)`{=latex} at 1.
- Above it, `\(n\)`{=latex} says: the last value of the counter is `\(n\)`{=latex}, and
  slot `\(n\)`{=latex} is added too.
- Beside it, `\(a_i b_i\)`{=latex} says what to add each time: slot `\(i\)`{=latex} of
  `\(\mathbf{a}\)`{=latex} times slot `\(i\)`{=latex} of `\(\mathbf{b}\)`{=latex}.

It is a loop, written by a mathematician. With it, the two formulas of the last two
chapters fit in a line each:

```{=latex}
\[ L = \frac{1}{n}\sum_{i=1}^{n} e_i^2 = \frac{\mathbf{e} \cdot \mathbf{e}}{n}
   \qquad\qquad
   \frac{dL}{dw} = \frac{2}{n}\sum_{i=1}^{n} e_i x_i = \frac{2\,(\mathbf{e} \cdot \mathbf{x})}{n} \]
```

On the left is chapter 1's loss. The sum of the squared errors is the error vector dotted
with itself. On the right is chapter 2's slope: twice the dot product of the errors and
the distances, divided by the number of trips.

Check both against what you already know.

<!-- lab: ch03/vectors.py lines=10-12 -->
```text
error . error      = 0.34
sum(error x error) = 0.34
loss of line B     = 0.0567
```

The loss of line B is [0.0567]{.lab from="ch03/vectors.py:loss-B"}, which is chapter 1's
figure. And the slope at `\(w = 1\)`{=latex} is twice −126.02, divided by 6:

<!-- lab: ch03/vectors.py lines=18-18 -->
```text
slope of the loss  = -42.0067
```

That is chapter 2's [−42.0067]{.lab from="ch03/vectors.py:slope-at-1"}.

### What a Dot Product Is For

A dot product is a **weighted sum**. Each number in one vector is multiplied by the number
beside it in the other, so one vector says *how much each slot counts* and the other says
*how much there is in each slot*.

That is exactly what a model with more than one input needs. Suppose the taxi charged for
time as well as distance: 1.5 for each kilometre and 0.2 for each minute. A trip of 3 km
that took 8 minutes then costs `\(1.5 \times 3 + 0.2 \times 8 = 6.1\)`{=latex}, before the
charge for getting in. Put the two prices in one vector and the two measurements in another
and that sum is a dot product:

```{=latex}
\[ \mathbf{w} \cdot \mathbf{x} = w_1x_1 + w_2x_2 \]
```

This is where a dot product sits inside a neural network. The neuron of chapter 5 begins
by taking one, between its inputs and its own parameters. Chapter 34's attention uses one
as a score for how well two vectors match.

Two facts are worth knowing about it now.

**The order does not matter.** `\(\mathbf{a} \cdot \mathbf{b}\)`{=latex} and
`\(\mathbf{b} \cdot \mathbf{a}\)`{=latex} are the same number, because each product
`\(a_ib_i\)`{=latex} is the same either way round.

**The two vectors must have the same number of slots.** There is no dot product of six
numbers with five.

## The Length of a Vector

Dot a vector with itself and you get the sum of its squares. Take the square root of that
and you have the **length** of the vector, written with double bars:

```{=latex}
\[ \lVert \mathbf{a} \rVert = \sqrt{\mathbf{a} \cdot \mathbf{a}} = \sqrt{a_1^2 + a_2^2 + \dots + a_n^2} \]
```

It is called a length because for two numbers it is one. Walk 3 steps east and 4 steps
north and you are `\(\sqrt{3^2 + 4^2}\)`{=latex} steps from where you started, which is 5.
That is the rule for the long side of a right-angled triangle, from school. The formula
above is the same rule with more slots.

For line B's error vector:

<!-- lab: ch03/vectors.py lines=13-13 -->
```text
length of error    = 0.5831
```

So the six errors of line B, taken as one vector, have a length of
[0.5831]{.lab from="ch03/vectors.py:length-B"}. The loss can be said in these words too: it
is the squared length of the error vector, divided by the number of trips. **Training with
this loss makes the error vector short.**

> **Note:** The field calls this length the *Euclidean norm* or the *L2 norm*, and often
> just the *norm*. There are other norms, which measure size in other ways. When a text
> says "the norm" and nothing more, it nearly always means this one: the square root of the
> sum of the squares. And beware one clash: in Python, `len()` of a list counts how many numbers are in it. That is
> a different thing from this length.

## A Matrix Is a Grid of Numbers

One list was enough while each trip had one input. Give each trip two inputs, its distance
and the minutes it took, and the inputs no longer fit in a list. They need a grid, with a
row for each trip and a column for each kind of input:

```{=latex}
\[ \mathbf{X} = \begin{bmatrix} 1 & 3 \\ 2 & 5 \\ 3 & 8 \\ 4 & 10 \\ 6 & 14 \\ 8 & 20 \end{bmatrix} \]
```

A grid of numbers is a **matrix**, and its letter is a bold capital. The first column is
the six distances from before. The second column is new and made up: how many minutes each
trip took.

The **shape** of a matrix is its number of rows and its number of columns, in that order.
This one is 6 by 2, written 6 × 2. One number in it is named by its row and then its
column: `\(X_{32} = 8\)`{=latex} is row 3, column 2, the minutes of the third trip.

This layout is a habit of the field, and this book keeps it throughout: **each row is one
example, and each column is one input.**

A vector can be seen as a matrix too, with one column. When a vector stands next to a
matrix in a formula, that is how it is treated: as a column.

## A Matrix Times a Vector

Now the third operation. Take the prices from before as a vector,
`\(\mathbf{w} = (1.5,\ 0.2)\)`{=latex}: 1.5 for a kilometre and 0.2 for a minute.

To multiply the matrix `\(\mathbf{X}\)`{=latex} by the vector `\(\mathbf{w}\)`{=latex},
take the dot product of *each row* of `\(\mathbf{X}\)`{=latex} with
`\(\mathbf{w}\)`{=latex}. Six rows give six dot products, so the answer is a vector of six
numbers.

<!-- lab: ch03/matrix.py lines=11-17 -->
```text
X @ w, one row at a time:
    1 x 1.5 +  3 x 0.2 =   2.1
    2 x 1.5 +  5 x 0.2 =   4.0
    3 x 1.5 +  8 x 0.2 =   6.1
    4 x 1.5 + 10 x 0.2 =   8.0
    6 x 1.5 + 14 x 0.2 =  11.8
    8 x 1.5 + 20 x 0.2 =  16.0
```

Every line is one trip: its two inputs, each times its price, added. Add 2 to each for
getting in, and those are six predictions. Take the fares away and those are six errors.

<!-- lab: ch03/matrix.py lines=18-21 -->
```text
X @ w + b, shape (6,):
       4.1     6.0     8.1    10.0    13.8    18.0
error, shape (6,):
      -1.1    -0.8    -1.0    -1.3    -0.8    -1.0
```

The first prediction is [4.1]{.lab from="ch03/matrix.py:first-prediction"}: 2.1 from the
first row above, plus 2. In symbols, the model for every trip at once is one short line:

```{=latex}
\[ \hat{\mathbf{y}} = \mathbf{X}\mathbf{w} + b \]
```

Two bold letters written side by side, with nothing between them, mean this kind of
multiplication. Compare it with chapter 1's `\(\hat{y} = wx + b\)`{=latex}. It is the same
rule with a second input: each input times its price, plus the charge for getting in. And
one prediction became six.

Notice that the order changed. Chapter 1 wrote the parameter first, and here the matrix of
inputs comes first. With plain numbers the order made no difference. With a matrix it
does, because each row of `\(\mathbf{X}\)`{=latex} has to meet `\(\mathbf{w}\)`{=latex}.
The next sections show why.

**The shapes have to fit.** Each row of `\(\mathbf{X}\)`{=latex} has two numbers, so
`\(\mathbf{w}\)`{=latex} must have two. The answer has one number for each row of
`\(\mathbf{X}\)`{=latex}. A 6 × 2 matrix times a vector of 2 gives a vector of 6.

## The Transpose

One small operation is needed before the last big one. The **transpose** of a matrix turns
its rows into columns and its columns into rows. It is written with a small raised T:
`\(\mathbf{X}^{\top}\)`{=latex}. The first row of `\(\mathbf{X}\)`{=latex} becomes the
first column of `\(\mathbf{X}^{\top}\)`{=latex}, the second row becomes the second column,
and so on. A 6 × 2 matrix becomes a 2 × 6 one.

<!-- lab: ch03/matrix.py lines=23-25 -->
```text
X transposed, shape (2, 6):
       1.0     2.0     3.0     4.0     6.0     8.0
       3.0     5.0     8.0    10.0    14.0    20.0
```

The six distances were a column of `\(\mathbf{X}\)`{=latex}. In the transpose they are a
row.

That is useful at once. Multiplying a matrix by a vector takes one dot product for each
*row*. So multiplying the transpose by the error vector takes one dot product for each
*column* of the original: the errors with the distances, and the errors with the minutes.

<!-- lab: ch03/matrix.py lines=26-27 -->
```text
X transposed @ error, shape (2,):
     -23.7   -59.5
```

The first number, −23.7, is `\(\mathbf{e} \cdot \mathbf{x}\)`{=latex} for this model: the
dot product of the errors and the distances, which is the quantity chapter 2's slope was
built from. The second is the same thing for the minutes. One line of notation,
`\(\mathbf{X}^{\top}\mathbf{e}\)`{=latex}, produced both. Chapter 4 picks this up.

## A Matrix Times a Matrix

The last operation is the one the others were leading to. To multiply a matrix
`\(\mathbf{A}\)`{=latex} by a matrix `\(\mathbf{B}\)`{=latex}, take the dot product of
*every row* of `\(\mathbf{A}\)`{=latex} with *every column* of `\(\mathbf{B}\)`{=latex}.
Each dot product goes where its row and its column meet. This is **matrix
multiplication**.

Take two small matrices:

```{=latex}
\[ \mathbf{A} = \begin{bmatrix} 2 & 0 & 1 \\ 1 & 3 & 0 \end{bmatrix}
   \qquad
   \mathbf{B} = \begin{bmatrix} 1 & 2 \\ 0 & 1 \\ 4 & 0 \end{bmatrix} \]
```

`\(\mathbf{A}\)`{=latex} is 2 × 3 and `\(\mathbf{B}\)`{=latex} is 3 × 2. The top-left
number of the answer comes from row 1 of `\(\mathbf{A}\)`{=latex}, which is (2, 0, 1), and
column 1 of `\(\mathbf{B}\)`{=latex}, which is (1, 0, 4):

```{=latex}
\begin{align*}
\text{row 1, column 1} &= 2 \times 1 + 0 \times 0 + 1 \times 4 = 6 \\
\text{row 1, column 2} &= 2 \times 2 + 0 \times 1 + 1 \times 0 = 4 \\
\text{row 2, column 1} &= 1 \times 1 + 3 \times 0 + 0 \times 4 = 1 \\
\text{row 2, column 2} &= 1 \times 2 + 3 \times 1 + 0 \times 0 = 5
\end{align*}
```

Two rows and two columns make four dot products, so the answer is a 2 × 2 matrix. The
lab's program agrees:

<!-- lab: ch03/matrix.py lines=36-38 -->
```text
A @ B, shape (2, 2):
       6.0     4.0
       1.0     5.0
```

### The Shape Rule

A row of `\(\mathbf{A}\)`{=latex} and a column of `\(\mathbf{B}\)`{=latex} have to be the
same size, or there is no dot product to take. A row of `\(\mathbf{A}\)`{=latex} has as
many numbers as `\(\mathbf{A}\)`{=latex} has columns. A column of `\(\mathbf{B}\)`{=latex}
has as many as `\(\mathbf{B}\)`{=latex} has rows. So:

```text
  (2 x 3) times (3 x 2)  gives  (2 x 2)
       ^         ^
       these two must match

  the answer takes the two outside numbers
```

**The inside numbers must match, and the outside numbers are the shape of the answer.**
That rule earns its place because it lets you check a formula without computing
anything. A matrix times a vector is the same rule: (6 × 2) times a
column of 2, which is (2 × 1), gives (6 × 1), a column of 6.

### The Order Matters

With plain numbers, 3 × 4 and 4 × 3 are the same. With matrices the two orders usually
give different answers. Multiply the
same two the other way round and the shapes are (3 × 2) times (2 × 3). The inside numbers
match, so it is allowed, and the answer is 3 × 3:

<!-- lab: ch03/matrix.py lines=39-42 -->
```text
B @ A, shape (3, 3):
       4.0     6.0     1.0
       1.0     3.0     0.0
       8.0     0.0     4.0
```

`\(\mathbf{A}\mathbf{B}\)`{=latex} was a 2 × 2 matrix. `\(\mathbf{B}\mathbf{A}\)`{=latex}
is a 3 × 3 one. They are not even the same shape. And some products are not allowed at
all:

<!-- lab: ch03/matrix.py lines=44-44 -->
```text
A @ A is refused: (2, 3) cannot go with (2, 3)
```

A row of `\(\mathbf{A}\)`{=latex} has three numbers and a column of
`\(\mathbf{A}\)`{=latex} has two, so `\(\mathbf{A}\)`{=latex} cannot be multiplied by
itself.

The order matters even when the shapes stay the same. Take two 2 × 2 matrices:

```{=latex}
\[ \mathbf{C} = \begin{bmatrix} 1 & 2 \\ 0 & 1 \end{bmatrix} \qquad \mathbf{D} = \begin{bmatrix} 1 & 0 \\ 3 & 1 \end{bmatrix} \]
```

Both orders are allowed, and both give a 2 × 2 answer. They are not the same answer:

<!-- lab: ch03/matrix.py lines=46-51 -->
```text
C @ D, shape (2, 2):
       7.0     2.0
       3.0     1.0
D @ C, shape (2, 2):
       1.0     2.0
       3.0     7.0
```

The top-left number is 1 × 1 + 2 × 3 = 7 one way, and 1 × 1 + 0 × 0 = 1 the other.

> **Warning:** There are now two different ways to multiply, and they are easy to confuse.
> In the mathematics, *elementwise* multiplication needs two things of the same shape, and
> multiplies each slot with its partner. *Matrix* multiplication needs the inside numbers to match and takes dot products.
> When a formula puts two bold letters side by side, it means matrix multiplication.

Chapter 6 computes a whole network as a chain of these products.

## NumPy: The Loop Disappears

Every sum in chapters 1 and 2 was a Python loop over six trips. **NumPy** is the Python
package that does these operations on a whole vector or matrix in one call. Its list of
numbers is called an **array**.

Here is chapter 1's loss and chapter 2's slope, each written both ways. First with a loop:

<!-- lab-source: ch03/loops.py lines=8-23 -->
```python
def loss_loop(w, b):
    """Chapter 1's loss: one trip at a time."""
    total = 0.0
    for km, fare in zip(KM, FARE):
        error = w * km + b - fare
        total += error ** 2
    return total / len(KM)


def slope_loop(w, b):
    """Chapter 2's slope of the loss: one trip at a time."""
    total = 0.0
    for km, fare in zip(KM, FARE):
        error = w * km + b - fare
        total += 2 * error * km
    return total / len(KM)
```

And then without one:

<!-- lab-source: ch03/loops.py lines=26-39 -->
```python
km = np.array(KM)
fare = np.array(FARE)


def loss_vector(w, b):
    """The same loss: all six trips in each line."""
    error = w * km + b - fare
    return error @ error / len(km)


def slope_vector(w, b):
    """The same slope: all six trips in each line."""
    error = w * km + b - fare
    return 2 * (error @ km) / len(km)
```

Read the second version against the formulas. `w * km + b - fare` is
`\(\hat{\mathbf{y}} - \mathbf{y}\)`{=latex}, for all six trips. `error @ error` is
`\(\mathbf{e} \cdot \mathbf{e}\)`{=latex}. The loop has gone, and what is left reads like
the mathematics.

| In a formula | In NumPy | What it does |
|---|---|---|
| `\(2\mathbf{x} + 3\)`{=latex} | `2 * x + 3` | The same thing to every number |
| `\(\mathbf{a} \cdot \mathbf{b}\)`{=latex} | `a @ b` | The dot product of two vectors |
| `\(\mathbf{X}\mathbf{w}\)`{=latex} | `X @ w` | A matrix times a vector |
| `\(\mathbf{A}\mathbf{B}\)`{=latex} | `A @ B` | A matrix times a matrix |
| `\(\mathbf{X}^{\top}\)`{=latex} | `X.T` | The transpose |
| rows × columns | `X.shape` | The shape |

Both versions give the same numbers:

<!-- lab: ch03/loops.py lines=1-4 -->
```text
                         with a loop   without
loss of line B                0.0567    0.0567
slope at w = 1              -42.0067  -42.0067
the two ways agree: True
```

Three things about NumPy catch out everybody once.

**`*` is elementwise and `@` is the dot product.** `error * error` is six numbers.
`error @ error` is one. The Warning above, in code.

**A vector's shape has a comma in it.** The six distances have the shape `(6,)`. That is
how Python writes a shape that holds one number only: there are six numbers, and that is
all there is to say. A matrix has two numbers in its shape, such as `(6, 2)`. A NumPy vector
of shape `(6,)` is neither a row nor a column, and it is not the same thing as a matrix of
shape `(6, 1)`. Where the mathematics says "a column of 6", the arrays of this chapter print `(6,)`.

**A scalar is stretched to fit.** In `2 * km + 3`, the 3 is one number and `2 * km` is six.
NumPy adds the 3 to every slot, as if it had been copied six times. This is called
**broadcasting**. It is why the formula `\(2\mathbf{x} + 3\)`{=latex} can be typed as it is
written. NumPy stretches more than scalars. It will also stretch a vector across every row
of a matrix, when the vector has as many numbers as a row does. Step 5 of the lab runs
into that on purpose.

### Why It Is Worth It

There are two reasons to write it this way. The first you have seen: the code looks like
the formula, so there is less to get wrong.

The second is speed. The loop did not really vanish. It moved inside NumPy, where it is
run by fast code that was prepared in advance, and not read one line at a time as Python
is. For six numbers that makes no difference you could notice. For a million it does. The
lab's last program takes the dot product of two vectors of a million numbers each, both
ways, five times. The loop is plain Python over two lists, like the one above:

<!-- lab: ch03/speed.py lines=1-7 -->
```text
a dot product of 1,000,000 numbers, five times each way
  run 1: loop 0.0183 s, one line 0.00022 s,   84 times faster
  run 2: loop 0.0186 s, one line 0.00023 s,   79 times faster
  run 3: loop 0.0183 s, one line 0.00039 s,   47 times faster
  run 4: loop 0.0186 s, one line 0.00034 s,   54 times faster
  run 5: loop 0.0184 s, one line 0.00025 s,   75 times faster
the two answers agree: True
```

In those five runs the one-line version was between
[47 and 84]{.lab from="ch03/speed.py:speedup"} times faster. That figure is a timing, so
it is not exact: it changes from run to run, as the five rows show, it will be different
on your machine, and it depends on how the loop is written. But it is not a matter of a
few per cent. On this machine one line of arithmetic ran tens of times faster than the
loop.

## Lab: Six Trips Without a Loop

Allow forty minutes. You need Python and `uv`. Every file you write goes in one new folder.

**Step 1.** Make the folder, and save this as `vectors.py`.

```bash
mkdir -p ~/sandbox/ch03
cd ~/sandbox/ch03
```

<!-- lab-source: ch03/vectors.py -->
```python
"""Chapters 1 and 2 again, with each list of six numbers as one vector."""
import numpy as np

km = np.array([1, 2, 3, 4, 6, 8])                      # the six distances
fare = np.array([5.2, 6.8, 9.1, 11.3, 14.6, 19.0])     # the six fares


def show(name, v):
    """Print a vector on one line, to at most two decimal places."""
    print(f"{name:<15}", "  ".join(f"{float(n):6.2f}" for n in v))


if __name__ == "__main__":
    print(f"km has {km.shape[0]} numbers; its shape is {km.shape}")
    print()

    # A number times a vector, and a number added to a vector.
    predicted = 2 * km + 3                 # line B from chapter 1
    error = predicted - fare               # one vector minus another
    show("km", km)
    show("2 x km", 2 * km)
    show("2 x km + 3", predicted)
    show("fare", fare)
    show("error", error)
    show("error x error", error * error)
    print()

    # The dot product: multiply slot by slot, then add up.
    print(f"error . error      = {error @ error:.2f}")
    print(f"sum(error x error) = {np.sum(error * error):.2f}")
    print(f"loss of line B     = {error @ error / len(fare):.4f}")
    print(f"length of error    = {np.sqrt(error @ error):.4f}")
    print()

    # Chapter 2's slope of the loss, at w = 1 with the height at 3.12.
    e = 1 * km + 3.12 - fare
    show("error at w = 1", e)
    show("error x km", e * km)
    print(f"error . km         = {e @ km:.2f}")
    print(f"slope of the loss  = {2 * (e @ km) / len(fare):.4f}")
    print()
    print(f"result loss-B: {error @ error / len(fare):.4f}")
    print(f"result length-B: {np.sqrt(error @ error):.4f}")
    print(f"result dot-e-km: {e @ km:.2f}")
    print(f"result slope-at-1: {2 * (e @ km) / len(fare):.4f}")
```

This program needs NumPy. The command below fetches that one package into a store that
`uv` keeps for itself, and runs the program with it. Every program in this lab is run the
same way.

```bash
uv run --with numpy==2.5.5 python vectors.py
```

*Expected result:* the lines below. Each program in this lab also ends with lines
that begin `result`. They repeat the figures this chapter quotes, and they are
not shown here.

<!-- lab: ch03/vectors.py lines=1-18 -->
```text
km has 6 numbers; its shape is (6,)

km                1.00    2.00    3.00    4.00    6.00    8.00
2 x km            2.00    4.00    6.00    8.00   12.00   16.00
2 x km + 3        5.00    7.00    9.00   11.00   15.00   19.00
fare              5.20    6.80    9.10   11.30   14.60   19.00
error            -0.20    0.20   -0.10   -0.30    0.40    0.00
error x error     0.04    0.04    0.01    0.09    0.16    0.00

error . error      = 0.34
sum(error x error) = 0.34
loss of line B     = 0.0567
length of error    = 0.5831

error at w = 1   -1.08   -1.68   -2.98   -4.18   -5.48   -7.88
error x km       -1.08   -3.36   -8.94  -16.72  -32.88  -63.04
error . km         = -126.02
slope of the loss  = -42.0067
```

If the loss is not 0.0567, a distance or a fare is mistyped. If the slope is not −42.0067, check the
line that builds `e`: the starting height in it is 3.12, not 3.

**Step 2.** By hand, with a calculator. Take these two vectors:

```text
  u = (2, 1, 0, 3)
  v = (1, 4, 2, 0)
```

Work out `\(\mathbf{u} \cdot \mathbf{v}\)`{=latex}, the length of each, and the vector
`\(2\mathbf{u} + \mathbf{v}\)`{=latex}. Then take these two matrices:

```text
  P =  [ 0  2  1 ]        Q =  [ 1  0 ]
       [ 3  1  0 ]             [ 2  1 ]
                               [ 0  5 ]
```

Before you multiply anything, write down the shape of `P @ Q` and the shape of `Q @ P`.
Then work out `P @ Q`.

**Step 3.** Save this as `check.py` and run it to check step 2.

<!-- lab-source: ch03/check.py -->
```python
"""The key to the hand exercises."""
import numpy as np

u = np.array([2, 1, 0, 3])
v = np.array([1, 4, 2, 0])
print(f"u . v          = {u @ v}")
print(f"u . u          = {u @ u}")
print(f"length of u    = {np.sqrt(u @ u):.4f}")
print(f"v . v          = {v @ v}")
print(f"length of v    = {np.sqrt(v @ v):.4f}")
print(f"2 x u + v      = {2 * u + v}")
print()
P = np.array([[0, 2, 1],
              [3, 1, 0]])
Q = np.array([[1, 0],
              [2, 1],
              [0, 5]])
print(f"P has shape {P.shape}, Q has shape {Q.shape}")
print(f"P @ Q has shape {(P @ Q).shape}:")
print(P @ Q)
print(f"Q @ P has shape {(Q @ P).shape}:")
print(Q @ P)
print(f"P transposed has shape {P.T.shape}:")
print(P.T)
print()
print(f"result u-dot-v: {u @ v}")
print(f"result length-u: {np.sqrt(u @ u):.4f}")
```

```bash
uv run --with numpy==2.5.5 python check.py
```

*Expected result:*

<!-- lab: ch03/check.py lines=1-19 -->
```text
u . v          = 6
u . u          = 14
length of u    = 3.7417
v . v          = 21
length of v    = 4.5826
2 x u + v      = [5 6 2 6]

P has shape (2, 3), Q has shape (3, 2)
P @ Q has shape (2, 2):
[[4 7]
 [5 1]]
Q @ P has shape (3, 3):
[[ 0  2  1]
 [ 3  5  2]
 [15  5  0]]
P transposed has shape (3, 2):
[[0 3]
 [2 1]
 [1 0]]
```

The dot product is 6, because only the first two slots contribute: the third slot of
`\(\mathbf{u}\)`{=latex} and the fourth of `\(\mathbf{v}\)`{=latex} are zero. If your
shape for `P @ Q` was 3 × 3, you took the inside numbers where the rule takes the outside
ones.

**Step 4.** Save this as `loops.py`.

<!-- lab-source: ch03/loops.py -->
```python
"""The same two numbers, with a loop and without one."""
import numpy as np

KM = [1, 2, 3, 4, 6, 8]
FARE = [5.2, 6.8, 9.1, 11.3, 14.6, 19.0]


def loss_loop(w, b):
    """Chapter 1's loss: one trip at a time."""
    total = 0.0
    for km, fare in zip(KM, FARE):
        error = w * km + b - fare
        total += error ** 2
    return total / len(KM)


def slope_loop(w, b):
    """Chapter 2's slope of the loss: one trip at a time."""
    total = 0.0
    for km, fare in zip(KM, FARE):
        error = w * km + b - fare
        total += 2 * error * km
    return total / len(KM)


km = np.array(KM)
fare = np.array(FARE)


def loss_vector(w, b):
    """The same loss: all six trips in each line."""
    error = w * km + b - fare
    return error @ error / len(km)


def slope_vector(w, b):
    """The same slope: all six trips in each line."""
    error = w * km + b - fare
    return 2 * (error @ km) / len(km)


if __name__ == "__main__":
    print("                         with a loop   without")
    print(f"loss of line B       {loss_loop(2, 3):15.4f}"
          f"  {loss_vector(2, 3):8.4f}")
    print(f"slope at w = 1       {slope_loop(1, 3.12):15.4f}"
          f"  {slope_vector(1, 3.12):8.4f}")
    same = (abs(loss_loop(2, 3) - loss_vector(2, 3)) < 1e-12
            and abs(slope_loop(1, 3.12) - slope_vector(1, 3.12)) < 1e-12)
    print(f"the two ways agree: {same}")
    print()
    print(f"result loss: {loss_vector(2, 3):.4f}")
    print(f"result slope: {slope_vector(1, 3.12):.4f}")
```

```bash
uv run --with numpy==2.5.5 python loops.py
```

*Expected result:*

<!-- lab: ch03/loops.py lines=1-4 -->
```text
                         with a loop   without
loss of line B                0.0567    0.0567
slope at w = 1              -42.0067  -42.0067
the two ways agree: True
```

The last line is the program checking itself: it compares the two versions and prints
`True` only if they agree to twelve decimal places.

**Step 5.** Save this as `matrix.py`.

<!-- lab-source: ch03/matrix.py -->
```python
"""A grid of numbers, and the three things this chapter does with one."""
import numpy as np


def show(name, m):
    """Print a matrix, one row to a line."""
    print(f"{name}, shape {m.shape}:")
    for row in np.atleast_2d(m):
        print("   ", "  ".join(f"{float(n):6.1f}" for n in row))


if __name__ == "__main__":
    # Six trips, two inputs each: the distance, and the minutes it took.
    X = np.array([[1, 3],
                  [2, 5],
                  [3, 8],
                  [4, 10],
                  [6, 14],
                  [8, 20]])
    fare = np.array([5.2, 6.8, 9.1, 11.3, 14.6, 19.0])
    w = np.array([1.5, 0.2])     # 1.5 for each km, 0.2 for each minute
    b = 2.0                      # to get in

    show("X", X)
    show("w", w)
    print()

    # A matrix times a vector: one dot product for each row.
    predicted = X @ w + b
    print("X @ w, one row at a time:")
    for row in X:
        print(f"    {row[0]} x {w[0]} + {row[1]:2d} x {w[1]} = {row @ w:5.1f}")
    show("X @ w + b", predicted)
    error = predicted - fare
    show("error", error)
    print()

    # The transpose turns rows into columns.
    show("X transposed", X.T)
    show("X transposed @ error", X.T @ error)
    print()

    # A matrix times a matrix: every row of the first with every column
    # of the second.
    A = np.array([[2, 0, 1],
                  [1, 3, 0]])
    B = np.array([[1, 2],
                  [0, 1],
                  [4, 0]])
    show("A", A)
    show("B", B)
    show("A @ B", A @ B)
    show("B @ A", B @ A)
    print()

    # Shapes that do not fit are refused.
    try:
        A @ A
    except ValueError:
        print(f"A @ A is refused: {A.shape} cannot go with {A.shape}")
    print()

    # Two square matrices of one shape: the order still matters.
    C = np.array([[1, 2],
                  [0, 1]])
    D = np.array([[1, 0],
                  [3, 1]])
    show("C @ D", C @ D)
    show("D @ C", D @ C)
    print()
    print(f"result first-prediction: {predicted[0]:.1f}")
    print(f"result ab-top-left: {(A @ B)[0, 0]}")
    print(f"result ab-shape-rows: {(A @ B).shape[0]}")
    print(f"result ba-shape-rows: {(B @ A).shape[0]}")
```

```bash
uv run --with numpy==2.5.5 python matrix.py
```

*Expected result:*

<!-- lab: ch03/matrix.py lines=1-51 -->
```text
X, shape (6, 2):
       1.0     3.0
       2.0     5.0
       3.0     8.0
       4.0    10.0
       6.0    14.0
       8.0    20.0
w, shape (2,):
       1.5     0.2

X @ w, one row at a time:
    1 x 1.5 +  3 x 0.2 =   2.1
    2 x 1.5 +  5 x 0.2 =   4.0
    3 x 1.5 +  8 x 0.2 =   6.1
    4 x 1.5 + 10 x 0.2 =   8.0
    6 x 1.5 + 14 x 0.2 =  11.8
    8 x 1.5 + 20 x 0.2 =  16.0
X @ w + b, shape (6,):
       4.1     6.0     8.1    10.0    13.8    18.0
error, shape (6,):
      -1.1    -0.8    -1.0    -1.3    -0.8    -1.0

X transposed, shape (2, 6):
       1.0     2.0     3.0     4.0     6.0     8.0
       3.0     5.0     8.0    10.0    14.0    20.0
X transposed @ error, shape (2,):
     -23.7   -59.5

A, shape (2, 3):
       2.0     0.0     1.0
       1.0     3.0     0.0
B, shape (3, 2):
       1.0     2.0
       0.0     1.0
       4.0     0.0
A @ B, shape (2, 2):
       6.0     4.0
       1.0     5.0
B @ A, shape (3, 3):
       4.0     6.0     1.0
       1.0     3.0     0.0
       8.0     0.0     4.0

A @ A is refused: (2, 3) cannot go with (2, 3)

C @ D, shape (2, 2):
       7.0     2.0
       3.0     1.0
D @ C, shape (2, 2):
       1.0     2.0
       3.0     7.0
```

Now break it on purpose. In the line `predicted = X @ w + b`, change `X @ w` to `X * w`
and run it again. That line raises no error. The program goes on and prints a grid of 6
rows and 2 columns where the six predictions should be, with `shape (6, 2)` in its
heading, because `*` multiplied each column by its price and added nothing up. NumPy allowed
it by stretching the two prices across all six rows, which is broadcasting again. The
program stops only a few lines later, at `error = predicted - fare`, with a `ValueError`
which says that the shapes `(6,2)` and `(6,)` could not be broadcast together: it cannot
take six fares away from that grid. **The line the error names is not the line that was wrong.** Printing the shape of
each result is how you find the line that was. Put the line back.

**Step 6.** Save this as `speed.py`.

<!-- lab-source: ch03/speed.py -->
```python
"""How long does a dot product of a million numbers take, each way?"""
# lab-no-seed: no random number is drawn; the two vectors are 0, 1, 2, ...
import time

import numpy as np

N = 1_000_000
xs = [i * 1.0 for i in range(N)]    # 0.0, 1.0, 2.0, ... in a Python list
ys = [i * 1.0 for i in range(N)]
a = np.array(xs)                    # the same numbers in a NumPy array
b = np.array(ys)


def with_loop():
    total = 0.0
    for x, y in zip(xs, ys):        # plain Python, over two lists
        total += x * y
    return total


def without():
    return a @ b


def seconds(f):
    start = time.perf_counter()
    f()
    return time.perf_counter() - start


if __name__ == "__main__":
    print(f"a dot product of {N:,} numbers, five times each way")
    with_loop(), without()      # once unmeasured: a first run is slow to start
    ratios = []
    for run in range(1, 6):
        slow, fast = seconds(with_loop), seconds(without)
        ratios.append(slow / fast)
        print(f"  run {run}: loop {slow:.4f} s, one line {fast:.5f} s,"
              f" {slow / fast:4.0f} times faster")
    same = abs(with_loop() - without()) / without() < 1e-9
    print(f"the two answers agree: {same}")
    print()
    print(f"result speedup: {min(ratios):.0f} to {max(ratios):.0f}")
```

```bash
uv run --with numpy==2.5.5 python speed.py
```

*Expected result:* five rows like the ones below, and `True` on the line after them. Your
times will not match these, and they will not match each other from one run to the next.
The one-line version should be many times faster in every row: ten times or more.

<!-- lab: ch03/speed.py lines=1-7 -->
```text
a dot product of 1,000,000 numbers, five times each way
  run 1: loop 0.0183 s, one line 0.00022 s,   84 times faster
  run 2: loop 0.0186 s, one line 0.00023 s,   79 times faster
  run 3: loop 0.0183 s, one line 0.00039 s,   47 times faster
  run 4: loop 0.0186 s, one line 0.00034 s,   54 times faster
  run 5: loop 0.0184 s, one line 0.00025 s,   75 times faster
the two answers agree: True
```

## Summary, Key Terms, and Review Questions

### Summary

A vector is an ordered list of numbers, written as a bold lower-case letter, and a scalar
is one plain number. Elementwise operations do the same thing to every slot. The dot
product multiplies two vectors slot by slot and adds the results, giving one number; it is
a weighted sum, and the sum sign is a short way to write it. Chapter 1's loss is the error
vector dotted with itself, divided by the number of trips, and chapter 2's slope is twice
the dot product of the errors and the distances, divided by the number of trips. The length
of a vector is the square root of its dot product with itself. A matrix is a grid, written
as a bold capital, with a shape of rows by columns; in this book each row is one example
and each column is one input. A matrix times a vector takes one dot product for each row,
so the model for every trip at once is the matrix of inputs times the vector of prices,
plus the charge for getting in. The transpose swaps rows and columns. A matrix times a
matrix takes the dot product of every row of the first with every column of the second:
the inside numbers of the two shapes must match, the outside numbers give the shape of the
answer, and the order matters. NumPy does all of this on whole arrays, so the loops of the
first two chapters become single lines that read like the formulas, and on a million
numbers the single line ran tens of times faster than the loop.

### Key Terms

| Term | Meaning |
|---|---|
| **Scalar** | One plain number, as opposed to a list or a grid of them |
| **Vector** | An ordered list of numbers, treated as one thing. Written as a bold lower-case letter |
| **Elementwise** | Of an operation: done slot by slot, giving back something of the same shape |
| **Dot product** | Multiply two vectors slot by slot and add the results. It gives one number, and the two vectors must have the same number of slots |
| **Weighted sum** | A sum in which each number is first multiplied by how much it counts. A dot product is one |
| **Length** | Of a vector: the square root of its dot product with itself. Also called the norm, the Euclidean norm or the L2 norm |
| **Matrix** | A grid of numbers. Written as a bold capital letter |
| **Shape** | Of a matrix: its number of rows and its number of columns, in that order |
| **Transpose** | The matrix with its rows and columns swapped. Written with a small raised T |
| **Matrix multiplication** | The dot product of every row of the first matrix with every column of the second. The first must have as many columns as the second has rows |
| **NumPy** | The Python package that does these operations on whole vectors and matrices in one call |
| **Array** | NumPy's name for a vector, a matrix, or a larger block of numbers whose shape holds three numbers or more |
| **Broadcasting** | NumPy stretching a smaller thing, such as one number, to fit a larger one before an elementwise operation |

### Worth Memorising

| Item | Value or formula |
|---|---|
| Dot product | `\(\mathbf{a} \cdot \mathbf{b} = \sum_i a_i b_i\)`{=latex}. One number. The order does not matter |
| Length of a vector | `\(\lVert \mathbf{a} \rVert = \sqrt{\mathbf{a} \cdot \mathbf{a}}\)`{=latex} |
| The shape rule | (m × k) times (k × n) gives (m × n). The inside numbers must match |
| The model for every example at once | `\(\hat{\mathbf{y}} = \mathbf{X}\mathbf{w} + b\)`{=latex}: one row of `\(\mathbf{X}\)`{=latex} for each example |
| Mean squared error, with vectors | `\(L = (\mathbf{e} \cdot \mathbf{e}) / n\)`{=latex} |
| In NumPy | `*` is elementwise; `@` is the dot product and matrix multiplication; `.T` is the transpose |

### Review Questions

1. A formula contains `\(\mathbf{X}\mathbf{w}\)`{=latex}. `\(\mathbf{X}\)`{=latex} has the
shape 6 × 2. What must `\(\mathbf{w}\)`{=latex} be, what comes out, and what does one
number of the answer hold?
2. Multiply a 2 × 3 matrix by a 3 × 2 matrix. What shape comes out, and how did you know
before you multiplied? What about the other way round?
3. What does a dot product compute, and why is a prediction from several inputs one?
4. `error * error` and `error @ error` differ by one character. What does each give for a
vector of six errors, and which one is in the loss?
5. Line B's error vector has a length of 0.5831. How is that number connected to line B's
loss of 0.0567?
6. Why does the order matter when two matrices are multiplied, when it does not for two
plain numbers or for a dot product?

### Review Answers

1. `\(\mathbf{w}\)`{=latex} must be a vector of 2 numbers, one for each column of
`\(\mathbf{X}\)`{=latex}. The answer is a vector of 6 numbers, one for each row. Each
number is the dot product of one row of `\(\mathbf{X}\)`{=latex} with
`\(\mathbf{w}\)`{=latex}: one example's inputs, each multiplied by its parameter, added
up.
2. The answer is 2 × 2. The inside numbers, 3 and 3, match, so the product is allowed, and
the outside numbers, 2 and 2, are the shape of the answer. The other way round is (3 × 2)
times (2 × 3): the inside numbers are 2 and 2, so it is allowed too, and the answer is
3 × 3.
3. It multiplies two vectors slot by slot and adds the results, which gives one number. A
prediction from several inputs multiplies each input by its own parameter and adds those up,
and that is the same sum: the dot product of the vector of inputs and the vector of
parameters.
4. `error * error` is elementwise: it gives six numbers, the six squared errors.
`error @ error` is the dot product: it gives one number, their sum. The loss uses the
second, divided by the number of trips.
5. The length is the square root of the error vector dotted with itself. Square it and
you have that dot product back: 0.5831 squared is 0.34, the sum of the squared errors.
Divide by the 6 trips and you have the loss, 0.0567.
6. Because the rows of the first are paired with the columns of the second, and swapping
the two matrices changes which rows meet which columns. The shapes can even change: a
2 × 3 times a 3 × 2 is 2 × 2, and the other way round it is 3 × 3. Even when the shape
stays the same the numbers change, as the two 2 × 2 matrices of this chapter showed. A
dot product pairs
slot 1 with slot 1 and slot 2 with slot 2 whichever vector comes first, so its order does
not matter.

> **You understand this when** you can look at a formula with bold letters in it, say the
> shape of each one, say the shape of the answer before you compute it, and work one
> number of the answer out by hand.
