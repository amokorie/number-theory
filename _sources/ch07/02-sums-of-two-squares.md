# 7.2 Sums of Two Squares

Which positive integers can be written as $x^2 + y^2$? Looking at small cases gives $1 = 1 + 0$, $2 = 1 + 1$, $4$, $5 = 1 + 4$, $8$, $9$, $10$, $13$, $16$, $17$, $18$, and the missing numbers $3, 6, 7, 11, 12, 14, 15, \dots$ look irregular. They are not. This lecture proves two clean theorems: **an odd prime is a sum of two squares exactly when it is $1$ modulo $4$** (Fermat, with a proof by a pigeonhole argument that we owe to Thue), and **an integer is a sum of two squares exactly when every prime $\equiv 3 \pmod 4$ divides it to an even power** (Euler). The proofs use two earlier ideas: that $-1$ is a square modulo $p$ exactly when $p \equiv 1 \pmod 4$ (Lecture 5.3) and a product identity that shows sums of two squares are closed under multiplication. The data application is geometric: $x^2 + y^2 = n$ counts the pixels on a circle, so the theorem tells us exactly which distances occur on a pixel grid and why **nearest-neighbor searches on a grid are full of ties**.

**Contents**

- 7.2.1 The product identity
- 7.2.2 Primes that are sums of two squares
- 7.2.3 Which integers are sums of two squares?
- 7.2.4 How many representations?
- 7.2.5 Do it by hand
- 7.2.6 Counterexamples and flawed proofs
- 7.2.7 Now do it in Python
- 7.2.8 Data science connection
- 7.2.9 Exercises
- 7.2.10 Summary

```{admonition} Objectives for this lecture
**You will understand:**

- why the product of two sums of two squares is again a sum of two squares, and how the identity produces *two* representations of the product;
- why every prime $p \equiv 1 \pmod 4$ is a sum of two squares (a pigeonhole argument on the numbers $u - av \bmod p$);
- why a prime $q \equiv 3 \pmod 4$ that divides $x^2 + y^2$ must divide both $x$ and $y$;
- how these facts combine into the characterization of all sums of two squares;
- what the count $r_2(n) = 4(d_1(n) - d_3(n))$ says (cited, not proved).

**You will be able to:**

- decide by factoring whether $n$ is a sum of two squares and, if so, find a representation;
- combine representations with the identity;
- write two-column proofs of Fermat's two-squares theorem and of Euler's characterization;
- find counterexamples to false claims such as "the sum of two sums of two squares is a sum of two squares";
- compute representations in Python, check the characterization by brute force, and explain ties in nearest-neighbor searches on a grid.
```

## 7.2.1 The product identity

```{admonition} Lemma 7.2.1 (Brahmagupta–Fibonacci identity)
For all integers $a, b, c, d$:

$$(a^2 + b^2)(c^2 + d^2) = (ac - bd)^2 + (ad + bc)^2 = (ac + bd)^2 + (ad - bc)^2.$$

```

*Two-column proof.*

| Step | Statement | Reason |
|---|---|---|
| 1 | $(ac - bd)^2 = a^2c^2 - 2abcd + b^2d^2$ | Expand |
| 2 | $(ad + bc)^2 = a^2d^2 + 2abcd + b^2c^2$ | Expand |
| 3 | The sum of Steps 1 and 2 is $a^2c^2 + b^2d^2 + a^2d^2 + b^2c^2$ | The cross terms $\mp 2abcd$ cancel |
| 4 | That equals $(a^2 + b^2)(c^2 + d^2)$ | Factor |
| 5 | The second identity is the first with $b$ replaced by $-b$ | Substitution |

**Consequence.** If $m$ and $n$ are sums of two squares, so is $mn$. In terms of complex numbers: $|a + bi|^2\,|c + di|^2 = |(a + bi)(c + di)|^2$. Taking both identities gives (in general) two different representations of $mn$.

## 7.2.2 Primes that are sums of two squares

