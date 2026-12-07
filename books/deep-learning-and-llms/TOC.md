# Deep Learning and LLMs from Zero — Table of Contents

**Status: APPROVED by the owner on 2026-12-07**, as the third draft (`../future-books/README.md`
decision 39). **The rules are written too: `GATES.md`** (decision 40). Its §8 lists what is
done before chapter 1, **and all of it is now done**.

**Two independent reviews were made the same day, one of each earlier draft.** The last three
sections say what each found and what changed. **The chapter numbers inside the two review
sections are not today's**; the last section, *After the reviews*, says which draft each uses
and gives the numbers that moved. **A third, narrow check then read only the changed rows and
every chapter number**; it found no wrong number and nothing that stops a chapter being written.

- **One book, three stages.** Core deep learning (Parts I to III), the bridge to language
  (Part IV), then LLMs (Parts V to VII). Decision 33 records where that edge came from: the
  contents of nine books and courses, read on 2026-12-07.
- **The reader** can write Python and has school algebra: an equation and a graph can be read.
  **No calculus, no linear algebra, no probability and no machine learning is assumed**
  (decisions 25, 31 and 38).
- **Mathematics is taught in the chapter that first needs it** (decision 27). Each row's *Covers*
  column names it as **Maths:**. **The rule this draft is checked against: no chapter may use a
  piece of mathematics that no earlier row names.**
- **Every chapter in Parts I to VII has a lab with expected results**, on the owner's machine: an
  Apple M4 with 16 GB (decision 18). Part VIII's two chapters have none, as in the finished book.
- **A row says so when the owner's machine cannot show an effect clearly** (decision 32). The
  topic is still taught: the mechanism, a worked example by hand, and a lab at the size the
  machine allows, beside a published measurement where one is needed.
- **Part I is NumPy and arithmetic by hand. PyTorch starts at chapter 13** (decision 38). The
  reason: Part I shows what a framework does before one is used, and a GPT in plain NumPy is too
  slow to train.
- **Eight parts, named by subject** (decision 38). The default four names (Understand, Use,
  Apply, What Next) do not fit a book that builds one thing in order.
- **No closing part for the four threads** (decision 35). Speed and cost are taught in Part VI
  and failure in chapter 22; security has no natural place in a book about building a model.
- **Two models.** The reader builds and pretrains his own, of about ten million parameters
  (Parts V and VI). **Part VII runs on published GPT-2 small weights, loaded into that same
  code** (decision 34), because the small model shows those effects too weakly to see. Chapters 53 and 54 also
  train a small model of the reader's own.
- **No page estimates, on purpose.** Decision 14: a page count may never be cited for including
  something, for excluding something, or as progress.
- **Chapters are numbered straight through, 1 to 57.** Order is reading order and writing order.
- Every chapter opens with its problem below, then the question it raises (the writer words the
  question). **Each problem must be true for a reader who has read every earlier chapter.**

---

## Part I · From One Number to a Network — chapters 1–13

*What to ignore for now:* PyTorch until chapter 13, and every name of a famous model. This part
is one small network, worked until nothing in it is hidden.

