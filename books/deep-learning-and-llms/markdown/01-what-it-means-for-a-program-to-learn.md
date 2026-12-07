# What It Means for a Program to Learn

This chapter answers the question underneath every other chapter in this book: when people
say a program learned something, what happened inside it? By the end you will have found a
rule for six examples, by hand and then with a program, and you will be able to say which
parts of that rule a person chose and which parts the examples chose.

*The problem.* People say the program "learned" it. Nobody wrote the rule, so I don't see
where the rule came from.

*The question.* When a program learns, what is it that changes, and what decides how it
changes?

## The Short Answer

A program that learns, in the sense this book starts from, is an ordinary program with
some numbers left blank.

A person writes the shape of the rule and leaves the numbers out. Then the program is shown
examples, each with its right answer, and it searches for numbers that make the rule agree
with those answers. That search is what "learning" means here: try some numbers, measure how
wrong the rule is on the examples, and keep the numbers that are less wrong.

That sentence contradicts the picture most people start with, so it is worth taking apart.
The program does not study the examples and come to understand them. No rule appears out of
nothing. A person chose what kind of rule to look for, chose how to measure "wrong", and
chose how to search. The examples decided which numbers won, and nothing else.

The rest of this chapter does it once, slowly, on a problem small enough to check with a
calculator.

## Six Trips: Examples That Carry Their Answers

You arrive in a town and take six taxi trips. No price list is printed on the door. You
write down how far each trip went and what you were charged.

| Trip | Distance (km) | Fare |
|---|---|---|
| 1 | 1 | 5.2 |
| 2 | 2 | 6.8 |
| 3 | 3 | 9.1 |
| 4 | 4 | 11.3 |
| 5 | 6 | 14.6 |
| 6 | 8 | 19.0 |

Each row is an **example**. It has two halves. The distance is the **input**: the thing you
know before the trip. The fare is the **label**: the right answer for that input, which
somebody had to supply. Here you supplied it, by paying.

Learning from examples that carry their answers is called **supervised learning**, and it
is the kind this chapter is about. The name is a little grand. It means only that every
example comes with its answer attached, so the program can be told how wrong it was.

What you want is a way to say what a trip will cost *before* you take it. There is a rule
behind these fares somewhere, in a meter or in a driver's head. You cannot see it. You have
six examples of what it does.

> **Note:** These six trips are made up, and every reader has the same six. That is on
> purpose: it means every figure in this chapter can be checked, and it means the lab at the
> end has one right answer.

## A Model Is a Function With Blanks in It

A **function** is a rule that turns an input into an output. You met one at school:
*y = 2x + 3* takes a number *x*, doubles it and adds three. Put in 4 and you get 11. The
same input gives the same output every time.

Look down the table and the fares rise steadily with distance. So here is a guess about the
*shape* of the hidden rule, with the numbers left out:

```text
  fare  =  (something) x distance  +  (something else)
```

The `x` in that line, with a space on each side, means *times*. The programs in this
chapter print it the same way.

That is a straight line, and a straight line has two numbers in it.

- The **slope** is how much the fare goes up for each extra kilometre.
- The **starting height** is the fare at a distance of zero: what you pay for getting in.

A function with blanks in it is a **model**. Each blank is a **parameter**: a number the
model needs before it can answer anything, and one that you are free to adjust. This model
has two.

In symbols the same model is written like this:

```{=latex}
\[ \hat{y} = wx + b \]
```

Read it one symbol at a time. `\(x\)`{=latex} is the input, the distance. `\(w\)`{=latex} is
the slope. `\(b\)`{=latex} is the starting height. `\(\hat{y}\)`{=latex} is read "y hat",
and it is the model's answer: the fare it expects. The hat is there to keep it apart from
plain `\(y\)`{=latex}, which is the fare you really paid. The whole line says: multiply the
distance by the slope, and add the starting height. Here `\(x\)`{=latex} is a letter
that stands for the input. It is not the times sign of the line above.

There are now three kinds of number on the table, and they are easy to confuse.

| | What it is here | Who sets it | When it changes |
|---|---|---|---|
| Input | The distance, `\(x\)`{=latex} | The world: it comes with the example | From one trip to the next |
| Label | The fare paid, `\(y\)`{=latex} | The world: it comes with the example | From one trip to the next |
| Parameter | The slope `\(w\)`{=latex} and the starting height `\(b\)`{=latex} | The search | While the search runs. Then it stays |

