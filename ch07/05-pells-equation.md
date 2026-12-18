# 7.5 Pell's Equation

The equation $x^2 - dy^2 = 1$, with $d$ a positive integer that is not a perfect square, is called **Pell's equation**. (The name is a historical mistake: Euler attributed to John Pell a method that belongs to others, and the equation was studied in India and in Greece long before. I am quoting this history from memory and cannot confirm the details.) Its integer solutions $(x, y)$ are the lattice points on a hyperbola, and they are tied to two earlier ideas: the continued fraction of $\sqrt d$ (Lecture 6.3), because $x/y$ is a very good rational approximation of $\sqrt d$, and the multiplicative structure of numbers $x + y\sqrt d$, which is like the multiplication of complex numbers in Lecture 7.3. This lecture proves that **once one nontrivial solution exists, all of them are the powers of the smallest one**, that the equation has **no** nontrivial solutions when $d$ is a perfect square, and that its sibling $x^2 - dy^2 = -1$ is sometimes solvable and sometimes not (with a congruence argument that returns to Lecture 7.2). We **cite** (without proof) Lagrange's theorem that the continued fraction of $\sqrt d$ is periodic and the resulting description of the smallest solution, and we verify it by computer. The data application is a warning about numerical computing: the smallest solution can be astronomically large (for $d = 61$ it has $y = 226{,}153{,}980$), so brute-force search fails, 64-bit integers overflow, and floating-point arithmetic checks the equation wrongly.

**Contents**

- 7.5.1 Pell's equation and the trivial cases
- 7.5.2 The structure of the solutions
- 7.5.3 Finding the smallest solution with continued fractions
- 7.5.4 The equation $x^2 - dy^2 = -1$
- 7.5.5 Do it by hand
- 7.5.6 Counterexamples and flawed proofs
- 7.5.7 Now do it in Python
- 7.5.8 Data science connection
- 7.5.9 Exercises
- 7.5.10 Summary

```{admonition} Objectives for this lecture
**You will understand:**

- why Pell's equation has only the trivial solutions $(\pm 1, 0)$ when $d$ is a perfect square;
- why every solution is a power of one fundamental solution, and how the product rule $(x + y\sqrt d)(u + v\sqrt d)$ makes the solutions into a growing sequence;
- how the continued fraction of $\sqrt d$ produces the fundamental solution (cited theorem, verified by computer);
- why $x^2 - dy^2 = -1$ has no solutions when $d$ has a prime factor $\equiv 3 \pmod 4$ or $4 \mid d$, and why these conditions are necessary but not sufficient;
- why solution sizes explode and what this means for integer overflow and floating point.

**You will be able to:**

- find the fundamental solution of $x^2 - dy^2 = 1$ for small $d$ from the convergents of $\sqrt d$, and generate further solutions by the recurrence;
- write two-column proofs of the structure theorem and of the non-solvability criteria;
- decide whether $x^2 - dy^2 = -1$ can be solvable, and find a solution when it is;
- compute fundamental solutions in Python with exact integers and show how floating-point and 64-bit checks fail.
```

## 7.5.1 Pell's equation and the trivial cases

```{admonition} Definition 7.5.1 (Pell's equation)
Let $d$ be a positive integer. **Pell's equation** is $x^2 - dy^2 = 1$ in integers $x, y$. A solution is **trivial** if $y = 0$ (then $x = \pm 1$). A **positive solution** has $x, y \ge 1$. For $a, b$ integers write $N(a + b\sqrt d) = a^2 - db^2$ (the **norm**).
```

For $d = 2$: $(3, 2)$ is a solution ($9 - 8 = 1$) and so is $(17, 12)$ ($289 - 288 = 1$). Notice that the norm is **multiplicative**: if $\alpha = a + b\sqrt d$ and $\beta = c + e\sqrt d$ then $\alpha\beta = (ac + dbe) + (ae + bc)\sqrt d$ and $N(\alpha\beta) = N(\alpha)N(\beta)$. This is the whole idea behind the structure of the solutions.

```{admonition} Lemma 7.5.2 (The norm is multiplicative)
For integers $a, b, c, e$ and $d \ge 1$:

$$(a^2 - db^2)(c^2 - de^2) = (ac + dbe)^2 - d(ae + bc)^2.$$

```

*Two-column proof.*

| Step | Statement | Reason |
|---|---|---|
| 1 | $(ac + dbe)^2 = a^2c^2 + 2dabce + d^2b^2e^2$ | Expand |
| 2 | $d(ae + bc)^2 = da^2e^2 + 2dabce + db^2c^2$ | Expand |
| 3 | Subtract: the middle terms $2dabce$ cancel, leaving $a^2c^2 + d^2b^2e^2 - da^2e^2 - db^2c^2$ | Steps 1, 2 |
| 4 | That equals $(a^2 - db^2)(c^2 - de^2) = a^2c^2 - da^2e^2 - db^2c^2 + d^2b^2e^2$ | Expand the product |

```{admonition} Theorem 7.5.3 (Perfect squares)
If $d = e^2$ is a perfect square, then $x^2 - dy^2 = 1$ has only the trivial solutions $(\pm 1, 0)$.
```

*Two-column proof.*

| Step | Statement | Reason |
|---|---|---|
| 1 | $x^2 - e^2y^2 = (x - ey)(x + ey) = 1$ | Factor the difference of squares |
| 2 | $x - ey$ and $x + ey$ are integers whose product is $1$, so both are $1$ or both are $-1$ | The only integer divisors of $1$ are $\pm 1$ |
| 3 | In either case $x - ey = x + ey$, so $2ey = 0$ and $y = 0$ | Subtract |
| 4 | Then $x^2 = 1$, so $x = \pm 1$ | Step 3 |

