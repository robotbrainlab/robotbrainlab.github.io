# The Slope, and Walking Downhill

Chapter 1 found a good value for a parameter by trying hundreds of values and keeping the
best. This chapter finds one in twenty steps, by asking one question at each step: which way
is downhill? By the end you
will be able to work out the slope of a curve from a table of small differences, take one
step downhill by hand, and say what goes wrong when the step is too large or too small.

*The problem.* Trying values until they fit worked for two numbers. I can't see it working
for a million.

*The question.* Standing at one value of a parameter, how do I know which way to move it,
and how far?

## The Short Answer

Do not try every value. Stand at one value and feel which way the ground slopes.

The loss in chapter 1 was a bowl. If you stand on the side of a bowl and the ground falls
away to your right, the bottom is to your right. You do not need to see the bottom to know
that. So take a step to the right, and ask the same question again.

That is the method. It needs one new idea, which is how to turn "which way does the
ground slope here?" into a number. That number has a name, the *derivative*, and it is less
than its name suggests. It is a slope, and you can find it with a calculator.

> **Note:** Two different slopes are in play in this chapter, and it is easy to mix them up.
> Chapter 1's model was a straight line, and its first parameter was *the slope of the fare
> line*, written `\(w\)`{=latex}. This chapter is about *the slope of the loss*: how the
> loss changes when `\(w\)`{=latex} changes. To keep them apart, this chapter calls the
> parameter `\(w\)`{=latex} wherever it can.

## The Slope of a Straight Line

Start with what school taught. A straight line has one slope, and it is the same
everywhere on the line: how far the line rises for each step of 1 to the right.

Chapter 1's fare line, *fare = 2 × distance + 3*, has a slope of 2. Go from 4 km to 5 km and
the fare rises by 2. Go from 4 km to 4.1 km and it rises by 0.2, which is still 2 for each
kilometre. To find the slope of a line from two of its points, divide the rise by the
distance you moved:

```text
  slope  =  rise / step
```

A line that falls as you move right has a negative slope. A flat line has a slope of zero.

## The Slope of a Curve Changes From Place to Place

A curve does not have one slope. A bowl is steep at its sides and flat at its bottom. So
for a curve the question has to be asked at one place: how steep is it *here*?

Take a simple curve, `\(y = x^2\)`{=latex}, and stand at
`\(x = 3\)`{=latex}, where `\(y = 9\)`{=latex}. Take a step of size `\(h\)`{=latex} to the
right, see how far the curve rose, and divide the rise by the step, exactly as for a line.
Then do it again with a smaller step.

<!-- lab: ch02/square.py lines=1-6 -->
```text
y = x squared, at x = 3, where y = 9
       step h         rise    rise / h
        1.000     7.000000       7.000
        0.100     0.610000       6.100
        0.010     0.060100       6.010
        0.001     0.006001       6.001
```

With a step of 1 the answer is 7. With a step of 0.1 it is 6.1. With smaller steps it is
6.01 and then 6.001. The answers are closing in on 6.

Two things are happening in that table, and both matter.

**The answer depends on the step, because the curve bends.** Dividing a rise by a step
gives the slope of the straight line between two points on the curve. Over a long step the
curve has bent a good deal, and that straight line is a poor match for it. Over a short
step it has hardly bent at all.

**The answers settle.** They do not wander. They close in on one number, and that number
is what "the slope at this place" means.

The number that the table settles towards is called the **derivative** of the curve at
that place. The derivative of `\(x^2\)`{=latex} at 3 is 6.

You do not have to take the table's word for it. School algebra shows why it settles, and
on what. Stand at any `\(x\)`{=latex} and step by `\(h\)`{=latex}. The curve goes from
`\(x^2\)`{=latex} to `\((x + h)^2\)`{=latex}. Multiply the bracket out:

```{=latex}
\begin{align*}
(x + h)^2 &= x^2 + 2xh + h^2 && \text{multiply out; at } x = 3,\ h = 0.1:\ 9 + 0.6 + 0.01 = 9.61 \\
\text{rise} &= 2xh + h^2 && \text{take away where you started, } x^2:\ 9.61 - 9 = 0.61 \\
\frac{\text{rise}}{h} &= 2x + h && \text{divide by the step: } 0.61 / 0.1 = 6.1
\end{align*}
```

Look at the last line. The rise divided by the step is `\(2x + h\)`{=latex}: twice where
you stand, plus the step itself. At `\(x = 3\)`{=latex} that is `\(6 + h\)`{=latex}, which
is every row of the table: 7, 6.1, 6.01, 6.001. Make the step as small as you like and what
is left is `\(2x\)`{=latex}.

So the derivative of `\(x^2\)`{=latex} is `\(2x\)`{=latex}, at every place at once. At 3
it is 6. At 5 it is 10, and the lab checks that with a second table. At 0 it is 0, which
is the flat bottom of the curve.

The field writes a derivative like this:

```{=latex}
\[ \frac{dy}{dx} = 2x \]
```

Read it as "d y by d x". On one line it is written `\(dy/dx\)`{=latex}. The letter d
stands for "a small change in". So the left side
says: a small change in `\(y\)`{=latex}, divided by the small change in `\(x\)`{=latex}
that caused it. It is "rise over step" in the field's handwriting. It is not a fraction you
can cancel, and the d is not a number.

> **Tip:** When you meet a derivative, say it as a sentence about two things: "how fast
> does *this* change when I nudge *that*?" `\(dy/dx\)`{=latex} is the change in
> `\(y\)`{=latex} per unit of `\(x\)`{=latex}, measured with a nudge too small for the
> curve to bend. If you can name the two things, you have read
> it.

## What the Sign and the Size Tell You

A derivative is one number, and it carries two pieces of news.

**Its sign says which way is uphill.** A positive derivative means the curve rises as you
move right. A negative derivative means it falls as you move right. Zero means it is flat
where you stand.

**Its size says how steep.** Ignore the sign, and a larger number is a steeper place. A
derivative near zero is nearly level.