An input is something the model is *given*. A parameter is something the model *is*. Change
the input and you are asking the same model a new question. Change a parameter and you have
a different model.

> **Note:** The letters `\(w\)`{=latex} and `\(b\)`{=latex} are the ones the field uses, and
> you will hear parameters called *weights*. Chapter 5 says where the letters and that name come
> from. Until
> then, *slope* and *starting height* say what these two do.

One more thing before any arithmetic. **The straight line was my choice.** Nothing in the six
trips says the hidden rule is a line. It looked like one, so that is the shape being tried.
If the town charged double after midnight, no pair of numbers in this model could say so.

## A Prediction and Its Error

Fill in the blanks with anything at all and the model will answer. Start with the laziest
model there is: ignore the distance and charge every trip the same. The six fares add up to
66, so the average fare is `\(66 / 6 = 11\)`{=latex}. Call it line A: a slope of 0
and a starting height of 11.

What the model says for one input is its **prediction**. The gap between the prediction and
the label is the **error**:

```text
  error  =  prediction  -  label
```

A positive error means the model said too much. A negative error means it said too little.
For the first trip, line A predicts 11 and you paid 5.2, so the error is +5.8.

Here are all six, as the lab's first program prints them. The last column belongs to the
next section.

<!-- lab: ch01/loss.py lines=1-8 -->
```text
Line A: fare = 0 x km + 11
    km    fare   predicted   error   squared
     1     5.2        11.0    +5.8     33.64
     2     6.8        11.0    +4.2     17.64
     3     9.1        11.0    +1.9      3.61
     4    11.3        11.0    -0.3      0.09
     6    14.6        11.0    -3.6     12.96
     8    19.0        11.0    -8.0     64.00
```

Line A is wrong on every trip. Its closest answer is 0.3 out, and its worst is 8.0 out.

## One Number That Says How Wrong

Six errors are not yet a verdict. To search for good parameters you must be able to say that
one line is better than another, and with six errors each, one line can be closer on some
trips and further on others. So the six errors have to be combined into *one number*.

The obvious way to combine them is to add them up. Do it for line A:

<!-- lab: ch01/loss.py lines=9-9 -->
```text
  errors added up:          +0.00
```

Zero. Added up, the errors say that a line which is wrong on every trip is perfect. The
errors that were too high and the errors that were too low have cancelled each other. That
is no accident: line A sits at the average fare, so what it charges too much on some trips
it must charge too little on others.

The repair is to **square** each error before adding: multiply it by itself. Squaring does
two things, and you can see both in the last column of the table above.

- **No square is negative.** `\((-8.0)^2 = 64\)`{=latex}, the same as `\(8.0^2\)`{=latex}. So
  nothing cancels, and a miss counts as a miss in either direction.
- **A large miss counts for much more than a small one.** The error of 0.3 becomes 0.09. The
  error of 8.0 becomes 64.00, which is nearly half of the whole total.

Then take the **mean**: add the squares up and divide by how many there are. Dividing by the
count keeps the number from growing just because you took more trips.

<!-- lab: ch01/loss.py lines=10-11 -->
```text
  squared errors added up:  131.94
  divided by 6 trips:       21.9900
```

A number that says how wrong a model is on a set of examples is called a **loss**. This
particular loss, the mean of the squared errors, is the **mean squared error**, shortened to
MSE[]{idx="MSE"} almost everywhere. Line A has a loss of
[21.99]{.lab from="ch01/loss.py:loss-A"}.

In symbols, for `\(n\)`{=latex} examples:

```{=latex}
\[ L = \frac{(\hat{y}_1 - y_1)^2 + (\hat{y}_2 - y_2)^2 + \dots + (\hat{y}_n - y_n)^2}{n} \]
```

Read it from the inside out. The small number below the line says which example:
`\(\hat{y}_1\)`{=latex} is the prediction for trip 1 and `\(y_1\)`{=latex} is its label.
Each bracket is one error. The small 2 squares it. The three dots mean "and so on, for the
trips in between". The line across the middle divides the total by `\(n\)`{=latex}, which is
6 here. `\(L\)`{=latex} is the loss. It is the table above, written in one line.

Two things about this number are easy to get wrong.