| # | Chapter | Opens with | Covers |
|---|---|---|---|
| 1 | What It Means for a Program to Learn | People say the program "learned" it. Nobody wrote the rule, so I don't see where the rule came from. | A model as a function with adjustable numbers; data as examples that carry their answers; a prediction and its error; a straight line, which has two numbers — a slope and a starting height — fitted by trying values, and drawn as a plot; parameters; the loss as one number that says how wrong the model is; mean squared error. **Maths:** a function, a mean, a square |
| 2 | The Slope, and Walking Downhill | Trying values until they fit worked for two numbers. I can't see it working for a million. | The derivative as a slope, found first from a table of small differences; the derivative of the loss; gradient descent on one parameter, with the other held still; the learning rate, too large and too small, both shown. **Maths:** the derivative, from zero |
| 3 | Vectors and Matrices | The formulas I meet are full of bold letters and grids of numbers, and that is where I stop reading. | A vector as a list of numbers; its length; a matrix as a grid; matrix multiplication, by hand; the dot product; NumPy arrays, shapes, and why the loop disappears. **Maths:** vectors, matrices, the length of a vector |
| 4 | Many Parameters at Once | A real model has thousands of numbers to adjust, and I don't know which to move, or by how much. | The partial derivative; the gradient as one slope per parameter; chapter 1's line fitted on both parameters at once; a model with several inputs fitted by gradient descent. **Maths:** partial derivatives, the gradient |
| 5 | The Neuron, and Why a Straight Line Is Not Enough | I have data no straight line can fit, however long I train. | A problem a line cannot solve, worked; the neuron as a weighted sum, a bias and an activation; sigmoid, tanh and ReLU, each drawn, with its slope read from the graph and from a table of differences (chapter 7 gives the formulas); why stacking lines gives only a line. **Maths:** the exponential and the number e, from zero |
| 6 | A Network, Computed by Hand | One neuron is clear. A drawing with circles and forty arrows is not. | Layers and the hidden layer; the forward pass as matrix products, every number worked on a network of two inputs, three hidden neurons and one output — thirteen parameters; shapes, and how to read them; counting parameters; what a hidden layer holds; that a wide enough network can fit any reasonable function, stated as a fact and shown as a picture, not proved |
| 7 | Backpropagation by Hand | The network has thirteen numbers and one error. I don't know how much of the error belongs to each number. | The chain rule, from zero; the slope of each activation as a formula; the network as a graph of small steps; the backward pass on chapter 6's network, every number; why one backward sweep gives every derivative; **the numerical check** — each derivative compared with a slope measured directly. **Maths:** the chain rule; the derivative of the exponential |
| 8 | Build Your Own Autograd | I did the backward pass by hand once. I am not doing it by hand for every network I ever build. | A value that remembers how it was made; visiting the graph in the right order; one `backward()` call; starting values drawn at random, with a seed so that a run repeats; chapter 6's network trained with the engine; the engine checked against chapter 7's hand numbers and against the numerical check |
| 9 | Probability, and Choosing Between Classes | My network outputs a number. I need it to say "cat" or "dog", and how sure it is. | Probability, from zero; a quantity that varies by chance, and its distribution; the average you expect; two quantities that do not affect each other; scores turned into probabilities with **softmax**; logits. **Maths:** probability, a distribution, expectation, independence |
| 10 | The Loss for Classes | I have probabilities now. I don't know how to score them against the right answer. | **Likelihood**; why the logarithm appears; **cross-entropy** as the loss for classes; why squared error is a worse loss here, and by how much, measured; the slope of cross-entropy through softmax, worked — it comes out as the prediction minus the answer. **Maths:** the logarithm and its derivative |
| 11 | Backpropagation in Matrices | My engine handles one number at a time, and my next network has thousands. | A whole batch through the network as matrix products; the backward pass through a matrix product, derived on a small case and checked; shapes on the way back; the result checked against chapter 8's engine and the numerical check |
| 12 | The Training Loop in Full | I have every piece. I have never seen them run together on real data. | Batches and epochs; stochastic gradient descent, and why a noisy slope is good enough; shuffling; a picture of a handwritten digit as a grid of numbers, flattened to a list and scaled to a small range; a classifier for them trained end to end in NumPy; a set of pictures held back and never trained on; accuracy on it; reading the loss as it falls |
| 13 | The Same Network in PyTorch | Everybody uses a framework. I don't know which of my hundred lines it replaces. | Tensors; automatic differentiation; a module; an optimiser; a data loader; running on the machine's graphics processor, which stores numbers in 32 bits where NumPy used 64; chapter 12's network rewritten, with the same starting values and the same batch order, and shown to agree to several decimal places over the first steps; the small difference that grows over a whole run is shown too |

## Part II · Making Training Work — chapters 14–22

*What to ignore for now:* colour photographs and text. Almost every experiment here uses
chapter 12's digits, so the only thing that changes is the idea being taught.

