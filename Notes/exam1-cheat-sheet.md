## Matrix operations

Shapes are **rows × cols**. A vector $x$ is a column ($r\times1$); $x^T$ is a row ($1\times r$).

**Multiplication** $AB$: entry $(i,j)$ = row $i$ of $A$ times column $j$ of $B$ (multiply the pairs, add). Needs cols of $A$ = rows of $B$: $(r_1\times c_1)(c_1\times c_2) = r_1\times c_2$.

$$\begin{bmatrix}1&2\\3&4\end{bmatrix}\begin{bmatrix}5&6\\7&8\end{bmatrix} = \begin{bmatrix}1\cdot5+2\cdot7 & 1\cdot6+2\cdot8\\ 3\cdot5+4\cdot7 & 3\cdot6+4\cdot8\end{bmatrix} = \begin{bmatrix}19&22\\43&50\end{bmatrix}$$

**Transpose** $A^T$: row $i$ becomes column $i$. $r\times c$ becomes $c\times r$.

$$\begin{bmatrix}1&2&3\\4&5&6\end{bmatrix}^T = \begin{bmatrix}1&4\\2&5\\3&6\end{bmatrix} \qquad \begin{bmatrix}1\\2\end{bmatrix}^T = \begin{bmatrix}1&2\end{bmatrix}$$

**Hadamard** $A\odot B$: multiply matching entries. Same shape required.

$$\begin{bmatrix}1&2\\3&4\end{bmatrix}\odot\begin{bmatrix}5&6\\7&8\end{bmatrix} = \begin{bmatrix}5&12\\21&32\end{bmatrix}$$

**Inner product** $\langle\cdot,\cdot\rangle$: multiply matching entries, then add **everything**. The result is one number. Same shape required.

$$\text{vectors: } \left\langle \begin{bmatrix}1\\2\\3\end{bmatrix}, \begin{bmatrix}4\\5\\6\end{bmatrix}\right\rangle = x^Ty = 1\cdot4 + 2\cdot5 + 3\cdot6 = 32$$

$$\text{matrices: } \left\langle \begin{bmatrix}1&2\\3&4\end{bmatrix}, \begin{bmatrix}5&6\\7&8\end{bmatrix}\right\rangle = 1\cdot5 + 2\cdot6 + 3\cdot7 + 4\cdot8 = 70 = \text{sum of } A\odot B$$

**Outer product** $x\otimes y = xy^T$: entry $(i,j) = x_i\,y_j$. Length $r$ and length $c$ give an $r\times c$ matrix.

$$\begin{bmatrix}1\\2\end{bmatrix}\otimes\begin{bmatrix}3\\4\\5\end{bmatrix} = \begin{bmatrix}1\\2\end{bmatrix}\begin{bmatrix}3&4&5\end{bmatrix} = \begin{bmatrix}1\cdot3&1\cdot4&1\cdot5\\2\cdot3&2\cdot4&2\cdot5\end{bmatrix} = \begin{bmatrix}3&4&5\\6&8&10\end{bmatrix}$$

For matrices, $\otimes$ is the Kronecker product: replace each entry $a_{ij}$ with the block $a_{ij}B$.

$$\begin{bmatrix}1&2\\3&4\end{bmatrix}\otimes\begin{bmatrix}0&1\\1&0\end{bmatrix} = \begin{bmatrix}1B&2B\\3B&4B\end{bmatrix} = \begin{bmatrix}0&1&0&2\\1&0&2&0\\0&3&0&4\\3&0&4&0\end{bmatrix}$$

**Trace** $\text{Tr}(A)$: add the diagonal. Square matrices only.

$$\text{Tr}\begin{bmatrix}1&2\\3&4\end{bmatrix} = 1 + 4 = 5$$

**Indexing** (starts at 1): $X_{i,:}$ = row $i$, $X_{:,j}$ = column $j$, $X_{i,j}$ = row $i$, column $j$.
For $A = \begin{bmatrix}1&2\\3&4\end{bmatrix}$: $A_{1,:} = \begin{bmatrix}1&2\end{bmatrix}$, $A_{:,2} = \begin{bmatrix}2\\4\end{bmatrix}$, $A_{2,2} = 4$.

**Rules:** $(AB)^T = B^TA^T$ (order flips), $(A+B)^T = A^T + B^T$, $\text{Tr}(ABC) = \text{Tr}(CAB) = \text{Tr}(BCA)$.
If an operation isn't possible, write both shapes and the rule that fails.

---

## Norms (the size of a vector)

Every example uses $x = (3, -4, 0)$.