**It is not a fare.** The errors were squared, so 21.99 is not "about 22 off". It is useful
for one job, which is comparing: a smaller loss means the line sits closer to the six trips, by
this way of measuring.

**It is a choice.** You could have dropped the sign of each error and left out the
squaring, and that loss is used too. This chapter uses the squared one, and chapter 10 brings in a different loss for a different job.

## Fitting by Trying Values

Now there is a way to score a line, so try a better one. The fares go up by about 2 for each
kilometre, and a trip of 1 km cost about 5, so guess a slope of 2 and a starting height
of 3. Call it line B.

<!-- lab: ch01/loss.py lines=13-23 -->
```text
Line B: fare = 2 x km + 3
    km    fare   predicted   error   squared
     1     5.2         5.0    -0.2      0.04
     2     6.8         7.0    +0.2      0.04
     3     9.1         9.0    -0.1      0.01
     4    11.3        11.0    -0.3      0.09
     6    14.6        15.0    +0.4      0.16
     8    19.0        19.0    +0.0      0.00
  errors added up:          +0.00
  squared errors added up:  0.34
  divided by 6 trips:       0.0567
```

The loss has fallen from 21.99 to [0.0567]{.lab from="ch01/loss.py:loss-B"}. That is
[388]{.lab from="ch01/loss.py:times-smaller"} times smaller, and nothing changed except two
numbers.

Look at the line under the table as well. Line B's errors also add up to zero. (Not every
line's errors do: line C, in the lab, comes to +6.00.) So adding up
the errors gave the same verdict to line A and to line B. The loss tells them apart, and
that is the job it was built for.

Guessing by eye worked once. A program can do the same thing without the eye: try a great
many pairs of numbers and keep the pair with the lowest loss. Searching for parameter values
that make the loss small is called **training**, or *fitting* the model. Fitting a straight
line this way has a name of its own, **linear regression**, and a straight line is one of
the simplest models that is trained at all.

The lab's second program tries every slope from 0 to 4 with every starting height from 0 to
6, in steps of 0.5. That is `\(9 \times 13 = 117\)`{=latex} lines. These are the five best:

<!-- lab: ch01/fit.py lines=1-7 -->
```text
step 0.5: 9 slopes x 13 heights = 117 lines tried
    loss     slope   height
    0.0567    2.00    3.00
    0.3067    2.00    2.50
    0.3067    2.00    3.50
    1.0567    2.00    2.00
    1.0567    2.00    4.00
```

Line B wins. Now make the steps fifty times finer, 0.01 apart:

<!-- lab: ch01/fit.py lines=15-21 -->
```text
step 0.01: 401 slopes x 601 heights = 241,001 lines tried
    loss     slope   height
    0.0508    1.97    3.12
    0.0509    1.97    3.11
    0.0509    1.97    3.13
    0.0511    1.96    3.16
    0.0512    1.96    3.17
```

The best line found is a slope of [1.97]{.lab from="ch01/fit.py:fine-slope"} and a starting
height of [3.12]{.lab from="ch01/fit.py:fine-height"}, with a loss of
[0.0508]{.lab from="ch01/fit.py:fine-loss"}. Here it is, drawn through the six trips, with
line A beside it.

![The six trips, line A, and the best line the search found.](../labs/ch01/line.pdf)

Three things in those results matter more than the numbers.

**"Best" means the best of the lines that were tried.** At a step of 0.5 the winner was line
B. At a step of 0.01 the search found a line that line B loses to. A finer step again might
find a better one still. Nothing in this method tells you when you have reached the lowest
loss there is.

**The search did not hand back the rule that made the data.** These fares were made by
starting from "2 for each kilometre, plus 3" and then moving five of the six by a few
tenths, the way a meter in traffic might. Line B *is* that rule. The search preferred another
line, because on these six trips it has a slightly lower loss: 0.0508 against 0.0567. A
fitted model describes the examples it was given. Whether it also describes the next trip is
a separate question, and chapter 14 is where this book takes it up.

**It took a great many tries.** Two parameters at this fineness took
[241,001]{.lab from="ch01/fit.py:fine-tried"} lines. That is the price of searching blind,
and it is worth seeing what the search was blind to. Hold the starting height at 3.12, change
only the slope, and plot the loss:

![The loss against the slope, with the starting height held at 3.12. The dot is the best slope found.](../labs/ch01/bowl.pdf)

