# Interview Bank

A hundred and thirty-eight questions of the kind this book prepares you to answer, each keyed to
the chapter that holds the answer.

**The questions came first.** Every one was written from the contents, before any chapter
existed, so they are not a summary of what got written: they are the standard it has to
meet. A chapter is not finished until its questions can be answered from it, and if one
cannot, the chapter is short of something rather than the question being unfair.

**The answers are at the end, and they are written to be said.** Each is about what sixty
seconds of speech holds: the mechanism, the trade-off, and how you would check it. Each is
written from its own chapter, read immediately before, and each is written after every
chapter is finished. Until then this appendix holds the questions alone.

**There are no chapter numbers inside an answer**, because an answer is a thing you say and
nobody says a chapter number out loud. The *Ch* column is where to go when an answer raises
something you cannot yet defend.

**Two chapters carry no question, on purpose.** Chapter 56 is a list of what this book left
out, and chapter 57 is advice about what to read next. Neither is something anybody will
ask you. Every other chapter has at least one, and most have two or three.

## Part I · From One Number to a Network

| # | Question | Ch |
|---|---|---|
| 1 | Nobody wrote the rule a trained model follows. Where did the rule come from? | 1 |
| 2 | What is a loss, and why does training need it to be one number? | 1 |
| 3 | What is the difference between a parameter and an input? | 1 |
| 4 | What is a derivative, explained to somebody who has never met one? | 2 |
| 5 | Walk me through one step of gradient descent on a single parameter. | 2 |
| 6 | What happens when the learning rate is too large, and when it is too small? How would you tell which you have? | 2 |
| 7 | Multiply a two-by-three matrix by a three-by-two matrix. What shape comes out, and how did you know before you multiplied? | 3 |
| 8 | What does a dot product compute, and where does it appear inside a neural network? | 3 |
| 9 | What is a gradient, and how does it differ from a derivative? | 4 |
| 10 | A model has a thousand parameters. How does gradient descent decide which to change, and by how much? | 4 |
| 11 | Why can a stack of linear layers do no more than one linear layer? | 5 |
| 12 | What does an activation function do, and what are sigmoid, tanh and ReLU each like? | 5 |
| 13 | Give a problem that no straight line can solve, and say why. | 5 |
| 14 | A network has two inputs, three hidden neurons and one output. How many parameters does it have? Show the count. | 6 |
| 15 | What does a hidden layer hold after a forward pass? | 6 |
| 16 | A wide enough network can fit any reasonable function. What does that statement promise, and what does it not? | 6 |
| 17 | What is backpropagation? Explain it without the word "magic" and without a formula. | 7 |
| 18 | Why does one backward sweep give the derivative for every parameter, when you might expect one sweep per parameter? | 7 |
| 19 | How do you check that a gradient you computed is right? | 7 |
| 20 | What does an automatic differentiation engine have to remember about each value? | 8 |
| 21 | Why must the backward pass visit the values in a particular order? | 8 |
| 22 | Why are a network's starting values drawn at random, and why do you set a seed? | 8 |
| 23 | What does softmax do to a list of scores? What is a logit? | 9 |
| 24 | What is an expectation, in plain words, with a small example? | 9 |
| 25 | Why is cross-entropy the loss for choosing between classes? Where does the logarithm come from? | 10 |
| 26 | Why is squared error a worse loss for classification? Worse, or wrong? | 10 |
| 27 | The slope of cross-entropy through softmax comes out very simply. What is it? | 10 |
| 28 | What changes when the backward pass works on a whole batch as matrices in place of one number at a time? | 11 |
| 29 | On the backward pass through a matrix product, how do you know what shape each gradient must have? | 11 |
| 30 | What are a batch and an epoch? | 12 |
| 31 | Why is the gradient from a small batch good enough to train on? | 12 |
| 32 | Why hold back pictures that the network never trains on? | 12 |
| 33 | Which lines of a hand-written training loop does a framework replace, and which does it leave to you? | 13 |
| 34 | You write the same network in NumPy and in PyTorch with the same starting values. Do the two give the same numbers? | 13 |

## Part II · Making Training Work

