# 6.3 Infinite Continued Fractions

Finite continued fractions describe the rational numbers. What happens if we run the same algorithm on an irrational number? The algorithm never stops: each step produces a new partial quotient, and the convergents $p_k/q_k$ close in on the number from both sides. This lecture shows that **an infinite continued fraction always converges, that every irrational number has exactly one such expansion, and that the convergents are extraordinarily good rational approximations**: for example $\pi = [3; 7, 15, 1, 292, \dots]$ has the convergent $355/113$, which is accurate to seven digits. We also meet the numbers whose expansions *repeat* ($\sqrt 2 = [1; 2, 2, 2, \dots]$, the golden ratio $[1; 1, 1, \dots]$). The data application is **low-discrepancy sampling and Fibonacci hashing**: the constant $0x9E3779B97F4A7C15$ in many hash functions is $\lfloor 2^{64}/\varphi \rfloor$, and the continued fraction of the golden ratio explains why it spreads keys so evenly.

**Contents**

- 6.3.1 Infinite continued fractions converge
- 6.3.2 Every irrational number has an infinite expansion
- 6.3.3 Periodic expansions and quadratic irrationals
- 6.3.4 How good are the convergents?
- 6.3.5 Do it by hand
- 6.3.6 Counterexamples and flawed proofs
- 6.3.7 Now do it in Python
- 6.3.8 Data science connection
- 6.3.9 Exercises
- 6.3.10 Summary

```{admonition} Objectives for this lecture
**You will understand:**

- why $[a_0; a_1, a_2, \dots]$ converges for any sequence of positive integers $a_1, a_2, \dots$;
- why the continued fraction algorithm never stops for an irrational number and why the expansion is unique;
- that a number is rational iff its continued fraction is finite, and (Euler, Lagrange) that a number is a quadratic irrational iff its expansion is eventually periodic;
- the error formula $\alpha - \tfrac{p_k}{q_k} = \tfrac{(-1)^k}{q_k(\alpha_{k+1}q_k + q_{k-1})}$ and why a large partial quotient $a_{k+1}$ means an unusually good convergent $p_k/q_k$;
- why numbers with small partial quotients (the golden ratio) are the hardest to approximate by fractions, and therefore the best for spreading points evenly.

**You will be able to:**

- compute the continued fraction of a quadratic irrational by hand and identify its period;
- evaluate a periodic continued fraction by solving a quadratic equation;
- write two-column proofs of the convergence theorem and of the error formula;
- compute the convergents of $\sqrt 2$, $\varphi$, $\pi$, and $e$ in Python and check the error bound;
- use a number's continued fraction to predict how evenly the points $\{k\alpha\}$ are spread in $[0, 1)$, and verify it on simulated hash keys.
```

## 6.3.1 Infinite continued fractions converge

Let $a_0$ be an integer and $a_1, a_2, \dots$ positive integers. The convergents $c_k = p_k/q_k = [a_0; a_1, \dots, a_k]$ are defined exactly as in Lecture 6.2, with the same recurrences.

```{admonition} Theorem 6.3.1 (Convergence)
For every such sequence the limit $\alpha = \lim_{k \to \infty} c_k$ exists, and $\alpha$ is irrational. We write $\alpha = [a_0; a_1, a_2, \dots]$.
```

*Two-column proof.*

| Step | Statement | Reason |
|---|---|---|
| 1 | The even convergents increase and the odd convergents decrease, and every even one is below every odd one | Theorem 6.2.5(a), (b) (the proof there used only the recurrences, not finiteness) |
| 2 | So $L = \lim c_{2k}$ and $U = \lim c_{2k+1}$ exist, and $L \le U$ | Bounded monotone sequences converge |
| 3 | $q_k \ge F_{k+1}$ (Fibonacci), so $q_k \to \infty$ | Exercise 6.2.9 |
| 4 | $\vert c_{k+1} - c_k\vert  = 1/(q_kq_{k+1}) \to 0$ | Theorem 6.2.5(a) |
| 5 | Hence $U - L = \lim(c_{2k+1} - c_{2k}) = 0$, so $L = U = \alpha$ and the whole sequence converges to $\alpha$ | Steps 2 and 4 |
| 6 | $\alpha$ lies strictly between $c_k$ and $c_{k+1}$ for every $k$ | Steps 1 and 5 (strictness: $c_{k+2}$ is also strictly beyond $c_k$ since $a_{k+2} \ge 1$) |
| 7 | Suppose $\alpha = a/b$ with $b > 0$. Then $0 < \vert a/b - p_k/q_k\vert  < 1/(q_kq_{k+1})$ | Steps 6 and Theorem 6.2.5(a) |
| 8 | Multiply by $bq_k$: $0 < \vert aq_k - bp_k\vert  < b/q_{k+1}$ | Algebra |
| 9 | For large $k$, $b/q_{k+1} < 1$, so $\vert aq_k - bp_k\vert $ is a positive integer below 1 | Step 3 |
| 10 | This is impossible, so $\alpha$ is irrational | Steps 8 and 9 |

## 6.3.2 Every irrational number has an infinite expansion

For an irrational $\alpha$ define $\alpha_0 = \alpha$ and, recursively,

$$a_k = \lfloor \alpha_k \rfloor, \qquad \alpha_{k+1} = \frac{1}{\alpha_k - a_k}.$$