That is all you need to walk downhill. If the derivative is positive, downhill is to the
left. If it is negative, downhill is to the right. Either way, **downhill is the direction
opposite to the sign of the derivative.**

## The Slope of the Loss

Now use it on the thing that matters. Chapter 1's last picture held the starting height at
3.12 and plotted the loss against `\(w\)`{=latex}. This chapter does the same: the height
stays at 3.12 throughout, and only `\(w\)`{=latex} moves. With the height held, the loss is
a curve with one input, like `\(x^2\)`{=latex}, and it has a slope at each place.

Stand at `\(w = 1\)`{=latex}, a fare line that charges 1 for each kilometre. Measure the
slope of the loss there the same way as before: step, see how far the loss rose, divide.

<!-- lab: ch02/slope.py lines=1-7 -->
```text
the loss at w = 1: 20.4111
measured, with smaller and smaller steps:
       step h    rise / h
       0.1000    -39.8400
       0.0100    -41.7900
       0.0010    -41.9850
       0.0001    -42.0045
```

Every answer is negative, so the loss *falls* as `\(w\)`{=latex} rises from 1. Downhill
is to the right, towards larger values of `\(w\)`{=latex}. And the answers are settling,
near −42. That is a steep place: raise `\(w\)`{=latex} by a tenth and the loss drops by
about 4.

Here is that slope drawn on chapter 1's bowl. Close to the dot, the straight line and the
curve cannot be told apart. That is what a derivative is: the slope of the straight line
that the curve looks like when you stand close enough to it.

![The loss against w, and a straight line with the slope of the loss at w = 1.](../labs/ch02/slope.pdf)

### A Formula for It

A table works, but it costs two computations of the loss for every slope, and it gives an
answer that is only close. The same algebra that gave `\(2x\)`{=latex} gives an exact
formula here.

Take one trip. Its error is the prediction minus the label; call it `\(e\)`{=latex}. Its
distance is `\(x\)`{=latex}, which is fixed: it belongs to the trip. The trip's share of
the loss is its squared error, `\(e^2\)`{=latex}.

One warning before the algebra. Two sections back, `\(x\)`{=latex} was the thing being
nudged. Here `\(x\)`{=latex} stays still, and the thing being nudged is `\(w\)`{=latex}.
Now raise `\(w\)`{=latex} by a small step `\(h\)`{=latex} and follow
what happens.

```{=latex}
\begin{align*}
\text{new prediction} &= \text{old prediction} + hx && \text{each km now costs } h \text{ more, and the trip is } x \text{ km} \\
\text{new error} &= e + hx && \text{the label has not moved} \\
(e + hx)^2 &= e^2 + 2ehx + h^2x^2 && \text{multiply out, as before} \\
\text{rise} &= 2ehx + h^2x^2 && \text{take away the old squared error, } e^2 \\
\frac{\text{rise}}{h} &= 2ex + hx^2 && \text{divide by the step}
\end{align*}
```

Make the step small and what is left is `\(2ex\)`{=latex}: **twice the error, times the
distance.** That is the slope of one trip's squared error.

The loss is the mean of the six squared errors. When each of the six rises by some amount,
their mean rises by the mean of those amounts. So the slope of the loss is the mean of the
six slopes:

```{=latex}
\[ \frac{dL}{dw} = \frac{2e_1x_1 + 2e_2x_2 + \dots + 2e_nx_n}{n} \]
```

Read it the way chapter 1 read the loss. `\(dL/dw\)`{=latex} is how fast the loss changes
as you nudge `\(w\)`{=latex}. `\(e_1\)`{=latex} is the error on trip 1 and
`\(x_1\)`{=latex} is its distance. Each term is one trip's "twice the error times the
distance". The line across the middle divides by the number of trips.

Work it at `\(w = 1\)`{=latex}:

<!-- lab: ch02/slope.py lines=9-18 -->
```text
from the formula, at w = 1:
    km    fare   error   2 x error x km
     1     5.2   -1.08            -2.16
     2     6.8   -1.68            -6.72
     3     9.1   -2.98           -17.88
     4    11.3   -4.18           -33.44
     6    14.6   -5.48           -65.76
     8    19.0   -7.88          -126.08
  added up:                   -252.04
  divided by 6 trips:         -42.0067
```

The formula gives [−42.0067]{.lab from="ch02/slope.py:formula-at-1"}. The table's last row
gave [−42.0045]{.lab from="ch02/slope.py:measured-at-1"}, and it was still closing in. The
two routes share the six trips and the model. They reach the slope differently: the table
from two values of the loss, the formula from the six errors. They agree to within 0.01,
and the small gap that is left is the last term of the derivation above, the one with
`\(h\)`{=latex} in it, averaged over the six trips. The table measured the slope. The formula computed it.

The formula also says something the table could not. Look at the last column: the 8 km
trip contributes −126.08 and the 1 km trip contributes −2.16. **A trip pulls on
`\(w\)`{=latex} in proportion to its error and to its distance.** A long trip that is
badly wrong pulls hardest. That is sensible: `\(w\)`{=latex} is the price of a kilometre,
and a long trip has the most kilometres for it to act on.

> **Note:** Some books halve this loss before they start, so that the 2 in the formula
> cancels and the slope is simply "error times distance". The bottom of the bowl
> stays in the same place, but every slope is half as large. That matters as soon as a
> slope is used to decide how far to move, and the Warning near the end of this chapter
> comes back to it. This book leaves the loss as chapter 1 defined it and
> keeps the 2 in view.

### The Slope at Five Places

Here is the formula at five values of `\(w\)`{=latex}:

<!-- lab: ch02/slope.py lines=20-26 -->
```text
the slope of the loss at five values of w:
       w   slope of the loss
    0.00            -85.3400   the loss falls
    1.00            -42.0067   the loss falls
    1.97              0.0267   nearly flat
    3.00             44.6600   the loss rises
    4.00             87.9933   the loss rises
```

Read it as a walk across the bowl from left to right. At 0 the loss is falling steeply.
At 1 it is falling about half as steeply. At 1.97, the best value chapter 1 found, it is nearly
flat. At 3 and at 4 it is rising, more and more steeply. The sign changes where the bowl
turns, and the size shrinks as you come near the bottom.