| Norm | Formula | Example |
|---|---|---|
| $L_0$ (cardinality) $\lVert x\rVert_0$ | number of nonzero entries | $3$ and $-4$ are nonzero, so $2$ |
| $L_1$ $\lVert x\rVert_1$ | $\sum \lvert x_i\rvert$ | $3 + 4 + 0 = 7$ |
| $L_2$ $\lVert x\rVert_2$ | $\sqrt{\sum x_i^2}$ | $\sqrt{9 + 16 + 0} = 5$ |
| $L_p$ $\lVert x\rVert_p$ | $\left(\sum \lvert x_i\rvert^p\right)^{1/p}$ | $p = 3$: $(27 + 64 + 0)^{1/3} = 4.498$ |
| $L_\infty$ $\lVert x\rVert_\infty$ | $\max \lvert x_i\rvert$ | $\max(3, 4, 0) = 4$ |

Squared $L_2$: $\lVert x\rVert_2^2 = \sum x_i^2 = x^Tx$ (squaring cancels the root). Example: $9 + 16 + 0 = 25$.

---

## Derivatives

The derivative has the **same shape as the variable**. For a sum of terms, add the derivatives of each term.

| $f$ | Derivative | 1D version |
|---|---|---|
| $y^Tx$ or $x^Ty$ | $y$ | $ax \to a$ |
| $x^T\mathbf{1}$ (sum of the entries of $x$) | $\mathbf{1}$ (vector of ones) | $x \to 1$ |
| $y^TAx$ | $A^Ty$ | $ayx \to ay$ |
| $x^Tx = \lVert x\rVert_2^2$ | $2x$ | $x^2 \to 2x$ |
| $x^TAx$ | $(A + A^T)x$, or $2Ax$ if $A = A^T$ | $ax^2 \to 2ax$ |
| $\frac1n\sum(w^Tx_i - y_i)^2$ | $\frac2n X^T(Xw - y)$ | $(ax - b)^2 \to 2a(ax - b)$ |
| $\text{ReLU}(w^Tx)$ | $\mathbb{1}[w^Tx > 0]\,x$, where $\mathbb{1}[\cdot] = 1$ if true, $0$ if false | step function |
| $\sigma(z) = \frac{1}{1 + e^{-z}}$ | $\sigma(z)(1 - \sigma(z))$ | |
| $\lVert x\rVert_1$ | $\text{sign}(x)$: $+1$ per positive entry, $-1$ per negative, $0$ per zero | $\lvert x\rvert \to \text{sign}(x)$ |
| $\lVert x\rVert_2$ | $x / \lVert x\rVert_2$ | |
| $\text{Tr}(x^TAx)$ | same as $x^TAx$ | |

**Chain rule** (for $g$ = any expression from the table above):

| $f$ | Derivative |
|---|---|
| $\text{ReLU}(g)$ | $\mathbb{1}[g > 0]\,\nabla g$ |
| $\sigma(g)$ | $\sigma(g)(1 - \sigma(g))\,\nabla g$ |
| $e^{g}$ | $e^{g}\,\nabla g$ |
| $\log g$ | $\frac{1}{g}\,\nabla g$ |
| $g^2$ | $2g\,\nabla g$ |
| $\frac{1}{g}$ | $-\frac{1}{g^2}\,\nabla g$ |

**Log and reciprocal rules:** $\log(ab) = \log a + \log b$, $\;\log\prod a_i = \sum\log a_i$, $\;\log\frac1u = -\log u$, $\;\log a^b = b\log a$, $\;\frac{d}{dx}\log x = \frac1x$, $\;\frac{d}{dx}\frac1x = -\frac{1}{x^2}$.
With two variables $(a, b)$, the derivative is the vector $\left(\frac{\partial f}{\partial a}, \frac{\partial f}{\partial b}\right)$.

**ReLU example.** $f(x) = \text{ReLU}(x^TAx)$, $A = \begin{bmatrix}1&2\\2&-3\end{bmatrix}$. Inside $g = x^TAx$, so $\nabla g = (A + A^T)x = 2Ax$ ($A$ is symmetric). Then $\nabla f = \mathbb{1}[g > 0]\,\nabla g$.

$$x = \begin{bmatrix}1\\1\end{bmatrix}: \; g = 1 + 2 + 2 - 3 = 2 > 0 \;\Rightarrow\; \nabla f = 2Ax = 2\begin{bmatrix}3\\-1\end{bmatrix} = \begin{bmatrix}6\\-2\end{bmatrix} \qquad x = \begin{bmatrix}0\\1\end{bmatrix}: \; g = -3 \le 0 \;\Rightarrow\; \nabla f = \begin{bmatrix}0\\0\end{bmatrix}$$

