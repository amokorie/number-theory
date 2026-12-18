# 7.3 Sums of Four Squares

Lecture 7.2 showed that many integers are *not* sums of two squares. What if we allow more squares? Three squares still miss some integers ($7$, $15$, $23$, $28$, $31$, $\dots$), but **four squares always suffice**. This is Lagrange's theorem (1770), and its proof is a beautiful mix of three ideas we have already met: an algebraic identity (Euler's four-square identity, the analogue of the product formula of 7.2), a pigeonhole argument modulo a prime, and a descent that shrinks a multiplier until it reaches $1$. We then show, with an easy congruence argument, that numbers of the form $4^a(8b+7)$ are *never* sums of three squares, and we state (without proof) that these are the only exceptions. The data application: when you bin grid points by their **integer squared radius**, the number of empty bins depends on the dimension. In $2$ dimensions most bins are empty; in $3$ dimensions about one in six is empty; in $4$ dimensions **none** is empty, a direct consequence of Lagrange's theorem.

**Contents**

- 7.3.1 Euler's four-square identity
- 7.3.2 Lagrange's four-square theorem
- 7.3.3 Why four squares? Three squares and the exceptions
- 7.3.4 Do it by hand
- 7.3.5 Counterexamples and flawed proofs
- 7.3.6 Now do it in Python
- 7.3.7 Data science connection
- 7.3.8 Exercises
- 7.3.9 Summary

```{admonition} Objectives for this lecture
**You will understand:**

- why the product of two sums of four squares is a sum of four squares (Euler's identity) and why it reduces the theorem to primes;
- how a pigeonhole argument gives a multiple $mp$ of a prime $p$ as a sum of four squares with $m < p$;
- how a descent argument shows that the smallest such $m$ equals $1$;
- why numbers of the form $4^a(8b + 7)$ are not sums of three squares (and that the converse is Legendre's theorem, cited);
- what Jacobi's formula for the number of representations says (cited).

**You will be able to:**

- write a number as a sum of four squares by hand and by computer;
- carry out the descent step numerically on a given multiple $mp$;
- write two-column proofs of the lemmas and of Lagrange's theorem;
- decide whether $n$ is a sum of three squares from its factorization;
- explain how many bins of an integer radial profile are empty in dimensions $2$, $3$ and $4$.
```

## 7.3.1 Euler's four-square identity

We begin with a complex-number version, because its proof is a short calculation and it implies the integer identity.

```{admonition} Lemma 7.3.1 (Euler's four-square identity)
For complex numbers $\alpha, \beta, \gamma, \delta$:

$$\bigl(|\alpha|^2 + |\beta|^2\bigr)\bigl(|\gamma|^2 + |\delta|^2\bigr) = |\alpha\gamma - \beta\bar\delta|^2 + |\alpha\delta + \beta\bar\gamma|^2.$$

Consequently, for integers $a, b, c, d, x, y, z, w$:

$$(a^2 + b^2 + c^2 + d^2)(x^2 + y^2 + z^2 + w^2) = A^2 + B^2 + C^2 + D^2,$$

where

$$\begin{aligned} A &= ax - by - cz - dw, & B &= ay + bx + cw - dz,\\ C &= az - bw + cx + dy, & D &= aw + bz + dx - cy.\end{aligned}$$

```

*Two-column proof of the complex identity.*

| Step | Statement | Reason |
|---|---|---|
| 1 | $\vert u - v\vert ^2 = \vert u\vert ^2 + \vert v\vert ^2 - 2\operatorname{Re}(u\bar v)$ and $\vert u + v\vert ^2 = \vert u\vert ^2 + \vert v\vert ^2 + 2\operatorname{Re}(u\bar v)$ | Expand $\vert u \pm v\vert ^2 = (u \pm v)(\bar u \pm \bar v)$ |
| 2 | Take $u_1 = \alpha\gamma$, $v_1 = \beta\bar\delta$. Then $\vert u_1\vert ^2 = \vert \alpha\vert ^2\vert \gamma\vert ^2$, $\vert v_1\vert ^2 = \vert \beta\vert ^2\vert \delta\vert ^2$, and $u_1\bar v_1 = \alpha\gamma\bar\beta\delta$ | $\vert zw\vert  = \vert z\vert \vert w\vert $, $\vert \bar z\vert  = \vert z\vert $, $\bar{\bar\delta} = \delta$ |
| 3 | Take $u_2 = \alpha\delta$, $v_2 = \beta\bar\gamma$. Then $\vert u_2\vert ^2 = \vert \alpha\vert ^2\vert \delta\vert ^2$, $\vert v_2\vert ^2 = \vert \beta\vert ^2\vert \gamma\vert ^2$, and $u_2\bar v_2 = \alpha\delta\bar\beta\gamma$ | Same |
| 4 | $u_1\bar v_1 = u_2\bar v_2$ | Multiplication of complex numbers is commutative |
| 5 | Adding $\vert u_1 - v_1\vert ^2 + \vert u_2 + v_2\vert ^2$, the terms $-2\operatorname{Re}(u_1\bar v_1)$ and $+2\operatorname{Re}(u_2\bar v_2)$ cancel | Steps 1 and 4 |
| 6 | The sum is $\vert \alpha\vert ^2\vert \gamma\vert ^2 + \vert \beta\vert ^2\vert \delta\vert ^2 + \vert \alpha\vert ^2\vert \delta\vert ^2 + \vert \beta\vert ^2\vert \gamma\vert ^2 = (\vert \alpha\vert ^2 + \vert \beta\vert ^2)(\vert \gamma\vert ^2 + \vert \delta\vert ^2)$ | Steps 2, 3, 5; factor |