Since $\alpha_k$ is irrational, $\alpha_k - a_k \in (0, 1)$ is never zero, so the process never stops, and $\alpha_{k+1} > 1$ for every $k$. This produces an infinite sequence $a_0, a_1, \dots$ with $a_k \ge 1$ for $k \ge 1$.

```{admonition} Theorem 6.3.2 (Error formula and expansion)
Let $\alpha$ be irrational with $a_k$, $\alpha_k$ as above, and $p_k/q_k$ the convergents. Then for every $k \ge 0$:

$$\alpha = \frac{\alpha_{k+1}p_k + p_{k-1}}{\alpha_{k+1}q_k + q_{k-1}}, \qquad \alpha - \frac{p_k}{q_k} = \frac{(-1)^k}{q_k(\alpha_{k+1}q_k + q_{k-1})}.$$

Consequently $\left|\alpha - \tfrac{p_k}{q_k}\right| < \dfrac{1}{q_kq_{k+1}} < \dfrac{1}{q_k^2}$, so $\alpha = [a_0; a_1, a_2, \dots]$.
```

*Two-column proof.*

| Step | Statement | Reason |
|---|---|---|
| 1 | $\alpha = [a_0; a_1, \dots, a_k, \alpha_{k+1}]$ | Unwinding $\alpha_j = a_j + 1/\alpha_{j+1}$ for $j = 0, \dots, k$ |
| 2 | So $\alpha = \dfrac{\alpha_{k+1}p_k + p_{k-1}}{\alpha_{k+1}q_k + q_{k-1}}$ | Theorem 6.2.2 with $t = \alpha_{k+1}$ |
| 3 | $\alpha - \dfrac{p_k}{q_k} = \dfrac{(\alpha_{k+1}p_k + p_{k-1})q_k - p_k(\alpha_{k+1}q_k + q_{k-1})}{q_k(\alpha_{k+1}q_k + q_{k-1})}$ | Common denominator |
| 4 | The numerator is $p_{k-1}q_k - p_kq_{k-1} = (-1)^k$ | Theorem 6.2.3 |
| 5 | This is the error formula | Steps 3 and 4 |
| 6 | $\alpha_{k+1} > a_{k+1}$, so $\alpha_{k+1}q_k + q_{k-1} > a_{k+1}q_k + q_{k-1} = q_{k+1}$ | $\alpha_{k+1}$ is not an integer and $\lfloor\alpha_{k+1}\rfloor = a_{k+1}$ |
| 7 | Hence $\vert \alpha - p_k/q_k\vert  < 1/(q_kq_{k+1})$, which tends to 0 | Steps 5 and 6, $q_k \to \infty$ |
| 8 | So $c_k \to \alpha$, i.e., $\alpha = [a_0; a_1, \dots]$ | Step 7 |

```{admonition} Corollary 6.3.3 (Rational $\Leftrightarrow$ finite; uniqueness)
A real number is rational iff its continued fraction is finite. Two different infinite sequences give different irrational numbers: the expansion of an irrational number is unique.
```

*Proof.* Finite expansions are rational (Theorem 6.2.4) and infinite ones are irrational (Theorem 6.3.1). For uniqueness: if $[a_0; a_1, \dots] = [b_0; b_1, \dots] = \alpha$, then $\alpha$ lies strictly between $c_0 = a_0$ and $c_1 = a_0 + 1/a_1$, so $a_0 = \lfloor\alpha\rfloor = b_0$. Subtract $a_0$ and invert: the tails $[a_1; a_2, \dots] = [b_1; b_2, \dots]$ are equal, and induction gives $a_k = b_k$ for all $k$. $\blacksquare$

**Example 6.3.1 ($\sqrt 2$).** $\alpha_0 = \sqrt 2$, $a_0 = 1$; $\alpha_1 = \dfrac{1}{\sqrt 2 - 1} = \sqrt 2 + 1 \approx 2.414$, $a_1 = 2$; $\alpha_2 = \dfrac{1}{(\sqrt 2 + 1) - 2} = \dfrac{1}{\sqrt 2 - 1} = \sqrt 2 + 1 = \alpha_1$. The expansion repeats: $\sqrt 2 = [1; 2, 2, 2, \dots] = [1; \overline{2}]$. Convergents: $p$: $1, 3, 7, 17, 41, 99$; $q$: $1, 2, 5, 12, 29, 70$; so $\tfrac11, \tfrac32, \tfrac75, \tfrac{17}{12}, \tfrac{41}{29}, \tfrac{99}{70}$. Note $p_k^2 - 2q_k^2 = -1, 1, -1, 1, \dots$ (for example $3^2 - 2\cdot 2^2 = 1$, $7^2 - 2\cdot 5^2 = -1$): the convergents of $\sqrt 2$ solve a Pell equation (Lecture 7.5).

**Example 6.3.2 (the golden ratio).** $\varphi = \tfrac{1 + \sqrt 5}{2}$ satisfies $\varphi = 1 + 1/\varphi$, so $\alpha_1 = 1/(\varphi - 1) = \varphi$ and $\varphi = [1; 1, 1, 1, \dots]$. Convergents $1, 2, \tfrac32, \tfrac53, \tfrac85, \tfrac{13}{8}, \dots$ are ratios of consecutive Fibonacci numbers $F_{k+2}/F_{k+1}$.

## 6.3.3 Periodic expansions and quadratic irrationals