| # | Chapter | Opens with | Covers |
|---|---|---|---|
| 14 | Generalisation | My network scores well on the pictures it trained on and worse on the ones I held back. I want to know why, and how bad that can get. | Training, validation and test data, and what each is for; overfitting and underfitting, on a training set made small so the gap is large enough to see; bias and variance, built on chapter 9's expectation and worked on a small example; a larger model that does *better* on new data, shown under the conditions that make it visible; **seeds and spread** — the same run repeated, and how to compare two runs honestly; what learning theory proves, and where its bounds become too loose to say anything. **Maths:** variance |
| 15 | Regularisation | I know my network memorised the answers. I don't know how to stop it. | **Weight decay**, and what it does to the update; **dropout**; early stopping; data augmentation, on the digits; the mechanism behind each, and a measurement of each with chapter 14's spread |
| 16 | Initialisation | I changed nothing but the starting numbers, and now the network does not learn at all. | **The variance of a sum**; a signal sent through fifty layers, shrinking or growing, measured; the two standard starting rules derived for one layer; why all-zero weights cannot work. **Maths:** the standard deviation; the variance of a sum and of a product of independent quantities; the normal distribution, as the thing starting values are drawn from |
| 17 | Optimisers | Everyone says "just use Adam". I don't know what it does that plain gradient descent doesn't. | Momentum; scaling each parameter's step by its own history; Adam, term by term; weight decay done correctly, which is AdamW; **schedules for the learning rate** — warm-up and cosine decay; **clipping** a gradient whose length is too large. Warm-up and clipping are defined here, where the digits network gives them nothing to do; clipping is seen at work in chapter 31, and both in chapter 41. **Maths:** the cosine curve |
| 18 | Why Walking Downhill Arrives Anywhere | The loss has a million dimensions and I am following a slope. I don't see why that ends somewhere good. | A bowl against a landscape; what is proved for the bowl, with the one-parameter case shown in full; saddle points and local minima; what nobody has proved about real networks — including the common claim that the noise of small batches helps, which is a hypothesis and is taught as one. **Maths:** the second derivative, curvature, convexity |
| 19 | How a Computer Stores a Number | My loss printed `nan` and every number after it was `nan` too. | A number in 64, 32 and 16 bits; where each breaks; overflow and underflow; computing the logarithm of a sum safely; how much memory a training run needs, calculated; training in 16 bits and what it risks, as far as this machine supports it |
| 20 | Normalisation | My starting values were right. A few hundred steps into training, the numbers inside the network are enormous or nearly zero again. | Keeping the numbers inside a network in a usable range while it trains, which is the other half of numerical stability; **batch normalisation**; **layer normalisation**; where each goes; what each is observed to fix, measured; what is still disputed about *why* batch normalisation works |
| 21 | Residual Connections and Depth | I added more layers to make the network better, and it got worse. | A deeper network that trains worse — the lab finds the depth and data where it shows, and if this machine cannot reach it the chapter says so and gives the published measurement; **the skip connection**; what a sum does to a gradient; what more layers let a network compute; **why depth helps, which is an open research question** — what is known, and what is not |
| 22 | Debugging a Training Run | It runs without an error and learns nothing. I have no idea where to look. | Fitting one batch perfectly as the first test; chapter 7's numerical check on a real network; a catalogue of loss curves and what each means; units that stopped responding; finding a workable learning rate; making a run repeatable |

## Part III · Networks for Images — chapters 23–26

*What to ignore for now:* text. This part teaches the first network whose **shape** matches its
data, which is the idea every later architecture rests on.

| # | Chapter | Opens with | Covers |
|---|---|---|---|
| 23 | Convolution, by Hand | A small photo is 150,000 numbers. Connecting every one to every neuron cannot be how this is done. | An image as an array; the filter, slid across by hand; the feature map; stride and padding; shared weights, with the parameter arithmetic; why a shifted picture gives a shifted answer; **inductive bias** — what a design assumes before it sees any data |
| 24 | A Convolutional Network | I can slide one filter. I don't know how that becomes "this is a cat". | Channels; pooling; stacking layers; how much of the picture one unit sees; a network trained on digits and then on small colour photographs; the backward pass through a convolution, checked with the numerical check |
| 25 | Deeper Convolutional Networks | The famous image networks have a hundred layers. I want to know what mine is missing. | Chapter 20's batch normalisation inside a convolutional network; chapter 21's skip connection as a residual block; a small residual network built and trained on the colour photographs; what the added depth buys here, measured, with the published large-scale result beside it |
| 26 | What a Trained Network Has Learned | It works. I would like to know what is actually inside it. | Looking at filters and feature maps — on the reader's own network, and on a published network trained on a large image set, downloaded, because a small one does not show the pattern clearly; early layers finding edges, later layers finding parts; reusing the published network for a new task; **fine-tuning**, met for the first time; why learned features transfer |

## Part IV · The Bridge: Language as a Prediction Problem — chapters 27–33

*What to ignore for now:* the transformer. This part turns text into numbers, builds a language
model, finds what it cannot do, and answers that — four times. Attention arrives last, as an
answer.

| # | Chapter | Opens with | Covers |
|---|---|---|---|
| 27 | Tokens | A network takes numbers. I have a paragraph. | Text as integers; characters, words and pieces of words, and what each costs; **the merge procedure** built by hand on a tiny corpus, then in code; the size of the vocabulary as a trade-off; special tokens, and the token that means *the text ends here* |
| 28 | The Smallest Language Model | "It predicts the next word" is the whole explanation I have been given. | Next-token prediction as the task; a model made of counts; counts into probabilities; text sampled from it; the probability of a whole text as a product of next-token probabilities; chapter 10's likelihood and cross-entropy applied to it; **perplexity**; the same model written as one layer with a softmax and trained to the same numbers. **Maths:** conditional probability; the probability of a sequence as a product |
| 29 | Embeddings, and Why the Geometry Carries Meaning | The token "cat" is number 4,211. That number says nothing about cats. | The lookup table as a matrix; word vectors trained by predicting neighbours; measuring how close two vectors are; **representation learning** — why training to predict arranges the vectors usefully; the famous word arithmetic, tried on the reader's own small vectors and on published ones trained on a large corpus, with where it holds and where it does not. **Maths:** the angle between two vectors |
| 30 | A Neural Language Model | Counting pairs of words cannot see three words back. | A fixed window of previous tokens, each looked up in chapter 29's table, fed to a network; trained, and measured against the counts; its two limits — the window has an end, and the layer after the table learns each position separately |
| 31 | Recurrent Networks | A sentence has no fixed length, and my network has a fixed number of inputs. | A hidden state carried from token to token; the same weights at every step; **inductive bias, a second case** — what a recurrent network assumes; backpropagation through time; a character-level model trained; the gradient over a long sequence, vanishing and exploding, measured; chapter 17's clipping, seen at work |
| 32 | The LSTM, and Why It Was Needed | My recurrent network forgets the start of the sentence before it reaches the end. | Gates; a cell state that carries information forward, and its likeness to chapter 21's skip connection; the simpler gated unit; what improves, measured, and what still fails |
| 33 | Sequence to Sequence, and the First Attention | My models read text and continue it. I need one that reads a sequence and writes a different one, of a different length. | An encoder and a decoder, on a small made-up task such as rewriting a date; the bottleneck, shown failing on long input; **attention** as the decoder looking back at every encoder state; the weights drawn as a picture; what is left when the recurrence is taken away |

