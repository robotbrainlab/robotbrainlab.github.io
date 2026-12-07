# Preface

People say a program "learned" something. They say a model "understands" language, that it was
"trained", that it has "billions of parameters". These words are used as if everybody knew what
is behind them. This book is for the reader who does not, and who wants to find out by doing
the arithmetic rather than by taking anybody's word for it.

It starts with one adjustable number and ends with a language model that you train on your own
machine and then change. Each step on the way is worked with numbers you can check, and an
idea is used only after the book has taught it.

## Who This Book Is For

You can write Python: functions, loops, lists, a file you run from a terminal. You remember
school algebra well enough to read an equation such as *y = 2x + 3* and to read a graph.

That is all this book assumes. It assumes no calculus, no linear algebra, no probability and
no machine learning. Each of those is taught in the chapter that first needs it, with an
example small enough to check by hand.

## How This Book Is Organized

There are eight parts, and they build one thing in order.

- **Part I, From One Number to a Network.** One small network, worked by hand and then in
  code, until nothing in it is hidden.
- **Part II, Making Training Work.** Why a network that should learn does not, and what is
  done about it.
- **Part III, Networks for Images.** The first network whose shape matches its data.
- **Part IV, The Bridge.** Text turned into numbers, and four attempts at a model that
  predicts the next word.
- **Part V, The Transformer.** The model behind today's language models, built piece by
  piece.
- **Part VI, Train It and Run It.** Your own model, trained on your own machine, measured,
  and made to run faster.
- **Part VII, Change It.** A published model, loaded into the code you wrote, and taught to
  do new things.
- **Part VIII, What Next.** What this book did not teach, and what to read after it.

Four appendices close the book: a cheat sheet, a bank of interview questions, a glossary and
an index.

## How to Use This Book

Read the chapters in order. Each one opens with a problem, in the words of somebody who has
read every chapter before it, and nothing in a chapter leans on a later one.

Do the labs. Every chapter in Parts I to VII has one, and every step says what you should
see, so you can be wrong and find out. A chapter you have only read is a chapter you can
recognise. A chapter whose lab you have done is one you can explain.

Check the arithmetic. Where the book works something by hand, the numbers are small on
purpose. Take a calculator and follow them.

## What You Need Installed

- **Python 3.15.** The early chapters need nothing else.
- **`uv`**, a tool that installs Python packages into a folder of their own, so that a lab
  never changes the Python you use for other work.

The labs use three packages, and each lab says when it first needs one:

| Package | Version | First needed |
|---|---|---|
| Matplotlib | 3.11.2 | Chapter 1, to draw a plot |
| NumPy | 2.5.5 | Chapter 3 |
| PyTorch | 2.15.0 | Chapter 13 |

Every figure this book prints came from a program run on one machine: an Apple M4 laptop
with 16 GB of memory, running macOS 27. Where a result depends on the machine, the chapter
says so, and tells you what range to expect on yours.

> **Note:** Versions date. The three above are the ones every figure in this book was
> produced with. A later version will usually give the same results, and where a lab's
> result is a trained model's score, the chapter gives a range and not one number.

## Conventions Used in This Book

**A term in bold** is being defined, there and then. Every such term is in that chapter's
*Key Terms* table and in the glossary.

A block like this one is something you type, or the contents of a file:

```python
print("hello")
```

A block like this one is what a program printed:

```text
hello
```

Three kinds of note stand apart from the text:

> **Tip:** Something that saves time or trouble.

> **Note:** Something to be aware of, including anything that will date.

> **Warning:** Something that can cost you a wrong conclusion.

Mathematics is set like this: `\(y = 2x + 3\)`{=latex}. A formula is a sentence, and the
book reads each new one aloud the first time it appears.