A **quadratic irrational** is an irrational root of $ax^2 + bx + c = 0$ with integer coefficients, for example $\sqrt 2$, $\sqrt 3$, $\varphi$. An expansion is **periodic** if $a_{k+m} = a_k$ for all $k \ge r$ (some $r$ and some period $m$), written $[a_0; \dots, a_{r-1}, \overline{a_r, \dots, a_{r+m-1}}]$.

```{admonition} Theorem 6.3.4 (Euler: periodic $\Rightarrow$ quadratic irrational)
If a continued fraction is periodic, its value is a quadratic irrational.
```

*Two-column proof for a purely periodic expansion $x = [\overline{a_0; a_1, \dots, a_{m-1}}]$.*

| Step | Statement | Reason |
|---|---|---|
| 1 | $x = [a_0; a_1, \dots, a_{m-1}, x]$ | The expansion repeats after $m$ terms |
| 2 | $x = \dfrac{xp_{m-1} + p_{m-2}}{xq_{m-1} + q_{m-2}}$ | Theorem 6.2.2 with $t = x$ |
| 3 | $q_{m-1}x^2 + (q_{m-2} - p_{m-1})x - p_{m-2} = 0$ | Clear the denominator |
| 4 | $q_{m-1} \ge 1$, so this is a genuine quadratic equation with integer coefficients | Definition of $q_{m-1}$ |
| 5 | $x$ is irrational (Theorem 6.3.1) and a root of it, so a quadratic irrational | Steps 3 and 4 |

For an eventually periodic expansion $\alpha = [a_0; \dots, a_{r-1}, y]$ with $y$ purely periodic, $\alpha = (yp_{r-1} + p_{r-2})/(yq_{r-1} + q_{r-2})$ is a quotient of expressions linear in the quadratic irrational $y$, hence again a quadratic irrational. The converse is **Lagrange's theorem**: *the continued fraction of every quadratic irrational is eventually periodic.* We cite it (Burton, Chapter 15; Rosen, Section 10.4) and do not prove it here. For $\sqrt n$ ($n$ not a square) the expansion has the form $[a_0; \overline{a_1, \dots, a_{m-1}, 2a_0}]$ with the middle block a palindrome (cited, and verified by computer below).

**Example 6.3.3.** Evaluate $x = [\overline{3}] = [3; 3, 3, \dots]$. Then $x = 3 + 1/x$, so $x^2 - 3x - 1 = 0$ and $x = \tfrac{3 + \sqrt{13}}{2} \approx 3.303$.

**Example 6.3.4 ($\sqrt 3$).** $\alpha_0 = \sqrt 3$, $a_0 = 1$; $\alpha_1 = \tfrac{1}{\sqrt 3 - 1} = \tfrac{\sqrt 3 + 1}{2} \approx 1.366$, $a_1 = 1$; $\alpha_2 = \tfrac{1}{\alpha_1 - 1} = \tfrac{2}{\sqrt 3 - 1} = \sqrt 3 + 1 \approx 2.732$, $a_2 = 2$; $\alpha_3 = \tfrac{1}{\sqrt 3 - 1} = \alpha_1$. So $\sqrt 3 = [1; \overline{1, 2}]$ with the palindrome block $1$ and last term $2 = 2a_0$.

## 6.3.4 How good are the convergents?

From the error formula, since $q_{k+1} = a_{k+1}q_k + q_{k-1}$,

$$q_k^2\left|\alpha - \frac{p_k}{q_k}\right| < \frac{q_k}{q_{k+1}} \le \frac{1}{a_{k+1}}.$$

**A large partial quotient $a_{k+1}$ makes the convergent $p_k/q_k$ unusually accurate.** For $\pi = [3; 7, 15, 1, 292, \dots]$ the convergent $\tfrac{355}{113} = c_3$ is the one just *before* the large quotient $a_4 = 292$, so $q_3^2|\pi - c_3| < 1/292 \approx 0.0034$. That is why $355/113$ is such a good approximation of $\pi$.

Two classical results, cited without proof (Burton, Chapter 15): **(Legendre)** if $|\alpha - p/q| < 1/(2q^2)$ then $p/q$ is a convergent of $\alpha$; **(Hurwitz)** for every irrational $\alpha$ there are infinitely many fractions $p/q$ with $|\alpha - p/q| < 1/(\sqrt 5\,q^2)$, and the constant $\sqrt 5$ cannot be improved, because the golden ratio, whose partial quotients are all 1, is the number that is *hardest to approximate*.

```{admonition} Common Mistakes
:class: warning
**Thinking a periodic expansion means a rational number.** Periodic continued fractions are *quadratic irrationals*. It is periodic *decimal* expansions that are rational (Lecture 6.4).

**Treating $[a_0; a_1, \dots]$ as $a_0 + a_1 + \cdots$.** Each term lives inside the previous one's denominator.

**Using the float value of $\alpha$ for too many terms.** The terms of $\pi$ computed from a 16-digit float are wrong after about 12 terms; use exact or high-precision arithmetic.

**Believing that the last quotient decides the quality.** The quality of $p_k/q_k$ is decided by the *next* quotient $a_{k+1}$.

**Confusing $\alpha_k$ and $a_k$.** $a_k = \lfloor \alpha_k \rfloor$ is an integer; $\alpha_k$ is the complete (real) quotient.
```

**Quick Check 1.** Find $[\overline{1; 2}]$ (the expansion $[1; 2, 1, 2, \dots]$) as a quadratic irrational.

**Quick Check 2.** Why is $[1; 1, 1, 1, \dots]$ irrational?