From now on **$d$ is not a perfect square**.

## 7.5.2 The structure of the solutions

We assume (cited below, Theorem 7.5.6) that a positive solution exists, and describe all of them.

```{admonition} Definition 7.5.4 (Fundamental solution)
The **fundamental solution** $(x_1, y_1)$ of $x^2 - dy^2 = 1$ is the positive solution with the smallest $y$. (It also has the smallest $x$ and the smallest value of $x + y\sqrt d$, because $x^2 = 1 + dy^2$ increases with $y$.)
```

```{admonition} Theorem 7.5.5 (All solutions are powers of the fundamental solution)
Let $(x_1, y_1)$ be the fundamental solution of $x^2 - dy^2 = 1$, $d$ not a perfect square. Define integers $x_n, y_n$ by $x_n + y_n\sqrt d = (x_1 + y_1\sqrt d)^n$ for $n = 1, 2, 3, \dots$. Then:
(a) every $(x_n, y_n)$ is a positive solution, and the solutions are distinct (so there are infinitely many);
(b) every positive solution is some $(x_n, y_n)$;
(c) the sequence satisfies $x_{n+1} = x_1x_n + dy_1y_n$ and $y_{n+1} = x_1y_n + y_1x_n$.
```

*Two-column proof of (a) and (c).*

| Step | Statement | Reason |
|---|---|---|
| 1 | $x_{n+1} + y_{n+1}\sqrt d = (x_1 + y_1\sqrt d)(x_n + y_n\sqrt d) = (x_1x_n + dy_1y_n) + (x_1y_n + y_1x_n)\sqrt d$ | Definition of the powers; multiply out (Lemma 7.5.2 notation) |
| 2 | Since $\sqrt d$ is irrational, equal expressions $a + b\sqrt d = a' + b'\sqrt d$ with integers have $a = a'$ and $b = b'$ | Lecture 6.1 ($\sqrt d$ is irrational for non-square $d$) |
| 3 | So $x_{n+1} = x_1x_n + dy_1y_n$ and $y_{n+1} = x_1y_n + y_1x_n$, which proves (c) | Steps 1, 2 |
| 4 | By induction all $x_n, y_n$ are positive integers | $x_1, y_1 \ge 1$ and Step 3 |
| 5 | $x_n^2 - dy_n^2 = (x_1^2 - dy_1^2)^n = 1$ | Lemma 7.5.2 applied $n$ times |
| 6 | $x_n + y_n\sqrt d = (x_1 + y_1\sqrt d)^n$ is strictly increasing in $n$ because $x_1 + y_1\sqrt d > 1$ | Powers of a number greater than $1$ |
| 7 | So the solutions $(x_n, y_n)$ are pairwise distinct | Step 6 |

*Two-column proof of (b).* Let $(x, y)$ be a positive solution, $\alpha = x + y\sqrt d$ and $\varepsilon = x_1 + y_1\sqrt d$. Then $\alpha \ge \varepsilon > 1$.

| Step | Statement | Reason |
|---|---|---|
| 1 | There is an integer $n \ge 1$ with $\varepsilon^n \le \alpha < \varepsilon^{n+1}$ | $\varepsilon > 1$, so powers of $\varepsilon$ increase without bound |
| 2 | $\varepsilon^{-1} = x_1 - y_1\sqrt d$ | $(x_1 + y_1\sqrt d)(x_1 - y_1\sqrt d) = 1$ |
| 3 | $\beta := \alpha\varepsilon^{-n} = (x + y\sqrt d)(x_1 - y_1\sqrt d)^n = u + v\sqrt d$ with $u, v$ integers | Expand; the coefficients of the powers are integers |
| 4 | $u^2 - dv^2 = N(\alpha)\,N(x_1 - y_1\sqrt d)^n = 1$ | Lemma 7.5.2 |
| 5 | $1 \le \beta < \varepsilon$ | Step 1 divided by $\varepsilon^n$ |
| 6 | $u - v\sqrt d = 1/\beta \in (\varepsilon^{-1}, 1]$ is positive | $(u + v\sqrt d)(u - v\sqrt d) = 1$ and Step 5 |
| 7 | $u = \tfrac12\left(\beta + \tfrac1\beta\right) > 0$ and $v = \dfrac{1}{2\sqrt d}\left(\beta - \dfrac1\beta\right) \ge 0$ | Add and subtract $u \pm v\sqrt d$ |
| 8 | If $v \ge 1$ then $(u, v)$ is a positive solution with $u + v\sqrt d < \varepsilon$, contradicting that $\varepsilon$ is the smallest | Definition 7.5.4 |
| 9 | So $v = 0$, hence $u^2 = 1$, $u = 1$, $\beta = 1$ and $\alpha = \varepsilon^n$, i.e., $(x, y) = (x_n, y_n)$ | Steps 4, 7, 8 |

**Example 7.5.1 (powers).** For $d = 2$, $(x_1, y_1) = (3, 2)$. Then $(3 + 2\sqrt 2)^2 = 9 + 8 + 12\sqrt 2 = 17 + 12\sqrt 2$ and $(3 + 2\sqrt 2)^3 = (3 + 2\sqrt 2)(17 + 12\sqrt 2) = 51 + 48 + (36 + 34)\sqrt 2 = 99 + 70\sqrt 2$. So $(17, 12)$ and $(99, 70)$ are the next solutions, and $99^2 - 2\cdot 70^2 = 9801 - 9800 = 1$.

## 7.5.3 Finding the smallest solution with continued fractions

Theorem 7.5.5 describes all solutions but assumes that one exists and that we know the smallest. Both facts come from the continued fraction of $\sqrt d$.