## Part V · The Transformer — chapters 34–39

*What to ignore for now:* long training runs on real text, and anything about speed. This part builds the
model and proves each piece by hand.

| # | Chapter | Opens with | Covers |
|---|---|---|---|
| 34 | Attention, Built | Chapter 33 added attention to a recurrent network. I am told the modern model is attention and little else. | Queries, keys and values; the dot product as a score; **why the scores are divided by the square root of the dimension**, from chapter 16's variance of a sum; softmax over the scores; the blend of values; written in code and checked against numbers worked by hand |
| 35 | Self-Attention, Masks and Heads | In a language model the answer is the next word, and attention can see every word, including that one. | A sequence attending to itself; the mask that hides the future; several heads, and what separate heads are for; one batched implementation; why the cost grows with the square of the length; **inductive bias, a third case** — how little attention assumes, and what that costs in data |
| 36 | How Position Reaches the Model | I took the mask off and shuffled the words. Every word came out with exactly the vector it had before, only in a new place. | Attention's indifference to order, shown without the mask; learned positions; sinusoidal positions; rotary positions; what each costs and what each allows. **Maths:** sine and cosine as a pair; rotation |
| 37 | The Block | I have attention. The diagrams show four more boxes around it. | The residual stream, which is chapter 21's skip connection; chapter 20's layer normalisation, before or after, and why it moved; the feed-forward layer; the activation it uses; chapter 15's dropout; the two variants current open models use — a simpler normalisation and a gated feed-forward layer; where the parameters are, counted |
| 38 | A GPT, Assembled | I have every part on the bench and no machine. | The whole model in about two hundred lines, written to the published GPT-2 design — learned positions, normalisation before each sublayer — so that chapter 49 can load published weights into it; sharing the embedding table with the output layer; the published model's own starting rule, set beside chapter 16's two; the parameter count predicted and then checked; one forward pass verified; the untrained model producing noise, which is correct |
| 39 | Encoders, Decoders and the Three Families | BERT, GPT and T5 are all called transformers. I have built one of the three and I don't know what the other two are. | A model that reads in both directions and fills in blanks; a model that reads left to right and continues, which is the one chapter 38 built; a model with both halves, joined by **cross-attention** — chapter 33's attention in its transformer form; which family suits which job; why LLMs are the second kind. Lab: the mask taken out of chapter 35's attention to make the first kind, trained to fill in blanks on a small corpus |

## Part VI · Train It and Run It — chapters 40–48

*What to ignore for now:* changing what the model does. Every chapter here is a lab on the model
chapter 38 built, of about ten million parameters.