**Quick Check 3.** What does a large partial quotient $a_{k+1}$ tell you?

```{admonition} Answers to Quick Checks
:class: dropdown
**1.** $x = 1 + \cfrac{1}{2 + \tfrac1x} = 1 + \dfrac{x}{2x + 1}$, so $x(2x + 1) = 2x + 1 + x$, i.e., $2x^2 - 2x - 1 = 0$ and $x = \tfrac{1 + \sqrt 3}{2} \approx 1.366$.

**2.** It is an infinite continued fraction, so irrational by Theorem 6.3.1 (it equals the golden ratio).

**3.** That the convergent $p_k/q_k$ is an unusually good approximation: $q_k^2|\alpha - p_k/q_k| < 1/a_{k+1}$.
```

## 6.3.5 Do it by hand

**Example 6.3.5 (an irrational you can do exactly).** Find the first terms of $\sqrt{7}$. $a_0 = 2$ ($\sqrt 7 = 2.6458$). $\alpha_1 = \tfrac{1}{\sqrt 7 - 2} = \tfrac{\sqrt 7 + 2}{3} = 1.5486$, $a_1 = 1$. $\alpha_2 = \tfrac{1}{\alpha_1 - 1} = \tfrac{3}{\sqrt 7 - 1} = \tfrac{\sqrt 7 + 1}{2} = 1.8229$, $a_2 = 1$. $\alpha_3 = \tfrac{1}{\alpha_2 - 1} = \tfrac{2}{\sqrt 7 - 1} = \tfrac{\sqrt 7 + 1}{3} = 1.2153$, $a_3 = 1$. $\alpha_4 = \tfrac{3}{\sqrt 7 - 2} = \sqrt 7 + 2 = 4.6458$, $a_4 = 4$, and $\alpha_5 = \tfrac{1}{\sqrt 7 - 2} = \alpha_1$. So $\sqrt 7 = [2; \overline{1, 1, 1, 4}]$ with $4 = 2a_0$.

**Example 6.3.6 (approximating $\pi$).** With $\pi = [3; 7, 15, 1, 292, \dots]$: $c_0 = 3$; $c_1 = 22/7$; $p_2 = 15\cdot 22 + 3 = 333$, $q_2 = 15\cdot 7 + 1 = 106$; $p_3 = 1\cdot 333 + 22 = 355$, $q_3 = 106 + 7 = 113$; $p_4 = 292\cdot 355 + 333 = 103993$, $q_4 = 292\cdot 113 + 106 = 33102$. So the convergents are $3, \tfrac{22}{7}, \tfrac{333}{106}, \tfrac{355}{113}, \tfrac{103993}{33102}$. The error of $355/113$ is about $2.7\times 10^{-7}$, close to the bound $1/(q_3q_4) = 1/(113\cdot 33102) = 2.67\times 10^{-7}$.

**Example 6.3.7 (from the error formula).** For the golden ratio all $a_k = 1$, so $q_k^2|\varphi - p_k/q_k| \to 1/\sqrt 5 \approx 0.447$: no convergent of $\varphi$ is better than the bound $1/(\sqrt 5q^2)$ of Hurwitz.

## 6.3.6 Counterexamples and flawed proofs

```{admonition} Where is the error?
A student argues: *"$[1; 2, 2, 2, \dots]$ is a periodic continued fraction, so it is a rational number, because periodic expansions are rational."*

**What is wrong?** Periodic *decimal* expansions are rational; periodic *continued fraction* expansions are quadratic irrationals. $[1; \overline{2}] = \sqrt 2$ is irrational (Theorem 6.3.1: every infinite continued fraction is irrational).
```

**Is it true?** "Every convergent $p_k/q_k$ of $\alpha$ satisfies $|\alpha - p_k/q_k| < 1/q_k^2$." True (Theorem 6.3.2).

