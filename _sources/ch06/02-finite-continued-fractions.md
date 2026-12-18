# 6.2 Finite Continued Fractions

Divide 62 by 23: the quotient is 2 and the remainder is 16. Divide 23 by 16, then 16 by 7, and so on. You have run the Euclidean algorithm, and the list of quotients $2, 1, 2, 3, 2$ is not just bookkeeping. Written as a nested fraction

$$\frac{62}{23} = 2 + \cfrac{1}{1 + \cfrac{1}{2 + \cfrac{1}{3 + \cfrac{1}{2}}}}$$

it is the **continued fraction** of $62/23$. Truncating this expression early gives a sequence of simple fractions, the **convergents** $2, 3, 8/3, 27/10, 62/23$, each of which is the best possible approximation of $62/23$ for its denominator size. This lecture develops the theory for rational numbers, where everything terminates; Lecture 6.3 lets the expansion run forever. In the data application we use convergents to **recover the exact counts $k/n$ from a rounded proportion**, a problem that arises whenever a report publishes percentages but not the underlying counts.

**Contents**

- 6.2.1 Continued fractions and the Euclidean algorithm
- 6.2.2 Convergents and the recurrence
- 6.2.3 The determinant identity
- 6.2.4 Rational numbers and finite continued fractions
- 6.2.5 Convergents approximate
- 6.2.6 Do it by hand
- 6.2.7 Counterexamples and flawed proofs
- 6.2.8 Now do it in Python
- 6.2.9 Data science connection
- 6.2.10 Exercises
- 6.2.11 Summary

```{admonition} Objectives for this lecture
**You will understand:**

- that the quotients of the Euclidean algorithm are the partial quotients of a continued fraction;
- how the convergents $p_k/q_k$ are built by a two-term recurrence;
- why $p_kq_{k-1} - p_{k-1}q_k = (-1)^{k-1}$, and what it implies: convergents are in lowest terms, and they give a solution of a linear Diophantine equation;
- that every rational number has exactly two finite continued fractions;
- why consecutive convergents lie on alternate sides of the number and why $\left|x - \tfrac{p_k}{q_k}\right| < \tfrac{1}{q_kq_{k+1}}$.

**You will be able to:**

- compute the continued fraction and all convergents of a rational number by hand and in Python;
- write two-column proofs of the convergent formula and of the determinant identity by induction;
- use the convergents to find the Bézout coefficients and a modular inverse;
- convert a finite continued fraction back to a fraction;
- recover a fraction $k/n$ from a rounded decimal value and decide when the recovery is guaranteed to be unique.
```

## 6.2.1 Continued fractions and the Euclidean algorithm

```{admonition} Definition 6.2.1 (Finite continued fraction)
For an integer $a_0$ and positive integers $a_1, \dots, a_n$, define

$$[a_0; a_1, \dots, a_n] = a_0 + \cfrac{1}{a_1 + \cfrac{1}{a_2 + \cfrac{1}{\ddots + \cfrac{1}{a_n}}}}.$$

The $a_i$ are the **partial quotients**.
```

**The algorithm.** For a rational $x = a/b$ with $b > 0$, let $a_0 = \lfloor x \rfloor$. If $x \ne a_0$, put $x_1 = 1/(x - a_0) > 1$, let $a_1 = \lfloor x_1 \rfloor$, and continue. In terms of integers this is exactly the Euclidean algorithm:

$$a = a_0b + r_1,\quad b = a_1r_1 + r_2,\quad r_1 = a_2r_2 + r_3,\ \dots,\ r_{n-1} = a_nr_n$$

with $0 \le r_{i+1} < r_i$, so the process stops after finitely many steps and the quotients are $a_0, a_1, \dots, a_n$.

**Example 6.2.1.** $62/23$: $62 = 2\cdot 23 + 16$; $23 = 1\cdot 16 + 7$; $16 = 2\cdot 7 + 2$; $7 = 3\cdot 2 + 1$; $2 = 2\cdot 1$. So $62/23 = [2; 1, 2, 3, 2]$.

## 6.2.2 Convergents and the recurrence

The $k$-th **convergent** is $c_k = [a_0; a_1, \dots, a_k]$. Define integers by

$$p_{-1} = 1,\ q_{-1} = 0,\quad p_0 = a_0,\ q_0 = 1,\quad p_k = a_kp_{k-1} + p_{k-2},\ \ q_k = a_kq_{k-1} + q_{k-2}\ (k \ge 1).$$

```{admonition} Theorem 6.2.2 (Convergent formula)
For every $k \ge 0$, $\ [a_0; a_1, \dots, a_k] = \dfrac{p_k}{q_k}$. More generally, for any real $t > 0$ in place of $a_k$: $\ [a_0; a_1, \dots, a_{k-1}, t] = \dfrac{tp_{k-1} + p_{k-2}}{tq_{k-1} + q_{k-2}}$ for $k \ge 1$.
```

*Two-column proof (induction on $k$ of the general statement).*