| # | Question | Ch |
|---|---|---|
| 35 | What are training, validation and test data each for? | 14 |
| 36 | What is overfitting, and how do you see it in the numbers? | 14 |
| 37 | Explain bias and variance with a small example. | 14 |
| 38 | Model A scores a little higher than model B on one run. What do you need before you say A is better? | 14 |
| 39 | Can a larger model do better on new data than a smaller one? Under what conditions did you see it? | 14 |
| 40 | What does weight decay do to the update? | 15 |
| 41 | What does dropout do during training, and what changes when the model is used? | 15 |
| 42 | Name four ways to make a network memorise less, and say how each one works. | 15 |
| 43 | Why can a network not start with every weight at zero? | 16 |
| 44 | Where do the standard rules for starting values come from? What are they trying to keep steady? | 16 |
| 45 | What does momentum add to plain gradient descent? | 17 |
| 46 | What does Adam do, term by term? What does AdamW change? | 17 |
| 47 | What are warm-up, a cosine schedule and gradient clipping each for? | 17 |
| 48 | Why should following the slope downhill arrive anywhere good? What is proved, and what is not? | 18 |
| 49 | What is a saddle point, and why does it matter more than a local minimum in a large network? | 18 |
| 50 | People say the noise of small batches helps a network generalise. How sure is that? | 18 |
| 51 | Your loss printed `nan`. Name the likely causes and how you would find which one it is. | 19 |
| 52 | What do you gain and what do you risk by storing numbers in 16 bits in place of 32? | 19 |
| 53 | How do you work out, before you run it, how much memory a training run needs? | 19 |
| 54 | What is the difference between batch normalisation and layer normalisation? Where does each go? | 20 |
| 55 | What does normalisation fix that good starting values do not? | 20 |
| 56 | Why does batch normalisation work? Which part of the usual answer is settled and which is disputed? | 20 |
| 57 | You added layers and the network got worse on the training data. Why is that not overfitting? | 21 |
| 58 | What is a skip connection, and what does it do to the gradient? | 21 |
| 59 | Why does depth help? What is known and what is still open? | 21 |
| 60 | A training run finishes without an error and has learned nothing. What do you check, in order? | 22 |
| 61 | Why is fitting a single batch perfectly the first test of a training loop? | 22 |
| 62 | How do you find a workable learning rate for a new network? | 22 |

## Part III · Networks for Images

| # | Question | Ch |
|---|---|---|
| 63 | What is a convolution? Work one small example by hand. | 23 |
| 64 | Why do shared weights matter? Put a number on the saving for a small photograph. | 23 |
| 65 | What is an inductive bias? What does a convolution assume about its data? | 23 |
| 66 | What do stride and padding each change? | 23 |
| 67 | What does pooling do, and what does it throw away? | 24 |
| 68 | How much of the picture does one unit in a deep layer see, and why does that grow with depth? | 24 |
| 69 | What is inside a residual block of a convolutional network? | 25 |
| 70 | What did the added depth buy on the colour photographs, and how do you know it was the depth? | 25 |
| 71 | What do the early layers of a trained image network find, and what do the later layers find? | 26 |
| 72 | What is fine-tuning, and why do features learned on one task transfer to another? | 26 |

## Part IV · The Bridge: Language as a Prediction Problem

| # | Question | Ch |
|---|---|---|
| 73 | Why split text into pieces of words, and not into whole words or single characters? | 27 |
| 74 | Walk me through the merge procedure on a tiny corpus. | 27 |
| 75 | What does the size of the vocabulary trade against? | 27 |
| 76 | What exactly does a language model predict? | 28 |
| 77 | How do you get the probability of a whole sentence from next-token probabilities? | 28 |
| 78 | What is perplexity? What does a perplexity of 20 mean in plain words? | 28 |
| 79 | What is an embedding table, as a piece of arithmetic? | 29 |
| 80 | Why does training to predict neighbouring words arrange the vectors so that similar words sit close together? | 29 |
| 81 | The famous word arithmetic: where does it hold, and where does it not? | 29 |
| 82 | What can a neural language model with a fixed window do that a model made of counts cannot? | 30 |
| 83 | Name the two limits of a fixed-window language model. | 30 |
| 84 | What does a recurrent network carry from one token to the next? | 31 |
| 85 | Why do gradients vanish or explode over a long sequence? | 31 |
| 86 | What does gradient clipping do, and where did you see it at work? | 31 |
| 87 | What do the gates of an LSTM do, and what is the cell state for? | 32 |
| 88 | What does an LSTM fix, and what does it still fail at? | 32 |
| 89 | What is the bottleneck in an encoder and decoder without attention? | 33 |
| 90 | What did the first attention add, and what is left when you take the recurrence away? | 33 |