The loss is high on the left, falls to its lowest point near 2, and rises again on the
right. It is the shape of a bowl. This picture changes one parameter and holds the other
still. Let both change and the bowl is a real one, like a dish: the loss is lowest at one
point, and fitting the model means finding that point. Trying a great many values is a way
to get near it without ever looking at which way the ground slopes.

That is affordable for two parameters. Now suppose a model had three, and you tried
[401]{.lab from="ch01/fit.py:values-each"} values for each, which is how many the slope had
here. That is `\(401 \times 401 \times 401 = 64{,}481{,}201\)`{=latex} combinations to try. The models at
the end of this book have millions of parameters. Chapter 2 starts there.

## What "Learned" Means Here

After the search, the program holds this:

```text
  fare  =  1.97 x distance  +  3.12
```

It can price a trip that is not in the table. For 5 km it says
[12.97]{.lab from="ch01/fit.py:new-trip"}. Nobody typed 1.97 or 3.12. In the everyday sense
of the word, the program has learned the town's fares.

Now be exact about where that rule came from.

| Chosen by a person | Chosen by the examples |
|---|---|
| Which examples to collect, and what counts as the input and the label | The slope, from among the values tried |
| The shape of the rule: a straight line | The starting height, from among the values tried |
| The loss: mean squared error | |
| The search: which values to try, and how fine the step | |

The right-hand column is short, and it is the only part that deserves the word *learned*.
The proof that it came from the examples is that it moves when they move. Suppose one fare
was written down wrongly: the last trip entered as 29.0 where you paid 19.0. Fit again and
compare.

<!-- lab: ch01/typo.py lines=1-3 -->
```text
                      slope   height     loss
the six trips          1.97     3.12   0.0508
one fare typed wrong   3.14     0.11   6.5280
```

One wrong label in six, and the rule has gone from about 2 a kilometre plus 3 to about 3 a
kilometre plus almost nothing. Squaring is part of the reason it moved so far: an error of 10
counts a hundred times as much as an error of 1, so one large miss pulls hard. And the
program did not hesitate, because it has no way to know that 29.0 is a mistake. Of the lines it
tried, it kept the one with the lowest loss on the examples it was given, which is the one
thing it does.

> **Warning:** A model trained this way is a summary of its examples, bad ones included. It
> cannot tell a true label from a typing error, and the loss, being one number, does not
> say which example is the poor one. When a model behaves strangely, the examples are the first place to
> look.

So the honest answer to "where did the rule come from?" has two halves. Its shape came from
a person. Its numbers came from the examples, by a search that a person designed, steered by
a loss that a person picked.

The rest of Part I keeps those four pieces — examples, a model with parameters, a loss, and
a search — and changes what is inside each one.

## Lab: Fit a Line by Trying Values

Allow half an hour. You need Python, and for the last step you need `uv`. Every file
you write goes in one new folder.

**Step 1.** Make the folder and the six trips.

```bash
mkdir -p ~/sandbox/ch01
cd ~/sandbox/ch01
```

Save this as `trips.py`:

<!-- lab-source: ch01/trips.py -->
```python
# lab-module
"""Six taxi trips in one town: how far each went, and what it cost.

The numbers are made up. They are typed here, not drawn at random, so
every reader has the same six trips and can check every figure.
"""

# (distance in km, fare)
TRIPS = [
    (1, 5.2),
    (2, 6.8),
    (3, 9.1),
    (4, 11.3),
    (6, 14.6),
    (8, 19.0),
]
```

*Expected result:* one file. The first line is a comment and you may leave it out.

**Step 2.** Save this as `loss.py`. It holds the model in `predict` and the mean squared
error in `loss`.