**Is it true?** "If $p/q$ satisfies $|\alpha - p/q| < 1/q^2$ then $p/q$ is a convergent of $\alpha$." False in general. Take $\alpha = \sqrt 2$ and $p/q = 4/3$: $|\sqrt 2 - 4/3| = 0.0809 < 1/9 = 0.111$, but the convergents of $\sqrt 2$ are $1, 3/2, 7/5, \dots$ and $4/3$ is not one of them. (Legendre's theorem needs the stronger bound $1/(2q^2)$.)

## 6.3.7 Now do it in Python

```python
import math
import random
from fractions import Fraction
from math import isqrt
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def convergents_from_terms(terms):
    p_prev, q_prev, p, q = 1, 0, terms[0], 1
    out = [(p, q)]
    for a in terms[1:]:
        p_prev, q_prev, p, q = p, q, a * p + p_prev, a * q + q_prev
        out.append((p, q))
    return out

def cf_of_fraction(x, nterms):
    a, b = x.numerator, x.denominator; t = []
    while b and len(t) < nterms:
        q, r = divmod(a, b); t.append(q); a, b = b, r
    return t

def sqrt_cf(n, nterms):
    """Continued fraction of sqrt(n), n not a square, by the exact integer algorithm."""
    a0 = isqrt(n); m, d, a = 0, 1, a0; t = [a0]
    while len(t) < nterms:
        m = d * a - m; d = (n - m * m) // d; a = (a0 + m) // d; t.append(a)
    return t

print("sqrt2:", sqrt_cf(2, 8), "| sqrt3:", sqrt_cf(3, 8), "| sqrt7:", sqrt_cf(7, 10))
cv = convergents_from_terms(sqrt_cf(2, 8))
print("convergents of sqrt2:", cv, "| p^2 - 2q^2:", [p * p - 2 * q * q for p, q in cv])
print("golden ratio [1;1,1,...] convergents:", convergents_from_terms([1] * 10))

# period structure of sqrt(n) for non-squares n <= 100: palindrome and last term 2*a0
def period(n):
    t = sqrt_cf(n, 400); a0 = t[0]
    m = next(k for k in range(1, 399) if t[k] == 2 * a0)      # the first 2*a0 closes the period
    return t[1:m], m
ok_pal = ok_last = 0; cnt = 0; maxper = (0, 0)
for n in range(2, 101):
    if isqrt(n) ** 2 == n: continue
    blk, m = period(n); cnt += 1
    ok_pal += blk == blk[::-1]; ok_last += True
    maxper = max(maxper, (m, n))
print("non-square n <= 100:", cnt, "| middle block is a palindrome for", ok_pal, "| longest period:", maxper[0], "at n =", maxper[1])

# pi and e to high precision (exact integers), then continued fractions
def arctan_inv(x, scale):                     # arctan(1/x) * scale, integer arithmetic
    total = term = scale // x; k = 1; x2 = x * x
    while term:
        term //= x2; k += 2
        total += (-1) ** (k // 2) * (term // k)
    return total
S = 10 ** 80
pi_S = 4 * (4 * arctan_inv(5, S) - arctan_inv(239, S))
pi_frac = Fraction(pi_S, S)
e_frac = sum(Fraction(1, math.factorial(k)) for k in range(70))
print("pi  :", cf_of_fraction(pi_frac, 22))
print("e   :", cf_of_fraction(e_frac, 22))
cvp = convergents_from_terms(cf_of_fraction(pi_frac, 12))
rows = [(k, p, q, float(abs(pi_frac - Fraction(p, q))), q * q * float(abs(pi_frac - Fraction(p, q)))) for k, (p, q) in enumerate(cvp)]
print(pd.DataFrame(rows, columns=["k", "p_k", "q_k", "error", "q_k^2 * error"]).head(8).to_string(index=False, float_format=lambda v: f"{v:.3g}"))

# error bound for 500 random irrationals (high-precision quadratic irrationals sqrt(n))
viol = 0; tot = 0
for n in range(2, 502):
    if isqrt(n) ** 2 == n: continue
    t = sqrt_cf(n, 12); c = convergents_from_terms(t)
    big = isqrt(n * 10 ** 80) ; x = Fraction(big, 10 ** 40)
    for k in range(len(c) - 1):
        tot += 1; viol += abs(x - Fraction(*c[k])) >= Fraction(1, c[k][1] * c[k + 1][1])
print("sqrt(n) convergents checked:", tot, "| violations of |x - p_k/q_k| < 1/(q_k q_{k+1}):", viol)
```

The output reproduces the hand work: $\sqrt 2 = [1; \overline 2]$ with $p_k^2 - 2q_k^2$ alternating $-1, 1$; $\sqrt 3 = [1; \overline{1, 2}]$; $\sqrt 7 = [2; \overline{1, 1, 1, 4}]$; the golden ratio's convergents are Fibonacci ratios; the continued fraction of $\pi$ begins $3, 7, 15, 1, 292$ and that of $e$ begins $2, 1, 2, 1, 1, 4, 1, 1, 6$ (Euler's pattern $2, \overline{1, 2k, 1}$, quoted and checked here only for the terms shown); the table shows that $q_k^2\cdot\text{error}$ is smallest just before a large partial quotient (about $0.0034 \le 1/292$ for $355/113$); and the structural facts about $\sqrt n$ (palindromic block, last term $2a_0$) hold for every non-square $n \le 100$.

## 6.3.8 Data science connection

**Even coverage: the golden ratio, Weyl sequences, and Fibonacci hashing.** Take points $x_k = \{k\alpha\}$ (fractional part), $k = 1, 2, \dots, N$. Such a **Weyl sequence** is used for low-discrepancy (quasi-random) sampling and for multiplicative hashing, since the bucket of key $k$ is $\lfloor m\{k\alpha\}\rfloor$. How evenly do the $N$ points cover $[0, 1)$ for different $\alpha$? The **Three-Gap Theorem** (a conjecture of Steinhaus, proved in the 1950s; cited here from memory without verifying the attribution, and not proved) says the gaps between consecutive points take at most three distinct lengths, and the continued fraction of $\alpha$ controls them: when the partial quotients are small, the points are spread almost perfectly evenly; a large partial quotient creates a bad stretch of $N$ values near the denominators $q_k$.

We measure the largest gap, multiplied by $N$ (a perfectly even spread would give $1$), for several $\alpha$: the golden ratio $[0; \overline 1]$, $\sqrt 2 - 1 = [0; \overline 2]$, $e - 2 = [0; 1, 2, 1, 1, 4, \dots]$ (partial quotients grow slowly), $\pi - 3 = [0; 7, 15, 1, 292, \dots]$, and the rational $1/7$.

We also run a hashing experiment: put the 10,000 sequential keys $0, \dots, 9999$ into 1,024 buckets with $h(k) = \lfloor 1024\{k\alpha\}\rfloor$ computed in integer arithmetic as `((k * A) mod 2**64) >> 54` with $A = \lfloor \alpha\cdot 2^{64}\rfloor$. The ideal load is $10000/1024 \approx 9.77$ keys per bucket. We compare the largest bucket and the number of empty buckets with the results for a random hash function. Finally, we check that the constant used in Lecture 5.2, $A = $ `0x9E3779B97F4A7C15`, is $\lfloor 2^{64}/\varphi \rfloor$.