*The integer version.* Put $\alpha = a + bi$, $\beta = c + di$, $\gamma = x + yi$, $\delta = z + wi$. Then $\alpha\gamma - \beta\bar\delta = (ax - by - cz - dw) + (ay + bx + cw - dz)i$ and $\alpha\delta + \beta\bar\gamma = (az - bw + cx + dy) + (aw + bz + dx - cy)i$. Taking squared absolute values gives the stated identity. $\blacksquare$ (Section 7.3.6 also checks the identity on random integers.)

**Consequence.** If $m$ and $n$ are sums of four squares, so is $mn$. Since $1 = 1^2$, $2 = 1^2 + 1^2$, it is enough to prove Lagrange's theorem for **odd primes**.

## 7.3.2 Lagrange's four-square theorem

```{admonition} Lemma 7.3.2 (A multiple of $p$ as a sum of four squares)
Let $p$ be an odd prime. Then there are integers $x, y$ with $0 \le x, y \le \frac{p-1}{2}$ such that $x^2 + y^2 + 1 \equiv 0 \pmod p$. Hence $mp = x^2 + y^2 + 1^2 + 0^2$ for some integer $m$ with $1 \le m < p$.
```

*Two-column proof.* Let $h = (p - 1)/2$.

| Step | Statement | Reason |
|---|---|---|
| 1 | The $h + 1$ numbers $x^2$, $0 \le x \le h$, are pairwise incongruent modulo $p$ | If $x^2 \equiv x'^2$ with $x \ne x'$, then $p \mid (x - x')(x + x')$; but $0 < \vert x - x'\vert  < p$ and $0 < x + x' \le 2h < p$ |
| 2 | The $h + 1$ numbers $-1 - y^2$, $0 \le y \le h$, are pairwise incongruent modulo $p$ | Same argument applied to $y^2$ |
| 3 | The two lists together have $2(h + 1) = p + 1 > p$ numbers, so two of them are congruent modulo $p$ | Pigeonhole (only $p$ residue classes) |
| 4 | Two numbers from the same list are never congruent, so some $x^2 \equiv -1 - y^2 \pmod p$, i.e., $p \mid x^2 + y^2 + 1$ | Steps 1 to 3 |
| 5 | $x^2 + y^2 + 1 \le 2h^2 + 1 = \dfrac{(p-1)^2}{2} + 1 < p^2$ | $p \ge 3$ |
| 6 | So $x^2 + y^2 + 1 = mp$ with $m \ge 1$ and $m < p$ | Steps 4 and 5 |

```{admonition} Lemma 7.3.3 (Descent)
Let $p$ be an odd prime and let $m$ be the **smallest** positive integer such that $mp$ is a sum of four squares. Then $m = 1$.
```

*Two-column proof.* By Lemma 7.3.2, $m < p$. Write $mp = a^2 + b^2 + c^2 + d^2$ and suppose, for a contradiction, that $m > 1$.

| Step | Statement | Reason |
|---|---|---|
| 1 | **Case $m$ even.** Then $a^2 + b^2 + c^2 + d^2$ is even, so an even number of $a, b, c, d$ are odd. Renumber so that $a \equiv b$ and $c \equiv d \pmod 2$ | Parity of squares |
| 2 | $\dfrac{a + b}{2}, \dfrac{a - b}{2}, \dfrac{c + d}{2}, \dfrac{c - d}{2}$ are integers, and their squares sum to $\dfrac{a^2 + b^2}{2} + \dfrac{c^2 + d^2}{2} = \dfrac m2\,p$ | $\left(\frac{a + b}2\right)^2 + \left(\frac{a - b}2\right)^2 = \frac{a^2 + b^2}2$ |
| 3 | So $\frac m2 p$ is a sum of four squares with $\frac m2 < m$, contradicting minimality | Step 2 |
| 4 | **Case $m$ odd, $m \ge 3$.** Let $x, y, z, w$ be the *absolutely least residues* of $a, -b, -c, -d$ modulo $m$, i.e., $x \equiv a$, $y \equiv -b$, $z \equiv -c$, $w \equiv -d \pmod m$ and each has absolute value at most $(m-1)/2$ | $m$ is odd |
| 5 | $x^2 + y^2 + z^2 + w^2 \equiv a^2 + b^2 + c^2 + d^2 = mp \equiv 0 \pmod m$, so it equals $km$ for an integer $k \ge 0$ | Step 4 |
| 6 | $km \le 4\left(\dfrac{m-1}{2}\right)^2 < m^2$, so $k < m$ | Step 4 |
| 7 | $k \ne 0$ | If $k = 0$ then $x = y = z = w = 0$, so $m$ divides $a, b, c, d$, hence $m^2 \mid mp$, so $m \mid p$, impossible because $1 < m < p$ and $p$ is prime |
| 8 | By Lemma 7.3.1, $(mp)(km) = A^2 + B^2 + C^2 + D^2$ with $A = ax - by - cz - dw$ etc. | Euler's identity |
| 9 | $A \equiv a\cdot a - b(-b) - c(-c) - d(-d) = a^2 + b^2 + c^2 + d^2 \equiv 0 \pmod m$ | Step 4 |
| 10 | $B \equiv a(-b) + ba + c(-d) - d(-c) = 0$, $C \equiv a(-c) - b(-d) + ca + d(-b) = 0$, $D \equiv a(-d) + b(-c) + da - c(-b) = 0 \pmod m$ | Step 4: substitute $x \equiv a$, $y \equiv -b$, $z \equiv -c$, $w \equiv -d$ |
| 11 | So $A, B, C, D$ are divisible by $m$, and dividing step 8 by $m^2$ gives $kp = (A/m)^2 + (B/m)^2 + (C/m)^2 + (D/m)^2$ | Steps 8 to 10 |
| 12 | This is a smaller positive multiple ($0 < k < m$) of $p$ that is a sum of four squares, contradicting minimality | Steps 6, 7, 11 |
| 13 | Both cases contradict $m > 1$, so $m = 1$ | Steps 3 and 12 |