| # | Chapter | Opens with | Covers |
|---|---|---|---|
| 40 | The Training Loop for Text | My language models so far trained in a minute. This one has ten million parameters, and I don't know what the loop around it needs. | A corpus, tokenized once with chapter 27's tokenizer and saved; batches of sequences; the loss at every position at once; AdamW with chapter 15's weight decay; chapter 17's warm-up, schedule and clipping, set up; chapter 19's memory sum, worked for this model; saving a run so it can continue; the loop proved on one batch before any long run, which is chapter 22's first test |
| 41 | Pretraining | I pressed run. I don't know what a good hour of training looks like. | The run itself, on the owner's machine; chapter 17's warm-up, schedule and clipping, each seen doing its job; chapter 19's memory sum, checked against the run; the two loss curves and chapter 28's perplexity read together; samples taken at stages, from noise to words to sentences; the failures a first run usually has, each produced on purpose and diagnosed |
| 42 | Measuring What You Built | I have a trained model and a feeling that it is good. | Perplexity on text the model never saw, and why a low perplexity does not mean good text; accuracy on a named task — choosing the true ending of a held-out sentence from two; judging text the model wrote — by a fixed check in code, by a second model, by a person — and how far each can be trusted; chapter 14's seeds and spread applied to a language model; what a small model's numbers say and do not say. **This is the method every later chapter measures with** |
| 43 | What Changes With Size | Mine has ten million parameters and theirs has a hundred billion. I want to know what the difference buys. | The same model trained at several widths, depths and amounts of data, sized so the whole sweep runs overnight; the loss against each, measured; a straight line on a log plot; **scaling laws** — which are fitted to measurements, not derived; what *can* be derived once the fitted form is assumed, which is how best to spend a compute budget. The reader's range is narrow, and the chapter says plainly that it is weak evidence and sets the published curves beside it. **Maths:** power laws, logarithmic axes |
| 44 | Mixture-of-Experts | I am told the largest models use only a fraction of their parameters for each word. I don't see how that can work. | Many feed-forward layers and a router that picks a few; built into chapter 38's model at small size; active against total parameters, counted; what it saves; the benefit appears only at a scale this machine cannot reach, and the chapter says so and gives the published figures |
| 45 | Generation | My model writes something different every time, and half of it is nonsense. | Taking the most likely token, and the repetition that follows; temperature, dividing the logits before the softmax; top-k and top-p; stopping at chapter 27's end token; searching several continuations at once |
| 46 | The Key-Value Cache | The longer the reply gets, the slower each new word arrives. | Why the plain loop repeats work; reading the prompt against writing the reply; the cache built into chapter 34's attention; time per token before and after, measured at a context long enough for the growth to show; the memory it costs, calculated and then checked |
| 47 | Serving Many Requests | My model answers one person at a time. A real service answers thousands. | **Batching** requests of different lengths together; what it does to speed for each request and for all of them; **speculative decoding** with a second, smaller model that guesses ahead; each built and timed; what a single laptop can and cannot show about either |
| 48 | Quantisation | The model file is larger than it needs to be, and I am told most of each number is wasted. | Bits per parameter, from chapter 19; storing weights in eight bits and then four; the size, calculated and checked; the loss in quality, measured with chapter 42's method; where it breaks |

## Part VII · Change It — chapters 49–55

*What to ignore for now:* nothing. **This part runs on the published GPT-2 small weights**
(decision 34). Chapter 49 loads them into chapter 38's own code, so the model being changed is
still one the reader wrote. It is about twelve times the size of the model he pretrained, and it
is still small by today's standard; each row says what it can show. **Two chapters also train a
small model of the reader's own**: 53 and 54. **The last two chapters change nothing inside the
model**: they are about what a trained model can be led to do, and they close the part.

| # | Chapter | Opens with | Covers |
|---|---|---|---|
| 49 | Fine-Tuning to Classify | I have a model that writes. I need one that sorts messages into two piles. | **The published model**: its vocabulary and merge rules loaded into chapter 27's tokenizer code, its weights loaded into chapter 38's code, and one forward pass checked against the published output; chapter 26's fine-tuning, on a language model; replacing the output layer; training all of the model or only the end; a small labelled set; the same classifier trained from random starting values, to see what pretraining gave, measured; what the model forgets, measured |
| 50 | Fine-Tuning to Follow Instructions | My model continues my question instead of answering it. | Instruction and response as a text format, with chapter 27's special tokens; supervised fine-tuning on pairs; what changes in the behaviour and what cannot; what the published model can answer after tuning and what it still cannot, shown |
| 51 | LoRA | Fine-tuning changed every one of a hundred and twenty-four million numbers to teach one small thing. | A change to a weight matrix written as the product of two small matrices; that the change fine-tuning makes fits in a small product, which is an observation and is taught as one; the parameter arithmetic; chapter 50 repeated with about one in a hundred of the parameters trained; the result compared with full fine-tuning. **Maths:** the rank of a matrix |
| 52 | Preference Optimisation | I can show the model a good answer. I cannot write down what makes one answer better than another. | Why examples alone are not enough; learning from "this answer is better than that one"; a reward model and reinforcement learning from human feedback, as a mechanism; **the direct preference objective, derived**; a small run on the published model, with the size of the effect measured and stated plainly. **Maths:** the probability that one of two things is preferred; a distance between two distributions |
| 53 | Distillation | The published model is good and too large for what I need. My own is small and not good enough. | A small model trained to copy a large one; the large model's whole distribution as the target, not only its top answer, using chapter 52's distance between two distributions; the published model as the teacher; the student is a small model of the reader's own design, trained on the published vocabulary so that the two distributions line up token for token; the student measured against the same model trained without a teacher — the gain may be inside chapter 14's spread, and the chapter measures it and says so |
| 54 | Writing Out the Steps | My model gets a sum wrong when it answers at once, and I am told to let it "think step by step". | The model's only scratchpad is its own output, so later tokens can use earlier work; a small transformer trained on addition twice — once to give the answer, once to write the steps — and the difference measured; what training does to make the written steps useful; what is not understood about why large models became good at this |
| 55 | Learning From the Prompt | I put two examples in my question and the model copied the pattern. Nothing in it was trained. | **In-context learning** — the published model continuing a simple pattern from examples placed in its prompt, with no training at all; a model this size does it unreliably, and the chapter measures how often, and how the number of examples changes that; how this differs from the fine-tuning chapter 50 did to the same model; what is known about how it works, and what is not |