**Two-variable example.** $v = \begin{bmatrix}a\\b\end{bmatrix}$. Take the partial with respect to each variable, treating the other as a constant, then stack them.

$$f(v) = 3a^2b + 2b - \ln a \;\Rightarrow\; \frac{df}{dv} = \begin{bmatrix}\partial f/\partial a\\ \partial f/\partial b\end{bmatrix} = \begin{bmatrix}6ab - \frac1a\\ 3a^2 + 2\end{bmatrix}$$

$$f(v) = \log\prod_{i=1}^n a\,e^{-bx_i} = \sum_{i=1}^n\left(\log a - bx_i\right) = n\log a - b\sum x_i \;\Rightarrow\; \frac{df}{dv} = \begin{bmatrix}\frac{n}{a}\\ -\sum x_i\end{bmatrix}$$

---

## Gradient descent

$$w_{\text{new}} = w - \eta\,\nabla f(w) \qquad (\text{minimize: minus. Update every entry using the old } w.)$$

**Function (partials given or derived):**
1. Find each partial (derive it with the rules above if not given)
2. Plug the current point into every partial to get $\nabla f$
3. $w_{\text{new}} = w - \eta\nabla f$

**Example: function of two variables.** $\frac{\partial f}{\partial\alpha} = 10\alpha + 6\beta - 16$, $\frac{\partial f}{\partial\beta} = 6\alpha + 6\beta - 12$, start $(1, 2)$, $\eta = 0.1$

$$\nabla f = \begin{bmatrix}10 + 12 - 16\\ 6 + 12 - 12\end{bmatrix} = \begin{bmatrix}6\\6\end{bmatrix} \qquad w_{\text{new}} = \begin{bmatrix}1\\2\end{bmatrix} - 0.1\begin{bmatrix}6\\6\end{bmatrix} = \begin{bmatrix}0.4\\1.4\end{bmatrix}$$

**Regression.** Model $f(x) = w^T\phi(x)$.
$\phi(x)$ = basis functions (linear $[x,\ 1]$, quadratic $[x^2,\ x,\ 1]$). $\Phi$ = data matrix, row $i$ = $\phi(x_i)$. $n$ = number of data points.

1. Build $\Phi$
2. $r = \Phi w - y$
3. $g = \frac2n\Phi^Tr$ (plus the penalty gradient for regularization)
4. $w_{\text{new}} = w - \eta\,g$

**Example: 3 points, linear.** $x = (1, 2, 3)$, $y = (2, 4, 6)$, $w = (0, 0)$, $\eta = 0.1$

$$\Phi = \begin{bmatrix}1&1\\2&1\\3&1\end{bmatrix} \qquad r = \Phi w - y = \begin{bmatrix}0\\0\\0\end{bmatrix} - \begin{bmatrix}2\\4\\6\end{bmatrix} = \begin{bmatrix}-2\\-4\\-6\end{bmatrix}$$

$$g = \frac23\,\Phi^Tr = \frac23\begin{bmatrix}1&2&3\\1&1&1\end{bmatrix}\begin{bmatrix}-2\\-4\\-6\end{bmatrix} = \frac23\begin{bmatrix}-28\\-12\end{bmatrix} = \begin{bmatrix}-18.667\\-8\end{bmatrix}$$

$$w_{\text{new}} = \begin{bmatrix}0\\0\end{bmatrix} - 0.1\begin{bmatrix}-18.667\\-8\end{bmatrix} = \begin{bmatrix}1.867\\0.8\end{bmatrix}$$

**Example: 1 point.** $\phi(x) = (1, 2)$, $y = 1$, $w = (1, 1)$, $\eta = 0.1$. With $n = 1$, $g = 2r\,\phi(x)$.

$$r = w^T\phi(x) - y = (1 + 2) - 1 = 2 \qquad g = 2\cdot2\begin{bmatrix}1\\2\end{bmatrix} = \begin{bmatrix}4\\8\end{bmatrix} \qquad w_{\text{new}} = \begin{bmatrix}1\\1\end{bmatrix} - 0.1\begin{bmatrix}4\\8\end{bmatrix} = \begin{bmatrix}0.6\\0.2\end{bmatrix}$$

**Regularized step.** Same 4 steps; in step 3 add the penalty gradient to $g$.