```{admonition} Theorem 7.3.4 (Lagrange's four-square theorem)
Every positive integer is a sum of four squares of integers (zero allowed).
```

*Proof.* $n = 1 = 1^2 + 0 + 0 + 0$. A prime $p = 2 = 1^2 + 1^2 + 0 + 0$ and an odd prime $p$ is a sum of four squares by Lemma 7.3.3. Every $n > 1$ is a product of primes, and the product of sums of four squares is a sum of four squares (Lemma 7.3.1). $\blacksquare$

The proof is **constructive**: starting from Lemma 7.3.2 and repeating the descent we obtain a representation of $p$, and Section 7.3.6 turns it into a program.

## 7.3.3 Why four squares? Three squares and the exceptions

Three squares are not enough: $7 = 4 + 1 + 1 + 1$ is not a sum of three squares. The reason is a congruence.

```{admonition} Theorem 7.3.5 (The easy half of Legendre's three-square theorem)
No integer of the form $4^a(8b + 7)$, with $a, b \ge 0$, is a sum of three squares.
```

*Two-column proof.*

| Step | Statement | Reason |
|---|---|---|
| 1 | Squares are congruent to $0, 1$ or $4$ modulo $8$ | Check $x = 0, \dots, 7$ |
| 2 | A sum of three of $\{0, 1, 4\}$ is congruent modulo $8$ to one of $0, 1, 2, 3, 4, 5, 6$ and never to $7$ | Check the $10$ combinations |
| 3 | So $a = 0$ is done: $8b + 7$ is not a sum of three squares | Steps 1 and 2 |
| 4 | Let $a \ge 1$ and suppose $x^2 + y^2 + z^2 = 4^a(8b + 7)$, which is divisible by $4$ | Hypothesis |
| 5 | Squares are $0$ or $1$ modulo $4$, so $x^2 + y^2 + z^2 \equiv 0 \pmod 4$ forces $x, y, z$ all even | Check the cases (the sum equals the number of odd terms modulo $4$) |
| 6 | Then $(x/2)^2 + (y/2)^2 + (z/2)^2 = 4^{a-1}(8b + 7)$ | Divide by $4$ |
| 7 | Repeating $a$ times we would write $8b + 7$ as a sum of three squares, contradicting Step 3 | Induction on $a$ |

**Legendre's three-square theorem** (cited, not proved here): *a positive integer is a sum of three squares if and only if it is **not** of the form $4^a(8b + 7)$.* The hard direction needs more machinery (quadratic forms; see Burton, Section 13.3, for the discussion and Rosen's chapter on sums of squares). We verify it by computer up to $10^5$ in Section 7.3.6.

**Jacobi's four-square formula** (cited, not proved): the number of ordered representations $n = a^2 + b^2 + c^2 + d^2$ with $a, b, c, d \in \mathbb Z$ is $r_4(n) = 8\sum_{d \mid n,\ 4 \nmid d} d$. We check this numerically for $n \le 1000$.

## 7.3.4 Do it by hand

**Example 7.3.1 (a power of 2 and small numbers).** $7 = 4 + 1 + 1 + 1$, $15 = 9 + 4 + 1 + 1$, $23 = 9 + 9 + 4 + 1$, $28 = 25 + 1 + 1 + 1$, $31 = 25 + 4 + 1 + 1$. These are exactly the numbers $\le 31$ that need all four squares: $7, 15, 23, 28, 31 = 8b + 7$ or $4(8b + 7)$ ($28 = 4\cdot 7$).

**Example 7.3.2 (the pigeonhole lemma for $p = 7$).** $h = 3$. The numbers $x^2 \bmod 7$ for $x = 0, 1, 2, 3$ are $0, 1, 4, 2$; the numbers $-1 - y^2 \bmod 7$ for $y = 0, 1, 2, 3$ are $6, 5, 2, 4$ (since $-1 \equiv 6$, $-2 \equiv 5$, $-5 \equiv 2$, $-10 \equiv 4$). The common value $2$ gives $x = 3$ ($9 \equiv 2$) and $y = 2$: $9 + 4 + 1 = 14 = 2\cdot 7$, so $m = 2$. Since $m$ is even, order the numbers $(3, 2, 1, 0)$ so that the two odd ones come first: $(3, 1, 2, 0)$. Then $\left(\frac{3 + 1}{2}, \frac{3 - 1}{2}, \frac{2 + 0}{2}, \frac{2 - 0}{2}\right) = (2, 1, 1, 1)$ and $4 + 1 + 1 + 1 = 7$.

