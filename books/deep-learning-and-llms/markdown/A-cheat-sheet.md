# Cheat Sheet

The numbers, defaults and formulas worth carrying in your head, in the order the book
introduces them. Every line came from the chapter that teaches it, so nothing here was
written from memory.

## Part I · From One Number to a Network

| Item | Value or formula | Ch |
|---|---|---|
| A straight-line model | `\(\hat{y} = wx + b\)`{=latex}: slope times input, plus starting height. Two parameters | 1 |
| Error, for one example | prediction − label | 1 |
| Mean squared error | Square each error, add the squares, divide by the number of examples | 1 |
| Lines tried by a blind search | (values tried for each parameter) multiplied together, once for each parameter: 401 values each for 3 parameters is 64,481,201 | 1 |
| The slope of a curve, measured | How far the curve rises over a small step, divided by the step. Smaller steps give closer answers, down to a limit set by how a computer stores numbers (chapter 19) | 2 |
| The derivative of `\(x^2\)`{=latex} | `\(2x\)`{=latex} | 2 |
| The slope of a squared error as `\(w\)`{=latex} changes, in a straight-line model | twice the error, times the input | 2 |
| One update of gradient descent | `\(w_{\text{new}} = w - \eta \, dL/dw\)`{=latex} | 2 |
| Which way is downhill | Opposite to the sign of the derivative | 2 |
