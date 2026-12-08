# Glossary

Every term the book defines, with the chapter that owns it. A term is defined in exactly one
chapter; every other chapter refers to it rather than redefining it.

| Term | Meaning | Ch |
|---|---|---|
| **Converge** | Of a walk: to settle on one value | 2 |
| **Derivative** | The slope of a curve at one place: how much the output changes for a small change in the input, divided by that change. It is the number a table of smaller and smaller steps settles on | 2 |
| **Diverge** | Of a walk: to run further away at each step, with the loss rising | 2 |
| **Error** | The prediction minus the label, for one example. Positive means the model said too much | 1 |
| **Example** | One case the model learns from: an input together with its right answer | 1 |
| **Function** | A rule that turns an input into an output. The same input gives the same output | 1 |
| **Gradient descent** | Finding a low loss by repeating one move: work out the slope of the loss, and shift the parameter a little the opposite way | 2 |
| **Input** | The part of an example the model is given. Here, the distance of a trip | 1 |
| **Label** | The right answer for an input, supplied by somebody. Here, the fare paid | 1 |
| **Learning rate** | The small number that the slope is multiplied by, to give the size of an update. It is chosen by a person, not learned. Written `\(\eta\)`{=latex} | 2 |
| **Linear regression** | Fitting a straight line to examples by making the mean squared error small | 1 |
| **Loss** | One number that says how wrong a model is on a set of examples. Smaller is better | 1 |
| **Mean** | The average: add the values up and divide by how many there are | 1 |
| **Mean squared error** | A loss: square each error, add the squares, divide by the number of examples. Shortened to MSE | 1 |
| **Model** | A function with adjustable numbers in it. A person chooses its shape | 1 |
| **Parameter** | One of a model's adjustable numbers. It is set by training and then stays fixed, where an input changes with every example. Also called a weight | 1 |
| **Prediction** | What a model answers for one input | 1 |
| **Slope** | In a straight-line model, how much the output rises for each step of 1 in the input | 1 |
| **Square** | A number multiplied by itself. It is never negative | 1 |
| **Starting height** | In a straight-line model, the output when the input is zero | 1 |
| **Supervised learning** | Learning from examples that each carry their label | 1 |
| **Training** | Searching for parameter values that make the loss small on the examples. Also called fitting | 1 |
| **Update** | One move of gradient descent: the new value is the old one, minus the learning rate times the slope | 2 |