```{admonition} Lemma 7.5.6 (Solutions are convergents)
Let $d \ge 2$ be a non-square integer and $x, y \ge 1$ with $x^2 - dy^2 = \pm 1$. Then $x/y$ is a convergent of $\sqrt d$.
```

*Two-column proof.* We use **Legendre's theorem** (cited in Lecture 6.3): if $|\alpha - p/q| < 1/(2q^2)$ then $p/q$ is a convergent of $\alpha$.

| Step | Statement | Reason |
|---|---|---|
| 1 | $\left\vert \dfrac xy - \sqrt d\right\vert  = \dfrac{\vert x^2 - dy^2\vert }{y\,(x + y\sqrt d)} = \dfrac{1}{y\,(x + y\sqrt d)}$ | $x^2 - dy^2 = \pm 1$; $x/y - \sqrt d = (x^2 - dy^2)/(y(x + y\sqrt d))$ |
| 2 | **Case $+1$:** $x > y\sqrt d$, so $x + y\sqrt d > 2y\sqrt d > 2y$ | $d \ge 2$ so $\sqrt d > 1$ |
| 3 | **Case $-1$:** $x^2 = dy^2 - 1 \ge 2y^2 - 1 \ge y^2$, so $x \ge y$, and $x + y\sqrt d \ge y + \sqrt 2\,y > 2y$ | $d \ge 2$, $y \ge 1$ |
| 4 | In both cases $\left\vert \dfrac xy - \sqrt d\right\vert  < \dfrac{1}{y\cdot 2y} = \dfrac{1}{2y^2}$ | Steps 1 to 3 |
| 5 | By Legendre's theorem, $x/y$ is a convergent of $\sqrt d$ | Step 4 |

```{admonition} Theorem 7.5.7 (Lagrange; cited, not proved here)
Let $d$ be a positive non-square integer. Then:
(a) $\sqrt d = [a_0;\, \overline{a_1, a_2, \dots, a_{r-1}, 2a_0}]$ is periodic from the first partial quotient on, with $r$ the length of the shortest period, so that $a_r = 2a_0$ (Lecture 6.3, Lagrange's theorem on periodic continued fractions).
(b) Let $p_k/q_k$ be the convergents of $\sqrt d$. If $r$ is **even**, the fundamental solution of $x^2 - dy^2 = 1$ is $(p_{r-1}, q_{r-1})$ and $x^2 - dy^2 = -1$ has **no** integer solution. If $r$ is **odd**, $x^2 - dy^2 = -1$ has the solution $(p_{r-1}, q_{r-1})$ (its smallest), and the fundamental solution of $x^2 - dy^2 = 1$ is $(p_{2r-1}, q_{2r-1})$.
```

This is the theorem found in Burton, Section 15.4. Lemma 7.5.6 shows that the fundamental solution *must* be a convergent; what the cited theorem adds is *which* convergent and that one exists. **We verify the theorem by computer for every non-square $d \le 10{,}000$** (Section 7.5.7): the first convergent satisfying $x^2 - dy^2 = 1$ is at index $r - 1$ if $r$ is even and $2r - 1$ if $r$ is odd, and a convergent with norm $-1$ appears exactly when $r$ is odd.

**The algorithm.** To get the convergents we use the recurrence for the partial quotients of $\sqrt d$ with integers only: $m_0 = 0$, $q_0 = 1$, $a_0 = \lfloor\sqrt d\rfloor$, and $m_{k+1} = q_ka_k - m_k$, $q_{k+1} = (d - m_{k+1}^2)/q_k$, $a_{k+1} = \lfloor(a_0 + m_{k+1})/q_{k+1}\rfloor$. Then $p_k = a_kp_{k-1} + p_{k-2}$ and $q_k$ similarly (with $p_{-1} = 1$, $p_0 = a_0$ and the denominators $0$ and $1$). We use this recurrence without proof here (its correctness is the content of the theory of continued fractions in Lecture 6.3).

## 7.5.4 The equation $x^2 - dy^2 = -1$

```{admonition} Theorem 7.5.8 (Necessary conditions for $x^2 - dy^2 = -1$)
If $x^2 - dy^2 = -1$ has an integer solution, then $4 \nmid d$ and no prime $q \equiv 3 \pmod 4$ divides $d$. In particular, $d \equiv 3 \pmod 4$ and $d = 6, 7, 11, \dots$ (anything divisible by $3$ or $7$ or $11$) give no solutions.
```

*Two-column proof.*

| Step | Statement | Reason |
|---|---|---|
| 1 | Suppose $x^2 - dy^2 = -1$ | Assumption |
| 2 | **If $4 \mid d$:** reducing modulo $4$ gives $x^2 \equiv -1 \equiv 3 \pmod 4$ | Step 1 with $d \equiv 0$ |
| 3 | But squares are $0$ or $1 \pmod 4$, a contradiction | Check $x \bmod 4$ |
| 4 | **If a prime $q \equiv 3 \pmod 4$ divides $d$:** reducing modulo $q$ gives $x^2 \equiv -1 \pmod q$ | Step 1 with $d \equiv 0 \pmod q$ |
| 5 | So $-1$ is a quadratic residue modulo $q$ | Step 4 |
| 6 | But $\left(\tfrac{-1}{q}\right) = (-1)^{(q-1)/2} = -1$ for $q \equiv 3 \pmod 4$ | Euler's criterion (Lecture 5.3), as in Lemma 7.2.3 |
| 7 | Steps 5 and 6 contradict, so no such $q$ divides $d$ | Contradiction |

**The conditions are not sufficient.** $d = 34 = 2\cdot 17$ is not divisible by $4$ and has no prime factor $\equiv 3 \pmod 4$, yet $x^2 - 34y^2 = -1$ has no solution (period of $\sqrt{34}$ is $4$, even; checked by computer). This is a good example to remember when a necessary condition is mistaken for an "if and only if".