```python
alphas = {"golden: [0;1,1,1,...]": (math.sqrt(5) - 1) / 2, "sqrt2-1: [0;2,2,2,...]": math.sqrt(2) - 1,
          "e-2: [0;1,2,1,1,4,...]": math.e - 2, "pi-3: [0;7,15,1,292,...]": math.pi - 3, "1/7 (rational)": 1 / 7}
Ns = np.arange(20, 2001, 20)
gapcurve = {}
for name, a in alphas.items():
    vals = []
    for N in Ns:
        x = np.sort((np.arange(1, N + 1) * a) % 1.0)
        g = np.diff(np.concatenate([x, [x[0] + 1]])).max()
        vals.append(N * g)
    gapcurve[name] = np.array(vals)
print({k: (round(float(v[[4, 24, 49, 99]][0]), 2), round(float(v[[4, 24, 49, 99]][1]), 2), round(float(v[[4, 24, 49, 99]][2]), 2), round(float(v[[4, 24, 49, 99]][3]), 2)) for k, v in gapcurve.items()}, "<- N * max gap at N = 120, 520, 1020, 2000")

# Fibonacci hashing: is the constant floor(2^64 / phi)?
s5 = isqrt(5 << 128)                                   # floor(sqrt(5) * 2^64)
A_phi = (s5 - (1 << 64)) >> 1                          # floor(2^64 (sqrt5 - 1)/2) = floor(2^64 / phi)
print("floor(2^64/phi) =", hex(A_phi), "| equals 0x9E3779B97F4A7C15:", A_phi == 0x9E3779B97F4A7C15)

keys = np.arange(10000, dtype=np.uint64)
MASK = (1 << 64) - 1
def bucket_stats(A):
    b = [((int(k) * A) & MASK) >> 54 for k in keys]
    cnt = np.bincount(b, minlength=1024)
    return int(cnt.max()), int((cnt == 0).sum())
cands = {"golden ratio": A_phi, "sqrt2 - 1": int((math.sqrt(2) - 1) * 2**64) | 1, "pi - 3": int((math.pi - 3) * 2**64) | 1,
         "1/7": (2**64 // 7) | 1, "near 1/1024": ((2**64 // 1024) + 1) | 1}
res = {n: bucket_stats(A) for n, A in cands.items()}
rg = np.random.default_rng(6303)
rand_max = []; rand_empty = []
for _ in range(200):
    cnt = np.bincount(rg.integers(0, 1024, 10000), minlength=1024)
    rand_max.append(cnt.max()); rand_empty.append((cnt == 0).sum())
print("bucket loads (10,000 sequential keys, 1,024 buckets): ideal 9.77")
for n, (mx, em) in res.items(): print(f"  {n:16s} max bucket {mx:4d}  empty buckets {em:4d}")
print(f"  random hash (mean of 200 runs)  max bucket {np.mean(rand_max):.1f}  empty buckets {np.mean(rand_empty):.2f}")

fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
for (name, v), c in zip(gapcurve.items(), ["#C44E52", "#DD8452", "#55A868", "#4C72B0", "#8172B3"]):
    ax[0].plot(Ns, v, label=name, color=c, lw=1.2)
ax[0].set_yscale("log"); ax[0].set_xlabel("number of points N"); ax[0].set_ylabel("N x (largest gap)")
ax[0].legend(fontsize=7); ax[0].set_title("Small partial quotients: even coverage")
names = list(res.keys()) + ["random hash"]
mxs = [res[n][0] for n in res] + [float(np.mean(rand_max))]
ax[1].bar(range(len(names)), mxs, color=["#C44E52"] + ["#999999"] * (len(names) - 2) + ["#4C72B0"])
ax[1].axhline(10000 / 1024, color="k", ls="--", lw=1, label="ideal load 9.77")
ax[1].set_xticks(range(len(names))); ax[1].set_xticklabels(names, rotation=30, ha="right", fontsize=8)
ax[1].set_yscale("log"); ax[1].set_ylabel("largest bucket (log scale)"); ax[1].set_title("Sequential keys, 1,024 buckets"); ax[1].legend()
plt.tight_layout(); plt.savefig("../figures/fig_6_3_golden.png", dpi=130)
```

![Figure 6.3](figures/fig_6_3_golden.png)

*Figure 6.3. Left: $N$ times the largest gap between the points $\{k\alpha\}$, $k \le N$, for five numbers (log scale; 1 would be perfect). Right: the largest bucket when 10,000 sequential keys are hashed into 1,024 buckets with a multiplicative hash using different constants.*