That last fact gives a test that chapter 1's search did not have. **At the bottom of this
curve the slope is zero.** At 1.97 the slope is 0.0267. That is small, and it is not zero.
It is also positive, which says that the bottom of the curve is a little to the left of
1.97.

Be exact about what the test covers. This curve is the loss with the height held at 3.12.
A slope of zero says you are at the bottom of *this curve*. It does not say whether 3.12 is
the best height. The walk below shows that limit with a number.

## Walking Downhill

Everything is now in place.

1. Stand at some value of `\(w\)`{=latex}.
2. Work out the slope of the loss there.
3. Move `\(w\)`{=latex} a little in the opposite direction.
4. Go back to 2.

"A little in the opposite direction" needs one decision: how far. The simplest answer is to
move by the slope multiplied by a small number. That number is called the **learning
rate**, and it is written `\(\eta\)`{=latex}, the Greek letter eta.

```{=latex}
\[ w_{\text{new}} = w - \eta \, \frac{dL}{dw} \]
```

Read it as: the new `\(w\)`{=latex} is the old one, minus the learning rate times the
slope. The minus sign is the whole idea. Where the slope is negative, subtracting it raises
`\(w\)`{=latex}. Where the slope is positive, subtracting it lowers `\(w\)`{=latex}.
Either way the move sets off downhill. Whether it ends up lower depends on how far it goes,
and the next section is about that.

One such move is called an **update**. Repeating updates is **gradient descent**.
*Descent* is the walking downhill. *Gradient* is a word for slope that chapter 4 explains
properly, when there is more than one parameter to walk on.

When to stop is one more choice for a person. Here it is the simplest one: a fixed number
of updates.

Take one update by hand. Start at `\(w = 1\)`{=latex}, where the slope is −42.0067, and
use a learning rate of 0.01:

```{=latex}
\begin{align*}
\eta \, \frac{dL}{dw} &= 0.01 \times (-42.0067) = -0.4201 && \text{the size of the move, rounded to four places} \\
w_{\text{new}} &= 1 - (-0.4201) = 1.4201 && \text{subtracting a negative number adds}
\end{align*}
```

`\(w\)`{=latex} has gone from 1 to [1.4201]{.lab from="ch02/descend.py:first-step"}. Now
do it twenty times, with a program:

<!-- lab: ch02/descend.py lines=1-11 -->
```text
start at w = 1, learning rate 0.01, 20 updates
  step         w   slope of the loss      loss
     0    1.0000            -42.0067   20.4111
     1    1.4201            -23.8038    6.5887
     2    1.6581            -13.4888    2.1502
     3    1.7930             -7.6437    0.7249
     4    1.8694             -4.3314    0.2672
     5    1.9127             -2.4545    0.1203
    10    1.9661             -0.1434    0.0510
    15    1.9692             -0.0084    0.0508
    20    1.9694             -0.0005    0.0508
```

Read down the columns.

**The loss never rises.** It goes from 20.41 to 0.0508. Nothing was tried and thrown
away. Each step used the slope where it stood and moved.

**On this bowl the steps get shorter without being told to.** The first update moved `\(w\)`{=latex} by
0.42, the second by 0.24, the third by 0.13. The learning rate did not change. The slope
did: it is large far from the bottom and small near it, and the move is the
slope times the learning rate. So the walk slows down as it arrives. Do not turn that
round. A small slope is not proof of being near a bottom: other losses have flat places
that are not a bottom, and chapter 18 shows them.

**After twenty updates the slope is nearly zero.** `\(w\)`{=latex} is
[1.9694]{.lab from="ch02/descend.py:end-from-1"} and the slope of the loss is
[0.0005]{.lab from="ch02/descend.py:end-slope"} in size. The walk stopped because it was
told to take twenty updates, not because it knew it had arrived. But look where it stands.
Chapter 1's search could only answer 1.97, because 1.97 was the closest value on its list.
The walk had no list, and it stands at 1.9694, between two values that the search tried.

Start on the other side of the bowl, at `\(w = 3\)`{=latex}, and the slope is positive, so
every update lowers `\(w\)`{=latex}:

<!-- lab: ch02/descend.py lines=13-23 -->
```text
start at w = 3, learning rate 0.01, 20 updates
  step         w   slope of the loss      loss
     0    3.0000             44.6600   23.0644
     1    2.5534             25.3073    7.4407
     2    2.3003             14.3408    2.4237
     3    2.1569              8.1265    0.8128
     4    2.0757              4.6050    0.2954
     5    2.0296              2.6095    0.1293
    10    1.9729              0.1525    0.0510
    15    1.9696              0.0089    0.0508
    20    1.9694              0.0005    0.0508
```

It arrives at the same place, [1.9694]{.lab from="ch02/descend.py:end-from-3"}, from the
other direction.

Now the limit that the last section promised. The walk moved `\(w\)`{=latex} and nothing
else. Stand where it ended and nudge the *other* parameter, the starting height, by 0.001:

<!-- lab: ch02/descend.py lines=25-28 -->
```text
at the end, w = 1.9694 and the height is 3.12
  the loss there:               0.0507585
  with the height 0.001 higher: 0.0507545
  raising the height lowers the loss: True
```

The loss falls. So the place where the walk ended is not the lowest loss this model can
reach. It is, to four decimal places, the lowest point of one curve, the one with the
height held at 3.12. Chapter 1's question, whether a search has found the lowest loss there
is, is still open, and it cannot be closed while only one parameter moves.

Now count the work, with care. Chapter 1's last picture computed the loss at 401 values of
`\(w\)`{=latex}, and the lowest was at 1.97. This walk used
[20]{.lab from="ch02/descend.py:updates"} slopes, one for each update, and reached 1.9694.
One slope costs about what one loss costs: each looks at the six trips once. It is not a
fair race yet. The 401 values were chosen to draw a picture, and the 20 updates had a start
and a learning rate that a person picked well. The next section shows what a poor pick
costs.

## The Learning Rate, Too Small and Too Large