<!-- lab-source: ch01/loss.py -->
```python
"""How wrong is one straight line? Print each error, and then the loss."""
# lab-depends: trips.py
from trips import TRIPS


def predict(slope, height, km):
    """The model: a straight line. Two parameters, one input."""
    return slope * km + height


def loss(slope, height):
    """Mean squared error: square each error, then take the mean."""
    total = 0.0
    for km, fare in TRIPS:
        error = predict(slope, height, km) - fare
        total += error ** 2
    return total / len(TRIPS)


def show(name, slope, height):
    print(f"{name}: fare = {slope} x km + {height}")
    print("    km    fare   predicted   error   squared")
    sum_errors, sum_squares = 0.0, 0.0
    for km, fare in TRIPS:
        predicted = predict(slope, height, km)
        error = predicted - fare
        sum_errors += error
        sum_squares += error ** 2
        print(f"  {km:4d}  {fare:6.1f}  {predicted:10.1f}"
              f"  {error:+6.1f}  {error ** 2:8.2f}")
    print(f"  errors added up:          {sum_errors:+.2f}")
    print(f"  squared errors added up:  {sum_squares:.2f}")
    print(f"  divided by {len(TRIPS)} trips:       {loss(slope, height):.4f}")
    print()


if __name__ == "__main__":
    show("Line A", 0, 11)
    show("Line B", 2, 3)
    print(f"result loss-A: {loss(0, 11):.4f}")
    print(f"result loss-B: {loss(2, 3):.4f}")
    print(f"result times-smaller: {loss(0, 11) / loss(2, 3):.0f}")
```

Run it:

```bash
python3 loss.py
```

*Expected result:* the two tables below, then three lines that begin `result`. The next three
programs end with `result` lines too. They repeat the figures this chapter quotes, and
they are not shown again below.

<!-- lab: ch01/loss.py lines=1-23 -->
```text
Line A: fare = 0 x km + 11
    km    fare   predicted   error   squared
     1     5.2        11.0    +5.8     33.64
     2     6.8        11.0    +4.2     17.64
     3     9.1        11.0    +1.9      3.61
     4    11.3        11.0    -0.3      0.09
     6    14.6        11.0    -3.6     12.96
     8    19.0        11.0    -8.0     64.00
  errors added up:          +0.00
  squared errors added up:  131.94
  divided by 6 trips:       21.9900

Line B: fare = 2 x km + 3
    km    fare   predicted   error   squared
     1     5.2         5.0    -0.2      0.04
     2     6.8         7.0    +0.2      0.04
     3     9.1         9.0    -0.1      0.01
     4    11.3        11.0    -0.3      0.09
     6    14.6        15.0    +0.4      0.16
     8    19.0        19.0    +0.0      0.00
  errors added up:          +0.00
  squared errors added up:  0.34
  divided by 6 trips:       0.0567
```

If line A's errors do not add up to `+0.00`, a fare in `trips.py` is mistyped. A mistyped
distance does not show there, because line A ignores the distance. It shows in line B's
table.

**Step 3.** By hand, with a calculator. Line C charges 3 for each kilometre and nothing to
get in: a slope of 3 and a starting height of 0. Work out its six predictions, its six
errors and its loss. Then save this as `check.py` and run it to check yourself.

<!-- lab-source: ch01/check.py -->
```python
"""The key to the hand exercise: a line with no starting charge."""
# lab-depends: trips.py
# lab-depends: loss.py
from loss import loss, show

show("Line C", 3, 0)
print(f"result loss-C: {loss(3, 0):.4f}")
```

*Expected result:*

<!-- lab: ch01/check.py lines=1-11 -->
```text
Line C: fare = 3 x km + 0
    km    fare   predicted   error   squared
     1     5.2         3.0    -2.2      4.84
     2     6.8         6.0    -0.8      0.64
     3     9.1         9.0    -0.1      0.01
     4    11.3        12.0    +0.7      0.49
     6    14.6        18.0    +3.4     11.56
     8    19.0        24.0    +5.0     25.00
  errors added up:          +6.00
  squared errors added up:  42.54
  divided by 6 trips:       7.0900
```

Line C's errors do not cancel: they add up to +6.00, so on balance it charges too much. Its
loss is [7.09]{.lab from="ch01/check.py:loss-C"}, which puts it between line A and line B. If
you got 42.54, you forgot to divide by 6.

**Step 4.** Save this as `fit.py`.