## Part V · The Transformer

| # | Question | Ch |
|---|---|---|
| 91 | Walk me through attention with queries, keys and values on a small example. | 34 |
| 92 | Why are the attention scores divided by the square root of the dimension? | 34 |
| 93 | What does the mask in a language model hide, and why must it? | 35 |
| 94 | What do several attention heads give you that one does not? | 35 |
| 95 | Why does the cost of attention grow with the square of the length? | 35 |
| 96 | How little does attention assume about its data, and what does that cost? | 35 |
| 97 | Is attention blind to word order? State the conditions exactly. | 36 |
| 98 | Compare learned, sinusoidal and rotary positions. What does each cost and what does each allow? | 36 |
| 99 | Name the parts of a transformer block and say what each is for. | 37 |
| 100 | Where are most of the parameters in a transformer block? | 37 |
| 101 | Why did the normalisation move to before each sublayer? | 37 |
| 102 | Predict the parameter count of a small GPT from its settings. What do you need to know? | 38 |
| 103 | Why can the embedding table be shared with the output layer? | 38 |
| 104 | An untrained GPT writes noise. How do you know that is correct and not a bug? | 38 |
| 105 | What are the three families of transformer, and which job suits each? | 39 |
| 106 | What is cross-attention? | 39 |

## Part VI · Train It and Run It

| # | Question | Ch |
|---|---|---|
| 107 | How is one batch for a language model built from a long text, and what is the target at each position? | 40 |
| 108 | What do you prove on one batch before you start a long run? | 40 |
| 109 | What does a healthy pretraining run look like in its loss curves and in its samples? | 41 |
| 110 | Name three ways a first pretraining run usually fails, and how each one looks. | 41 |
| 111 | Why does a low perplexity not mean good text? | 42 |
| 112 | Name three ways to judge text a model wrote, and say how far each can be trusted. | 42 |
| 113 | What is a scaling law? Which part is fitted to measurements and which part is derived? | 43 |
| 114 | You have a fixed compute budget. How do you split it between a bigger model and more data? | 43 |
| 115 | How does a mixture-of-experts model use only part of its parameters for each token? | 44 |
| 116 | What is the difference between active and total parameters, and what does it save? | 44 |
| 117 | What do temperature, top-k and top-p each do to the next-token distribution? | 45 |
| 118 | Why does always taking the most likely token lead to repetition? | 45 |
| 119 | Why does each new token arrive more slowly without a key-value cache? What does the cache store, and what does it cost? | 46 |
| 120 | What does batching requests do to the speed of each request, and to the speed of all of them together? | 47 |
| 121 | How does speculative decoding get the same output faster? | 47 |
| 122 | What is quantisation, and what do you measure to decide whether it broke the model? | 48 |
| 123 | A model has ten million parameters. How large is its file at 32, 8 and 4 bits each? | 48 |

## Part VII · Change It

| # | Question | Ch |
|---|---|---|
| 124 | How do you turn a model that writes into a model that sorts messages into two piles? | 49 |
| 125 | What did pretraining give the classifier, and how did you measure it? | 49 |
| 126 | What does a model forget when you fine-tune it? | 49 |
| 127 | Why does a pretrained model continue your question when you wanted an answer? What does instruction tuning change? | 50 |
| 128 | What can instruction tuning not change? | 50 |
| 129 | What is LoRA, with the parameter arithmetic? | 51 |
| 130 | LoRA rests on a claim about the change that fine-tuning makes. What is the claim, and is it proved or observed? | 51 |
| 131 | Why are examples of good answers not enough to teach what "better" means? | 52 |
| 132 | What is the direct preference objective minimising, in words? | 52 |
| 133 | What is distillation, and why is the teacher's whole distribution a better target than its top answer? | 53 |
| 134 | The student gained a little from the teacher. How do you decide whether that gain is real? | 53 |
| 135 | Why can a model get a sum right when it writes out the steps and wrong when it answers at once? | 54 |
| 136 | The mechanism says a model can use its own output as a scratchpad. What else do you need before you claim the answers improve? | 54 |
| 137 | What is in-context learning, and how does it differ from fine-tuning? | 55 |
| 138 | How reliably does a small published model learn from examples in its prompt? How did the number of examples change that? | 55 |