The learning rate was 0.01 because I chose it. It is not a parameter of the model, and the
walk does not learn it. It is one more thing chosen by a person, and it is easy to choose
badly.

Here is the same walk, from the same start, at four learning rates. The table shows where
`\(w\)`{=latex} stands after each step.

<!-- lab: ch02/rates.py lines=1-9 -->
```text
w after each update, starting from w = 1
  step   rate 0.001    rate 0.01    rate 0.04    rate 0.05
     0       1.0000       1.0000       1.0000       1.0000
     1       1.0420       1.4201       2.6803       3.1003
     2       1.0822       1.6581       1.4481       0.6499
     3       1.1206       1.7930       2.3517       3.5087
     5       1.1926       1.9127       2.1750       4.0646
    10       1.3469       1.9661       1.9258      -2.5592
    20       1.5697       1.9694       1.9674     -19.1865
```

And the loss at the same steps:

<!-- lab: ch02/rates.py lines=11-19 -->
```text
the loss after each update
  step   rate 0.001    rate 0.01    rate 0.04    rate 0.05
     0      20.4111      20.4111      20.4111      20.4111
     1      18.6847       6.5887      11.0001      27.7634
     2      17.1048       2.1502       5.9391      37.7707
     3      15.6588       0.7249       3.2174      51.3918
     5      13.1242       0.1203       0.9666      95.1665
    10       8.4453       0.0510       0.0920     444.3956
    20       3.5118       0.0508       0.0508    9697.4647
```

**At 0.001 the walk is right and slow.** Every step is downhill. After twenty steps
`\(w\)`{=latex} has reached [1.5697]{.lab from="ch02/rates.py:end-001"} and the loss is
still [3.5118]{.lab from="ch02/rates.py:loss-001"}. It would get there. It needs many more
steps than twenty.

**At 0.01 it arrives.** This is the walk of the last section.

**At 0.04 it jumps over the bottom, every time, and still arrives.** Look at the first
three steps: 2.68, then 1.45, then 2.35. The bottom is near 1.97, and each update lands on
the other side of it. But each landing is closer than the last, so the loss falls at every
step and the walk settles. A walk that settles on a value is said to **converge**.

**At 0.05 it jumps over the bottom and lands further away than it started.** The first
update goes from 1 to 3.10. That is further from the bottom than 1 was, on the other side.
The slope is larger there, so the next jump is longer, and it lands further out again. The loss does not fall at all. It goes
from 20.41 to 27.76 to 37.77, and after twenty steps it is 9,697. A walk that runs away
like this is said to **diverge**.

Here are the first three walks as a picture. The fourth is left out because it leaves the
frame.

![Where w stands after each step, at three learning rates. The grey line is the bottom of the bowl.](../labs/ch02/walks.pdf)

So there are two ways to be wrong, and they do not look alike. The program counts the
signs of each:

<!-- lab: ch02/rates.py lines=21-26 -->
```text
what happened in 20 updates
   rate  loss rose  crossed the bottom
  0.001     0 times       0 times   loss still above 0.1
  0.010     0 times       0 times   loss below 0.1
  0.040     0 times      20 times   loss below 0.1
  0.050    20 times      20 times   worse than the start
```

| What you see as the walk runs | What it means | What to do |
|---|---|---|
| The loss falls at every step, slowly, and is still falling when you stop | The learning rate is too small | Raise it |
| The loss falls, and `\(w\)`{=latex} jumps from one side of the bottom to the other | The learning rate is large. It may still converge, as 0.04 did | Lower it a little, and watch |
| The loss rises | The learning rate is too large | Lower it |

On a loss as simple as this one, those three signs are enough. Chapter 22 comes back to
reading a loss when more than the learning rate can be wrong.

> **Warning:** These four numbers belong to this bowl. 0.04 converges here and 0.05 does
> not. What decides it is how quickly this bowl's slope grows as you move away from its
> bottom: the table of five places shows it growing by about 43 for each 1 of
> `\(w\)`{=latex}. Chapter 18 comes back to that. A different model or different data makes a
> different bowl, and the learning rate that worked here may be far too large or far too
> small there. Even the same bowl
> written another way changes it: in a book that halves its loss, every slope is half as
> large, so the same learning rate moves half as far. There is no value to memorise. What carries over is what to watch: print the
> loss at every step, and read it.

## What This Chapter Did, and What It Left Out

It replaced the blind search of chapter 1 with a walk. The walk uses the same four pieces
chapter 1 named: the examples, the model, the loss and a search. Only the search changed.
It no longer tries values and throws most of them away. It asks the loss which way is down.

Three things were left easy on purpose.

**Only one parameter moved.** The starting height stayed at 3.12, a value that chapter 1's
blind search had to find first. A walk that can only move one parameter while somebody else
supplies the other has not yet earned its place. Chapter 4 moves both at once.

**The loss was a bowl.** A bowl has one bottom, and with a learning rate that suits it,
walking downhill leads there: the walks from 1 and from 3 ended at the same value. Not every loss is a bowl. Chapter 18
asks what walking downhill finds on other shapes.

**The slope came from a formula worked out by hand.** That was possible because the model
is one multiplication and one addition. For a network it takes more organisation, and
chapter 7 is about that. Chapter 7 also comes back to the table of small differences, as a
way to check that a formula is right.

## Lab: Walk Down the Bowl

Allow forty minutes. You need Python, and for the last step you need `uv`. Every file you
write goes in one new folder.

**Step 1.** Make the folder, and copy two files from chapter 1's lab into it.

```bash
mkdir -p ~/sandbox/ch02
cd ~/sandbox/ch02
cp ~/sandbox/ch01/trips.py ~/sandbox/ch01/loss.py .
```

*Expected result:* a folder holding `trips.py` and `loss.py`. Run `python3 loss.py` and you
should see chapter 1's two tables again.

**Step 2.** Before you run anything, work out by hand the slope of
`\(y = x^2\)`{=latex} at `\(x = 5\)`{=latex} with a step of 0.1. Then save this as
`square.py` and run it.