<!-- lab-source: ch01/fit.py -->
```python
"""Fit a straight line by trying values: every slope with every height."""
# lab-depends: trips.py
# lab-depends: loss.py
from loss import loss


def search(step):
    """Try every slope from 0 to 4 and every height from 0 to 6.

    Neighbouring values are `step` apart. Returns how many slopes and how
    many heights there were, and every line tried, lowest loss first.
    """
    slopes = [round(i * step, 2) for i in range(int(round(4 / step)) + 1)]
    heights = [round(i * step, 2) for i in range(int(round(6 / step)) + 1)]
    tried = []
    for slope in slopes:
        for height in heights:
            tried.append((loss(slope, height), slope, height))
    tried.sort()
    return len(slopes), len(heights), tried


def report(step, show):
    n_slopes, n_heights, tried = search(step)
    print(f"step {step}: {n_slopes} slopes x {n_heights} heights "
          f"= {len(tried):,} lines tried")
    print("    loss     slope   height")
    for value, slope, height in tried[:show]:
        print(f"  {value:8.4f}  {slope:6.2f}  {height:6.2f}")
    print()
    return tried


if __name__ == "__main__":
    coarse = report(0.5, 5)
    middle = report(0.1, 3)
    fine = report(0.01, 5)

    best_loss, best_slope, best_height = fine[0]
    km = 5
    print(f"the best line found: fare = {best_slope} x km + {best_height}")
    print(f"a trip of {km} km, which is not one of the six:")
    print(f"  {best_slope} x {km} + {best_height} "
          f"= {best_slope * km + best_height:.2f}")
    print()
    print(f"result coarse-tried: {len(coarse)}")
    print(f"result coarse-slope: {coarse[0][1]}")
    print(f"result coarse-height: {coarse[0][2]}")
    print(f"result coarse-loss: {coarse[0][0]:.4f}")
    print(f"result middle-tried: {len(middle)}")
    print(f"result fine-tried: {len(fine)}")
    print(f"result fine-slope: {best_slope}")
    print(f"result fine-height: {best_height}")
    print(f"result fine-loss: {best_loss:.4f}")
    print(f"result new-trip: {best_slope * km + best_height:.2f}")
    # Three numbers to adjust in place of two, each with as many values
    # as the slope had at the finest step:
    n_slopes = len({slope for _, slope, _ in fine})
    print(f"result values-each: {n_slopes}")
    print(f"result three-numbers: {n_slopes ** 3}")
```

Before you run it, work out one number yourself. At a step of 0.1 there are 41 slopes from
0 to 4 and 61 heights from 0 to 6. How many lines is that?

```bash
python3 fit.py
```

*Expected result:* three searches, each finer than the last, then the best line found.

<!-- lab: ch01/fit.py lines=1-25 -->
```text
step 0.5: 9 slopes x 13 heights = 117 lines tried
    loss     slope   height
    0.0567    2.00    3.00
    0.3067    2.00    2.50
    0.3067    2.00    3.50
    1.0567    2.00    2.00
    1.0567    2.00    4.00

step 0.1: 41 slopes x 61 heights = 2,501 lines tried
    loss     slope   height
    0.0567    2.00    3.00
    0.0667    2.00    2.90
    0.0667    2.00    3.10

step 0.01: 401 slopes x 601 heights = 241,001 lines tried
    loss     slope   height
    0.0508    1.97    3.12
    0.0509    1.97    3.11
    0.0509    1.97    3.13
    0.0511    1.96    3.16
    0.0512    1.96    3.17

the best line found: fare = 1.97 x km + 3.12
a trip of 5 km, which is not one of the six:
  1.97 x 5 + 3.12 = 12.97
```

The count you worked out is `\(41 \times 61 = 2{,}501\)`{=latex}. Notice what the middle
search found: at a step of 0.1 the best line is still line B. Making the step five times
finer cost twenty-one times the work and found nothing better. The finest step did.

**Step 5.** Save this as `typo.py`. It changes one fare and fits again.

<!-- lab-source: ch01/typo.py -->
```python
"""Change one answer and fit again. Does the rule change with the examples?"""
# lab-depends: trips.py
# lab-depends: loss.py
# lab-depends: fit.py
import trips
from fit import search

before = search(0.01)[2][0]

# One fare typed wrongly: the 8 km trip, 19.0 entered as 29.0.
trips.TRIPS[-1] = (8, 29.0)
after = search(0.01)[2][0]

print("                      slope   height     loss")
for name, (value, slope, height) in [("the six trips", before),
                                     ("one fare typed wrong", after)]:
    print(f"{name:<20} {slope:6.2f}  {height:7.2f}  {value:7.4f}")
at_edge = after[1] in (0.0, 4.0) or after[2] in (0.0, 6.0)
print(f"the new best line is at the edge of the search: {at_edge}")
print()
print(f"result typo-slope: {after[1]}")
print(f"result typo-height: {after[2]}")
print(f"result typo-loss: {after[0]:.4f}")
```