```{admonition} Proposition 7.5.9 (From $-1$ to $+1$)
If $(x, y)$ is a solution of $x^2 - dy^2 = -1$, then $(x^2 + dy^2,\ 2xy)$ is a solution of $x^2 - dy^2 = 1$.
```

*Proof.* $(x + y\sqrt d)^2 = (x^2 + dy^2) + 2xy\sqrt d$ and by Lemma 7.5.2 its norm is $(-1)^2 = 1$. $\blacksquare$ For $d = 2$: $(1, 1)$ solves $-1$, and $(1 + 2, 2) = (3, 2)$ solves $+1$, the fundamental solution. This is the "odd period" case of Theorem 7.5.7: the fundamental $+1$ solution is the square of the $-1$ solution.

## 7.5.5 Do it by hand

**Example 7.5.2 ($d = 2$).** $\sqrt 2 = [1; 2, 2, 2, \dots]$, period $r = 1$ (odd). Convergents: $1/1$ ($1 - 2 = -1$) and $3/2$ ($9 - 8 = 1$). So $(1, 1)$ solves the $-1$ equation, and the fundamental solution of the $+1$ equation is $(3, 2) = (p_{2r-1}, q_{2r-1}) = (p_1, q_1)$.

**Example 7.5.3 ($d = 3$).** $\sqrt 3 = [1; 1, 2, 1, 2, \dots]$, period $r = 2$ (even). Convergents: $1/1$ ($1 - 3 = -2$), $2/1$ ($4 - 3 = 1$). Fundamental solution $(2, 1)$; no solution of $-1$ (also $3 \equiv 3 \pmod 4$).

**Example 7.5.4 ($d = 5$).** $\sqrt 5 = [2; 4, 4, \dots]$, $r = 1$. Convergents $2/1$ ($4 - 5 = -1$) and $9/4$ ($81 - 80 = 1$). So $(2, 1)$ solves $-1$ and $(9, 4)$ is fundamental for $+1$.

**Example 7.5.5 ($d = 7$).** $\sqrt 7 = [2; 1, 1, 1, 4, 1, 1, 1, 4, \dots]$, $r = 4$. Convergents: $2/1, 3/1, 5/2, 8/3$. $64 - 63 = 1$: the fundamental solution is $(8, 3)$; next $(8 + 3\sqrt 7)^2 = 64 + 63 + 48\sqrt 7 = 127 + 48\sqrt 7$: $(127, 48)$, with $127^2 - 7\cdot 48^2 = 16129 - 16128 = 1$.

**Example 7.5.6 ($d = 13$).** $\sqrt{13} = [3; 1, 1, 1, 1, 6, \dots]$, $r = 5$ (odd). Convergents: $3, 4, 7/2, 11/3, 18/5$. The last is $(p_4, q_4) = (18, 5)$: $324 - 13\cdot 25 = 324 - 325 = -1$. So $-1$ is solvable, and the $+1$ fundamental solution is $(18 + 13\cdot 5, 2\cdot 18\cdot 5) = (649, 180)$ by Proposition 7.5.9: $649^2 = 421201$ and $13\cdot 180^2 = 421200$.

**Example 7.5.7 ($d = 6$ and $d = 14$).** $\sqrt 6 = [2; 2, 4, 2, 4, \dots]$, $r = 2$; convergents $2/1$ ($4 - 6 = -2$), $5/2$ ($25 - 24 = 1$): fundamental $(5, 2)$. $\sqrt{14} = [3; 1, 2, 1, 6, \dots]$, $r = 4$; convergents $3/1, 4/1, 11/3, 15/4$; $225 - 224 = 1$: fundamental $(15, 4)$.

```{admonition} Common Mistakes
:class: warning
**Expecting Pell's equation to have solutions for every $d$.** For a perfect square $d$ only the trivial solutions exist (Theorem 7.5.3).

**Expecting the smallest solution to be small.** For $d = 61$ the fundamental solution is $(1766319049, 226153980)$.

**Believing that the sequence $(x_n, y_n)$ is obtained by adding a constant.** The solutions grow geometrically: $x_n + y_n\sqrt d = \varepsilon^n$.

**Believing $x^2 - dy^2 = -1$ is solvable whenever $d$ looks harmless.** $d = 34$ passes the necessary conditions of Theorem 7.5.8 but has no solution.

**Treating $-1$ and $+1$ as the same problem.** If $-1$ is solvable, the fundamental $+1$ solution is the *square* of the fundamental $-1$ solution, so it is larger.
```

**Quick Check 1.** Is $(7, 5)$ a solution of $x^2 - 2y^2 = -1$?

**Quick Check 2.** What is the fundamental solution of $x^2 - 3y^2 = 1$?

**Quick Check 3.** Does $x^2 - 9y^2 = 1$ have a positive solution?

**Quick Check 4.** Can $x^2 - 12y^2 = -1$ have solutions?

```{admonition} Answers to Quick Checks
:class: dropdown
**1.** Yes: $49 - 50 = -1$.

**2.** $(2, 1)$, since $4 - 3 = 1$.

**3.** No: $d = 9 = 3^2$ is a perfect square, so only $(\pm 1, 0)$ (Theorem 7.5.3).

**4.** No: $4 \mid 12$ and also $3 \mid 12$ with $3 \equiv 3 \pmod 4$ (Theorem 7.5.8).
```

## 7.5.6 Counterexamples and flawed proofs