<!-- lab-source: ch02/square.py -->
```python
"""The slope of a curve at one point, from a table of small differences."""


def square(x):
    return x * x


def differences(f, x, steps):
    """For each small step h: how far f rises over that step, divided by h."""
    rows = []
    for h in steps:
        rise = f(x + h) - f(x)
        rows.append((h, rise, rise / h))
    return rows


def show(x):
    print(f"y = x squared, at x = {x}, where y = {square(x)}")
    print("       step h         rise    rise / h")
    for h, rise, slope in differences(square, x, [1, 0.1, 0.01, 0.001]):
        print(f"  {h:11.3f}  {rise:11.6f}  {slope:10.3f}")
    print()


if __name__ == "__main__":
    show(3)
    show(5)
    last = differences(square, 3, [0.001])[0][2]
    print(f"result slope-at-3: {last:.3f}")
```

```bash
python3 square.py
```

*Expected result:* the two tables below. Every program in this lab but the last also ends
with lines that begin `result`. They repeat the figures this chapter quotes, and they are not
shown here.

<!-- lab: ch02/square.py lines=1-13 -->
```text
y = x squared, at x = 3, where y = 9
       step h         rise    rise / h
        1.000     7.000000       7.000
        0.100     0.610000       6.100
        0.010     0.060100       6.010
        0.001     0.006001       6.001

y = x squared, at x = 5, where y = 25
       step h         rise    rise / h
        1.000    11.000000      11.000
        0.100     1.010000      10.100
        0.010     0.100100      10.010
        0.001     0.010001      10.001
```

Your hand answer should be 10.1: `\(5.1^2 = 26.01\)`{=latex}, which is a rise of 1.01 over
a step of 0.1. If you got 10, you worked out the derivative, which is where the table is
heading, and not the row for a step of 0.1.

**Step 3.** Save this as `slope.py`. It measures the slope of the loss with a table, and
computes it with the formula.

<!-- lab-source: ch02/slope.py -->
```python
"""The slope of the loss, two ways: measured, and from a formula."""
# lab-depends: trips.py
# lab-depends: loss.py
from loss import loss, predict
from trips import TRIPS

HEIGHT = 3.12   # the starting height is held here, where chapter 1 found it


def bowl(w):
    """The loss with the height held still. One number in, one number out."""
    return loss(w, HEIGHT)


def measured(w, h):
    """Take a small step h and see how far the loss rises, divided by h."""
    return (bowl(w + h) - bowl(w)) / h


def formula(w):
    """Twice the error times the distance, averaged over the trips."""
    total = 0.0
    for km, fare in TRIPS:
        error = predict(w, HEIGHT, km) - fare
        total += 2 * error * km
    return total / len(TRIPS)


def direction(value):
    """Say in words which way the loss goes as w is raised."""
    if abs(value) < 0.5:
        return "nearly flat"
    return "the loss rises" if value > 0 else "the loss falls"


if __name__ == "__main__":
    w = 1
    print(f"the loss at w = {w}: {bowl(w):.4f}")
    print("measured, with smaller and smaller steps:")
    print("       step h    rise / h")
    for h in [0.1, 0.01, 0.001, 0.0001]:
        print(f"  {h:11.4f}  {measured(w, h):10.4f}")
    print()

    print(f"from the formula, at w = {w}:")
    print("    km    fare   error   2 x error x km")
    for km, fare in TRIPS:
        error = predict(w, HEIGHT, km) - fare
        print(f"  {km:4d}  {fare:6.1f}  {error:+6.2f}  {2 * error * km:15.2f}")
    print(f"  added up:           {formula(w) * len(TRIPS):15.2f}")
    print(f"  divided by {len(TRIPS)} trips:  {formula(w):15.4f}")
    print()

    # The two routes must agree. If the formula had a wrong sign, this stops.
    gap = abs(measured(w, 0.0001) - formula(w))
    assert gap < 0.01, "the formula and the table disagree"

    print("the slope of the loss at five values of w:")
    print("       w   slope of the loss")
    for w in [0, 1, 1.97, 3, 4]:
        value = formula(w)
        print(f"  {w:6.2f}  {value:18.4f}   {direction(value)}")
    print()
    print(f"result measured-at-1: {measured(1, 0.0001):.4f}")
    print(f"result formula-at-1: {formula(1):.4f}")
    print(f"result gap-at-1: {abs(measured(1, 0.0001) - formula(1)):.4f}")
    print(f"result formula-at-3: {formula(3):.4f}")
    print(f"result formula-at-best: {formula(1.97):.4f}")
```

```bash
python3 slope.py
```

*Expected result:* the three tables below.

<!-- lab: ch02/slope.py lines=1-26 -->
```text
the loss at w = 1: 20.4111
measured, with smaller and smaller steps:
       step h    rise / h
       0.1000    -39.8400
       0.0100    -41.7900
       0.0010    -41.9850
       0.0001    -42.0045

from the formula, at w = 1:
    km    fare   error   2 x error x km
     1     5.2   -1.08            -2.16
     2     6.8   -1.68            -6.72
     3     9.1   -2.98           -17.88
     4    11.3   -4.18           -33.44
     6    14.6   -5.48           -65.76
     8    19.0   -7.88          -126.08
  added up:                   -252.04
  divided by 6 trips:         -42.0067

the slope of the loss at five values of w:
       w   slope of the loss
    0.00            -85.3400   the loss falls
    1.00            -42.0067   the loss falls
    1.97              0.0267   nearly flat
    3.00             44.6600   the loss rises
    4.00             87.9933   the loss rises
```

The program holds one line that begins `assert`. It stops the program if the table and the
formula disagree. Try it: inside the function `formula`, change `predict(w, HEIGHT, km) - fare` to
`fare - predict(w, HEIGHT, km)`, which turns every error upside down, and run it again. The
six rows of the second table still show the true errors, because they are worked out
separately. The two totals under them come from `formula`, and they now read 252.04 and
42.0067 with no minus sign. Then the program stops with
`the formula and the table disagree`. Put the line back.