```bash
python3 typo.py
```

*Expected result:*

<!-- lab: ch01/typo.py lines=1-4 -->
```text
                      slope   height     loss
the six trips          1.97     3.12   0.0508
one fare typed wrong   3.14     0.11   6.5280
the new best line is at the edge of the search: False
```

The last line is a check on the experiment itself. The search only tries slopes up to 4 and
heights down to 0. If the new best line sat on one of those limits, the true best might lie
outside them, and the search could not have told you. It does not, so the answer stands.

**Step 6.** Draw it. Save this as `plot.py`.

<!-- lab-source: ch01/plot.py -->
```python
"""Draw the six trips with two lines, and the loss against the slope."""
# lab-depends: trips.py
# lab-depends: loss.py
# lab-depends: fit.py
import pathlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from fit import search
from loss import loss, predict
from trips import TRIPS

HERE = pathlib.Path(__file__).parent

_, _, tried = search(0.01)
best_loss, best_slope, best_height = tried[0]

# Picture 1: the trips, the flat line A, and the best line found.
kms = [km for km, _ in TRIPS]
fares = [fare for _, fare in TRIPS]
ends = [0, 9]
fig, ax = plt.subplots(figsize=(4.6, 3.0))
ax.scatter(kms, fares, color="black", zorder=3, label="the six trips")
ax.plot(ends, [predict(0, 11, km) for km in ends], color="grey",
        linestyle="--", linewidth=1.0, label="line A: fare = 11")
ax.plot(ends, [predict(best_slope, best_height, km) for km in ends],
        color="black", linewidth=1.2,
        label=f"best found: {best_slope} x km + {best_height}")
ax.set_xlabel("distance (km)")
ax.set_ylabel("fare")
ax.set_xlim(0, 9)
ax.set_ylim(0, 22)
ax.spines[["top", "right"]].set_visible(False)
ax.legend(frameon=False, fontsize=8)
fig.tight_layout()
fig.savefig(HERE / "line.pdf", metadata={"CreationDate": None})

# Picture 2: hold the height at the best one found; change only the slope.
slopes = [round(i * 0.01, 2) for i in range(401)]
losses = [loss(slope, best_height) for slope in slopes]
fig, ax = plt.subplots(figsize=(4.6, 2.8))
ax.plot(slopes, losses, color="black", linewidth=1.2)
ax.scatter([best_slope], [best_loss], color="black", zorder=3)
ax.set_xlabel(f"slope (the height is held at {best_height})")
ax.set_ylabel("loss")
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig(HERE / "bowl.pdf", metadata={"CreationDate": None})

lowest = min(losses)
print(f"line.pdf: {len(TRIPS)} trips and 2 lines")
print(f"bowl.pdf: {len(slopes)} slopes, from {slopes[0]} to {slopes[-1]}")
print(f"  the loss at slope {slopes[0]}: {losses[0]:.2f}")
at = slopes[losses.index(lowest)]
print(f"  the lowest loss: {lowest:.4f}, at slope {at}")
print(f"  the loss at slope {slopes[-1]}: {losses[-1]:.2f}")
```

This program needs Matplotlib. The command below fetches that one package into a store that
`uv` keeps for itself, and runs the program with it. Your own Python is not changed.

```bash
uv run --with matplotlib==3.11.2 python plot.py
```

*Expected result:* two new files, `line.pdf` and `bowl.pdf`, which are the two pictures in
this chapter, and these lines:

<!-- lab: ch01/plot.py -->
```text
line.pdf: 6 trips and 2 lines
bowl.pdf: 401 slopes, from 0.0 to 4.0
  the loss at slope 0.0: 84.08
  the lowest loss: 0.0508, at slope 1.97
  the loss at slope 4.0: 89.39
```

Open `bowl.pdf`. The loss at the two ends is more than a thousand times the loss at the
bottom. If your bowl is not lowest near a slope of 2, check that `loss` in
`loss.py` squares each error before adding it.

## Summary, Key Terms, and Review Questions

### Summary