| Objective | Penalty | Add to $g$ |
|---|---|---|
| Lasso | $\lambda\lVert w\rVert_1$ | $\lambda\,\text{sign}(w)$ |
| Ridge | $\lambda\lVert w\rVert_2^2$ | $2\lambda w$ |
| Elastic Net | $\lambda_1\lVert w\rVert_1 + \lambda_2\lVert w\rVert_2^2$ | $\lambda_1\text{sign}(w) + 2\lambda_2 w$ |

$\text{sign}$ uses the **current** $w$ (entry $0$ gives $0$).

**Example: 1 point, all three.** Same data as above: $g_{\text{MSE}} = \begin{bmatrix}4\\8\end{bmatrix}$, $w = \begin{bmatrix}1\\1\end{bmatrix}$, $\eta = 0.1$

$$\text{Lasso } \lambda = 0.5: \; g = \begin{bmatrix}4\\8\end{bmatrix} + 0.5\begin{bmatrix}1\\1\end{bmatrix} = \begin{bmatrix}4.5\\8.5\end{bmatrix} \;\Rightarrow\; w_{\text{new}} = \begin{bmatrix}1\\1\end{bmatrix} - 0.1\begin{bmatrix}4.5\\8.5\end{bmatrix} = \begin{bmatrix}0.55\\0.15\end{bmatrix}$$

$$\text{Ridge } \lambda = 0.5: \; g = \begin{bmatrix}4\\8\end{bmatrix} + 2(0.5)\begin{bmatrix}1\\1\end{bmatrix} = \begin{bmatrix}5\\9\end{bmatrix} \;\Rightarrow\; w_{\text{new}} = \begin{bmatrix}0.5\\0.1\end{bmatrix}$$

$$\text{Elastic } \lambda_1 = \lambda_2 = 0.5: \; g = \begin{bmatrix}4\\8\end{bmatrix} + 0.5\begin{bmatrix}1\\1\end{bmatrix} + 2(0.5)\begin{bmatrix}1\\1\end{bmatrix} = \begin{bmatrix}5.5\\9.5\end{bmatrix} \;\Rightarrow\; w_{\text{new}} = \begin{bmatrix}0.45\\0.05\end{bmatrix}$$

$\eta$ too big: bounces or diverges. $\eta$ too small: slow. Updates per epoch: batch $1$, SGD $n$, mini-batch $n/\lvert B\rvert$.

---

## Building $\Phi$

1. Write the basis functions in the order given. Each one is a **column**
2. Each data point is a **row**: plug it into every basis function
3. Check the shape: $n$ points $\times$ $m$ basis functions

**Example.** $\phi(x) = [1,\ x_1,\ x_2,\ x_1^2,\ x_1x_2,\ x_2^2]$, points $(1, 1)$, $(0, 3)$, $(2, -1)$

$$\Phi = \begin{bmatrix}1&1&1&1&1&1\\ 1&0&3&0&0&9\\ 1&2&-1&4&-2&1\end{bmatrix} \quad (3\times6)$$

Choosing basis functions from a plot: straight line $\to [x,\ 1]$, one bend (U or ∩) $\to [x^2,\ x,\ 1]$, two bends $\to$ add $x^3$. The $1$ is the intercept.

---

## Closed-form regression

$$w = (\Phi^T\Phi)^{-1}\,\Phi^Ty$$

1. Build $\Phi$
2. Compute $\Phi^T\Phi$ (square) and $\Phi^Ty$ (vector)
3. Invert $\Phi^T\Phi$
4. Multiply: $w = (\Phi^T\Phi)^{-1}\Phi^Ty$

**2×2 inverse:** swap the diagonal, negate the off-diagonal, divide by the determinant. If $ad - bc = 0$, there's no inverse.

$$\begin{bmatrix}a&b\\c&d\end{bmatrix}^{-1} = \frac{1}{ad - bc}\begin{bmatrix}d&-b\\-c&a\end{bmatrix} \qquad \begin{bmatrix}2&1\\5&3\end{bmatrix}^{-1} = \frac{1}{6 - 5}\begin{bmatrix}3&-1\\-5&2\end{bmatrix} = \begin{bmatrix}3&-1\\-5&2\end{bmatrix}$$

**Example: linear, $f(x) = w_1x + w_2$.** $x = (1, 2, 4)$, $y = (9, 12, 20)$

$$\Phi = \begin{bmatrix}1&1\\2&1\\4&1\end{bmatrix} \qquad \Phi^T\Phi = \begin{bmatrix}1&2&4\\1&1&1\end{bmatrix}\begin{bmatrix}1&1\\2&1\\4&1\end{bmatrix} = \begin{bmatrix}21&7\\7&3\end{bmatrix} \qquad \Phi^Ty = \begin{bmatrix}1&2&4\\1&1&1\end{bmatrix}\begin{bmatrix}9\\12\\20\end{bmatrix} = \begin{bmatrix}113\\41\end{bmatrix}$$