**Example 7.3.3 (an odd multiplier, $p = 23$).** Lemma 7.3.2 gives $8^2 + 2^2 + 1^2 + 0^2 = 69 = 3\cdot 23$ (here $x = 8$ and $y = 2$ both lie in $[0, 11]$). Here $m = 3$ is odd and $(a, b, c, d) = (8, 2, 1, 0)$. The absolutely least residues modulo $3$ of $a, -b, -c, -d$ are $(x, y, z, w) = (-1, 1, -1, 0)$, with $x^2 + y^2 + z^2 + w^2 = 3 = 1\cdot 3$, so $k = 1$. Euler's identity gives $A = ax - by - cz - dw = -8 - 2 + 1 - 0 = -9$, $B = ay + bx + cw - dz = 8 - 2 + 0 - 0 = 6$, $C = az - bw + cx + dy = -8 - 0 - 1 + 0 = -9$, $D = aw + bz + dx - cy = 0 - 2 + 0 - 1 = -3$. All are divisible by $3$: $(A, B, C, D)/3 = (-3, 2, -3, -1)$ and $9 + 4 + 9 + 1 = 23$.

**Example 7.3.4 (the identity on numbers).** With $(a, b, c, d) = (1, 1, 1, 1)$ and $(x, y, z, w) = (2, 1, 0, 0)$: $A = ax - by - cz - dw = 2 - 1 - 0 - 0 = 1$; $B = ay + bx + cw - dz = 1 + 2 + 0 - 0 = 3$; $C = az - bw + cx + dy = 0 - 0 + 2 + 1 = 3$; $D = aw + bz + dx - cy = 0 + 0 + 2 - 1 = 1$. Check: $1 + 9 + 9 + 1 = 20 = 4\cdot 5 = (1 + 1 + 1 + 1)(4 + 1)$.

**Example 7.3.5 (which numbers need how many squares).** One square: $1, 4, 9, \dots$. Two squares: the numbers of Lecture 7.2. Three squares: all except $4^a(8b + 7)$. Four squares: all. For $n = 7$ the representation uses four *positive* squares.

```{admonition} Common Mistakes
:class: warning
**Believing that three squares suffice for everything.** $7, 15, 23, 28, 31$ need four.

**Forgetting zero.** $3 = 1 + 1 + 1 + 0$ uses three squares "with a zero". The theorem says four squares with zeros allowed.

**Using least positive residues in the descent.** Residues between $0$ and $m - 1$ can give $k \ge m$; the proof needs the absolutely least residues $|x| \le (m-1)/2$.

**Forgetting the $4^a$ in the exceptions.** $28 = 4\cdot 7$ is also not a sum of three squares; $8b + 7$ alone misses it.

**Misreading "the exceptions" as "the numbers $\equiv 7 \pmod 8$".** $4^a(8b + 7)$ includes $28, 60, 92, \dots$ and $112 = 16\cdot 7, \dots$ as well.
```

**Quick Check 1.** Write $7$ as a sum of four squares.

**Quick Check 2.** Write $15$ and $103$ as sums of four squares.

**Quick Check 3.** Is $28$ a sum of three squares? Is $29$?

**Quick Check 4.** Why can the descent use absolutely least residues $|x| \le (m - 1)/2$ when $m$ is odd?

```{admonition} Answers to Quick Checks
:class: dropdown
**1.** $4 + 1 + 1 + 1$.

**2.** $15 = 9 + 4 + 1 + 1$; $103 = 100 + 1 + 1 + 1$.

**3.** No: $28 = 4\cdot 7$. Yes: $29 = 25 + 4 + 0 = 5^2 + 2^2 + 0^2$.

**4.** For odd $m$ the integers $-(m-1)/2, \dots, (m-1)/2$ form a complete set of $m$ residues, so every integer has exactly one representative in that range. For even $m$ the residue $m/2$ would tie with $-m/2$; that case is handled separately by halving.
```

## 7.3.5 Counterexamples and flawed proofs

```{admonition} Where is the error?
A student writes the descent step as follows: *"Let $x, y, z, w$ be the least non-negative residues of $a, -b, -c, -d$ modulo $m$. Then $x^2 + y^2 + z^2 + w^2 = km$ with $k < m$."*

**What is wrong?** With residues in $\{0, \dots, m - 1\}$ the sum of four squares can be as large as $4(m - 1)^2$, which can exceed $m^2$, so $k < m$ is not guaranteed: for $m = 3$ and $(x, y, z, w) = (2, 2, 2, 0)$ the sum is $12 = 4\cdot 3$, so $k = 4 > m$. The argument needs $|x|, |y|, |z|, |w| < m/2$, so that the sum is less than $4\cdot m^2/4 = m^2$.
```

**Is it true?** "Every positive integer is a sum of at most three squares **or** of four positive squares." True but pointless: by Lagrange every integer is a sum of four squares with zeros allowed; "at most three nonzero squares" means one of the terms is zero.

**Is it true?** "If $m$ and $n$ are sums of three squares, so is $mn$." False: $3 = 1 + 1 + 1$ and $5 = 4 + 1 + 0$ are sums of three squares but $15 = 8 + 7$ is not.

## 7.3.6 Now do it in Python