A program that learns, in the sense this chapter uses, is a program with numbers left
blank. A person chooses the shape of
the rule, which is the model, and the blanks are its parameters. Examples carry their own
answers: each has an input and a label. For one input the model gives a prediction, and the
prediction minus the label is the error. Errors cannot simply be added, because the high
ones cancel the low ones: on the six trips a line that was wrong every time scored zero. So
each error is squared and the squares are averaged, which gives one number, the loss. This
one is the mean squared error. Training is the search for parameters that make the loss
small. Here the search was the simplest one possible: try many pairs of values and keep the
best. It found a line close to the rule that made the data but not equal to it, it found
only the best of the lines it tried, and the number of tries grows too fast to use on a
model with many parameters. What the program learned is two numbers. Everything else was
chosen by a person, and the two numbers changed sharply when one label was wrong.

### Key Terms

| Term | Meaning |
|---|---|
| **Example** | One case the model learns from: an input together with its right answer |
| **Input** | The part of an example the model is given. Here, the distance of a trip |
| **Label** | The right answer for an input, supplied by somebody. Here, the fare paid |
| **Supervised learning** | Learning from examples that each carry their label |
| **Function** | A rule that turns an input into an output. The same input gives the same output |
| **Model** | A function with adjustable numbers in it. A person chooses its shape |
| **Parameter** | One of a model's adjustable numbers. It is set by training and then stays fixed, where an input changes with every example. Also called a weight |
| **Slope** | In a straight-line model, how much the output rises for each step of 1 in the input |
| **Starting height** | In a straight-line model, the output when the input is zero |
| **Prediction** | What a model answers for one input |
| **Error** | The prediction minus the label, for one example. Positive means the model said too much |
| **Square** | A number multiplied by itself. It is never negative |
| **Mean** | The average: add the values up and divide by how many there are |
| **Loss** | One number that says how wrong a model is on a set of examples. Smaller is better |
| **Mean squared error** | A loss: square each error, add the squares, divide by the number of examples. Shortened to MSE |
| **Training** | Searching for parameter values that make the loss small on the examples. Also called fitting |
| **Linear regression** | Fitting a straight line to examples by making the mean squared error small |

### Worth Memorising

| Item | Value or formula |
|---|---|
| A straight-line model | `\(\hat{y} = wx + b\)`{=latex}: slope times input, plus starting height. Two parameters |
| Error, for one example | prediction − label |
| Mean squared error | Square each error, add the squares, divide by the number of examples |
| Lines tried by a blind search | (values tried for each parameter) multiplied together, once for each parameter: 401 values each for 3 parameters is 64,481,201 |

### Review Questions

1. Somebody says "nobody wrote the rule, the program worked it out". For the taxi model,
which parts of the rule did a person write, and which parts did the examples decide?
2. Line A is wrong on every trip, and its errors add up to zero. How can both be true, and
what does squaring do about it?
3. In `\(\hat{y} = wx + b\)`{=latex}, which symbols are parameters and which is an input?
What is the difference?
4. The search at a step of 0.5 said the best line was a slope of 2.0 and a starting height
of 3.0. The search at a step of 0.01 said otherwise. Was the first search wrong?
5. One fare of the six is entered wrongly and the fitted slope goes from 1.97 to 3.14. What
does that tell you about what the program learned?

### Review Answers

1. A person chose the examples, the shape of the rule (a straight line), the loss (mean
squared error) and the search (which values to try and how fine the step). The examples
decided which two numbers won: the slope and the starting height.
2. Line A is too high on the three short trips and too low on the three long ones, and the
amounts must balance, because line A sits at the average fare. So they cancel when added. A square is never negative, so squared
errors cannot cancel. Line A's squared errors add up to 131.94, and its loss is 21.99.
3. `\(w\)`{=latex} and `\(b\)`{=latex} are parameters; `\(x\)`{=latex} is an input. An input
comes with each example and changes from one trip to the next. A parameter belongs to the
model: training sets it, and after training it is the same for every trip.
4. It was right about the lines it tried and silent about the rest. It tried 117 lines, and
of those 117 the best was a slope of 2.0 and a starting height of 3.0. The finer search
tried lines the first one never looked at, and one of them has a lower loss. A search of
this kind finds the best of what it tries, and cannot say whether a better line exists.
5. That what it learned is a summary of its examples, in the shape a person chose. The program kept,
of the lines it tried, the one with the lowest loss on six labels, and when one label changed, that line changed.
It had no means of knowing the label was wrong.

> **You understand this when** you can take any straight line, work out its loss on the six
> trips by hand, and say which numbers in what you just did were chosen by you and which
> would be chosen by training.