Two tools from earlier lectures are used: **(i)** $-1$ is a quadratic residue modulo an odd prime $p$ if and only if $p \equiv 1 \pmod 4$ (Euler's criterion, Lecture 5.3: $\left(\tfrac{-1}{p}\right) = (-1)^{(p-1)/2}$), and **(ii)** the pigeonhole principle.

```{admonition} Theorem 7.2.2 (Fermat's two-squares theorem)
An odd prime $p$ is a sum of two squares of integers if and only if $p \equiv 1 \pmod 4$. Also $2 = 1^2 + 1^2$.
```

*Two-column proof ($\Leftarrow$, the existence of the representation).* Let $p \equiv 1 \pmod 4$.

| Step | Statement | Reason |
|---|---|---|
| 1 | There is an integer $a$ with $a^2 \equiv -1 \pmod p$ | Euler's criterion for $-1$ (Lecture 5.3) |
| 2 | Let $m = \lfloor\sqrt p\,\rfloor$. Then $m < \sqrt p < m + 1$, so $(m + 1)^2 > p$ | $p$ is prime, so not a perfect square |
| 3 | Consider the set $S = \{(u, v) : 0 \le u, v \le m\}$; it has $(m + 1)^2 > p$ elements | Step 2 |
| 4 | The numbers $u - av \bmod p$, for $(u, v) \in S$, take at most $p$ different values | There are only $p$ residue classes |
| 5 | By the pigeonhole principle there are two different pairs $(u_1, v_1) \ne (u_2, v_2)$ in $S$ with $u_1 - av_1 \equiv u_2 - av_2 \pmod p$ | Steps 3, 4 |
| 6 | Put $x = u_1 - u_2$ and $y = v_1 - v_2$. Then $(x, y) \ne (0, 0)$, $\vert x\vert , \vert y\vert  \le m < \sqrt p$, and $x \equiv ay \pmod p$ | Step 5 |
| 7 | $x^2 \equiv a^2y^2 \equiv -y^2 \pmod p$, so $p \mid x^2 + y^2$ | Steps 1, 6 |
| 8 | $0 < x^2 + y^2 < p + p = 2p$ | Step 6: each square is less than $p$ |
| 9 | Hence $x^2 + y^2 = p$ | Steps 7 and 8: the only multiple of $p$ strictly between $0$ and $2p$ is $p$ |

*Proof of ($\Rightarrow$).* Squares are $0$ or $1$ modulo $4$, so a sum of two squares is $0$, $1$, or $2$ modulo $4$. An odd prime is odd, hence $\equiv 1 \pmod 4$. $\blacksquare$

**Finding the representation.** Steps 1 to 9 are an existence proof, but they also suggest a computation. A faster method (Hermite–Serret–Cornacchia) finds a square root $a$ of $-1$ modulo $p$ with $0 < a < p/2$, runs the Euclidean algorithm on $(p, a)$, and stops at the first remainder $r < \sqrt p$; then $p = r^2 + s^2$ with $s = \sqrt{p - r^2}$. We **use this algorithm without proving that it always works**; Section 7.2.7 verifies it by computer for all primes $p \equiv 1 \pmod 4$ below $10^5$.

## 7.2.3 Which integers are sums of two squares?

```{admonition} Lemma 7.2.3 (A prime $q \equiv 3 \pmod 4$ divides both squares)
Let $q$ be a prime with $q \equiv 3 \pmod 4$. If $q \mid x^2 + y^2$ then $q \mid x$ and $q \mid y$.
```

*Two-column proof.*

| Step | Statement | Reason |
|---|---|---|
| 1 | Suppose $q \mid x^2 + y^2$ and $q \nmid y$ | Assume the opposite of the conclusion for $y$ |
| 2 | $y$ has an inverse $y^{-1}$ modulo $q$ | $\gcd(y, q) = 1$ |
| 3 | $(xy^{-1})^2 \equiv -1 \pmod q$ | Multiply $x^2 \equiv -y^2$ by $y^{-2}$ |
| 4 | So $-1$ is a quadratic residue modulo $q$ | Step 3 |
| 5 | But $\left(\tfrac{-1}{q}\right) = (-1)^{(q-1)/2} = -1$ because $(q - 1)/2$ is odd | Euler's criterion, $q \equiv 3 \pmod 4$ |
| 6 | Steps 4 and 5 contradict, so $q \mid y$ | Contradiction |
| 7 | Then $q \mid x^2 = (x^2 + y^2) - y^2$, so $q \mid x$ | $q$ prime |

```{admonition} Theorem 7.2.4 (Characterization of sums of two squares)
A positive integer $n$ is a sum of two squares of integers (zero allowed) if and only if every prime $q \equiv 3 \pmod 4$ divides $n$ to an **even** power.
```

*Two-column proof ($\Leftarrow$).*

| Step | Statement | Reason |
|---|---|---|
| 1 | Write $n = 2^e\prod_i p_i^{a_i}\prod_j q_j^{2b_j}$ with $p_i \equiv 1$ and $q_j \equiv 3 \pmod 4$ | Hypothesis and unique factorization |
| 2 | $2 = 1^2 + 1^2$; each $p_i$ is a sum of two squares; $q_j^{2b_j} = (q_j^{b_j})^2 + 0^2$ | Theorem 7.2.2 |
| 3 | Every prime power factor in Step 1 is a sum of two squares (a power of a sum is a product of sums) | Step 2 |
| 4 | So $n$ is a sum of two squares | Lemma 7.2.1 applied repeatedly |

*Two-column proof ($\Rightarrow$), by strong induction on $n$.*

| Step | Statement | Reason |
|---|---|---|
| 1 | Let $n = x^2 + y^2$ and let $q \equiv 3 \pmod 4$ be a prime dividing $n$ (if none divides $n$ there is nothing to prove) | Setup |
| 2 | $q \mid x$ and $q \mid y$, so $q^2 \mid n$ | Lemma 7.2.3 |
| 3 | $n/q^2 = (x/q)^2 + (y/q)^2$ is a smaller positive sum of two squares | Step 2 |
| 4 | By the induction hypothesis every prime $\equiv 3 \pmod 4$ divides $n/q^2$ to an even power | Step 3, $n/q^2 < n$ |
| 5 | The exponent of $q$ in $n$ is the exponent in $n/q^2$ plus $2$, so it is even. Other primes $\equiv 3 \pmod 4$ have the same exponent in $n$ as in $n/q^2$ | Steps 2 and 4 |

## 7.2.4 How many representations?

Let $r_2(n)$ be the number of ordered pairs $(x, y) \in \mathbb Z^2$ with $x^2 + y^2 = n$ (signs and order matter). For example $r_2(5) = 8$: $(\pm 1, \pm 2)$ and $(\pm 2, \pm 1)$.

**Theorem (Jacobi; cited, not proved here).** For $n \ge 1$,

$$r_2(n) = 4\bigl(d_1(n) - d_3(n)\bigr),$$

where $d_1(n)$ and $d_3(n)$ count the divisors of $n$ congruent to $1$ and $3$ modulo $4$. Since $r_2(n) = 0$ exactly when the characterization of Theorem 7.2.4 fails, one can read the vanishing of $d_1 - d_3$ as a statement about divisors. We **verify** the formula numerically in Section 7.2.7 but we do not prove it; a proof uses the Gaussian integers (Burton and Rosen discuss related counting results).

For a prime $p \equiv 1 \pmod 4$ the formula gives $r_2(p) = 4(2 - 0) = 8$: the single representation $p = a^2 + b^2$ (with $a \ne b$, both positive) appears in $8$ signed and ordered forms. That this representation is *unique* up to order and signs is Exercise 22.

## 7.2.5 Do it by hand

**Example 7.2.1 (the integers 1 to 30).** By Theorem 7.2.4 the integers $n \le 30$ that are sums of two squares are those whose $3 \bmod 4$ primes ($3, 7, 11, 19, 23$) occur to even powers: $1, 2, 4, 5, 8, 9, 10, 13, 16, 17, 18, 20, 25, 26, 29$ (15 numbers). The others fail: $3, 6, 7, 11, 12, 14, 15, 19, 21, 22, 23, 24, 27, 28, 30$. For example $30 = 2\cdot 3\cdot 5$ has $3^1$; and $12 = 4\cdot 3$ has $3^1$.

**Example 7.2.2 (primes).** $5 = 1 + 4$, $13 = 4 + 9$, $17 = 1 + 16$, $29 = 4 + 25$, $37 = 1 + 36$, $41 = 16 + 25$. The primes $3, 7, 11, 19, 23$ are $\equiv 3 \pmod 4$ and have no representation.

**Example 7.2.3 (Thue's method for $p = 13$).** $a = 5$ works since $5^2 = 25 \equiv -1 \pmod{13}$. $m = \lfloor\sqrt{13}\rfloor = 3$, so the pairs $(u, v)$ range over $0, \dots, 3$ (16 pairs for 13 residues). Take $(u, v) = (0, 0)$ and $(u, v) = (2, 3)$: $u - 5v$ is $0$ and $2 - 15 = -13 \equiv 0$. So $x = -2$, $y = -3$ and $x^2 + y^2 = 4 + 9 = 13$.

**Example 7.2.4 (using the identity).** $65 = 5\cdot 13 = (1^2 + 2^2)(2^2 + 3^2)$. With $(a, b, c, d) = (1, 2, 2, 3)$: $(ac - bd)^2 + (ad + bc)^2 = (2 - 6)^2 + (3 + 4)^2 = 16 + 49$ and $(ac + bd)^2 + (ad - bc)^2 = (2 + 6)^2 + (3 - 4)^2 = 64 + 1$. So $65 = 4^2 + 7^2 = 8^2 + 1^2$: two essentially different representations.

**Example 7.2.5 (a number with a repeated factor).** $450 = 2\cdot 3^2\cdot 5^2$. The prime $3 \equiv 3 \pmod 4$ occurs squared, so $450$ is a sum of two squares: $450 = 15^2 + 15^2$ ($225 + 225$). Also $450 = 21^2 + 3^2$ ($441 + 9$).

**Example 7.2.6 ($r_2$ for small $n$).** $r_2(5) = 4(2 - 0) = 8$ (divisors $1, 5$). $r_2(25) = 4(3 - 0) = 12$ (divisors $1, 5, 25$): $(\pm 5, 0), (0, \pm 5), (\pm 3, \pm 4), (\pm 4, \pm 3)$, which is $4 + 8$. $r_2(3) = 4(1 - 1) = 0$ (divisors $1, 3$). $r_2(10) = 4(2 - 0) = 8$.

```{admonition} Common Mistakes
:class: warning
**Believing "$n \equiv 3 \pmod 4$" is the only obstruction.** $21 = 3\cdot 7$ is $1 \pmod 4$ but not a sum of two squares; $77$ is $1 \pmod 4$ and not a sum of two squares.

**Stating the condition as "$n$ has no prime factor $\equiv 3 \pmod 4$".** The correct condition is *even exponents*: $9 = 3^2 = 3^2 + 0^2$ and $45 = 3^2\cdot 5 = 36 + 9$.

**Multiplying the representations term by term.** $(a^2 + b^2)(c^2 + d^2) \ne (ac)^2 + (bd)^2$ in general; the cross term $(ad)^2 + (bc)^2$ is missing. Use Lemma 7.2.1.

**Believing the sum of two sums of two squares is a sum of two squares.** $1 + 2 = 3$ is not. Only *products* are closed.

**Forgetting zero.** $9 = 3^2 + 0^2$ is a sum of two squares if $0$ is allowed. Some books require positive $x, y$; then $9$ is excluded and the statement changes.
```

**Quick Check 1.** Write $41$ as a sum of two squares.

**Quick Check 2.** Is $77$ a sum of two squares?

**Quick Check 3.** Is $98$ a sum of two squares?

**Quick Check 4.** Compute $r_2(10)$ by listing, and compare with $4(d_1 - d_3)$.

```{admonition} Answers to Quick Checks
:class: dropdown
**1.** $41 = 16 + 25 = 4^2 + 5^2$.

**2.** No: $77 = 7\cdot 11$ and both $7, 11 \equiv 3 \pmod 4$ occur to the first power.

**3.** Yes: $98 = 2\cdot 7^2$ has $7$ to an even power: $98 = 7^2 + 7^2$.

**4.** $10 = 1 + 9$: the ordered signed pairs are $(\pm 1, \pm 3)$ and $(\pm 3, \pm 1)$, eight of them. Divisors of $10$: $1, 2, 5, 10$; those $\equiv 1 \pmod 4$ are $1, 5$ and none is $\equiv 3$. So $4(2 - 0) = 8$.
```

## 7.2.6 Counterexamples and flawed proofs

```{admonition} Where is the error?
A student writes: *"$13 = 2^2 + 3^2$ and $29 = 2^2 + 5^2$, so $13\cdot 29 = 377 = (2\cdot 2)^2 + (3\cdot 5)^2 = 16 + 225 = 241$."*

**What is wrong?** $16 + 225 = 241 \ne 377$. Multiplying the squares term by term is not the product formula. By Lemma 7.2.1, $377 = (2\cdot 2 - 3\cdot 5)^2 + (2\cdot 5 + 3\cdot 2)^2 = 11^2 + 16^2 = 121 + 256$, and also $(2\cdot 2 + 3\cdot 5)^2 + (2\cdot 5 - 3\cdot 2)^2 = 19^2 + 4^2 = 361 + 16$.
```

**Is it true?** "A number that is a sum of two *positive* squares in two different ways must be composite." True: if it were prime, its representation is unique up to order (Exercise 22). The smallest such number is $50 = 1 + 49 = 25 + 25$, and the smallest odd one is $65 = 1 + 64 = 16 + 49$ (both found by computer).

**Is it true?** "If $n$ is a sum of two squares, so is $n^2$." True: $n = x^2 + y^2$ gives $n^2 = (x^2 - y^2)^2 + (2xy)^2$, which is the Pythagorean parametrization of Lecture 7.1.

## 7.2.7 Now do it in Python

```python
import math
import random
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def two_square_flags(N):
    flag = np.zeros(N + 1, dtype=bool)
    for x in range(math.isqrt(N) + 1):
        ys = np.arange(0, math.isqrt(N - x * x) + 1)
        flag[x * x + ys * ys] = True
    return flag

def spf_sieve(N):
    spf = np.arange(N + 1)
    for p in range(2, math.isqrt(N) + 1):
        if spf[p] == p:
            idx = np.arange(p * p, N + 1, p)
            m = spf[idx] == idx
            spf[idx[m]] = p
    return spf

def criterion(n, spf):
    """Theorem 7.2.4: every prime = 3 (mod 4) occurs to an even power."""
    while n > 1:
        q, e = int(spf[n]), 0
        while n % q == 0:
            n //= q; e += 1
        if q % 4 == 3 and e % 2: return False
    return True

N = 300_000
flag = two_square_flags(N)
spf = spf_sieve(N)
mismatch = [n for n in range(1, N + 1) if flag[n] != criterion(n, spf)]
print("n <= 300000: sums of two squares:", int(flag[1:].sum()), "| mismatches with Theorem 7.2.4:", len(mismatch))
print("n <= 30 that are sums of two squares:", [n for n in range(1, 31) if flag[n]])

def is_prime(n):
    return n > 1 and all(n % q for q in range(2, math.isqrt(n) + 1))

def sqrt_minus_one(p):
    for g in range(2, p):
        a = pow(g, (p - 1) // 4, p)
        if a * a % p == p - 1: return min(a, p - a)

def hsc(p):
    """Hermite-Serret-Cornacchia: run Euclid on (p, a) until the remainder is below sqrt(p)."""
    a, b = p, sqrt_minus_one(p)
    r = math.isqrt(p)
    while b > r:
        a, b = b, a % b
    s = math.isqrt(p - b * b)
    return b, s

primes = [p for p in range(5, 100_000) if p % 4 == 1 and is_prime(p)]
fails = [p for p in primes if sum(t * t for t in hsc(p)) != p]
print("primes = 1 mod 4 below 10^5:", len(primes), "| Hermite-Serret-Cornacchia failures:", len(fails), "| hsc(10009) =", hsc(10009))
print("odd primes = 3 mod 4 below 1000 with a representation:",
      sum(flag[p] for p in range(3, 1000) if is_prime(p) and p % 4 == 3))

# Jacobi's formula r2(n) = 4 (d1 - d3), checked against a direct count on a grid
R = 1000
xs = np.arange(-R, R + 1)
r2 = np.bincount((xs[:, None] ** 2 + xs[None, :] ** 2).ravel(), minlength=R * R + 1)
M = 3000
d1 = np.zeros(M + 1, dtype=np.int64); d3 = np.zeros(M + 1, dtype=np.int64)
for d in range(1, M + 1):
    if d % 4 == 1: d1[d::d] += 1
    elif d % 4 == 3: d3[d::d] += 1
print("r2(n) == 4 (d1 - d3) for all 1 <= n <= 3000:", bool(np.all(r2[1:M + 1] == 4 * (d1[1:M + 1] - d3[1:M + 1]))),
      "| r2(5), r2(25), r2(3), r2(10) =", [int(r2[n]) for n in (5, 25, 3, 10)])
```

Everything matches the theory: Theorem 7.2.4 agrees with the direct search for all $n \le 300{,}000$, the Hermite–Serret–Cornacchia procedure finds a representation of every prime $p \equiv 1 \pmod 4$ below $10^5$, no prime $\equiv 3 \pmod 4$ has one, and Jacobi's formula matches the grid count for $n \le 3000$.

## 7.2.8 Data science connection

**Distances on a pixel grid.** On a grid of integer coordinates, the squared Euclidean distance from a query point to a data point at offset $(x, y)$ is $x^2 + y^2$. By the theorem: (1) the possible squared distances are *exactly* the sums of two squares, so many "distances" never occur; (2) the number of grid points at squared distance $n$ is $r_2(n)$, which is $0$ or a multiple of $4$; and (3) distances come in large **tied** groups (the eight symmetries of the square map $(x, y)$ to $(\pm x, \pm y), (\pm y, \pm x)$). A k-nearest-neighbor query with $k$ that falls in the middle of a tied group has no unique answer: the algorithm's tie-breaking rule, often the order of rows in the table, silently decides which neighbors are returned.

We use a simulated $2001 \times 2001$ grid and a query at the center (no external data). We compute: **(1)** the *tie-free values of $k$* (those $k$ for which the $k$ nearest neighbors are uniquely determined, i.e., $k = r_2(1) + \dots + r_2(n)$ for some $n$); **(2)** how often the choice among tied neighbors changes if the table order changes (a 5-nearest-neighbor query with 200 random row orders); and **(3)** how the share of integers that are sums of two squares thins out as $N$ grows, which is the share of "possible distances".

```python
# (1) tie-free k: cumulative number of non-origin grid points up to squared distance n
cum = np.cumsum(r2[1:])                                       # cum[n-1] = r2(1) + ... + r2(n)
tie_free = sorted(set(int(c) for c in cum[:200]))
print("tie-free k up to 100:", [k for k in tie_free if k <= 100])
print("number of tie-free k in 1..100:", sum(k <= 100 for k in tie_free))

# (2) five nearest neighbors of a grid point, with 200 random orderings of the table
side = 21
gx, gy = np.meshgrid(np.arange(-side, side + 1), np.arange(-side, side + 1))
P = np.column_stack([gx.ravel(), gy.ravel()])
P = P[~np.all(P == 0, axis=1)]
d2 = (P ** 2).sum(axis=1)
rg = np.random.default_rng(7201)
outcomes = set()
for _ in range(200):
    perm = rg.permutation(len(P))
    order = perm[np.argsort(d2[perm], kind="stable")][:5]
    outcomes.add(frozenset(map(tuple, P[order])))
print("distinct sets of '5 nearest neighbors' over 200 row orders:", len(outcomes))
print("squared distances of the 5 nearest:", sorted(d2)[:5], "| points at squared distance 1 and 2:", int((d2 == 1).sum()), int((d2 == 2).sum()))

# (3) share of integers up to N that are sums of two squares
Ns = [10**2, 10**3, 10**4, 10**5, 10**6, 10**7]
big = two_square_flags(Ns[-1])
share = [float(big[1:N + 1].mean()) for N in Ns]
scaled = [s * math.sqrt(math.log(N)) for s, N in zip(share, Ns)]
print(pd.DataFrame({"N": Ns, "share": share, "share*sqrt(ln N)": scaled}).to_string(index=False, float_format=lambda v: f"{v:.4f}"))

fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
n_ = np.arange(1, 61)
ax[0].bar(n_, r2[1:61], color="#4C72B0")
ax[0].set_xlabel("squared distance n"); ax[0].set_ylabel("number of grid points r2(n)")
ax[0].set_title("Grid points at squared distance n")
ax[1].semilogx(Ns, scaled, "o-", color="#C44E52", label="share of n <= N that are sums of two squares, times sqrt(ln N)")
ax[1].axhline(0.7642, color="gray", ls=":", label="Landau-Ramanujan constant, about 0.7642 (cited)")
ax[1].set_xlabel("N"); ax[1].legend(fontsize=7); ax[1].set_title("Possible distances thin out slowly")
plt.tight_layout(); plt.savefig("../figures/fig_7_2_grid.png", dpi=130)
```

![Figure 7.2](figures/fig_7_2_grid.png)

*Figure 7.2. Left: the number of grid points at each squared distance $n \le 60$; gaps are non-sums, and values are multiples of 4. Right: the share of integers up to $N$ that are sums of two squares, multiplied by $\sqrt{\ln N}$, against the constant cited in the text.*

**Reading the result.** (All numbers are computed.) Among the $n \le 300{,}000$ checked in Section 7.2.7, $68{,}367$ (about $22.8\%$) are sums of two squares, and the criterion of Theorem 7.2.4 disagreed with the search $0$ times. On the grid, the $k$ for which the $k$ nearest neighbors are uniquely determined are $4, 8, 12, 20, 24, 28, 36, 44, 48, 56, 60, 68, 80, 88, 96, 100$ up to $k = 100$: only $16$ of the first $100$ values of $k$. In particular $k = 5$ is not tie-free: there are $4$ points at squared distance $1$ and $4$ at squared distance $2$, so the fifth neighbor is one of four equally good points, and over $200$ random row orders the query returned $4$ distinct sets of "5 nearest neighbors". The share of integers that are sums of two squares falls from $0.430$ at $N = 100$ to $0.1985$ at $N = 10^7$, so about four out of five integers are never an exact squared distance by $N = 10^7$. Multiplying the share by $\sqrt{\ln N}$ gives $0.923, 0.867, 0.834, 0.815, 0.804, 0.797$ for $N = 10^2, \dots, 10^7$: it decreases slowly toward the cited constant $\approx 0.7642$ (the Landau–Ramanujan constant, quoted from memory, so I cannot confirm its digits here). The data are consistent with the theorem that the share decays like $1/\sqrt{\ln N}$, but the computation does not prove it and the convergence is slow.

**Looking ahead.** Two squares are not enough to represent every integer. Lecture 7.3 proves that **four** squares always suffice.

## 7.2.9 Exercises

### Quick Check

1. Write $41$ as $x^2 + y^2$ and find $r_2(41)$.
2. Which of $21, 25, 45, 49, 77$ are sums of two squares?
3. True or false: the sum of two integers that are sums of two squares is a sum of two squares.
4. Which primes below $30$ are sums of two squares?

### Basic Practice

5. Write $113$ as a sum of two squares.
6. Write $130$ in two different ways as a sum of two squares, using Lemma 7.2.1 on $130 = 10\cdot 13$.
7. Is $2020$ a sum of two squares? Find a representation.
8. Find the least positive integer with three essentially different representations as a sum of two positive squares. (Use the computer; the search up to $n \le 1000$ is enough.)

### Intermediate Practice

9. Prove that no integer $n \equiv 3 \pmod 4$ is a sum of two squares, and no integer $n \equiv 7 \pmod 8$ is a sum of three squares (a preview of Lecture 7.3: squares modulo $8$).
10. Prove that if a prime $q \equiv 3 \pmod 4$ divides $x^2 + y^2$ with $\gcd(x, y) = 1$, we reach a contradiction. Conclude that every odd divisor of $x^2 + y^2$ with $\gcd(x, y) = 1$ is $\equiv 1 \pmod 4$.
11. Prove that if $n$ is a sum of two squares then $2n$ and $c^2n$ are also sums of two squares.
12. Prove that there are infinitely many primes $p \equiv 1 \pmod 4$. (Hint: for primes $p_1, \dots, p_k$ of this form, look at the prime divisors of $(2p_1\cdots p_k)^2 + 1$ and use Exercise 10.)

### Conceptual Understanding

13. **Valid or invalid?** "$3 \cdot 3 = 9$, and $3$ is not a sum of two squares, so a product of non-sums is a non-sum." Decide.
14. **Is it true?** "If $n$ and $m$ are sums of two squares then $n + m$ is." Decide.
15. **Counterexample or proof?** "If $n$ is a sum of two squares and a prime $q \equiv 3 \pmod 4$ divides $n$, then $q^2 \mid n$." Decide.
16. **Where is the error?** "$13\cdot 29 = (2\cdot 2)^2 + (3\cdot 5)^2$." Correct it.

### Python Practice

17. Verify Theorem 7.2.4 for all $n \le 10^6$ and report how many $n \le 10^6$ are sums of two squares.
18. Run Hermite–Serret–Cornacchia for all primes $p \equiv 1 \pmod 4$ below $10^6$ and verify the output.
19. Verify $r_2(n) = 4(d_1(n) - d_3(n))$ for $n \le 10{,}000$.
20. List the tie-free values of $k$ for a nearest-neighbor query on a square grid up to $k = 200$, and the largest gap between consecutive tie-free values.

### Visualization Practice

21. Plot all grid points $(x, y)$ with $|x|, |y| \le 20$, colored by the number of points at the same squared distance, $r_2(x^2 + y^2)$.

### Challenge

22. Prove that a prime $p \equiv 1 \pmod 4$ has a **unique** representation $p = a^2 + b^2$ with $0 < a < b$.
23. Prove that $n = x^2 + y^2$ with $\gcd(x, y) = 1$ has no prime divisor $q \equiv 3 \pmod 4$ and is not divisible by $4$.

### Hints and Solutions

```{admonition} Solutions to Quick Check
:class: dropdown
1. $41 = 4^2 + 5^2$. Divisors of $41$: $1, 41$, both $\equiv 1 \pmod 4$, so $r_2(41) = 8$.
2. $21 = 3\cdot 7$: no. $25$: yes ($3^2 + 4^2$ or $5^2 + 0^2$). $45 = 3^2\cdot 5$: yes ($6^2 + 3^2$). $49 = 7^2$: yes ($7^2 + 0^2$). $77 = 7\cdot 11$: no.
3. False: $1 + 2 = 3$.
4. $2, 5, 13, 17, 29$ (those $\equiv 1 \pmod 4$ and $2$).
```

```{admonition} Solutions to Basic Practice
:class: dropdown
5. $113 = 8^2 + 7^2 = 64 + 49$.
6. $130 = (1^2 + 3^2)(2^2 + 3^2)$: $(1\cdot 2 - 3\cdot 3)^2 + (1\cdot 3 + 3\cdot 2)^2 = 49 + 81$ and $(1\cdot 2 + 3\cdot 3)^2 + (1\cdot 3 - 3\cdot 2)^2 = 121 + 9$. So $130 = 7^2 + 9^2 = 11^2 + 3^2$.
7. $2020 = 4\cdot 5\cdot 101$; no prime $\equiv 3 \pmod 4$ divides it, so yes. $505 = 12^2 + 19^2$ ($144 + 361$), so $2020 = 24^2 + 38^2$ ($576 + 1444$).
8. $325 = 5^2\cdot 13$: $1^2 + 18^2 = 6^2 + 17^2 = 10^2 + 15^2$ (found by a computer search over $n \le 1000$; the next such numbers are $425$ and $650$).
```

```{admonition} Solutions to Intermediate Practice
:class: dropdown
9. Squares are $0, 1 \pmod 4$, so $x^2 + y^2 \in \{0, 1, 2\} \pmod 4$, never $3$. Squares modulo $8$ are $0, 1, 4$; sums of three squares modulo $8$ never equal $7$ (check the $\binom{3 + 2}{3} = 10$ combinations: the possible sums are $0, 1, 2, 3, 4, 5, 6$).
10. By Lemma 7.2.3, $q \mid x$ and $q \mid y$, contradicting $\gcd(x, y) = 1$. A divisor of $x^2 + y^2$ is a product of primes; none is $\equiv 3 \pmod 4$, and an odd prime that is not $\equiv 3$ is $\equiv 1$. A product of numbers $\equiv 1 \pmod 4$ is $\equiv 1 \pmod 4$.
11. $2n = (x + y)^2 + (x - y)^2$ and $c^2n = (cx)^2 + (cy)^2$.
12. Let $N = (2p_1\cdots p_k)^2 + 1$. It is odd. Any prime $q \mid N$ divides $z^2 + 1$ with $z = 2p_1\cdots p_k$ and $\gcd(z, 1) = 1$, so $q \equiv 1 \pmod 4$ by Exercise 10, and $q \ne p_i$ because $q \nmid z$. So there is a new prime $\equiv 1 \pmod 4$ for every finite list.
```

```{admonition} Solutions to Conceptual Understanding
:class: dropdown
13. Invalid: $9 = 3^2 + 0^2$.
14. False: $1 + 2 = 3$.
15. True. By Theorem 7.2.4, $q$ occurs to an even power, and it occurs at least once, so at least twice.
16. The identity is $(a^2 + b^2)(c^2 + d^2) = (ac - bd)^2 + (ad + bc)^2$. So $13\cdot 29 = 377 = 11^2 + 16^2 = 19^2 + 4^2$, not $16 + 225 = 241$.
```

```{admonition} Hints for Python, Visualization, and Challenge problems
:class: dropdown
**17.** Reuse `two_square_flags`, `spf_sieve` and `criterion` with $N = 10^6$.

**18.** Reuse `hsc`; the loop over primes up to $10^6$ is fast enough but computing $\sqrt{-1}$ by trial of $g$ is the slow part: stop at the first non-residue.

**19.** Compare `r2` from the grid with the divisor counts, as in Section 7.2.7.

**20.** Use the cumulative sums `np.cumsum(r2[1:])`.

**21.** Use `r2[x*x + y*y]` as the color.

**22.** Suppose $p = a^2 + b^2 = c^2 + d^2$ with all four positive. Then $(ad - bc)(ad + bc) = p(a^2 - c^2)$, so $p$ divides one factor. All of $a, b, c, d$ are less than $\sqrt p$, so $0 < ad + bc < 2p$ and $|ad - bc| < p$. If $p \mid ad - bc$ then $ad = bc$; because $\gcd(a, b) = 1$ (a common divisor would have square dividing $p$) we get $a \mid c$, and because $\gcd(c, d) = 1$ we get $c \mid a$; so $a = c$ and $b = d$. If $p \mid ad + bc$ then $ad + bc = p$ and the second identity of Lemma 7.2.1 gives $(ac - bd)^2 = p^2 - p^2 = 0$, so $ac = bd$; the same divisibility argument gives $a = d$ and $b = c$. In both cases $\{a, b\} = \{c, d\}$.

**23.** Lemma 7.2.3 shows a prime $q \equiv 3 \pmod 4$ dividing $n$ divides both $x$ and $y$; and if $4 \mid x^2 + y^2$ then $x, y$ are both even (squares are $0, 1 \pmod 4$).
```

## 7.2.10 Summary

The product identity $(a^2 + b^2)(c^2 + d^2) = (ac - bd)^2 + (ad + bc)^2$ shows that sums of two squares are closed under multiplication. A pigeonhole argument (Thue) shows that every prime $p \equiv 1 \pmod 4$ is a sum of two squares, because $-1$ is then a square modulo $p$. A prime $q \equiv 3 \pmod 4$ dividing $x^2 + y^2$ must divide both $x$ and $y$, so it appears to an even power. Together: $n$ is a sum of two squares **if and only if** every prime $\equiv 3 \pmod 4$ divides $n$ to an even power. The number of representations is $4(d_1(n) - d_3(n))$ (cited). On a pixel grid this means the possible distances are rare and heavily tied, so nearest-neighbor results can depend on the order of the data.

```{admonition} Say it out loud
:class: note
In 60 seconds, explain to a classmate why the primes $3, 7, 11$ can never divide $x^2 + y^2$ without dividing both $x$ and $y$, and say which earlier lecture's result about $-1$ the proof depends on.
```

*Parallel reading:* Burton, *Elementary Number Theory*, Chapter 13 (Section 13.2 Sums of Two Squares); Rosen, *Elementary Number Theory and Its Applications*, Chapter 11 (the sections on sums of squares; I could not confirm the section numbers, so check your edition).
