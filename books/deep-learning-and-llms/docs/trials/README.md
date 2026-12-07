# The two labs that were tried before chapter 1

Run on 2026-12-07. `../../TOC.md` names two labs whose claim might not hold on the owner's
machine, and says each *"is tried before chapter 1 is written. If either does not appear,
its row changes to say so."*

**Both appear. Neither row changes.** What follows is what each run showed and, as
important, what it did not. **Every figure below was copied from a saved `.out` file in this
folder.**

**These are trials, not the book's labs.** They show that an effect can be seen on this
machine and under which conditions. Chapters 14, 21 and 25 write their own programs in
`../../labs/`, with these as a starting point.

| File | What |
|---|---|
| `digits.py` | Reads the MNIST digit files. They are not in the repository: set `MNIST_DIR` |
| `width.py`, `width.out` | Trial 2: a larger model on new pictures |
| `depth.py`, `depth.out` | Trial 1, first run: depth, in three arms, 10 epochs |
| `depth2.py`, `depth2.out` | Trial 1, second run: 30 epochs, two learning rates, a correct skip-connection arm |

The machine and versions are in `../../labs/README.md`. Every cell is three seeds, and a
verdict is printed by the program, which calls a difference real only when every run of
one side is beyond every run of the other.

---

## Trial 2 — a larger model that does better on new data (chapter 14)

**The warning it answers.** A reviewer said this *"usually needs some labels made wrong on
purpose before it shows on digits."*

**The set-up.** One hidden layer. Only its width changes, from 2 to 4,096. 4,000 training
pictures, so that a wide model can fit them all exactly. Each model is trained for 300
epochs. Two arms: the labels as published, and 600 of the 4,000 labels made wrong.

**What it showed.**

- **With the published labels, larger is better, and no wrong label is needed.** From width
  16 upward every model gets every training picture right (train error 0.0000). The error on
  10,000 new pictures still falls all the way: 0.0959 at width 16, 0.0779 at 64, 0.0672 at
  256, 0.0585 at 1,024, 0.0528 at 4,096. Width 4,096 is better than widths 32, 64 and 256,
  outside the spread, in every comparison the program made.
- **The rise and the second fall need the wrong labels.** With the published labels the
  error on new pictures never rises. With 600 wrong labels it falls to 0.2115 at width 8,
  **rises to 0.2371 at width 16**, and then falls to 0.1148 at width 4,096. The ranges at
  width 8 (0.2053 to 0.2213) and width 16 (0.2289 to 0.2414) do not overlap.

**So the reviewer was half right.** The plain claim in the contents row, *a larger model
that does better on new data*, shows on clean digits. The curve that goes up and comes down
again shows only with wrong labels.

**What it did not show.**

- One training recipe: Adam, 300 epochs, nothing to hold the model back. A different recipe
  may move the peak or flatten it.
- The widths double each time, so the peak is one point wide. A finer sweep between 8 and
  32 is needed before a chapter says where the peak is.
- The peak is at width 16, where the model still gets 0.0752 of its training labels wrong.
  The model first fits every training label at width 128. The chapter must not say the peak
  is "where the model first fits the data" without measuring it.

---

## Trial 1 — a deeper network that trains worse (chapters 21 and 25)

**The warning it answers.** A reviewer said the published result compares 20 layers with 56
on colour photographs, and that a deep network on digits, *"with good starting values and
normalisation, may not get worse at all."*

**The set-up.** Fully connected layers, 64 wide, on 20,000 digits. Only the depth changes.
The thing measured is the **training** loss: a deeper network that ends with a higher
*training* loss is not memorising too much. It is harder to train.

**What it showed.**

- **It gets worse, with good starting values and with normalisation.** With batch
  normalisation after every layer and the standard starting rule, after 30 epochs and with
  the better of two learning rates for each depth: 2 layers end at 0.0005 to 0.0009, and
  **56 layers at 1.9295 to 2.0656**. A network that guesses gives 2.30. 20 layers end
  between 0.0262 and 0.0321, taking both learning rates together.
- **At 56 layers it is worse, not only slower.** Between epoch 20 and epoch 30 its loss
  went from 2.0167 to 2.0112 on average, and fell in 2 of 3 runs. It has all but stopped.
  **At 20 layers the run cannot tell worse from slower**: at a rate of 0.01 its loss is
  still falling at epoch 30 (0.0952 to 0.1074 after 10 epochs, 0.0444 to 0.0483 after 20,
  0.0262 to 0.0310 after 30).
- **A skip connection helps, outside the spread.** With one added around every layer and
  nothing else changed, 56 layers end at 0.0778 to 0.1782 where they ended at 1.9295 to
  2.0656 without. That holds at both learning rates.
- **The skip connection does not make 56 layers as good as 2 here.** 0.0778 to 0.1782
  against 0.0005 to 0.0014. Its loss is still falling at epoch 30, in 3 of 3 runs.

**What it did not show, and one thing that went wrong.**

- **The first run's skip-connection arm was badly built, and its result means nothing.** It
  had no normalisation, so each layer added to a sum that nothing kept in range. Every run
  from 10 layers gave "not a number". That arm differed from its neighbour in two things,
  not one. `depth2.py` has the arm with one difference.
- **The first run's plain arm blew up from 20 layers** (5 of its 9 deep runs gave "not a
  number") at a learning rate of 0.05. That is a different failure from training worse. It
  is chapter 19's and chapter 22's subject, and a ready example for them.
- **With a skip connection the learning rate matters a great deal.** At 20 layers: 0.0011 to
  0.0020 at a rate of 0.01, and 0.1226 to 0.2514 at 0.05. Two rates are too few to say
  which is best.
- The network is 64 wide and fully connected. The published result is for convolutional
  networks on colour photographs. **This trial says the effect can be seen on digits. It
  does not reproduce the published result**, and chapter 25 still measures it on the
  photographs.
- The skip is added after the activation. That is not the form current networks use, and
  chapter 21 chooses its own.