**Step 4.** By hand, with a calculator. Stand at `\(w = 3\)`{=latex}, with the height at
3.12. Work out the six errors, then "twice the error times the distance" for each trip,
then their mean. Then take one update with a learning rate of 0.01. Save this as
`check.py` and run it to check yourself.

<!-- lab-source: ch02/check.py -->
```python
"""The key to the hand exercise: one update from w = 3."""
# lab-depends: trips.py
# lab-depends: loss.py
# lab-depends: slope.py
from loss import predict
from slope import HEIGHT, bowl, formula
from trips import TRIPS

w, rate = 3, 0.01
print(f"at w = {w}, with the height held at {HEIGHT}:")
print("    km    fare   error   2 x error x km")
for km, fare in TRIPS:
    error = predict(w, HEIGHT, km) - fare
    print(f"  {km:4d}  {fare:6.1f}  {error:+6.2f}  {2 * error * km:15.2f}")
print(f"  added up:           {formula(w) * len(TRIPS):15.2f}")
print(f"  divided by {len(TRIPS)} trips:  {formula(w):15.4f}")
new = w - rate * formula(w)
print(f"one update: {w} - {rate} x {formula(w):.4f} = {new:.4f}")
print(f"the loss before: {bowl(w):.4f}   the loss after: {bowl(new):.4f}")
print()
print(f"result slope-at-3: {formula(w):.4f}")
print(f"result after-one-update: {new:.4f}")
```

```bash
python3 check.py
```

*Expected result:*

<!-- lab: ch02/check.py lines=1-12 -->
```text
at w = 3, with the height held at 3.12:
    km    fare   error   2 x error x km
     1     5.2   +0.92             1.84
     2     6.8   +2.32             9.28
     3     9.1   +3.02            18.12
     4    11.3   +3.82            30.56
     6    14.6   +6.52            78.24
     8    19.0   +8.12           129.92
  added up:                    267.96
  divided by 6 trips:          44.6600
one update: 3 - 0.01 x 44.6600 = 2.5534
the loss before: 23.0644   the loss after: 7.4407
```

The slope is positive, so the update must make `\(w\)`{=latex} smaller. If your new
`\(w\)`{=latex} is 3.4466, you added where the rule subtracts.

**Step 5.** Save this as `descend.py`.

<!-- lab-source: ch02/descend.py -->
```python
"""Walk downhill: move w a small step against the slope of the loss."""
# lab-depends: trips.py
# lab-depends: loss.py
# lab-depends: slope.py
from loss import loss
from slope import HEIGHT, bowl, formula


def walk(start, rate, steps):
    """Take `steps` updates. Returns each place: (step, w, slope, loss)."""
    w = start
    path = []
    for step in range(steps + 1):
        steep = formula(w)              # the slope of the loss, here
        path.append((step, w, steep, bowl(w)))
        if step < steps:
            w = w - rate * steep        # the update
    return path


def show(path, which):
    print("  step         w   slope of the loss      loss")
    for step, w, steep, value in path:
        if step in which:
            print(f"  {step:4d}  {w:8.4f}  {steep:18.4f}  {value:8.4f}")


if __name__ == "__main__":
    rate, steps = 0.01, 20
    print(f"start at w = 1, learning rate {rate}, {steps} updates")
    path = walk(1, rate, steps)
    show(path, [0, 1, 2, 3, 4, 5, 10, 15, 20])
    print()
    print(f"start at w = 3, learning rate {rate}, {steps} updates")
    other = walk(3, rate, steps)
    show(other, [0, 1, 2, 3, 4, 5, 10, 15, 20])
    print()

    # The walk moved w only. Is the place it ended the lowest loss of all?
    # Nudge the OTHER parameter, the height, and see.
    end_w = path[-1][1]
    here = loss(end_w, HEIGHT)
    nudged = loss(end_w, HEIGHT + 0.001)
    print(f"at the end, w = {end_w:.4f} and the height is {HEIGHT}")
    print(f"  the loss there:               {here:.7f}")
    print(f"  with the height 0.001 higher: {nudged:.7f}")
    print(f"  raising the height lowers the loss: {nudged < here}")
    print()
    end, far = path[-1], other[-1]
    print(f"result first-step: {path[1][1]:.4f}")
    print(f"result end-from-1: {end[1]:.4f}")
    print(f"result end-from-3: {far[1]:.4f}")
    print(f"result end-loss: {end[3]:.4f}")
    print(f"result end-slope: {abs(end[2]):.4f}")
    print(f"result updates: {steps}")
```

```bash
python3 descend.py
```

*Expected result:* two walks, one from each side of the bowl, ending at the same value,
and then the check on the other parameter.

<!-- lab: ch02/descend.py lines=1-28 -->
```text
start at w = 1, learning rate 0.01, 20 updates
  step         w   slope of the loss      loss
     0    1.0000            -42.0067   20.4111
     1    1.4201            -23.8038    6.5887
     2    1.6581            -13.4888    2.1502
     3    1.7930             -7.6437    0.7249
     4    1.8694             -4.3314    0.2672
     5    1.9127             -2.4545    0.1203
    10    1.9661             -0.1434    0.0510
    15    1.9692             -0.0084    0.0508
    20    1.9694             -0.0005    0.0508

start at w = 3, learning rate 0.01, 20 updates
  step         w   slope of the loss      loss
     0    3.0000             44.6600   23.0644
     1    2.5534             25.3073    7.4407
     2    2.3003             14.3408    2.4237
     3    2.1569              8.1265    0.8128
     4    2.0757              4.6050    0.2954
     5    2.0296              2.6095    0.1293
    10    1.9729              0.1525    0.0510
    15    1.9696              0.0089    0.0508
    20    1.9694              0.0005    0.0508

at the end, w = 1.9694 and the height is 3.12
  the loss there:               0.0507585
  with the height 0.001 higher: 0.0507545
  raising the height lowers the loss: True
```

**Step 6.** Save this as `rates.py`. Before you run it, look at the four learning rates at
the top and write down which of them you expect to make the loss rise.