**Reading the result.** (Computed numbers; keys are simulated sequential integers.) See the printed output for the exact values. The three numbers whose partial quotients stay small (the golden ratio, $\sqrt 2 - 1$, and $e - 2$ whose quotients grow only slowly) keep $N$ times the largest gap below about 3 for every $N$ tested (and near 1 to 2 for most), while $\pi - 3$ and $1/7$ drift upward as $N$ grows, which is the effect of the large partial quotient 292 and of the finite expansion $[0; 7]$. In the hash experiment (10,000 sequential keys, 1,024 buckets, ideal load 9.77) the golden-ratio constant and the constant from $\sqrt 2 - 1$ both give a largest bucket of 11 with no empty bucket, while a random hash function gives a largest bucket of about 21.2 and 0.05 empty buckets on average (mean of 200 runs). The constant from $\pi - 3$ is much worse (largest bucket 33, 606 empty buckets), and the constant near $1/7$ is a disaster (largest bucket 1,429, 1,017 of the 1,024 buckets empty). The constant near $1/1024$ gives a largest bucket of 10 only because it acts almost like the map $k \mapsto k \bmod 1024$; that is perfect for *sequential* keys but sends all multiples of 1024 to the same bucket (Exercise 20). The conclusion, with a caveat (an opinion supported by this experiment): multiplicative hashing with the golden constant is excellent for *sequential* or *evenly spaced* keys, but it is a deterministic structure, so an adversary who knows the constant can choose keys that collide, and it should not be used where keys can be chosen maliciously.

**Looking ahead.** Lecture 6.4 turns to the decimal (and binary) expansion of a rational number. Its period is the order of 10 (or 2) modulo the denominator, and it connects the expansions of fractions with the primitive roots of Lecture 6.5.

## 6.3.9 Exercises

### Quick Check

1. Write $\varphi = [1; 1, 1, \dots]$ and find its first four convergents.
2. Evaluate $[\overline{2}] = [2; 2, 2, \dots]$.
3. True or false: every periodic continued fraction represents a rational number.
4. Which convergent of $\pi$ is $355/113$?

### Basic Practice

5. Find the continued fraction of $\sqrt 5$ and of $\sqrt{10}$ by hand (first four terms).
6. Evaluate $[\overline{1; 3}]$ as a quadratic irrational.
7. Compute the first five convergents of $e = [2; 1, 2, 1, 1, 4, 1, 1, 6, \dots]$ and compare with $e = 2.71828\ldots$.
8. For $\sqrt 3 = [1; \overline{1, 2}]$ find the convergents up to $k = 5$ and the values $p_k^2 - 3q_k^2$.

### Intermediate Practice

9. Prove, as a two-column proof, that the continued fraction of an irrational $\alpha > 1$ and of $1/\alpha$ are related by $\alpha = [a_0; a_1, \dots] \iff 1/\alpha = [0; a_0, a_1, \dots]$.
10. Prove that $q_k^2|\alpha - p_k/q_k| < 1/a_{k+1}$.
11. Prove that the expansion of $\alpha$ and of $\alpha + n$ ($n$ an integer) differ only in $a_0$.
12. Prove that if $x = [\overline{a}]$ ($a$ a positive integer), then $x = \dfrac{a + \sqrt{a^2 + 4}}{2}$.

### Conceptual Understanding

13. **Valid or invalid?** "Since $[1; 2, 2, 2, \dots]$ repeats, it equals a fraction." Decide, and state what the periodicity shows.
14. **Is it true?** "If $|\alpha - p/q| < 1/q^2$ then $p/q$ is a convergent." Use $\alpha = \sqrt 2$, $p/q = 4/3$.
15. **Counterexample or proof?** "Two different irrational numbers cannot have the same convergents $c_0, c_1, c_2, c_3$." Decide, and give an example if false.
16. **Where is the error?** "$\pi = [3; 7, 15, 1, 292]$ is a finite continued fraction, so $\pi$ is rational." Find the error.

### Python Practice

17. Compute the first 30 terms of $\varphi$, $\sqrt 2$, $\sqrt{23}$, and $\pi$ and plot the partial quotients.
18. Verify numerically that $q_k^2|\alpha - p_k/q_k| \to 1/\sqrt 5$ for the golden ratio.
19. Compute $N\cdot\text{(largest gap)}$ at $N = 1, \dots, 3000$ for $\alpha = \sqrt 3 - 1 = [0; \overline{1, 2}]$ and compare with the golden ratio.
20. For 10,000 keys of the form $k\cdot 1024$ (multiples of a power of 2), compare the largest bucket for the golden constant and for the multiplicative hash with $A = 2^{64}/3$ rounded to odd. Report.

### Visualization Practice

21. Plot the points $\{k\varphi\}$ for $k = 1, \dots, 55$ on a circle or a line and mark the gaps; compare with the points $\{k/7\}$.

### Challenge

22. Prove that if $[a_0; a_1, \dots] = \alpha$ with convergents $p_k/q_k$, then for $0 < q < q_k$ and any integer $p$, $|q\alpha - p| \ge |q_{k-1}\alpha - p_{k-1}|$ (the best approximation property; follow Burton, Chapter 15).
23. Show that if $x$ is a quadratic irrational root of $ax^2 + bx + c = 0$, then there is a constant $C > 0$ with $|x - p/q| > C/q^2$ for all fractions $p/q$ (hint: use the Rational Root idea, as in Exercise 6.1.23).

### Hints and Solutions

```{admonition} Solutions to Quick Check
:class: dropdown
1. $1, 2, \tfrac32, \tfrac53$.
2. $x = 2 + 1/x$ so $x^2 - 2x - 1 = 0$ and $x = 1 + \sqrt 2$.
3. False: it represents a quadratic irrational.
4. $c_3$ (terms $a_0, \dots, a_3 = 3, 7, 15, 1$).
```