## Part VIII · What Next — chapters 56–57

No labs in this part.

| # | Chapter | Opens with | Covers |
|---|---|---|---|
| 56 | What This Book Did Not Teach | I have built one of everything. I want the list of what I have not. | The four-column table the owner approved: what this book does not teach · where you met it · what it actually is · where to read it. The rows are listed under *Short entries* below |
| 57 | What to Read Next | I want to open another book and not need this one. | The standard books, by chapter, for a reader who has finished this one; how to read a research paper; one complete open model to read end to end, which chapter 37's two variants prepare for |

## Appendices

| # | Appendix | Covers |
|---|---|---|
| A | Cheat Sheet | The numbers, defaults and formulas worth memorising, generated from the chapters' *Worth Memorising* tables |
| B | Interview Bank | Questions with model answers, keyed to chapters; each answer is what sixty seconds of speech holds. Decision 19 carries the bank across. **The questions are written first, from this contents list**, and are the acceptance test for each chapter, which is the finished book's `BOOK-GUIDE.md` §15; the answers are written last, from the finished chapters |
| C | Glossary | Every key term, generated from the chapters' *Key Terms* tables |
| D | Index | Generated from the LaTeX |

---

## Short entries — all ten, ruled

Decision 32 allows a short entry for two reasons only: **an open research question**, and **a
subject that is a different field, which the owner rules on by name**. Each is one row in
chapter 56. **The owner ruled on all ten on 2026-12-07 (decision 36). A new one needs a new
ruling.**

| Not taught | The field it belongs to | Note |
|---|---|---|
| Autoencoders and variational autoencoders, generative adversarial networks, normalizing flows, diffusion | Generative modelling of images | |
| Graph neural networks | Learning on graphs | |
| Reinforcement learning | Reinforcement learning | Chapter 52 teaches the part LLM training uses |
| Vision transformers | Computer vision | |
| Multimodal models | Computer vision and speech, joined to language | |
| Object detection and image segmentation | Computer vision | |
| Training across many machines | Systems engineering | |
| Classical machine learning | Classical machine learning | Deferred by the owner (decision 29) |
| Interpretability | Interpretability | Chapter 26 shows its first step |
| Self-supervised learning other than predicting a hidden or next token | Representation learning for images | Chapter 39 teaches filling in blanks |

**Why depth helps** is not in this table: chapter 21 teaches what is known and says what is open.
**Why models got better at intermediate steps** is not in it either: chapter 54 teaches it.

## Where chapter 17's thirteen went

*Modern AI Engineering from Zero*, chapter 17, lists thirteen things that book did not explain.
Decision 7 makes that list the spine of this one, and says this book *closes* the gaps. **All
thirteen are taught.**

| Item | Taught in |
|---|---|
| Backpropagation | 7, 8, 11 |
| Optimisation theory | 2, 4, 18 |
| Optimiser design | 17 |
| Initialisation | 16 |
| Regularisation | 15 |
| Generalisation theory | 14 |
| Numerical stability | 19, 20 |
| Inductive bias | 23, then 31 and 35 as two more cases |
| Why the embedding geometry carries meaning | 29 |
| Scaling laws | 43 |
| Why the preference objective is the right thing to minimise | 52 |
| Why depth helps | 21 — open, and said to be |
| Why models got better at intermediate steps | 54 — the mechanism and a measurement; what is open is said to be |

## Who owns what

Each concept is taught once, by its owner. Every other chapter refers to it by number. **Every
chapter cited here names the concept in its own row above.**