```python
import math
import random
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def euler_product(q1, q2):
    """Lemma 7.3.1 with (x, y, z, w) = q2: returns (A, B, C, D)."""
    a, b, c, d = q1; x, y, z, w = q2
    return (a*x - b*y - c*z - d*w, a*y + b*x + c*w - d*z, a*z - b*w + c*x + d*y, a*w + b*z + d*x - c*y)

random.seed(7301)
ok = True
for _ in range(2000):
    q1 = [random.randint(-10**6, 10**6) for _ in range(4)]
    q2 = [random.randint(-10**6, 10**6) for _ in range(4)]
    ok &= sum(t * t for t in euler_product(q1, q2)) == sum(t * t for t in q1) * sum(t * t for t in q2)
print("Euler's identity holds on 2000 random integer 8-tuples:", ok)

def lemma_start(p):
    """Lemma 7.3.2: x, y in [0, (p-1)/2] with x^2 + y^2 + 1 = 0 (mod p)."""
    h = (p - 1) // 2
    seen = {}
    for x in range(h + 1): seen.setdefault(x * x % p, x)
    for y in range(h + 1):
        if (-1 - y * y) % p in seen: return seen[(-1 - y * y) % p], y

def four_squares_prime(p, trace=False):
    """The proof of Lagrange's theorem as an algorithm (Lemmas 7.3.2 and 7.3.3)."""
    if p == 2: return ((1, 1, 0, 0), [(1, (1, 1, 0, 0))]) if trace else (1, 1, 0, 0)
    x, y = lemma_start(p)
    q = [x, y, 1, 0]
    m = sum(t * t for t in q) // p
    steps = [(m, tuple(q))]
    while m > 1:
        if m % 2 == 0:                                   # even case: halve
            odd = [t for t in q if t % 2]; even = [t for t in q if t % 2 == 0]
            a, b, c, d = odd + even
            q = [(a + b) // 2, (a - b) // 2, (c + d) // 2, (c - d) // 2]; m //= 2
        else:                                            # odd case: absolutely least residues, then Euler
            h = (m - 1) // 2
            red = lambda t: ((t + h) % m) - h
            a, b, c, d = q
            r = [red(a), red(-b), red(-c), red(-d)]
            k = sum(t * t for t in r) // m
            q = [t // m for t in euler_product(q, r)]; m = k
        assert sum(t * t for t in q) == m * p
        steps.append((m, tuple(q)))
    return (tuple(q), steps) if trace else tuple(q)

def is_prime(n):
    return n > 1 and all(n % q for q in range(2, math.isqrt(n) + 1))

primes = [p for p in range(2, 10_000) if is_prime(p)]
bad = [p for p in primes if sum(t * t for t in four_squares_prime(p)) != p]
print("primes below 10^4:", len(primes), "| failures of the descent algorithm:", len(bad))
print("trace for p = 23:", four_squares_prime(23, trace=True)[1])
print("trace for p = 79:", four_squares_prime(79, trace=True)[1])
longest = max(len(four_squares_prime(p, trace=True)[1]) for p in primes)
print("most descent steps (including the start) needed for a prime below 10^4:", longest)

# Lagrange's theorem and Legendre's theorem by direct search, n <= 10^5
N = 100_000
def two_square_values(N):
    f = np.zeros(N + 1, dtype=bool)
    for x in range(math.isqrt(N) + 1):
        ys = np.arange(0, math.isqrt(N - x * x) + 1); f[x * x + ys * ys] = True
    return f
f2 = two_square_values(N)
S = np.flatnonzero(f2)
has3 = np.zeros(N + 1, dtype=bool)
for z in range(math.isqrt(N) + 1):
    has3[z * z + S[S <= N - z * z]] = True
has4 = np.zeros(N + 1, dtype=bool)
for s in S:
    has4[s + S[S <= N - s]] = True
exceptions = [n for n in range(1, N + 1) if not has3[n]]
def legendre_form(n):
    while n % 4 == 0: n //= 4
    return n % 8 == 7
print("n <= 10^5: every n is a sum of four squares:", bool(has4[1:].all()),
      "| numbers that are not sums of three squares:", len(exceptions),
      "| they are exactly 4^a(8b+7):", exceptions == [n for n in range(1, N + 1) if legendre_form(n)])
print("first exceptions:", exceptions[:12])

# Jacobi's formula r4(n) = 8 * sum of divisors d of n with 4 not dividing d, checked by direct count, n <= 1000
R = 40
rng = np.arange(-R, R + 1)
sq = rng ** 2
s2 = (sq[:, None] + sq[None, :]).ravel()
cnt2 = np.bincount(s2, minlength=2 * R * R + 1)
M = 1000
r4_direct = np.array([int(np.sum(cnt2[:n + 1] * cnt2[n::-1])) for n in range(M + 1)])
r4_formula = np.array([0] + [8 * sum(d for d in range(1, n + 1) if n % d == 0 and d % 4 != 0) for n in range(1, M + 1)])
print("Jacobi's formula matches the count for 1 <= n <= 1000:", bool(np.all(r4_direct[1:] == r4_formula[1:])),
      "| r4(7), r4(8), r4(28) =", [int(r4_direct[n]) for n in (7, 8, 28)])
```

The proof-as-algorithm works for every prime below $10^4$; the direct search confirms Lagrange's theorem and Legendre's description of the exceptions up to $10^5$; and Jacobi's formula matches the direct count up to $1000$.