```{admonition} Where is the error?
A student searches $y = 1, 2, \dots, 10^6$ for a solution of $x^2 - 61y^2 = 1$, finds none, and concludes: *"Pell's equation for $d = 61$ has no solutions."*

**What is wrong?** The conclusion contradicts Theorem 7.5.7: a non-square $d$ always has a nontrivial solution. The smallest solution of $x^2 - 61y^2 = 1$ is $(1766319049, 226153980)$, and $y = 226{,}153{,}980$ is far beyond the search limit of $10^6$. A finite search can show that a solution exists (by finding one), but it can never show that none exists.
```

**Is it true?** "Every positive solution of $x^2 - dy^2 = 1$ with $d$ non-square has $x/y$ as a convergent of $\sqrt d$." True (Lemma 7.5.6).

**Is it true?** "If $d \equiv 1 \pmod 4$ then $x^2 - dy^2 = -1$ is solvable." False: $d = 21 = 3\cdot 7$ and $d = 33 = 3\cdot 11$ are $\equiv 1 \pmod 4$ but are divisible by the prime $3 \equiv 3 \pmod 4$, so Theorem 7.5.8 rules them out. The condition $d \equiv 1 \pmod 4$ is not the right test.

## 7.5.7 Now do it in Python

```python
import math
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def is_square(n):
    return math.isqrt(n) ** 2 == n

def period(d):
    """Length r of the period of the continued fraction of sqrt(d): the first k >= 1 with a_k = 2 a_0."""
    a0 = math.isqrt(d); m, q, a = 0, 1, a0
    k = 0
    while True:
        m = q * a - m; q = (d - m * m) // q; a = (a0 + m) // q; k += 1
        if a == 2 * a0: return k

def pell_cf(d):
    """First convergent with x^2 - d y^2 = 1, and the first with = -1 if it comes earlier (Theorem 7.5.7)."""
    a0 = math.isqrt(d); m, q, a = 0, 1, a0
    p_prev, p, q_prev, qq = 1, a0, 0, 1
    neg = None; k = 0
    while True:
        val = p * p - d * qq * qq
        if val == -1 and neg is None: neg = (p, qq, k)
        if val == 1: return p, qq, k, neg
        m = q * a - m; q = (d - m * m) // q; a = (a0 + m) // q
        p_prev, p = p, a * p + p_prev
        q_prev, qq = qq, a * qq + q_prev
        k += 1

for d in (2, 3, 5, 6, 7, 13, 14, 61):
    x, y, k, neg = pell_cf(d)
    print(f"d={d:>3}: r={period(d)}, fundamental (x, y)=({x}, {y}) at index {k}, check x^2-dy^2={x*x - d*y*y}, x^2-dy^2=-1 solution: {neg[:2] if neg else None}")

# Theorem 7.5.7 (b), non-square d <= 10^4: index and solvability pattern
nonsq = [d for d in range(2, 10_001) if not is_square(d)]
bad = []
for d in nonsq:
    x, y, k, neg = pell_cf(d); r = period(d)
    ok = (k == r - 1 and neg is None) if r % 2 == 0 else (k == 2 * r - 1 and neg is not None and neg[2] == r - 1)
    if not ok: bad.append(d)
print("non-square d <= 10^4:", len(nonsq), "| violations of Theorem 7.5.7(b):", len(bad))

# minimality by brute force for d <= 60 (y <= 10^6) and all solutions for d = 2, 3, 5, 6, 7 (y <= 3*10^5)
ys = np.arange(1, 10**6 + 1, dtype=np.int64)
mism = []
for d in [d for d in range(2, 61) if not is_square(d)]:
    t = d * ys * ys + 1
    r_ = np.rint(np.sqrt(t.astype(np.float64))).astype(np.int64)
    hit = np.flatnonzero(r_ * r_ == t)
    xb, yb = int(r_[hit[0]]), int(ys[hit[0]])
    if (xb, yb) != pell_cf(d)[:2]: mism.append(d)
print("d <= 60: brute-force fundamental solution equals the continued-fraction one for all d:", not mism)

def powers(d, ymax):
    x1, y1, *_ = pell_cf(d); out = []; x, y = x1, y1
    while y <= ymax:
        out.append((x, y)); x, y = x1 * x + d * y1 * y, x1 * y + y1 * x
    return out
ys2 = np.arange(1, 300_001, dtype=np.int64)
allsol = {}
for d in (2, 3, 5, 6, 7):
    t = d * ys2 * ys2 + 1
    r_ = np.rint(np.sqrt(t.astype(np.float64))).astype(np.int64)
    hit = np.flatnonzero(r_ * r_ == t)
    allsol[d] = [(int(r_[h]), int(ys2[h])) for h in hit]
print("all solutions with y <= 3*10^5 equal the powers of the fundamental solution (Theorem 7.5.5):",
      all(allsol[d] == powers(d, 300_000) for d in allsol), "| counts:", {d: len(v) for d, v in allsol.items()})
print("d = 2: first five solutions:", powers(2, 10**4)[:5])

# necessary conditions for x^2 - d y^2 = -1 (Theorem 7.5.8) versus actual solvability, d <= 1000
def small_factors(n):
    f, q = [], 2
    while q * q <= n:
        if n % q == 0:
            f.append(q)
            while n % q == 0: n //= q
        q += 1
    if n > 1: f.append(n)
    return f
nonsq1000 = [d for d in range(2, 1001) if not is_square(d)]
solv = {d for d in nonsq1000 if pell_cf(d)[3] is not None}
cond = {d for d in nonsq1000 if d % 4 != 0 and all(q % 4 != 3 for q in small_factors(d))}
print("non-square d <= 1000:", len(nonsq1000), "| -1 solvable:", len(solv), "| pass the necessary conditions:", len(cond),
      "| solvable but fail conditions:", len(solv - cond), "| pass but unsolvable (first ten):", sorted(cond - solv)[:10])
```