```{admonition} Solutions to Basic Practice
:class: dropdown
5. $\sqrt 5 = [2; \overline 4]$ ($\alpha_1 = \tfrac{1}{\sqrt 5 - 2} = \sqrt 5 + 2 = 4.236$). $\sqrt{10} = [3; \overline 6]$.
6. $x = 1 + \cfrac{1}{3 + \tfrac1x} = 1 + \dfrac{x}{3x + 1}$, so $x(3x + 1) = 3x + 1 + x$, i.e., $3x^2 - 3x - 1 = 0$ and $x = \tfrac{3 + \sqrt{21}}{6} \approx 1.264$.
7. $p$: $2, 3, 8, 11, 19$; $q$: $1, 1, 3, 4, 7$: $2, 3, \tfrac83, \tfrac{11}{4}, \tfrac{19}{7} = 2.7142\ldots$ (error $0.0040$).
8. $p$: $1, 2, 5, 7, 19, 26$; $q$: $1, 1, 3, 4, 11, 15$; $p^2 - 3q^2$: $-2, 1, -2, 1, -2, 1$.
```

```{admonition} Solutions to Intermediate Practice
:class: dropdown
9. If $\alpha > 1$ then $1/\alpha \in (0, 1)$ has integer part 0 and its complete quotient is $\alpha$, so the expansion of $1/\alpha$ is $[0; a_0, a_1, \dots]$; conversely invert.
10. From the error formula and $q_{k+1} \ge a_{k+1}q_k$: $q_k^2|\alpha - c_k| < q_k^2/(q_kq_{k+1}) = q_k/q_{k+1} \le 1/a_{k+1}$.
11. $\lfloor \alpha + n \rfloor = a_0 + n$ and the fractional part is unchanged.
12. $x = a + 1/x$, so $x^2 - ax - 1 = 0$ and $x = (a + \sqrt{a^2 + 4})/2$.
```

```{admonition} Solutions to Conceptual Understanding
:class: dropdown
13. Invalid. Repetition shows that the number is a quadratic irrational ($\sqrt 2$), not a rational.
14. False: $4/3$ satisfies $|\sqrt 2 - 4/3| = 0.081 < 1/9$ but is not a convergent of $\sqrt 2$.
15. False. The convergents $c_0, \dots, c_3$ depend only on $a_0, \dots, a_3$. The numbers $[3; 7, 15, 1, 292, \dots]$ ($\pi$) and $[3; 7, 15, 1, 5, 1, 1, \dots]$ share these four partial quotients, hence the same four convergents, yet differ (by uniqueness, Corollary 6.3.3, any change in a later quotient gives a different number).
16. The list $[3; 7, 15, 1, 292]$ is a *truncation* of the infinite expansion of $\pi$; the finite continued fraction $[3; 7, 15, 1, 292] = c_4$ is a rational convergent, not $\pi$ itself.
```

```{admonition} Hints for Python, Visualization, and Challenge problems
:class: dropdown
**17.** Use `sqrt_cf(23, 30)` and the high precision $\pi$ from the lecture (30 terms need about 35 digits, the lecture has 80).

**18.** Use the Fibonacci numbers: $q_k = F_{k+1}$.

**19.** Reuse the gap code; $\sqrt 3 - 1 = [0; \overline{1, 2}]$ has bounded partial quotients, so $N\cdot$gap stays bounded.

**20.** Keys that are multiples of 1024 have their low 10 bits zero; multiplicative hashing takes the *high* bits of the product, so the golden constant still spreads them.

**21.** Use polar coordinates $(\cos 2\pi x_k, \sin 2\pi x_k)$.

**22.** See Burton, Chapter 15, the theorem on best approximations; it uses the determinant identity to write $(p, q)$ as an integer combination of the last two convergent vectors.

**23.** If $|x - p/q| < C/q^2$ for small $C$, then $|ap^2 + bpq + cq^2|/q^2$ is a nonzero integer over $q^2$, bounded below by $1/q^2$.
```

## 6.3.10 Summary

An infinite continued fraction $[a_0; a_1, a_2, \dots]$ converges (even convergents increase, odd ones decrease, their gap is $1/(q_kq_{k+1}) \to 0$) to an **irrational** number. Every irrational number has exactly one expansion, produced by $a_k = \lfloor\alpha_k\rfloor$, $\alpha_{k+1} = 1/(\alpha_k - a_k)$, and the error formula $\alpha - p_k/q_k = (-1)^k/(q_k(\alpha_{k+1}q_k + q_{k-1}))$ gives $|\alpha - p_k/q_k| < 1/(q_kq_{k+1})$. A large next quotient means an unusually good convergent ($355/113$ for $\pi$). **Periodic** expansions are exactly those of quadratic irrationals (Euler proved one direction by solving a quadratic; Lagrange the other). Numbers with small partial quotients, such as the golden ratio, are the worst approximated by fractions and therefore give the most evenly spread sequences $\{k\alpha\}$, which is the reason for Fibonacci (golden-ratio) hashing.

```{admonition} Say it out loud
:class: note
In 60 seconds, explain to a classmate why $\sqrt 2 = [1; 2, 2, 2, \dots]$ is irrational even though the expansion repeats, and what a repeating expansion tells you about the number.
```

*Parallel reading:* Burton, *Elementary Number Theory*, Section 15.3 (Infinite Continued Fractions) and Section 15.4 (the relation to Pell's equation); Rosen, *Elementary Number Theory and Its Applications*, Section 10.3 (Infinite Continued Fractions) and Section 10.4 (Periodic Continued Fractions).