<!-- lab-source: ch02/rates.py -->
```python
"""The same walk at four learning rates, on this one bowl."""
# lab-depends: trips.py
# lab-depends: loss.py
# lab-depends: slope.py
# lab-depends: descend.py
from descend import walk

STEPS = 20
RATES = [0.001, 0.01, 0.04, 0.05]


def verdict(path):
    """Describe a walk from its own numbers, so the words cannot go stale."""
    losses = [value for _, _, _, value in path]
    slopes = [steep for _, _, steep, _ in path]
    rose = sum(1 for a, b in zip(losses, losses[1:]) if b > a)
    flips = sum(1 for a, b in zip(slopes, slopes[1:]) if a * b < 0)
    if losses[-1] > losses[0]:
        kind = "worse than the start"
    elif losses[-1] > 0.1:
        kind = "loss still above 0.1"
    else:
        kind = "loss below 0.1"
    return rose, flips, kind


if __name__ == "__main__":
    shown = [0, 1, 2, 3, 5, 10, 20]
    walks = {rate: walk(1, rate, STEPS) for rate in RATES}
    heads = "".join(f"{'rate ' + str(rate):>13}" for rate in RATES)

    print("w after each update, starting from w = 1")
    print("  step" + heads)
    for step in shown:
        row = "".join(f"{walks[rate][step][1]:13.4f}" for rate in RATES)
        print(f"  {step:4d}" + row)
    print()
    print("the loss after each update")
    print("  step" + heads)
    for step in shown:
        row = "".join(f"{walks[rate][step][3]:13.4f}" for rate in RATES)
        print(f"  {step:4d}" + row)
    print()
    print(f"what happened in {STEPS} updates")
    print("   rate  loss rose  crossed the bottom")
    for rate in RATES:
        rose, flips, kind = verdict(walks[rate])
        print(f"  {rate:5.3f}  {rose:4d} times  {flips:6d} times   {kind}")
    print()
    for rate in RATES:
        rose, flips, _ = verdict(walks[rate])
        name = str(rate).replace("0.", "")
        print(f"result end-{name}: {walks[rate][-1][1]:.4f}")
        print(f"result loss-{name}: {walks[rate][-1][3]:.4f}")
        print(f"result rose-{name}: {rose}")
        print(f"result crossed-{name}: {flips}")
```

```bash
python3 rates.py
```

*Expected result:*

<!-- lab: ch02/rates.py lines=1-26 -->
```text
w after each update, starting from w = 1
  step   rate 0.001    rate 0.01    rate 0.04    rate 0.05
     0       1.0000       1.0000       1.0000       1.0000
     1       1.0420       1.4201       2.6803       3.1003
     2       1.0822       1.6581       1.4481       0.6499
     3       1.1206       1.7930       2.3517       3.5087
     5       1.1926       1.9127       2.1750       4.0646
    10       1.3469       1.9661       1.9258      -2.5592
    20       1.5697       1.9694       1.9674     -19.1865

the loss after each update
  step   rate 0.001    rate 0.01    rate 0.04    rate 0.05
     0      20.4111      20.4111      20.4111      20.4111
     1      18.6847       6.5887      11.0001      27.7634
     2      17.1048       2.1502       5.9391      37.7707
     3      15.6588       0.7249       3.2174      51.3918
     5      13.1242       0.1203       0.9666      95.1665
    10       8.4453       0.0510       0.0920     444.3956
    20       3.5118       0.0508       0.0508    9697.4647

what happened in 20 updates
   rate  loss rose  crossed the bottom
  0.001     0 times       0 times   loss still above 0.1
  0.010     0 times       0 times   loss below 0.1
  0.040     0 times      20 times   loss below 0.1
  0.050    20 times      20 times   worse than the start
```

Only 0.05 makes the loss rise. If you also wrote down 0.04, look at its column again: it
crosses the bottom at every step and the loss still falls every time.

**Step 7.** Draw it. Save this as `plot.py`.

<!-- lab-source: ch02/plot.py -->
```python
"""Two pictures: the slope of the bowl at one point, and three walks."""
# lab-depends: trips.py
# lab-depends: loss.py
# lab-depends: slope.py
# lab-depends: descend.py
# lab-depends: rates.py
import pathlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from descend import walk
from rates import RATES, STEPS
from slope import bowl, formula

HERE = pathlib.Path(__file__).parent

# Picture 1: the bowl, and the straight line that has its slope at w = 1.
ws = [round(i * 0.01, 2) for i in range(401)]
at = 1
steep = formula(at)
near = [0.5, 1.5]
fig, ax = plt.subplots(figsize=(4.6, 2.8))
ax.plot(ws, [bowl(w) for w in ws], color="black", linewidth=1.2,
        label="the loss")
ax.plot(near, [bowl(at) + steep * (w - at) for w in near], color="grey",
        linestyle="--", linewidth=1.0,
        label=f"a straight line with slope {steep:.1f}")
ax.scatter([at], [bowl(at)], color="black", zorder=3)
ax.set_xlabel("w (the height is held at 3.12)")
ax.set_ylabel("loss")
ax.set_ylim(-5, 90)
ax.spines[["top", "right"]].set_visible(False)
ax.legend(frameon=False, fontsize=8)
fig.tight_layout()
fig.savefig(HERE / "slope.pdf", metadata={"CreationDate": None})

# Picture 2: where each walk stands after each step. The largest rate is
# left out: it leaves the picture after a few steps. Its numbers are in
# the table that rates.py prints.
drawn = RATES[:3]
styles = ["dotted", "solid", "dashed"]
fig, ax = plt.subplots(figsize=(4.6, 3.0))
for rate, style in zip(drawn, styles):
    path = walk(1, rate, STEPS)
    ax.plot([step for step, _, _, _ in path], [w for _, w, _, _ in path],
            color="black", linestyle=style, linewidth=1.1,
            label=f"rate {rate}")
bottom = walk(1, 0.01, 200)[-1][1]
ax.axhline(bottom, color="grey", linewidth=0.6)
ax.set_xlabel("step")
ax.set_ylabel("w")
ax.set_xlim(0, STEPS)
ax.set_ylim(0.8, 3.0)
ax.set_xticks(range(0, STEPS + 1, 5))
ax.spines[["top", "right"]].set_visible(False)
ax.legend(frameon=False, fontsize=8, loc="upper right")
fig.tight_layout()
fig.savefig(HERE / "walks.pdf", metadata={"CreationDate": None})

print(f"slope.pdf: the bowl, and a line of slope {steep:.4f} at w = {at}")
print(f"walks.pdf: {len(drawn)} walks of {STEPS} steps each")
print(f"  the grey line is the bottom of the bowl, at w = {bottom:.4f}")
```