The code confirms Theorem 7.5.7 for every non-square $d \le 10^4$, the structure theorem on its test range, and the minimality of the continued-fraction solution against a brute-force search for $d \le 60$. It also confirms the necessary conditions of Theorem 7.5.8 (no solvable $d$ violates them) and that they are not sufficient.

## 7.5.8 Data science connection

**How big can a "small" equation's answer be?** The numbers $x_1, y_1$ are determined by a tiny input (one integer $d$), but they can have dozens of digits. Anyone who searches for solutions with a loop over $y$, stores them in 64-bit integers, or checks them with floating-point arithmetic will get wrong answers. This is a clean worked example of three standard failure modes of numerical computing: **search cost** (brute force is exponential in the number of digits of $y_1$), **integer overflow** (a 64-bit signed integer holds numbers below $2^{63} \approx 9.2\times 10^{18}$; NumPy `int64` silently wraps around), and **loss of precision** (a 64-bit float has a 53-bit significand, so integers above $2^{53} \approx 9.0\times 10^{15}$ are not all representable and $x^2 - dy^2$ is computed with rounding errors much larger than $1$).

We compute (exact Python integers, all non-square $d \le 1000$): **(1)** the number of digits of $x_1$ for every $d$, the largest one, and how many $d$ have $x_1$ above $2^{53}$ or $2^{63}$ or $y_1$ above $10^7$ (a rough limit for a brute-force loop); **(2)** whether the equation is verified correctly by a float computation and by an `int64` computation (and what a "pass" in `int64` really proves, since overflow wraps around modulo $2^{64}$); **(3)** the relation between the period length $r$ of $\sqrt d$ and the size of the solution.

```python
rows = []
for d in nonsq1000:
    x, y, k, neg = pell_cf(d)
    rows.append((d, period(d), len(str(x)), math.log10(x), x, y))
df = pd.DataFrame(rows, columns=["d", "r", "digits_x1", "log10_x1", "x1", "y1"])
big = df.loc[df.digits_x1.idxmax()]
print("largest fundamental solution for d <= 1000: d =", int(big.d), "| digits of x1:", int(big.digits_x1), "| period r =", int(big.r))
print("median digits of x1:", int(df.digits_x1.median()), "| d with x1 >= 2^53:", int((df.x1 >= 2**53).sum()),
      "| x1 >= 2^63:", int((df.x1 >= 2**63).sum()), "| y1 > 10^7:", int((df.y1 > 10**7).sum()), "of", len(df))

# (2) checking the equation in float64 and in int64
def float_check(x, y, d):
    return float(x) * float(x) - d * float(y) * float(y) == 1.0
def int64_check(x, y, d):
    if x >= 2**63 or y >= 2**63: return None
    with np.errstate(over="ignore"):
        return int(np.int64(x) * np.int64(x) - np.int64(d) * np.int64(y) * np.int64(y)) == 1
fc = [float_check(x, y, d) for d, x, y in zip(df.d, df.x1, df.y1)]
ic = [int64_check(x, y, d) for d, x, y in zip(df.d, df.x1, df.y1)]
print("float64 verifies the (true) fundamental solution for", sum(fc), "of", len(fc), "values of d")
print("int64 verifies it for", sum(1 for v in ic if v), "of", len(ic), "| int64 could not even store x1 for", sum(1 for v in ic if v is None))
d61 = pell_cf(61)[:2]
print("d = 61:", d61, "| exact check:", d61[0] ** 2 - 61 * d61[1] ** 2, "| float64 check gives:", float(d61[0]) ** 2 - 61 * float(d61[1]) ** 2)
wrapped = sum(1 for x, ok in zip(df.x1, ic) if ok and x * x >= 2**63)
print("int64 'passes' although x1^2 itself overflowed int64 for", wrapped, "values of d (wraparound is arithmetic mod 2^64)")
xf, yf = 3 + 2**63, 2                                        # NOT a solution of x^2 - 2 y^2 = 1
with np.errstate(over="ignore"):
    w = int(np.uint64(xf) * np.uint64(xf) - np.uint64(2) * np.uint64(yf) * np.uint64(yf))
print("false positive in 64-bit unsigned arithmetic: wrapped value", w, "| true value equals 1:", xf * xf - 2 * yf * yf == 1)
print("correlation between log10(x1) and the period r:", round(float(np.corrcoef(df.r, df.log10_x1)[0, 1]), 3))

fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
ax[0].scatter(df.d, df.log10_x1, s=6, color="#4C72B0")
ax[0].axhline(math.log10(2**53), color="#DD8452", ls="--", label="2^53 (float64 exact integers)")
ax[0].axhline(math.log10(2**63), color="#C44E52", ls="--", label="2^63 (int64 overflow)")
ax[0].set_xlabel("d"); ax[0].set_ylabel("log10 of the fundamental x1"); ax[0].legend(fontsize=8)
ax[0].set_title("Size of the smallest solution")
ax[1].scatter(df.r, df.log10_x1, s=6, color="#C44E52")
ax[1].set_xlabel("period length r of the continued fraction of sqrt(d)"); ax[1].set_ylabel("log10 of x1")
ax[1].set_title("Longer period, larger solution")
plt.tight_layout(); plt.savefig("../figures/fig_7_5_pell.png", dpi=130)
```

![Figure 7.5](figures/fig_7_5_pell.png)

*Figure 7.5. Left: the base-10 logarithm of the fundamental solution $x_1$ for each non-square $d \le 1000$, with the largest integer a float64 stores exactly ($2^{53}$) and the largest int64 ($2^{63}$). Right: the same quantity against the period length of the continued fraction of $\sqrt d$.*