| Concept | Owner | Refers to it |
|---|---|---|
| The numerical check of a gradient | 7 | 8, 11, 22, 24 |
| Expectation | 9 | 14 |
| Softmax | 9 | 10, 28, 34, 45 |
| Likelihood | 10 | 28 |
| Cross-entropy | 10 | 28 |
| Seeds and spread | 14 | 15, 42, 53 |
| Weight decay | 15 | 17 (as AdamW), 40 |
| Dropout | 15 | 37 |
| The variance of a sum | 16 | 34 |
| Starting values | 16 | 38 |
| The learning-rate schedule and warm-up | 17 | 40, 41 |
| Clipping | 17 | 31, 40, 41 |
| Bits per number, and the memory a run needs | 19 | 40, 41, 48 |
| Batch normalisation | 20 | 25 |
| Layer normalisation | 20 | 37 |
| The skip connection | 21 | 25, 32, 37 |
| The first test of a training loop | 22 | 40 |
| Inductive bias | 23 | 31, 35 |
| Fine-tuning, as an idea | 26 | 49, 50, 51, 55 |
| Tokenization and special tokens | 27 | 40, 45, 49, 50 |
| Perplexity | 28 | 41, 42 |
| The lookup table, which is the embedding table | 29 | 30, 38 |
| Attention, first form | 33 | 34, 39 |
| Attention, the transformer's form | 34 | 35, 46 |
| Measuring a language model | 42 | 48 |
| The published model | 49 | 50, 51, 52, 53, 55 |
| A distance between two distributions | 52 | 53 |

## Still open

**Ruled on 2026-12-07, and so no longer open**: the published model for Part VII (decision 34);
no closing part for the four threads (35); the ten short entries (36); in-context learning and
distillation taught (37); the school-algebra floor, NumPy before PyTorch, and the part names
(38). **One placement differs from what the owner was shown**: distillation was put to him as a
chapter beside quantisation, and it is chapter 53, in Part VII, because its teacher is the
published model and that model first appears in chapter 49.

**For the owner to rule on:**

1. **The folder name**, `books/deep-learning-and-llms/` (decision 30).

**To settle before any chapter is drafted:**

- **The lab data.** The finished book ships its data so every expected result holds. This book
  needs the list below. **No licence has been checked yet; each must be free to redistribute or
  be fetched by the reader from its publisher**: handwritten digits (12 onward); small colour photographs
  (24, 25); a published image network (26); a corpus for word vectors and published word vectors
  (29); a text corpus for language models (28, 30 to 32, 39 to 41, 43, 53); a made-up sequence task (33);
  the published GPT-2 small weights, vocabulary and merge rules (49 to 53, 55); labelled
  messages (49); instruction pairs (50, 51); preference pairs (52); addition problems, generated
  (54).
- **No lab in this list has been run.** Two carry a claim that may not hold on this machine and
  are tried before chapter 1 is written: the deeper network that trains worse (21, 25), and the larger model
  that does better on new data (14). If either does not appear, its row changes to say so.
  **`[2026-12-07]` Both were tried, on the digits, and both appear. Neither row changes.**
  `docs/trials/README.md` has the figures and the conditions each holds under. Chapter 21's
  row still says what to do *"if this machine cannot reach it"*; the machine reaches it, and
  the row is left as approved.
- ~~**The rules.**~~ **Written 2026-12-07: `GATES.md`.** They are taken from *Modern AI
  Engineering from Zero*, at the owner's direction, and not from the Python book.

## What the review found

An independent agent read the first draft on 2026-12-07 with none of the discussion behind it. It
ran nothing; its findings on what this machine can show are judgements. Its verdict: **the
structure is sound; the draft was not ready to approve.** What changed because of it. **Chapter
numbers in the left column are the first draft's; those in the right column are the second draft's.**

| Fault in the first draft | What this draft does |
|---|---|
| The header promised a **Maths:** entry wherever mathematics is taught, and eight chapters had one. The exponential, expectation, variance before chapter 13, sine and cosine, closeness of vectors, the second derivative, rank, and the mathematics of the preference objective were all used and never named | Each is now named in the first row that needs it: 5 (the exponential), 9 (expectation), 14 (variance), 17 and 36 (cosine and sine), 29 (closeness), 18 (the second derivative), 51 (rank), 52 (the preference objective) |
| No chapter taught the backward pass in matrix form or the slope of cross-entropy through softmax, and chapter 9 needed both | Chapters 10 and 11 |
| Chapter 3 was two chapters, and chapter 8 was two | Split: 3 and 4; 9 and 10 |
| Number storage and normalisation were one chapter | Split: 19 and 20. Chapter 19 also takes the memory a run needs |
| The chapter on comparing models came after every comparison | Seeds and spread moved to 14; measuring a language model moved to 41, before the chapters that compare trained GPTs (42 onward). Chapters 30 and 32 compare small language models earlier, with chapter 14's method |
| A short entry said nothing about *why models got better at intermediate steps* can be shown on a small model. That is false | Chapter 50 teaches it. All thirteen of chapter 17's items are now taught |
| Two short entries gave reasons decision 32 does not allow | Each row now names the field it belongs to, and the owner then ruled on all ten by name: decision 36 |
| The four threads of decision 19 were left out without saying so | Said, and since ruled: decision 35 |
| *"Scaling laws, with the derivation"* — they are fitted, not derived | Chapter 42 says which part is fitted and which is derived |
| *"Proof that the two give the same numbers"* — 64-bit against 32-bit | Chapter 13: agree to several decimal places |
| *"Nothing learned at one position is used at another"* — the lookup table is shared | Chapter 30 |
| *"Why squared error is the wrong loss"* — it is worse, not wrong | Chapter 10 |
| Six chapter openings were false for a reader who had read the earlier chapters | Rewritten: 2, 4, 25, 36, 40, 44. The data-and-loop chapter is merged into 40 |
| One chapter held mixture-of-experts, batching and speculative decoding | Chapter 43, and chapter 46 |
| Only one chapter of the last part said its effect is weak on a small model | Part VII says it for the part, and each row says what it can show |
| Two tables cited chapters whose rows did not name the concept | Every citation in *Who owns what* was checked against its row; six missing concepts added |
| Part VI was twelve chapters | Two parts: VI, *Train It and Run It*; VII, *Change It* |
| Cross-attention, special tokens, the current block variants and training memory were not named | 38, 27, 37, 19 |