```bash
uv run --with matplotlib==3.11.2 python plot.py
```

*Expected result:* two new files, `slope.pdf` and `walks.pdf`, which are the two pictures
in this chapter, and these lines:

<!-- lab: ch02/plot.py -->
```text
slope.pdf: the bowl, and a line of slope -42.0067 at w = 1
walks.pdf: 3 walks of 20 steps each
  the grey line is the bottom of the bowl, at w = 1.9694
```

## Summary, Key Terms, and Review Questions

### Summary

A straight line has one slope. A curve has a slope at each place, and you can find it by
taking a small step, seeing how far the curve rose, and dividing the rise by the step. As
the step shrinks the answers settle on one number, the derivative. For `\(x^2\)`{=latex}
the derivative is `\(2x\)`{=latex}, and school algebra shows why. The sign of a derivative
says which way is uphill, and its size says how steep. With the starting height held at
3.12, the slope of chapter 1's loss is the mean, over the trips, of twice the error times
the distance; at `\(w = 1\)`{=latex} it is −42.0067, and a table of small differences
agrees. Gradient descent uses that slope: move `\(w\)`{=latex} against it, by the learning
rate times the slope, and repeat. From 1 and from 3, with a learning rate of 0.01, twenty
updates end at 1.9694, where the slope is nearly zero. That is, to four decimal places,
the bottom of one curve, with the height held at 3.12: nudge the height and the loss falls
again. The learning rate is chosen by a
person. On this bowl, 0.001 is slow, 0.04 jumps across the bottom at every step and still
converges, and 0.05 diverges: the loss rises at every step. Only one parameter moved in
this chapter, and the loss was a bowl.

### Key Terms

| Term | Meaning |
|---|---|
| **Derivative** | The slope of a curve at one place: how much the output changes for a small change in the input, divided by that change. It is the number a table of smaller and smaller steps settles on |
| **Gradient descent** | Finding a low loss by repeating one move: work out the slope of the loss, and shift the parameter a little the opposite way |
| **Learning rate** | The small number that the slope is multiplied by, to give the size of an update. It is chosen by a person, not learned. Written `\(\eta\)`{=latex} |
| **Update** | One move of gradient descent: the new value is the old one, minus the learning rate times the slope |
| **Converge** | Of a walk: to settle on one value |
| **Diverge** | Of a walk: to run further away at each step, with the loss rising |

### Worth Memorising

| Item | Value or formula |
|---|---|
| The slope of a curve, measured | How far the curve rises over a small step, divided by the step. Smaller steps give closer answers, down to a limit set by how a computer stores numbers (chapter 19) |
| The derivative of `\(x^2\)`{=latex} | `\(2x\)`{=latex} |
| The slope of a squared error as `\(w\)`{=latex} changes, in a straight-line model | twice the error, times the input |
| One update of gradient descent | `\(w_{\text{new}} = w - \eta \, dL/dw\)`{=latex} |
| Which way is downhill | Opposite to the sign of the derivative |

### Review Questions

1. A friend has never met a derivative. Explain what the derivative of a curve at a point
is, using a table and no formula.
2. At `\(w = 3\)`{=latex} the slope of the loss is +44.66. Which way should
`\(w\)`{=latex} move, and what is the new `\(w\)`{=latex} after one update with a
learning rate of 0.01?
3. The updates in the first walk moved `\(w\)`{=latex} by 0.42, then 0.24, then 0.13. The
learning rate never changed. Why did the moves get shorter?
4. You start a training run and the loss goes 20.4, 27.8, 37.8. What has happened, and what
do you change?
5. Two walks both reach a loss of 0.0508 on this bowl, one at a learning rate of 0.01 and
one at 0.04. How do their paths differ, and how would you see the difference in the
numbers?
6. Chapter 1's search could not say whether it had found the lowest loss. What test does
this chapter give, and where does the test stop being enough?

### Review Answers

1. Stand at the point. Take a step to the right, see how far the curve rose, and divide
the rise by the step. Do it again with a step ten times smaller, and again. The answers
change less and less and close in on one number. That number is the derivative: the slope
of the curve at that point.
2. The slope is positive, so the loss rises as `\(w\)`{=latex} rises, and `\(w\)`{=latex}
should move down. The update subtracts 0.01 times 44.66, which is 0.4466, so the new
`\(w\)`{=latex} is 2.5534.
3. An update moves by the learning rate times the slope. The learning rate stayed at 0.01,
but the slope shrank as the walk came nearer the bottom: −42.0, then −23.8, then −13.5. A
smaller slope gives a shorter move.
4. The loss is rising at every step, so the walk is diverging: each update jumps over the
bottom and lands further away than it started. The learning rate is too large for this
loss. Lower it and start again.
5. At 0.01 the walk comes in from one side and never crosses the bottom. At 0.04 it jumps
across the bottom at every step, landing closer each time. In the numbers, the sign of the
slope stays the same throughout the first walk and flips at every step of the second. The
loss falls at every step in both.
6. The test is the slope: at the bottom of the curve it is zero, and the walk ended where
it was 0.0005 in size. The test stops being enough in two ways. It covers only the
parameter that moved: with the height held at 3.12 the walk came to within four decimal places
of the bottom of one curve, and nudging the height lowered the loss again. And it relies on the curve being a bowl,
with one bottom. On a loss of another shape, a slope of zero can be found at places that
are not the lowest point, and chapter 18 takes that up.

> **You understand this when** you can stand at any value of `\(w\)`{=latex}, work out the
> slope of the loss there by hand, take one update, and say before you compute it which
> way `\(w\)`{=latex} will move.