**Reading the result.** (All numbers are computed with exact integers.) The continued-fraction method agreed with Theorem 7.5.7(b) for all $9{,}900$ non-square $d \le 10^4$, with brute-force minimality for every non-square $d \le 60$, and with the powers of the fundamental solution for $d = 2, 3, 5, 6, 7$ (for example $d = 2$ gives $(3, 2), (17, 12), (99, 70), (577, 408), (3363, 2378)$; with $y \le 3\times 10^5$ there are $7, 10, 4, 6, 5$ solutions for $d = 2, 3, 5, 6, 7$ and the lists coincide). For $d = 61$ the period is $r = 11$ (odd), $x^2 - 61y^2 = -1$ has the solution $(29718, 3805)$, and the fundamental $+1$ solution is $(1766319049, 226153980)$. Among the $969$ non-square $d \le 1000$ the equation $x^2 - dy^2 = -1$ is solvable for $152$; $182$ values pass the necessary conditions of Theorem 7.5.8, none of the solvable values violates them, and $30$ values pass but are unsolvable (the first are $34, 146, 178, 194, 205, 221, 305, 377, 386, 410$). The largest fundamental solution for $d \le 1000$ is at $d = 661$, with $38$ digits and period $39$; the median has $5$ digits. For $71$ values of $d$ the number $x_1$ exceeds $2^{53}$, for $46$ it exceeds $2^{63}$, and for $209$ of the $969$ values $y_1$ exceeds $10^7$, so a brute-force loop over $y$ up to $10^7$ misses about $21.6\%$ of the cases. A float64 check of the true fundamental solution succeeded for only $740$ of the $969$ values (for $d = 61$ the float expression returns $0.0$ instead of $1$). The `int64` check "passed" for $923$ values and could not store $x_1$ for $46$; but for $132$ of the passing values $x_1^2$ itself overflowed, so the pass only certifies the congruence $x^2 - dy^2 \equiv 1 \pmod{2^{64}}$: the pair $(3 + 2^{63}, 2)$, which is **not** a solution of $x^2 - 2y^2 = 1$, also gives the value $1$ in 64-bit unsigned arithmetic. Finally the correlation between $\log_{10}x_1$ and the period length $r$ is $0.878$ in this range, so long periods tend to mean large solutions (an observation, not a theorem here).

**Looking ahead.** This closes the syllabus topics of Module 7. The in-class activities will use these lectures as their base.

## 7.5.9 Exercises

### Quick Check

1. Is $(7, 5)$ a solution of $x^2 - 2y^2 = -1$?
2. Find the fundamental solution of $x^2 - 3y^2 = 1$.
3. Does $x^2 - 9y^2 = 1$ have a positive solution?
4. Can $x^2 - 12y^2 = -1$ have solutions?

### Basic Practice

5. Find the next two solutions of $x^2 - 2y^2 = 1$ after $(3, 2)$.
6. Find the fundamental solution of $x^2 - 6y^2 = 1$ and the next solution.
7. Find the fundamental solution of $x^2 - 7y^2 = 1$ and the next solution.
8. Use the continued fraction of $\sqrt{13}$ to find solutions of $x^2 - 13y^2 = -1$ and $x^2 - 13y^2 = 1$.

### Intermediate Practice

9. Prove the recurrences $x_{n+1} = x_1x_n + dy_1y_n$ and $y_{n+1} = x_1y_n + y_1x_n$.
10. Prove Lemma 7.5.2 again in the complex-number style: $N(\alpha) = \alpha\bar\alpha$ with $\bar\alpha = a - b\sqrt d$, and $\overline{\alpha\beta} = \bar\alpha\bar\beta$.
11. Prove that if $4 \mid d$ then $x^2 - dy^2 = -1$ has no solution, and find a non-square $d \equiv 2 \pmod 4$ with no solution to $x^2 - dy^2 = -1$ that is not excluded by Theorem 7.5.8.
12. Prove Proposition 7.5.9 and use it to produce the fundamental $+1$ solution for $d = 5$ from $(2, 1)$.

### Conceptual Understanding

13. **Valid or invalid?** "Pell's equation has infinitely many solutions for every positive integer $d$." Decide.
14. **Is it true?** "$x^2 - dy^2 = -1$ is solvable for every non-square $d$." Decide.
15. **Counterexample or proof?** "If $d \equiv 1 \pmod 4$ then $x^2 - dy^2 = -1$ is solvable." Decide.
16. **Where is the error?** "A search to $y = 10^6$ found no solution of $x^2 - 61y^2 = 1$, so none exist." Correct it.

### Python Practice

17. Verify by brute force that `pell_cf(d)` returns the smallest solution for every non-square $d \le 100$ whose smallest $y_1$ is at most $10^7$, and list the exceptions.
18. For non-square $d \le 10^4$, find the $d$ with the largest fundamental solution and report its number of digits.
19. Verify Theorem 7.5.7(b) for $d \le 10^4$ and count how many $d$ have an odd period.
20. Find all $d \le 200$ for which $x^2 - dy^2 = -1$ is solvable, and compare with the necessary conditions of Theorem 7.5.8.

### Visualization Practice

21. Plot $\log_{10} y_1$ against $d$ for non-square $d \le 500$ and annotate the five largest.

### Challenge

22. For $d = n^2 + 1$ ($n \ge 1$) prove that $(n, 1)$ solves $x^2 - dy^2 = -1$ and $(2n^2 + 1, 2n)$ solves $x^2 - dy^2 = 1$, and that the latter is the fundamental solution.
23. For $d = n^2 - 1$ ($n \ge 2$; note $d$ is not a perfect square because $(n - 1)^2 < d < n^2$) prove that $(n, 1)$ is the fundamental solution of $x^2 - dy^2 = 1$.

### Hints and Solutions