| Step | Statement | Reason |
|---|---|---|
| 1 | **Base case $k = 1$.** $[a_0; t] = a_0 + 1/t = \dfrac{ta_0 + 1}{t} = \dfrac{tp_0 + p_{-1}}{tq_0 + q_{-1}}$ | $p_0 = a_0$, $p_{-1} = 1$, $q_0 = 1$, $q_{-1} = 0$ |
| 2 | **Inductive step.** Assume the general statement for $k$ (for every real $t > 0$) | Induction hypothesis |
| 3 | $[a_0; \dots, a_{k-1}, a_k, t'] = [a_0; \dots, a_{k-1}, a_k + 1/t']$ | Definition of the nested fraction |
| 4 | Apply the hypothesis with $t = a_k + 1/t'$: $\ = \dfrac{(a_k + 1/t')p_{k-1} + p_{k-2}}{(a_k + 1/t')q_{k-1} + q_{k-2}}$ | Step 2 |
| 5 | $= \dfrac{(a_kp_{k-1} + p_{k-2}) + p_{k-1}/t'}{(a_kq_{k-1} + q_{k-2}) + q_{k-1}/t'} = \dfrac{p_k + p_{k-1}/t'}{q_k + q_{k-1}/t'}$ | Recurrence for $p_k, q_k$ |
| 6 | Multiply numerator and denominator by $t'$: $\ = \dfrac{t'p_k + p_{k-1}}{t'q_k + q_{k-1}}$ | Algebra |
| 7 | This is the statement for $k + 1$. Taking $t = a_k$ gives $[a_0; \dots, a_k] = p_k/q_k$ | Steps 2 to 6 |

## 6.2.3 The determinant identity

```{admonition} Theorem 6.2.3 (Determinant identity)
For every $k \ge 0$: $\ p_kq_{k-1} - p_{k-1}q_k = (-1)^{k-1}$. Consequently $\gcd(p_k, q_k) = 1$.
```

*Two-column proof.*

| Step | Statement | Reason |
|---|---|---|
| 1 | **Base case $k = 0$.** $p_0q_{-1} - p_{-1}q_0 = a_0\cdot 0 - 1\cdot 1 = -1 = (-1)^{-1}$ | Initial values |
| 2 | **Inductive step.** Assume $p_{k-1}q_{k-2} - p_{k-2}q_{k-1} = (-1)^{k-2}$ | Induction hypothesis |
| 3 | $p_kq_{k-1} - p_{k-1}q_k = (a_kp_{k-1} + p_{k-2})q_{k-1} - p_{k-1}(a_kq_{k-1} + q_{k-2})$ | Recurrence |
| 4 | $= p_{k-2}q_{k-1} - p_{k-1}q_{k-2}$ | The $a_k$ terms cancel |
| 5 | $= -(p_{k-1}q_{k-2} - p_{k-2}q_{k-1}) = -(-1)^{k-2} = (-1)^{k-1}$ | Step 2 |
| 6 | A common divisor of $p_k$ and $q_k$ divides $\pm 1$, so $\gcd(p_k, q_k) = 1$ | Step 5 (a divisor of both terms divides the left side) |

**Application.** If $x = a/b = [a_0; \dots, a_n]$ with $\gcd(a, b) = 1$, then $p_n/q_n = a/b$ in lowest terms with $q_n > 0$, so $p_n = a$ and $q_n = b$ (uniqueness of lowest terms, Lecture 6.1). The identity with $k = n$ reads

$$a\,q_{n-1} - b\,p_{n-1} = (-1)^{n-1},$$

which solves $ax + by = \pm 1$, i.e., gives the **Bézout coefficients** and the **inverse** of $a$ modulo $b$ without back-substitution. For $62/23$: $62\cdot 10 - 23\cdot 27 = 620 - 621 = -1$, so $23\cdot 27 \equiv 1 \pmod{62}$: the inverse of 23 modulo 62 is 27.

## 6.2.4 Rational numbers and finite continued fractions

```{admonition} Theorem 6.2.4 (Rationals = finite continued fractions)
(a) Every finite continued fraction $[a_0; a_1, \dots, a_n]$ is a rational number.
(b) Every rational number has a finite continued fraction, given by the Euclidean algorithm.
(c) Every rational number has exactly two finite continued fractions: one with last term $a_n \ge 2$ (when $n \ge 1$) and one ending in $1$, related by $[a_0; \dots, a_n] = [a_0; \dots, a_n - 1, 1]$.
```

*Proof.* (a) Induction on the length: $[a_0] = a_0$ and $[a_0; a_1, \dots, a_n] = a_0 + 1/[a_1; \dots, a_n]$ is a sum and quotient of rationals (Theorem 6.1.5). (b) The Euclidean algorithm terminates (Section 6.2.1). (c) The identity $a_n = (a_n - 1) + 1/1$ gives the second form. Conversely, suppose $[a_0; a_1, \dots, a_n] = [b_0; b_1, \dots, b_m]$. The integer part of a continued fraction $[c_0; c_1, \dots]$ with $c_1 \ge 1$ is $c_0$, except when the expansion is $[c_0; 1]$ (value $c_0 + 1$); so $a_0 = b_0$ (outside that one case, resolved by the identity above), and subtracting $a_0$ and inverting leaves the same problem for $[a_1; \dots]$ and $[b_1; \dots]$. Induction shows the partial quotients agree term by term up to the last-term ambiguity. $\blacksquare$

**Example 6.2.2.** $[2; 1, 2, 3, 2] = [2; 1, 2, 3, 1, 1]$, both equal to $62/23$.

## 6.2.5 Convergents approximate

```{admonition} Theorem 6.2.5 (Approximation by convergents)
Let $x = [a_0; a_1, \dots, a_n]$ with convergents $c_k = p_k/q_k$. Then
(a) $c_{k+1} - c_k = \dfrac{(-1)^k}{q_kq_{k+1}}$ for $0 \le k < n$;
(b) $q_0 \le q_1 < q_2 < \cdots$ (the denominators increase for $k \ge 1$), and $c_0 < c_2 < c_4 < \cdots \le x \le \cdots < c_3 < c_1$;
(c) $\left|x - c_k\right| < \dfrac{1}{q_kq_{k+1}}$ for $0 \le k \le n - 2$, and $\left|x - c_{n-1}\right| = \dfrac{1}{q_{n-1}q_n}$.
```

*Two-column proof.*

| Step | Statement | Reason |
|---|---|---|
| 1 | $c_{k+1} - c_k = \dfrac{p_{k+1}q_k - p_kq_{k+1}}{q_kq_{k+1}}$ | Common denominator |
| 2 | The numerator is $(-1)^k$ | Theorem 6.2.3 with $k + 1$ in place of $k$ |
| 3 | So (a) holds | Steps 1 and 2 |
| 4 | $q_{k} = a_kq_{k-1} + q_{k-2} \ge q_{k-1} + q_{k-2} > q_{k-1}$ for $k \ge 2$ (as $q_{k-2} \ge 1$) and $q_1 = a_1 \ge 1 = q_0$ | $a_k \ge 1$, recurrence |
| 5 | From (a) the signs of $c_{k+1} - c_k$ alternate, starting with $c_1 - c_0 > 0$ | (a) |
| 6 | The differences $c_{k+2} - c_k = a_{k+2}\dfrac{(-1)^k}{q_kq_{k+2}}$ have the sign of $(-1)^k$ | $c_{k+2} - c_k = (c_{k+2} - c_{k+1}) + (c_{k+1} - c_k)$ and the recurrence; so even convergents increase and odd ones decrease |
| 7 | Since every even convergent is below the adjacent odd one and $x = c_n$ is the last, $x$ lies between consecutive convergents $c_k, c_{k+1}$ | Steps 5 and 6 |
| 8 | For $k \le n - 2$, $x = c_n$ lies strictly between $c_k$ and $c_{k+1}$, so $\vert x - c_k\vert  < \vert c_{k+1} - c_k\vert  = 1/(q_kq_{k+1})$ | Step 7 and (a) |
| 9 | For $k = n - 1$, $x = c_n = c_{k+1}$, so $\vert x - c_k\vert  = 1/(q_kq_{k+1})$ exactly | (a) |

## 6.2.6 Do it by hand

**Example 6.2.3.** The continued fraction and convergents of $\dfrac{415}{93}$. $415 = 4\cdot 93 + 43$; $93 = 2\cdot 43 + 7$; $43 = 6\cdot 7 + 1$; $7 = 7\cdot 1$. So $[4; 2, 6, 7]$. Build the table:

| $k$ | $-1$ | 0 | 1 | 2 | 3 |
|---|---|---|---|---|---|
| $a_k$ | | 4 | 2 | 6 | 7 |
| $p_k$ | 1 | 4 | 9 | 58 | 415 |
| $q_k$ | 0 | 1 | 2 | 13 | 93 |

($p_2 = 6\cdot 9 + 4 = 58$, $q_2 = 6\cdot 2 + 1 = 13$, $p_3 = 7\cdot 58 + 9 = 415$, $q_3 = 7\cdot 13 + 2 = 93$.) The convergents are $4, \tfrac92, \tfrac{58}{13}, \tfrac{415}{93}$. Check the identity at $k = 3$: $415\cdot 13 - 58\cdot 93 = 5395 - 5394 = 1 = (-1)^2$ ✓.

**Example 6.2.4 (from a continued fraction to a fraction).** $[1; 2, 3] = 1 + \cfrac{1}{2 + \tfrac13} = 1 + \tfrac{3}{7} = \tfrac{10}{7}$. By the recurrence: $p_0 = 1, p_1 = 2\cdot 1 + 1 = 3, p_2 = 3\cdot 3 + 1 = 10$; $q_0 = 1, q_1 = 2, q_2 = 3\cdot 2 + 1 = 7$ ✓.

**Example 6.2.5 (negative numbers).** $-\tfrac{17}{5} = -4 + \tfrac35$ so $a_0 = -4$; $\tfrac53 = 1 + \tfrac23$; $\tfrac32 = 1 + \tfrac12$; $2 = 2$. So $-\tfrac{17}{5} = [-4; 1, 1, 2]$. Only $a_0$ can be negative or zero.

**Example 6.2.6 (Bézout).** For $415/93$: $p_2q_3 - p_3q_2 = 58\cdot 93 - 415\cdot 13 = 5394 - 5395 = -1$. So $93\cdot 58 \equiv -1 \pmod{415}$ and $93^{-1} \equiv -58 \equiv 357 \pmod{415}$.

**Example 6.2.7 (what an approximation looks like).** $\dfrac{415}{93} = 4.46236\ldots$. The convergent $\tfrac92 = 4.5$ has error $0.0376$, which is less than $\tfrac{1}{q_1q_2} = \tfrac1{26} = 0.0385$. The convergent $\tfrac{58}{13} = 4.4615\ldots$ is the last one before $x$ itself ($k = n - 1$), so equality holds: $\tfrac{415}{93} - \tfrac{58}{13} = \tfrac{1}{13\cdot 93} \approx 0.000827$.

```{admonition} Common Mistakes
:class: warning
**Adding the quotients.** $[a_0; a_1, a_2]$ is *not* $a_0 + a_1 + a_2$; each quotient sits inside the denominator of the previous one.

**Wrong start of the recurrence.** $p_1 = a_1p_0 + p_{-1}$ uses $p_{-1} = 1$ and $q_{-1} = 0$. Starting with $p_{-1} = 0$ gives wrong numbers.

**Forgetting that the expansion is not unique at the end.** $[2; 1, 2, 3, 2] = [2; 1, 2, 3, 1, 1]$.

**Allowing a zero partial quotient.** $a_i \ge 1$ for $i \ge 1$; if a quotient were 0, the expansion would collapse.

**Reading the Euclidean remainders instead of the quotients.** The partial quotients are the quotients.
```

**Quick Check 1.** Compute the continued fraction of $\tfrac{13}{5}$.

**Quick Check 2.** Evaluate $[0; 2, 1, 3]$.

**Quick Check 3.** What is $q_1$ for $[3; 7, 15]$?

```{admonition} Answers to Quick Checks
:class: dropdown
**1.** $13 = 2\cdot 5 + 3$, $5 = 1\cdot 3 + 2$, $3 = 1\cdot 2 + 1$, $2 = 2\cdot 1$: $[2; 1, 1, 2]$.

**2.** $[0; 2, 1, 3] = \cfrac{1}{2 + \cfrac{1}{1 + \tfrac13}} = \cfrac{1}{2 + \tfrac34} = \tfrac{4}{11}$.

**3.** $q_1 = a_1q_0 + q_{-1} = 7\cdot 1 + 0 = 7$.
```

## 6.2.7 Counterexamples and flawed proofs

```{admonition} Where is the error?
A student claims: *"The convergents of a continued fraction increase: $c_0 < c_1 < c_2 < \cdots$, so each one is a better lower bound."*

**What is wrong?** They **alternate**: even-indexed convergents increase and lie below $x$, odd-indexed convergents decrease and lie above $x$. For $415/93$: $4 < 4.4624$, but $4.5 > 4.4624$ and $4.4615 < 4.4624$. The error is $c_{k+1} - c_k = (-1)^k/(q_kq_{k+1})$: the sign alternates.
```

**Is it true?** "Every convergent is in lowest terms." True: Theorem 6.2.3 shows $\gcd(p_k, q_k) = 1$.

**Is it true?** "The convergent $c_k$ is the closest fraction to $x$ among all fractions with denominator at most $q_k$." True in the strong sense of Lagrange (best approximations of the second kind); we only prove the weaker bound of Theorem 6.2.5 here. Treat the strong statement as a cited fact (see Burton, Chapter 15, and Rosen, Chapter 10).

## 6.2.8 Now do it in Python

```python
import math
import random
from fractions import Fraction
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def cf_terms(x):
    """Continued fraction terms of a Fraction x (Euclidean algorithm)."""
    x = Fraction(x); terms = []
    a, b = x.numerator, x.denominator
    while b:
        q, r = divmod(a, b)           # floor division handles negative a
        terms.append(q); a, b = b, r
    return terms

def convergents(terms):
    p_prev, q_prev, p, q = 1, 0, terms[0], 1
    out = [(p, q)]
    for a in terms[1:]:
        p_prev, q_prev, p, q = p, q, a * p + p_prev, a * q + q_prev
        out.append((p, q))
    return out

def from_terms(terms):
    v = Fraction(terms[-1])
    for a in reversed(terms[:-1]):
        v = a + 1 / v
    return v

print("62/23:", cf_terms(Fraction(62, 23)), convergents(cf_terms(Fraction(62, 23))))
print("415/93:", cf_terms(Fraction(415, 93)), convergents(cf_terms(Fraction(415, 93))))
print("-17/5:", cf_terms(Fraction(-17, 5)), "| [1;2,3] =", from_terms([1, 2, 3]), "| [2;1,2,3,1,1] =", from_terms([2, 1, 2, 3, 1, 1]))

rng = random.Random(6202)
bad = dict(value=0, det=0, lowest=0, alt=0, bound=0, inv=0)
N = 3000
for _ in range(N):
    b = rng.randint(1, 5000); a = rng.randint(-5000, 5000)
    x = Fraction(a, b)
    t = cf_terms(x); cv = convergents(t)
    bad["value"] += from_terms(t) != x
    bad["det"] += any(cv[k][0] * (cv[k - 1][1] if k else 0) - (cv[k - 1][0] if k else 1) * cv[k][1] != (-1) ** (k - 1) for k in range(len(cv)))
    bad["lowest"] += any(math.gcd(p, q) != 1 for p, q in cv)
    bad["alt"] += any((Fraction(p, q) < x) != (k % 2 == 0) for k, (p, q) in enumerate(cv[:-1]))
    bad["bound"] += any(abs(x - Fraction(cv[k][0], cv[k][1])) > Fraction(1, cv[k][1] * cv[k + 1][1]) for k in range(len(cv) - 1))
    if x.denominator > 1:                       # Bezout / modular inverse from the last two convergents
        pn, qn = cv[-1]; pm, qm = cv[-2]
        bad["inv"] += (pn * qm - pm * qn) not in (1, -1)
print("random fractions tested:", N, "| failures by property:", bad)

# inverse of 23 mod 62 and of 93 mod 415 from convergents
def inv_via_cf(a, m):
    """Inverse of a mod m (gcd = 1, a > 1) from the convergents of m/a: p_n q_{n-1} - p_{n-1} q_n = (-1)^(n-1)
    with p_n = m, q_n = a gives a * p_{n-1} = (-1)^n (mod m)."""
    cv = convergents(cf_terms(Fraction(m, a)))
    n = len(cv) - 1
    return ((-1) ** n * cv[-2][0]) % m
print("inverse of 23 mod 62 via convergents:", inv_via_cf(23, 62), "| check pow:", pow(23, -1, 62))
print("inverse of 93 mod 415 via convergents:", inv_via_cf(93, 415), "| check pow:", pow(93, -1, 415))
```

The Euclidean algorithm and the recurrence reproduce the hand work, and in 3,000 random fractions (positive and negative) all identities hold: the value of the continued fraction equals $x$, the determinant identity, the lowest-terms property, the alternation of the convergents around $x$, the bound $|x - c_k| \le 1/(q_kq_{k+1})$, and the Bézout relation for the last two convergents.

## 6.2.9 Data science connection

**Recovering counts from rounded percentages.** Dashboards and reports often publish a proportion rounded to a few decimals and leave out the counts behind it. We build such a report from **real** data: the 2025 USGS earthquake catalog from Module 1 (`ch01/data/usgs_earthquakes_2025.xlsx`). For every region (the last part of the `place` field, such as `Alaska` or `Japan`) and month with 5 to 60 earthquakes, the number of trials $n$ is the number of earthquakes and the number of successes $k$ is the number at **intermediate depth** (70 km or deeper, the usual seismological boundary between shallow and intermediate earthquakes). The column `reported_rate` is $k/n$ **rounded to 3 decimals**, the way a dashboard would show it. Suppose an analyst has only `reported_rate` and knows that $n \le N$ with $N = 60$. Can the counts $(k, n)$ be recovered? The convergents of the reported value are the natural candidates. Two facts decide the answer.

**Uniqueness lemma.** Two different fractions $a/b \ne c/d$ with $b, d \le N$ differ by at least $1/(bd) \ge 1/N^2$, because $|a/b - c/d| = |ad - bc|/(bd)$ and $|ad - bc|$ is a positive integer. If a value $r$ is within $\varepsilon$ of **two** such fractions, then they differ by at most $2\varepsilon$. So if $1/N^2 > 2\varepsilon$, at most one fraction with denominator $\le N$ lies within $\varepsilon$ of $r$.

With rounding to 3 decimals, $\varepsilon = 0.0005$, and $1/N^2 > 0.001$ means $N \le 31$. So for $n \le 31$ the recovery is **guaranteed unique**, but for $32 \le n \le 60$ ambiguity is possible.

```python
eq = pd.read_excel("../../ch01/data/usgs_earthquakes_2025.xlsx", sheet_name="events")
eq = eq[eq.event_type == "earthquake"].copy()
eq["region"] = eq.place.fillna("").astype(str).str.split(", ").str[-1].str.strip()
eq["month"] = pd.to_datetime(eq.time_utc).dt.month
rates = (eq.groupby(["region", "month"])
           .agg(trials=("depth_km", "size"), successes=("depth_km", lambda d: int((d >= 70).sum())))
           .reset_index())
rates = rates[(rates.trials >= 5) & (rates.trials <= 60)].reset_index(drop=True)
rates["reported_rate"] = (rates.successes / rates.trials).round(3)     # what a dashboard would publish
print(rates.head(3).to_string(index=False))
EPS = Fraction(5, 10000)

def recover(r, N):
    """All fractions with denominator <= N within EPS of the reported rate r (found from convergents / best approximation)."""
    r = Fraction(r).limit_denominator(1000)       # exact 3-decimal value
    cands = set()
    for n in range(1, N + 1):
        k = round(r * n)
        if abs(Fraction(k, n) - r) <= EPS: cands.add(Fraction(k, n))
    return sorted(cands)

def best_by_convergents(r, N):
    """Last convergent of r with denominator <= N (a convergent-based recovery)."""
    cv = convergents(cf_terms(Fraction(r).limit_denominator(1000)))
    ok = [(p, q) for p, q in cv if q <= N]
    return Fraction(*ok[-1])

rates["true"] = [Fraction(int(k), int(n)) for k, n in zip(rates.successes, rates.trials)]
rates["n_cands"] = [len(recover(r, 60)) for r in rates.reported_rate]
rates["cv_ok"] = [best_by_convergents(r, 60) == t for r, t in zip(rates.reported_rate, rates["true"])]
small = rates.trials <= 31
print("region-months:", len(rates), "| trials <= 31:", int(small.sum()), "| trials 32..60:", int((~small).sum()))
print("every true fraction is among the candidates:", all(t in recover(r, 60) for r, t in zip(rates.reported_rate, rates["true"])))
print("region-months with a unique candidate (N = 60):", int((rates.n_cands == 1).sum()), "| with >= 2 candidates:", int((rates.n_cands >= 2).sum()))
print("trials <= 31: share with unique candidate (N = 31):", np.mean([len(recover(r, 31)) == 1 for r in rates.reported_rate[small]]))
uniq31 = [recover(r, 31) for r in rates.reported_rate[small]]
print("trials <= 31: the unique candidate equals the true fraction for", sum(c == [t] for c, t in zip(uniq31, rates["true"][small])), "of", int(small.sum()), "region-months")
print("shortcut 'last convergent with q <= N': correct for trials <= 31:", round(float(rates.cv_ok[small].mean()), 3), "| trials 32..60:", round(float(rates.cv_ok[~small].mean()), 3))

# bound |x - c_k| < 1/(q_k q_{k+1}) on all the reported rates
pts = []
for r in rates.reported_rate:
    x = Fraction(r).limit_denominator(1000); cv = convergents(cf_terms(x))
    for k in range(len(cv) - 1):
        pts.append((float(abs(x - Fraction(*cv[k]))), 1 / (cv[k][1] * cv[k + 1][1])))
pts = np.array([p for p in pts if p[0] > 0])
print("convergent approximations checked:", len(pts), "| all within the bound:", bool((pts[:, 0] <= pts[:, 1] * (1 + 1e-12)).all()))

fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
bins = [(5, 15), (16, 31), (32, 45), (46, 60)]
share = [rates[(rates.trials >= lo) & (rates.trials <= hi)].cv_ok.mean() for lo, hi in bins]
uniq = [(rates[(rates.trials >= lo) & (rates.trials <= hi)].n_cands == 1).mean() for lo, hi in bins]
xx = np.arange(4)
ax[0].bar(xx - 0.2, share, 0.4, label="last convergent (q <= 60) is correct", color="#4C72B0")
ax[0].bar(xx + 0.2, uniq, 0.4, label="unique candidate (N = 60)", color="#C44E52")
ax[0].set_xticks(xx); ax[0].set_xticklabels([f"{lo}-{hi}" for lo, hi in bins]); ax[0].set_xlabel("number of trials n"); ax[0].set_ylim(0, 1.05); ax[0].legend(fontsize=8)
ax[0].set_title("Recovery gets harder as n grows")
ax[1].loglog(pts[:, 1], pts[:, 0], ".", ms=4, color="#4C72B0")
lim = [pts.min() * 0.8, pts[:, 1].max() * 1.2]
ax[1].loglog(lim, lim, "k--", lw=1, label="error = 1/(q_k q_{k+1})")
ax[1].set_xlabel("1/(q_k q_{k+1})"); ax[1].set_ylabel("|x - p_k/q_k|"); ax[1].legend(); ax[1].set_title("Convergent errors stay below the bound")
plt.tight_layout(); plt.savefig("../figures/fig_6_2_recover.png", dpi=130)
```

<!-- output: recover -->
```text
     region  month  trials  successes  reported_rate
Afghanistan      1      12         10          0.833
Afghanistan      2      13         12          0.923
Afghanistan      3      11         10          0.909
region-months: 667 | trials <= 31: 586 | trials 32..60: 81
every true fraction is among the candidates: True
region-months with a unique candidate (N = 60): 633 | with >= 2 candidates: 34
trials <= 31: share with unique candidate (N = 31): 1.0
trials <= 31: the unique candidate equals the true fraction for 586 of 586 region-months
shortcut 'last convergent with q <= N': correct for trials <= 31: 0.998 | trials 32..60: 0.852
convergent approximations checked: 1430 | all within the bound: True
```

![Figure 6.2](figures/fig_6_2_recover.png)

*Figure 6.2. Left: recovery of the exact counts from rounded rates, by number of trials (the red bars use the loose bound N = 60, so ambiguity already appears below 31; with N = 31 the candidate is always unique). Right: the error of each convergent of each reported rate against the bound of Theorem 6.2.5.*

**Reading the result.** Of the 667 region-months, 586 have $n \le 31$ and 81 have $32 \le n \le 60$. The true fraction $k/n$ (in lowest terms) is always among the candidates within the rounding error. For all 586 region-months with $n \le 31$ the candidate is unique and equals the truth, as the uniqueness lemma guarantees. With the looser bound $N = 60$, 633 region-months have a unique candidate and 34 have two or more, so once larger samples are possible the counts cannot always be recovered. (In 319 of the 667 region-months the earthquakes were all shallow or all deep, so the rate is exactly 0 or 1; such rates are always recovered.) A warning about the shortcut "take the last convergent with denominator at most $N$": it is right for 99.8% of the small samples and only 85.2% of the large ones, because the closest fraction with a bounded denominator can be an intermediate fraction (a *semiconvergent*), not a convergent. Two practical conclusions follow (opinion, supported by these numbers): when a report rounds a proportion to three decimals, the original counts can be reconstructed reliably only for samples of about 30 or fewer, and for larger samples one needs more decimals or the denominators; and the candidate search is safer than the convergent shortcut.

**Looking ahead.** Lecture 6.3 lets the continued fraction continue forever. The irrational numbers are exactly those with an infinite expansion, and convergents of $\sqrt 2$, $\pi$, and the golden ratio will explain gear ratios, calendars, and low-discrepancy sampling.

## 6.2.10 Exercises

### Quick Check

1. Write $\tfrac{7}{3}$ as a continued fraction.
2. Evaluate $[1; 1, 1, 1]$.
3. What are the first two convergents of $[3; 7, 15, 1]$?
4. How many finite continued fractions does $\tfrac12$ have? Write them.

### Basic Practice

5. Find the continued fraction and the convergents of $\tfrac{89}{55}$ and of $\tfrac{355}{113}$.
6. Evaluate $[2; 3, 4, 5]$ as a fraction by the recurrence.
7. Use the determinant identity to find an integer solution of $355x - 113y = 1$ (hint: the last two convergents of $355/113$).
8. Find the inverse of $17$ modulo $43$ using the continued fraction of $43/17$.

### Intermediate Practice

9. Prove, as a two-column proof, that $q_k \ge F_{k+1}$ for $k \ge 0$, where $F_1 = F_2 = 1, F_3 = 2, \dots$ are the Fibonacci numbers, so the denominators grow at least exponentially. (Hint: induction using $q_k = a_kq_{k-1} + q_{k-2} \ge q_{k-1} + q_{k-2}$.)
10. Prove that $c_{k+2} - c_k = \dfrac{(-1)^ka_{k+2}}{q_kq_{k+2}}$.
11. Prove that for a rational $x = a/b > 1$ the continued fraction of $b/a$ is $[0; a_0, a_1, \dots]$ where $x = [a_0; a_1, \dots]$.
12. Prove that if $[a_0; a_1, \dots, a_n] = a/b$ in lowest terms, then $[a_n; a_{n-1}, \dots, a_0] = a/q$ where $q$ is a certain denominator; specifically show $q_n/q_{n-1} = [a_n; a_{n-1}, \dots, a_1]$.

### Conceptual Understanding

13. **Valid or invalid?** "Since $c_1 > c_0$ and $c_2 > c_1$, every convergent is larger than the previous one." Correct it.
14. **Is it true?** "If all partial quotients of a rational $x$ are $1$, then $x$ is a ratio of consecutive Fibonacci numbers." Prove or disprove.
15. **Counterexample or proof?** "$[a_0; a_1, \dots, a_n]$ with some $a_i = 0$ ($i \ge 1$) is still a valid continued fraction with the same properties." Examine $[1; 0, 2]$.
16. **Where is the error?** A student says $\tfrac{22}{7} = [3; 7]$, so its convergents are $3$ and $\tfrac{22}{7}$, and concludes that $\tfrac{22}{7}$ is the best approximation to $\pi$ among fractions with denominator at most 100. What can and cannot be concluded? (Check by computer which fraction with denominator $\le 100$ is closest to $\pi$.)

### Python Practice

17. Write `cf_terms` and `convergents` (or reuse the lecture code) and verify $q_nq_{n-1}$ bounds: for random fractions $a/b$ with $b \le 10^4$ confirm $q_n = b$ and the number of terms is at most $\log_\phi(b) + 2$.
18. Recover $(k, n)$ from the rounded rates of the earthquake region-months with the convergent method and compute the failure rate separately for $n \le 31$ and $n > 31$.
19. Rerun the recovery experiment with rates rounded to 4 decimals. What is the new guaranteed range of $n$ by the uniqueness lemma (find $N$ with $1/N^2 > 2\cdot 0.00005$)? Check it on the earthquake region-months.
20. Write a function that converts a decimal string like `"0.142857"` to the simplest fraction with denominator at most 1000 within $5\cdot 10^{-7}$, using convergents.

### Visualization Practice

21. Plot the convergents of $\tfrac{415}{93}$ on a number line, alternating colors for even and odd $k$, to show they straddle $x$.

### Challenge

22. Prove that if $|x - a/b| < 1/(2b^2)$ for a rational $x$ and a fraction $a/b$ in lowest terms, then $a/b$ is a convergent of $x$ (Legendre's theorem; look up the standard proof in Burton, Chapter 15).
23. Prove that for $a/b$ in lowest terms with continued fraction of length $n + 1$, the Euclidean algorithm takes $n + 1$ division steps, and the worst case among $b \le N$ is when all $a_i = 1$ (consecutive Fibonacci numbers).

### Hints and Solutions

```{admonition} Solutions to Quick Check
:class: dropdown
1. $7 = 2\cdot 3 + 1$, $3 = 3\cdot 1$: $[2; 3]$.
2. $[1; 1, 1, 1] = 1 + \cfrac{1}{1 + \cfrac{1}{2}} = 1 + \tfrac23 = \tfrac53$.
3. $c_0 = 3$, $c_1 = 3 + \tfrac17 = \tfrac{22}{7}$.
4. Two: $[0; 2]$ and $[0; 1, 1]$.
```

```{admonition} Solutions to Basic Practice
:class: dropdown
5. $\tfrac{89}{55} = [1; 1, 1, 1, 1, 1, 1, 1, 2]$ with convergents $1, 2, \tfrac32, \tfrac53, \tfrac85, \tfrac{13}{8}, \tfrac{21}{13}, \tfrac{34}{21}, \tfrac{89}{55}$. (Run `cf_terms` to confirm.) $\tfrac{355}{113} = [3; 7, 16]$ with convergents $3, \tfrac{22}{7}, \tfrac{355}{113}$.
6. $p$: $2, 7, 30, 157$; $q$: $1, 3, 13, 68$. So $[2; 3, 4, 5] = \tfrac{157}{68}$.
7. Convergents $\tfrac{22}{7}, \tfrac{355}{113}$: $355\cdot 7 - 22\cdot 113 = 2485 - 2486 = -1$, so $355\cdot(-7) - 113\cdot(-22) = 1$: $x = -7$, $y = -22$.
8. $\tfrac{43}{17} = [2; 1, 1, 8]$, convergents $2, 3, \tfrac52, \tfrac{43}{17}$. $43\cdot 2 - 17\cdot 5 = 86 - 85 = 1$... so $17\cdot(-5) \equiv 1 \pmod{43}$: the inverse is $-5 \equiv 38$. Check: $17\cdot 38 = 646 = 15\cdot 43 + 1$ ✓.
```

```{admonition} Solutions to Intermediate Practice
:class: dropdown
9. Base cases: $q_0 = 1 \ge F_1 = 1$ and $q_1 = a_1 \ge 1 = F_2$. Inductive step for $k \ge 2$: $q_k \ge q_{k-1} + q_{k-2} \ge F_k + F_{k-1} = F_{k+1}$.
10. $c_{k+2} - c_k = \dfrac{p_{k+2}q_k - p_kq_{k+2}}{q_kq_{k+2}}$ and $p_{k+2}q_k - p_kq_{k+2} = (a_{k+2}p_{k+1} + p_k)q_k - p_k(a_{k+2}q_{k+1} + q_k) = a_{k+2}(p_{k+1}q_k - p_kq_{k+1}) = a_{k+2}(-1)^k$.
11. $x = a_0 + \tfrac1{x_1}$ with $a_0 \ge 1$, so $\tfrac1x = [0; a_0, \dots]$ because $\tfrac1x < 1$ has integer part 0 and $1/(1/x) = x$.
12. Reverse the recurrence: $q_k/q_{k-1} = a_k + q_{k-2}/q_{k-1}$ and induct.
```

```{admonition} Solutions to Conceptual Understanding
:class: dropdown
13. The convergents alternate: $c_0 < c_2 < \cdots \le x \le \cdots < c_3 < c_1$. In general $c_2 < c_1$.
14. True: with all $a_i = 1$ the recurrences become Fibonacci recurrences, $p_k = F_{k+2}$, $q_k = F_{k+1}$, so $c_k = F_{k+2}/F_{k+1}$.
15. Invalid: $[1; 0, 2] = 1 + \cfrac{1}{0 + \tfrac12} = 3$, which equals $[3]$; a zero quotient collapses neighbours and breaks uniqueness and the determinant identity's use.
16. $[3; 7]$ is the continued fraction of $22/7$, not of $\pi$, so its convergents say nothing about $\pi$. The expansion of $\pi$ is $[3; 7, 15, 1, 292, \dots]$ and $22/7$ is its second convergent, but the next convergent $333/106$ has denominator above 100. A direct search shows that the closest fraction to $\pi$ with denominator at most 100 is $311/99$ (error about $1.8\times 10^{-4}$, against $1.3\times 10^{-3}$ for $22/7$). It is a *semiconvergent* (an intermediate fraction between the convergents $22/7$ and $333/106$), not a convergent, so "last convergent with $q \le N$" is not always the best approximation with denominator at most $N$.
```

```{admonition} Hints for Python, Visualization, and Challenge problems
:class: dropdown
**17.** Use `math.log(b, (1 + 5**0.5) / 2)` for the bound (Lamé's theorem).

**18.** Reuse `best_by_convergents`.

**19.** $1/N^2 > 0.0001$ gives $N \le 99$.

**20.** Use `Fraction(s)` and the convergents with $q \le 1000$, accept the last one within tolerance.

**21.** Plot `Fraction(p, q)` on a line using `plt.scatter(values, np.zeros_like(values), c=colors)`.

**22.** See Burton, Chapter 15, Theorem on convergents; the proof uses the determinant identity.

**23.** Each division step of the Euclidean algorithm produces one partial quotient; the Fibonacci case is Lamé's theorem (Exercise 17).
```

## 6.2.11 Summary

The Euclidean algorithm applied to $a/b$ produces the **partial quotients** of the continued fraction $[a_0; a_1, \dots, a_n]$. The **convergents** $p_k/q_k$ satisfy $p_k = a_kp_{k-1} + p_{k-2}$, $q_k = a_kq_{k-1} + q_{k-2}$, and $p_kq_{k-1} - p_{k-1}q_k = (-1)^{k-1}$, so they are in lowest terms and the last two give Bézout coefficients and modular inverses. A number is rational exactly when its continued fraction is finite, and each rational has exactly two such expansions. Convergents alternate around $x$, with $|x - p_k/q_k| < 1/(q_kq_{k+1})$ (equality at the last step). In data work, fractions with small denominators can be recovered from rounded values, uniquely when $N^2 < 1/(2\varepsilon)$.

```{admonition} Say it out loud
:class: note
In 60 seconds, explain to a classmate how the Euclidean algorithm on 62 and 23 produces the numbers $2, 1, 2, 3, 2$, and how those numbers produce the fractions $2, 3, 8/3, 27/10, 62/23$.
```

*Parallel reading:* Burton, *Elementary Number Theory*, Sections 15.2 (Finite Continued Fractions) and 2.4 (The Euclidean Algorithm); Rosen, *Elementary Number Theory and Its Applications*, Section 10.2 (Finite Continued Fractions) and Section 2.2 (The Euclidean Algorithm).