## What the second review found

A second independent agent read the second draft on 2026-12-07. It also ran nothing. Its verdict:
**not ready to approve.** Most fixes from the first review had landed. Seven findings had to be
fixed first, and **three of them had one cause: Part VII was moved to the published model
(decision 34) and the rows around that move were not swept.**

| Fault in the second draft | What was done |
|---|---|
| Chapter 48 loaded published weights and no row loaded the published vocabulary, without which the weights cannot run | Chapter 48 loads the vocabulary and merge rules; chapter 39 is written to the published design; the lab data names them |
| Chapter 53's teacher and student had different vocabularies, so their distributions could not be compared | The student is trained on the published vocabulary, and the row says the gain may be small |
| Chapter 51 still opened on a model of ten million parameters, and was missing from the published model's row in *Who owns what* | Both corrected |
| Conditional probability, and the probability of a text as a product, were named in no row | Chapter 28 |
| Chapter 12 used pictures and held-out data before any row named them | Chapter 12 names both, and the scaling of its inputs |
| The openings of chapters 11, 14, 33 and 36 were false for a reader at that point | Rewritten, with 20, 25 and 43 |
| Two claims in *What the review found* were not true of the file | Corrected |
| Mathematics still unnamed: the standard deviation, the variance of a product, the normal distribution | Chapter 16 |
| Five statements were overstated: 13, 14, 39, 51, and the Part II note | Each now states its condition |
| Chapter 38 named no lab; chapter 41 named no task; chapter 50 promised in-context learning without saying the model does it unreliably | Each row now says |
| Plotting and random seeds were used and never named | Chapters 1 and 8 |
| Appendix B cited decision 19 for a rule that is in the finished book's guide | Cited correctly |
| *"Eight books and courses"*: the list holds nine | Corrected here and in decision 33 |

**Four findings on the shape of the book were applied afterwards**; see *After the reviews*.

## After the reviews: four changes of shape

The second review proposed four changes that move chapters. The owner agreed to them on
2026-12-07. The book went from 55 chapters to 57.

| Change | Why |
|---|---|
| *A GPT, Assembled* now comes before *Encoders, Decoders and the Three Families* | The build from block to finished model is no longer interrupted, and the reader has built one family before the three are compared |
| The pretraining chapter is two: *The Training Loop for Text*, then *Pretraining* | One chapter held the setup, the run and its failures |
| *Measuring What You Built* also owns judging text a model wrote | It was thin, and decision 33 lists evaluation as part of the LLM stage |
| *Writing Out the Steps* and *Learning From the Prompt* are two chapters, at the end of Part VII | They were one chapter holding two subjects, and neither changes the model, so they no longer sit between fine-tuning and LoRA |

**Numbers that moved.** The second review's section, and the right column of the first review's
table, use the left column here. The first review's own left column uses first-draft numbers,
which no table maps.

| Chapter | Number when reviewed | Number now |
|---|---|---|
| Encoders, Decoders and the Three Families | 38 | 39 |
| A GPT, Assembled | 39 | 38 |
| Pretraining | 40 | 40 and 41 |
| Measuring What You Built | 41 | 42 |
| What Changes With Size | 42 | 43 |
| Mixture-of-Experts | 43 | 44 |
| Generation | 44 | 45 |
| The Key-Value Cache | 45 | 46 |
| Serving Many Requests | 46 | 47 |
| Quantisation | 47 | 48 |
| Fine-Tuning to Classify | 48 | 49 |
| Fine-Tuning to Follow Instructions | 49 | 50 |
| Writing Out the Steps | 50 | 54 and 55 |
| LoRA, Preference Optimisation, Distillation | 51, 52, 53 | unchanged |
| What This Book Did Not Teach | 54 | 56 |
| What to Read Next | 55 | 57 |