```{admonition} Solutions to Quick Check
:class: dropdown
1. Yes: $49 - 50 = -1$.
2. $(2, 1)$.
3. No: $d = 9$ is a perfect square, so only $(\pm 1, 0)$.
4. No: $4 \mid 12$ (and $3 \mid 12$).
```

```{admonition} Solutions to Basic Practice
:class: dropdown
5. $(17, 12)$ and $(99, 70)$ (Example 7.5.1).
6. Fundamental $(5, 2)$ ($25 - 24 = 1$); next $(5 + 2\sqrt 6)^2 = 49 + 20\sqrt 6$: $(49, 20)$, $2401 - 6\cdot 400 = 1$.
7. Fundamental $(8, 3)$; next $(127, 48)$ (Example 7.5.5).
8. $(18, 5)$ solves $-1$ ($324 - 325$); $(649, 180)$ solves $+1$ (Example 7.5.6).
```

```{admonition} Solutions to Intermediate Practice
:class: dropdown
9. See Steps 1 to 3 of the proof of Theorem 7.5.5(a),(c).
10. $N(\alpha\beta) = \alpha\beta\overline{\alpha\beta} = \alpha\bar\alpha\beta\bar\beta = N(\alpha)N(\beta)$.
11. If $4 \mid d$ then $x^2 \equiv -1 \pmod 4$, impossible. For example $d = 34$ (see Section 7.5.4; the period of $\sqrt{34}$ is even, so $-1$ is not solvable).
12. $(x + y\sqrt d)^2$ has norm $(-1)^2 = 1$. For $d = 5$: $(2 + \sqrt 5)^2 = 9 + 4\sqrt 5$, so $(9, 4)$.
```

```{admonition} Solutions to Conceptual Understanding
:class: dropdown
13. Invalid for perfect squares (Theorem 7.5.3): $d = 4$ gives only $(\pm 1, 0)$. It is valid for every non-square $d$ (Theorem 7.5.7, cited).
14. False: $d = 3$.
15. False: $d = 21$ ($3 \mid 21$, $3 \equiv 3 \pmod 4$).
16. A finite search can find a solution but cannot show that there is none. The fundamental solution for $d = 61$ has $y = 226{,}153{,}980$.
```

```{admonition} Hints for Python, Visualization, and Challenge problems
:class: dropdown
**17.** Reuse the brute-force code of Section 7.5.7. For non-square $d \le 100$ only $d = 61$ has $y_1 > 10^7$ (the case $d = 97$ needs $y$ up to $6{,}377{,}352$, so raise the search limit for it), so $61$ is the only exception.

**18.** Reuse `pell_cf` and `len(str(x))`.

**19.** Reuse the loop of Section 7.5.7 with `period(d) % 2`.

**20.** Reuse `solv` and `cond` of Section 7.5.7.

**21.** Use the data frame `df` of Section 7.5.8 with `np.log10(df.y1.astype(float))`.

**22.** $n^2 - (n^2 + 1) = -1$ and $(2n^2 + 1)^2 - (n^2 + 1)(2n)^2 = 4n^4 + 4n^2 + 1 - 4n^4 - 4n^2 = 1$. For "fundamental": with $\alpha = \sqrt{n^2 + 1}$ we have $\alpha = n + (\alpha - n)$ and $\dfrac{1}{\alpha - n} = \alpha + n = 2n + (\alpha - n)$, so $\sqrt{n^2 + 1} = [n; \overline{2n}]$ (period $1$). Its convergents are $p_0/q_0 = n/1$ (norm $-1$) and $p_1/q_1 = (2n\cdot n + 1)/(2n)$ (norm $+1$). By Lemma 7.5.6 every solution of $x^2 - dy^2 = 1$ is a convergent, the convergents have increasing denominators $1, 2n, \dots$, and the one with denominator $1$ has norm $-1$, so the smallest $+1$ solution is $(2n^2 + 1, 2n)$.

**23.** $y = 1$ gives $x^2 = d + 1 = n^2$, so $(n, 1)$ is a solution, and $y = 1$ is the smallest possible positive value of $y$.
```

## 7.5.10 Summary

For a non-square $d$, Pell's equation $x^2 - dy^2 = 1$ has infinitely many solutions, all powers of one fundamental solution $x_1 + y_1\sqrt d$ (Theorem 7.5.5, proved from the multiplicativity of the norm), generated by $x_{n+1} = x_1x_n + dy_1y_n$ and $y_{n+1} = x_1y_n + y_1x_n$. For a perfect square $d$ there are only trivial solutions. Every solution of $x^2 - dy^2 = \pm 1$ is a convergent of $\sqrt d$ (Lemma 7.5.6), and by Lagrange's theorem (cited, verified by computer for $d \le 10^4$) the fundamental solution sits at index $r - 1$ or $2r - 1$ in the period-$r$ expansion, and $x^2 - dy^2 = -1$ is solvable exactly when $r$ is odd. A congruence argument shows that $4 \mid d$ or a prime $q \equiv 3 \pmod 4$ dividing $d$ rules out $-1$, but these conditions are not sufficient. The solutions can be astronomically large, so brute-force search, `int64` arithmetic and floating point all fail, and exact integer arithmetic with the continued fraction method is the right tool.

```{admonition} Say it out loud
:class: note
In 60 seconds, explain to a classmate why multiplying two solutions of Pell's equation gives another solution, and how that explains why the solutions form an infinite sequence generated by one smallest solution.
```

*Parallel reading:* Burton, *Elementary Number Theory*, Chapter 15 (Section 15.4 Pell's Equation); Rosen, *Elementary Number Theory and Its Applications*, Chapter 11 (the section on Pell's equation, which I could not confirm by number, and Section 10.4 Periodic Continued Fractions).
