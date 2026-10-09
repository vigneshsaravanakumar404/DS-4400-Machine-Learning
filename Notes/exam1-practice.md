# Exam 1 practice: problem types 6–10

Use only the cheat sheet. Round to 3 decimals. Answers are folded under each problem.

## 1. Gradient descent on a function
$f(a, b) = a^2 + ab + 2b^2 - 4b$. Start at $(a, b) = (1, 1)$ with $\eta = 0.1$. Do one step.

<details><summary>Answer</summary>

$\partial f/\partial a = 2a + b = 3$, $\;\partial f/\partial b = a + 4b - 4 = 1$

$w_{\text{new}} = (1, 1) - 0.1(3, 1) = (0.7,\ 0.9)$
</details>

## 2. Build Φ
$\phi(x) = [x_1,\ x_2^2,\ x_1x_2,\ 1]$ with points $(2, 1)$, $(-1, 3)$, $(0, -2)$.

<details><summary>Answer</summary>

$$\Phi = \begin{bmatrix}2&1&2&1\\-1&9&-3&1\\0&4&0&1\end{bmatrix} \quad (3\times4)$$
</details>

## 3. One regression step
Linear model $f(x) = w_1x + w_2$. Data $x = (0, 1, 2)$, $y = (1, 2, 5)$. Start at $w = (1, 0)$ with $\eta = 0.1$.

<details><summary>Answer</summary>

$\Phi = \begin{bmatrix}0&1\\1&1\\2&1\end{bmatrix}$, $\;\Phi w = (0, 1, 2)$, $\;r = (-1, -1, -3)$

$\Phi^Tr = (0 - 1 - 6,\ -1 - 1 - 3) = (-7, -5)$, $\;g = \frac23(-7, -5) = (-4.667, -3.333)$

$w_{\text{new}} = (1, 0) - 0.1(-4.667, -3.333) = (1.467,\ 0.333)$
</details>

## 4. Closed-form regression
Linear model. Data $x = (1, 3, 4)$, $y = (2, 5, 9)$.

<details><summary>Answer</summary>

$\Phi^T\Phi = \begin{bmatrix}26&8\\8&3\end{bmatrix}$ (from $\sum x^2 = 26$, $\sum x = 8$, $n = 3$), $\;\Phi^Ty = (53, 16)$

Determinant $= 78 - 64 = 14$, so $(\Phi^T\Phi)^{-1} = \frac{1}{14}\begin{bmatrix}3&-8\\-8&26\end{bmatrix}$

$w = \frac{1}{14}(3\cdot53 - 8\cdot16,\ -8\cdot53 + 26\cdot16) = \frac{1}{14}(31, -8) = (2.214,\ -0.571)$, so $f(x) = 2.214x - 0.571$
</details>

## 5. Regularized step (all three)
One point: $\phi(x) = (2, -1, 1)$, $y = 1$, $w_0 = (1, -1, 0)$, $\eta = 0.1$.
(a) Lasso $\lambda = 0.5$ (b) Ridge $\lambda = 1$ (c) Elastic Net $\lambda_1 = \lambda_2 = 0.5$

<details><summary>Answer</summary>

$w^T\phi = 2 + 1 + 0 = 3$, $\;r = 2$, $\;g_{\text{MSE}} = 2\cdot2\cdot(2, -1, 1) = (8, -4, 4)$. Also $\text{sign}(w_0) = (1, -1, 0)$.

(a) $g = (8, -4, 4) + 0.5(1, -1, 0) = (8.5, -4.5, 4)$, so $w_1 = (0.15,\ -0.55,\ -0.4)$

(b) $g = (8, -4, 4) + 2(1)(1, -1, 0) = (10, -6, 4)$, so $w_1 = (0,\ -0.4,\ -0.4)$

(c) $g = (8, -4, 4) + 0.5(1, -1, 0) + 2(0.5)(1, -1, 0) = (9.5, -5.5, 4)$, so $w_1 = (0.05,\ -0.45,\ -0.4)$
</details>

## 6. Ridge closed form
No intercept. $\Phi = \begin{bmatrix}1&0\\1&1\\0&1\end{bmatrix}$, $y = (1, 2, 3)$, $\lambda = 1$. Then compare with OLS.

<details><summary>Answer</summary>

$\Phi^T\Phi = \begin{bmatrix}2&1\\1&2\end{bmatrix}$, plus $\lambda I$ gives $\begin{bmatrix}3&1\\1&3\end{bmatrix}$ (determinant 8). $\;\Phi^Ty = (3, 5)$

$w = \frac18\begin{bmatrix}3&-1\\-1&3\end{bmatrix}\begin{bmatrix}3\\5\end{bmatrix} = \frac18(4, 12) = (0.5,\ 1.5)$

OLS (no $\lambda$): $(0.333,\ 2.333)$. Ridge pulled the weights toward 0.
</details>

## 7. ReLU derivative
$f(x) = \text{ReLU}(x^TAx)$ with $A = \begin{bmatrix}2&1\\0&1\end{bmatrix}$ and $x = (1, -1)$.

<details><summary>Answer</summary>

$Ax = (1, -1)$, $\;x^TAx = 1 + 1 = 2 > 0$, so $\nabla f = (A + A^T)x$

$A + A^T = \begin{bmatrix}4&1\\1&2\end{bmatrix}$, so $\nabla f = (4 - 1,\ 1 - 2) = (3,\ -1)$
</details>

## 8. Standardize and min-max
$x = (2, 4, 4, 6)$

<details><summary>Answer</summary>

$\bar{x} = 4$, $\;s = \sqrt{(4 + 0 + 0 + 4)/4} = 1.414$. Standardized: $(-1.414,\ 0,\ 0,\ 1.414)$

Min-max: $(0,\ 0.5,\ 0.5,\ 1)$
</details>