$$(\Phi^T\Phi)^{-1} = \frac{1}{21\cdot3 - 7\cdot7}\begin{bmatrix}3&-7\\-7&21\end{bmatrix} = \frac{1}{14}\begin{bmatrix}3&-7\\-7&21\end{bmatrix}$$

$$w = \frac{1}{14}\begin{bmatrix}3&-7\\-7&21\end{bmatrix}\begin{bmatrix}113\\41\end{bmatrix} = \frac{1}{14}\begin{bmatrix}52\\70\end{bmatrix} = \begin{bmatrix}3.714\\5\end{bmatrix} \;\Rightarrow\; f(x) = 3.714x + 5$$

Shortcut for linear: $\Phi^T\Phi = \begin{bmatrix}\sum x^2 & \sum x\\ \sum x & n\end{bmatrix}$, $\;\Phi^Ty = \begin{bmatrix}\sum xy\\ \sum y\end{bmatrix}$.

**Ridge closed form:** $w = (\Phi^T\Phi + \lambda I)^{-1}\Phi^Ty$ (add $\lambda$ to the diagonal of $\Phi^T\Phi$; $\Phi$ has **no intercept column**). Lasso and Elastic Net have no closed form.
Example, one feature: $\sum x^2 = 21$, $\sum xy = 113$, $\lambda = 7$: OLS $w = 113/21 = 5.381$, Ridge $w = 113/(21 + 7) = 4.036$ (shrunk toward 0).

---

## Preprocessing

- **One-hot:** $k$ categories become $k$ columns of 0/1, with a single 1 per row. Yes/No becomes 1/0. This avoids inventing an order (e.g. Junior=1, Senior=2).
- **Standardize:** $x^* = \dfrac{x - \bar{x}}{s}$, $\;s = \sqrt{\tfrac1n\sum(x - \bar{x})^2}$ (divide by $n$). Example: $(1,2,2,1,4)$: $\bar{x} = 2$, $s = \sqrt{6/5} = 1.095$, giving $(-0.913,\ 0,\ 0,\ -0.913,\ 1.826)$
- **Min-max:** $x^* = \dfrac{x - \min}{\max - \min}$, which lands in $[0, 1]$. Example: $(800, 1000, 1400)$ gives $(0,\ 0.333,\ 1)$
- Scale the inputs $x$, usually not $y$. Scale so no feature looks important just because of its units.

---

## Model choice

| | Underfit | Good | Overfit |
|---|---|---|---|
| Bias / variance | high / low | low / low | low / high |
| Train error / val error | high / high | low / low | low / **high** |
| Fix | more complex model, smaller $\lambda$ | | simpler model, larger $\lambda$ |

- **Splits:** train 60–80% (fit), validation 10–20% (pick the model or $\lambda$), test 10–20% (report once)
- **Choosing $\lambda$:** fit each $\lambda$ on train, pick the one with the lowest validation MSE, report it on test. $\lambda = 0$ is plain OLS; larger $\lambda$ gives smaller weights
- **Leakage:** split first, compute the mean and $s$ on **train only**, then apply them to validation and test
- **Report error:** plug the final $w$ into the MSE

---

## Residuals: Gauss-Markov ($e = \hat{y} - y$, plot $\hat{y}$ vs $e$)

| Assumption | Good looks like | Failure looks like | Fix |
|---|---|---|---|
| Linearity | random band around 0 | curve (U shape) | change the feature map (add $x^2$, ...) |
| Homoscedasticity | even spread | funnel | robust or weighted regression |
| No autocorrelation | no pattern when sorted by time or space | waves | model the time or space structure |
| Normality (bonus) | histogram is a bell centered at 0 | skewed | power transform $y$ (Box-Cox) |

---

## Interpretation

- **Weight** = change in prediction per +1 in that feature, others fixed. Compare sizes only **after scaling**. A one-hot weight = the shift for being in that category
- **Lasso** sets unimportant weights to exactly 0 (feature selection). **Ridge** shrinks all weights but rarely to 0. Both trade a little accuracy for lower variance. Don't penalize the intercept
- Weights are unreliable when $p \gg n$ (more features than points: not identifiable) or with multicollinearity (related features)
- **Ethics:** stereotype (generalization about a group), representational bias (a group is misrepresented), allocative bias (resources or opportunities unfairly distributed). Judge models on appropriateness, interpretability, performance
