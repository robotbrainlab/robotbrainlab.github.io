# Build Proof Page

A page to prove that notation typesets, that a derivation lines up, and that a picture a lab
program saved reaches the page. Its name starts with an underscore, so the build skips it. To
build it, copy it to `99-build-proof.md` and add `\input{chapters/99-build-proof}` to `book.tex`.

*The problem.* I need to know that equations and plots render before a book is planned around them.

*The question.* Does the pipeline carry notation and a picture from Markdown to the page?

## Inline and Display

The loss is `\(L(w) = (w - 1)^2\)`{=latex} and its slope is `\(2(w - 1)\)`{=latex}. A price such
as $5 stays text.

```{=latex}
\[ p_i = \frac{\exp(z_i)}{\sum_{j=1}^{V} \exp(z_j)} \]
```

## A Derivation, One Step on Each Line

```{=latex}
\begin{align*}
L(w) &= (w - 1)^2 && \text{the loss, with } w = 3:\ (3 - 1)^2 = 4 \\
\frac{dL}{dw} &= 2(w - 1) && \text{the power rule, then the chain rule: } 2 \times 2 = 4 \\
w_{\text{new}} &= w - \eta \frac{dL}{dw} && \text{one step downhill, with } \eta = 0.1:\ 3 - 0.4 = 2.6
\end{align*}
```

A matrix times a vector:

```{=latex}
\[ \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix} \begin{bmatrix} 5 \\ 6 \end{bmatrix}
   = \begin{bmatrix} 1 \times 5 + 2 \times 6 \\ 3 \times 5 + 4 \times 6 \end{bmatrix}
   = \begin{bmatrix} 17 \\ 39 \end{bmatrix}, \qquad
   \frac{\partial L}{\partial \mathbf{W}} \in \mathbb{R}^{3 \times 2} \]
```

## A Picture

![The loss against one parameter. The dot marks the lowest point.](../labs/ch00-build-proof/bowl.pdf)

The program that drew it printed this:

```text
lowest loss 0.00 at w = 1.0
```