## 7.3.7 Data science connection

**Radial profiles and empty bins.** A standard way to summarize an image (or a 3-D volume, or a spatio-temporal tensor) is a **radially averaged profile**: group the pixels by their integer squared distance $n = x^2 + y^2$ from the center (for the power spectrum of an image, the center is the zero frequency), and average the values in each group. The group $n$ is nonempty if and only if $n = x^2 + y^2$ has an integer solution. By Theorem 7.2.4 about $77\%$ of the integers $n \le 3\times 10^5$ are **not** sums of two squares, so most of the bins of the exact radial profile of a $2$-D image are empty. In $3$ dimensions the bin $n$ is empty exactly when $n = 4^a(8b + 7)$ (Legendre's theorem), so a fraction close to $\tfrac16$ (the density of these integers is $\tfrac18 + \tfrac1{32} + \cdots = \tfrac16$) is empty. In $4$ dimensions **no** bin is empty, by Lagrange's theorem.

We measure this on integer grids that are large enough that every bin up to a threshold is complete: a $255 \times 255$ image ($|x|, |y| \le 127$, bins up to $n = 127^2$), a $127^3$ volume ($|x|, |y|, |z| \le 63$, bins up to $63^2$), and a $31^4$ hypervolume ($|x_i| \le 15$, bins up to $15^2$). For a **real** image we also compute the radially averaged power spectrum: a $256 \times 256$ grayscale crop of Vincent van Gogh's *The Bedroom* (1889) from the Art Institute of Chicago (file `aic_bedroom_grayscale_256.xlsx`, sheet `pixels`; public-domain image released under CC0, details in the sheet `source`). We compute it once with exact bins $n = x^2 + y^2$ and once with bins $\lfloor r\rfloor$ (distance rounded down), which are never empty.

```python
def occupancy(dim, half):
    r = np.arange(-half, half + 1)
    n = np.zeros([1] * dim, dtype=np.int64)
    for axis in range(dim):
        shape = [1] * dim; shape[axis] = -1
        n = n + (r ** 2).reshape(shape)
    cnt = np.bincount(n.ravel(), minlength=half * half + 1)[:half * half + 1]
    return cnt[1:]                                         # bins 1..half^2 (complete)

occ = {d: occupancy(d, h) for d, h in [(1, 127), (2, 127), (3, 63), (4, 15)]}
for d, c in occ.items():
    print(f"dimension {d}: bins 1..{len(c)}, empty bins: {int((c == 0).sum())}, share empty: {(c == 0).mean():.4f}")
leg3 = np.array([legendre_form(n) for n in range(1, len(occ[3]) + 1)])
print("3-D empty bins are exactly the integers 4^a(8b+7):", bool(np.all((occ[3] == 0) == leg3)))
print("expected share of 4^a(8b+7) among integers (1/8 + 1/32 + ...): ", round(1 / 6, 4))

# radially averaged power spectrum of a real image: exact bins versus floor(r) bins
pix = pd.read_excel("../data/aic_bedroom_grayscale_256.xlsx", sheet_name="pixels").to_numpy(dtype=float)
size = pix.shape[0]                                   # 256 x 256 grayscale crop of Van Gogh's The Bedroom (AIC, CC0)
img = pix - pix.mean()
P = np.abs(np.fft.fftshift(np.fft.fft2(img))) ** 2
cx = np.arange(size) - size // 2
X, Y = np.meshgrid(cx, cx)
n2 = (X ** 2 + Y ** 2).ravel()
inside = n2 <= 127 ** 2
sums = np.bincount(n2[inside], weights=P.ravel()[inside], minlength=127 ** 2 + 1)
cnts = np.bincount(n2[inside], minlength=127 ** 2 + 1)
exact_n = np.flatnonzero(cnts > 0)
exact_mean = sums[exact_n] / cnts[exact_n]
rr = np.floor(np.sqrt(n2[inside])).astype(int)
flo_mean = np.bincount(rr, weights=P.ravel()[inside]) / np.bincount(rr)
print("exact squared-radius bins 1..16129 that are empty:", int((cnts[1:] == 0).sum()), "of", 127 ** 2,
      "| floor(r) bins empty:", int((np.bincount(rr)[1:] == 0).sum()), "of", 127)

fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
ax[0].bar([f"{d}-D" for d in occ], [(c == 0).mean() for c in occ.values()], color=["#8c8c8c", "#C44E52", "#DD8452", "#4C72B0"])
ax[0].axhline(1 / 6, color="gray", ls=":"); ax[0].set_ylabel("share of empty integer-radius bins")
ax[0].set_title("Empty bins by dimension (dotted: 1/6)")
sel = exact_n[exact_n <= 300]
ax[1].loglog(np.sqrt(sel), exact_mean[:len(sel)], ".", ms=5, color="#C44E52", label="exact bins n = x^2 + y^2 (gaps)")
ax[1].loglog(np.arange(1, 18) + 0.5, flo_mean[1:18], "-", color="#4C72B0", label="bins floor(r) (no gaps)")
ax[1].set_xlabel("radius r"); ax[1].set_ylabel("mean power"); ax[1].legend(fontsize=8); ax[1].set_title("Radial power spectrum of a painting")
plt.tight_layout(); plt.savefig("../figures/fig_7_3_bins.png", dpi=130)
```

<!-- output: bins -->
```text
dimension 1: bins 1..16129, empty bins: 16002, share empty: 0.9921
dimension 2: bins 1..16129, empty bins: 11838, share empty: 0.7340
dimension 3: bins 1..3969, empty bins: 660, share empty: 0.1663
dimension 4: bins 1..225, empty bins: 0, share empty: 0.0000
3-D empty bins are exactly the integers 4^a(8b+7): True
expected share of 4^a(8b+7) among integers (1/8 + 1/32 + ...):  0.1667
exact squared-radius bins 1..16129 that are empty: 11838 of 16129 | floor(r) bins empty: 0 of 127
```

![Figure 7.3](figures/fig_7_3_bins.png)

*Figure 7.3. Left: share of empty integer squared-radius bins in dimensions 1 to 4 (the dotted line is $1/6$). Right: the radially averaged power spectrum of a grayscale crop of Van Gogh's *The Bedroom* (Art Institute of Chicago, CC0), using exact squared-radius bins (red points; gaps where $n$ is not a sum of two squares) and bins of the form $\lfloor r\rfloor$ (blue line).*

**Reading the result.** (All numbers are computed.) The descent algorithm of Section 7.3.6 produced a valid representation for each of the $1{,}229$ primes below $10^4$, using at most $10$ steps counting the start (for $p = 79$ the multipliers go $14, 7, 3, 1$). A direct search confirmed that every $n \le 10^5$ is a sum of four squares, and that the $16{,}664$ integers $n \le 10^5$ that are not sums of three squares ($7, 15, 23, 28, 31, 39, 47, \dots$) are exactly the integers of the form $4^a(8b + 7)$. Jacobi's formula matched the direct count for $n \le 1000$ (for example $r_4(7) = 64$, $r_4(8) = 24$, $r_4(28) = 192$). In the radial-bin experiment, the share of empty integer squared-radius bins was $0.992$ in dimension $1$ (only perfect squares occur), $0.734$ in dimension $2$ ($11{,}838$ of $16{,}129$ bins), $0.1663$ in dimension $3$ ($660$ of $3{,}969$ bins, which are exactly the integers $4^a(8b + 7)$; the density $1/6 = 0.1667$ is the value for the infinite sequence), and $0$ in dimension $4$ ($0$ of $225$ bins). For the painting, $11{,}838$ of the exact squared-radius bins were empty (the same count as for the bare grid, since emptiness depends only on the grid, not on the pixel values), while all $127$ bins of the form $\lfloor r\rfloor$ were populated. The exact bins also have very different numbers of pixels (for example $n = 1$ has $4$ and $n = 25$ has $12$), which is part of why the red points scatter around the blue curve in Figure 7.3.

**Looking ahead.** Lecture 7.4 asks how many squares are needed if we require every square to be **positive** (nonzero), which pushes the count from four to five for all integers beyond a small threshold.

## 7.3.8 Exercises

### Quick Check

1. Write $7$ as a sum of four squares.
2. Write $15$ and $103$ as sums of four squares.
3. Is $28$ a sum of three squares? Is $29$?
4. Which of $12, 14, 21, 24$ are sums of three squares?

### Basic Practice

5. Write $2023$ as a sum of four squares.
6. Use Euler's identity with $(a, b, c, d) = (1, 1, 1, 1)$ and $(x, y, z, w) = (2, 1, 0, 0)$ to write $20$ as a sum of four squares, and check it.
7. Run Lemma 7.3.2 by hand for $p = 13$ and finish the descent to a representation of $13$.
8. Find all $n \le 50$ that are not sums of three squares.

### Intermediate Practice

9. Prove that a sum of three squares is never $\equiv 7 \pmod 8$.
10. Prove that $4^a(8b + 7)$ is not a sum of three squares (Theorem 7.3.5, in your own words).
11. Prove the claim in Step 1 of Lemma 7.3.2: the numbers $x^2$, $0 \le x \le (p - 1)/2$, are pairwise incongruent modulo $p$.
12. Prove that every integer of the form $8b + 7$ needs *four positive* squares in any representation as a sum of four squares.

### Conceptual Understanding

13. **Valid or invalid?** "$7$ is not a sum of three squares, so Lagrange's theorem cannot be improved from four squares to three." Decide.
14. **Is it true?** "If $m$ and $n$ are sums of three squares, so is $mn$." Decide.
15. **Counterexample or proof?** "Every positive integer is a sum of four squares at least one of which is $0$." Decide.
16. **Where is the error?** "Choose $x, y, z, w \in \{0, \dots, m - 1\}$ congruent to $a, -b, -c, -d$; then $x^2 + y^2 + z^2 + w^2 = km$ with $k < m$." Correct it.

### Python Practice

17. Verify Lagrange's theorem for all $n \le 10^5$ by search, and report how many $n$ need all four squares to be nonzero.
18. Run `four_squares_prime` for all primes below $10^5$ and report the largest number of descent steps.
19. Verify Legendre's three-square theorem for $n \le 10^6$.
20. Verify Jacobi's formula $r_4(n) = 8\sum_{d \mid n,\,4 \nmid d} d$ for $n \le 5{,}000$.

### Visualization Practice

21. Plot, for $R = 5, 10, \dots, 100$, the share of integers $n \le R^2$ that are sums of $1$, $2$, $3$ and $4$ squares.

### Challenge

22. Prove that infinitely many positive integers need exactly four squares.
23. Prove that if $n = a^2 + b^2 + c^2 + d^2$ then $2n$ and $4n$ are also sums of four squares, and give an explicit representation of each.

### Hints and Solutions

```{admonition} Solutions to Quick Check
:class: dropdown
1. $4 + 1 + 1 + 1$.
2. $15 = 9 + 4 + 1 + 1$; $103 = 100 + 1 + 1 + 1$.
3. $28 = 4\cdot 7$: no. $29 = 25 + 4 + 0$: yes.
4. $12 = 4 + 4 + 4$ yes; $14 = 9 + 4 + 1$ yes; $21 = 16 + 4 + 1$ yes; $24 = 4\cdot 6$: $6 = 4 + 1 + 1$, so $24 = 16 + 4 + 4$ yes.
```

```{admonition} Solutions to Basic Practice
:class: dropdown
5. $2023 = 1849 + 169 + 4 + 1 = 43^2 + 13^2 + 2^2 + 1^2$.
6. $A = 1$, $B = 3$, $C = 3$, $D = 1$ (Example 7.3.4); $1 + 9 + 9 + 1 = 20 = 4\cdot 5$.
7. $h = 6$. The numbers $x^2 \bmod 13$ for $x = 0, \dots, 6$ are $0, 1, 4, 9, 3, 12, 10$ and $-1 - y^2$ for $y = 0$ is $12$, so $x = 5$, $y = 0$: $25 + 0 + 1 = 26 = 2\cdot 13$, $m = 2$. Odd entries first: $(5, 1, 0, 0)$, then $\left(\frac{5 + 1}2, \frac{5 - 1}2, 0, 0\right) = (3, 2, 0, 0)$ and $9 + 4 = 13$.
8. $7, 15, 23, 28, 31, 39, 47$ (the list $4^a(8b + 7) \le 50$; confirm by running the code).
```

```{admonition} Solutions to Intermediate Practice
:class: dropdown
9. Squares are $0, 1, 4 \pmod 8$; sums of three have the possible residues $0, 1, 2, 3, 4, 5, 6$ and never $7$.
10. See Theorem 7.3.5: for $a = 0$ use Exercise 9; for $a \ge 1$ the equation forces all three numbers even and divides through by $4$.
11. If $x^2 \equiv x'^2$ with $0 \le x < x' \le (p - 1)/2$ then $p \mid (x' - x)(x' + x)$; both factors are positive and less than $p$ (since $x' + x \le p - 1$), contradicting that $p$ is prime.
12. If one of the four squares were $0$ then $8b + 7$ would be a sum of three squares, contradicting Exercise 9.
```

```{admonition} Solutions to Conceptual Understanding
:class: dropdown
13. Valid: $7 \equiv 7 \pmod 8$, so it is not a sum of three squares (Exercise 9). One counterexample is enough to show that "three squares always suffice" is false.
14. False: $3$ and $5$ are sums of three squares but $15 = 8 + 7$ is not.
15. False: $7$ needs four positive squares.
16. Use absolutely least residues $|x|, |y|, |z|, |w| \le (m - 1)/2$ so that the sum is below $m^2$ and $k < m$.
```

```{admonition} Hints for Python, Visualization, and Challenge problems
:class: dropdown
**17.** Reuse the arrays `has4` and compute a search for representations with all four terms positive.

**18.** Use `four_squares_prime(p, trace=True)` and take the length of the list of steps.

**19.** Reuse the two-squares-plus-square method of Section 7.3.6.

**20.** Reuse the convolution of counts in Section 7.3.6.

**21.** Use `two_square_values` and the arrays from Section 7.3.6, with thresholds $R^2$.

**22.** Use $8b + 7$ for $b = 0, 1, 2, \dots$ and Exercise 9.

**23.** Since $(a + b)^2 + (a - b)^2 = 2a^2 + 2b^2$, we get $2n = (a + b)^2 + (a - b)^2 + (c + d)^2 + (c - d)^2$. And $4n = (2a)^2 + (2b)^2 + (2c)^2 + (2d)^2$.
```

## 7.3.9 Summary

Euler's identity makes the set of sums of four squares closed under multiplication, so it is enough to treat primes. For an odd prime $p$, a pigeonhole argument produces a multiple $mp$ with $m < p$ that is a sum of four squares, and a descent (halving when $m$ is even, Euler's identity with absolutely least residues when $m$ is odd) shows that the smallest such $m$ is $1$. Hence **every positive integer is a sum of four squares**. Numbers of the form $4^a(8b + 7)$ are never sums of three squares (an easy congruence argument), and by Legendre's theorem (cited) they are the only ones. For data on integer grids this means the integer squared-radius bins are mostly empty in 2-D, about one-sixth empty in 3-D, and never empty in 4-D.

```{admonition} Say it out loud
:class: note
In 60 seconds, explain to a classmate why the descent in the proof of Lagrange's theorem has to stop at $m = 1$, naming the two cases (even $m$ and odd $m$) and what decreases in each.
```

*Parallel reading:* Burton, *Elementary Number Theory*, Chapter 13 (Section 13.3 Sums of More Than Two Squares; Section 13.1 Joseph Louis Lagrange for historical background); Rosen, *Elementary Number Theory and Its Applications*, Chapter 11 (the sections on sums of squares; I could not confirm the section numbers, so check your edition).
