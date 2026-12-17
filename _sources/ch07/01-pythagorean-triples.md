# 7.1 Pythagorean Triples

A **Diophantine equation** asks for *integer* solutions of a polynomial equation. The oldest one is $x^2 + y^2 = z^2$: which right triangles have three whole-number sides? The triples $(3, 4, 5)$ and $(5, 12, 13)$ are familiar, and this lecture shows that **every** solution can be written down by one formula with two integer parameters. We prove the formula (a model of how factoring and unique factorization solve an equation), we use it to prove that the neighboring equation $x^4 + y^4 = z^2$ has **no** solutions in positive integers (Fermat's method of infinite descent), and we compute with it. The data application: points on a pixel grid can be rotated *exactly*, with integer arithmetic only, when $\cos\theta$ and $\sin\theta$ come from a Pythagorean triple. Floating-point rotations by the same angle drift away from the truth.

**Contents**

- 7.1.1 Pythagorean triples
- 7.1.2 The parametrization of primitive triples
- 7.1.3 Fermat's descent: $x^4 + y^4 = z^2$
- 7.1.4 Do it by hand
- 7.1.5 Counterexamples and flawed proofs
- 7.1.6 Now do it in Python
- 7.1.7 Data science connection
- 7.1.8 Exercises
- 7.1.9 Summary

```{admonition} Objectives for this lecture
**You will understand:**

- what a Pythagorean triple and a *primitive* Pythagorean triple are, and why every triple is a multiple of a primitive one;
- why exactly one leg of a primitive triple is even and the hypotenuse is odd;
- why $(m^2 - n^2,\; 2mn,\; m^2 + n^2)$ with $m > n > 0$, $\gcd(m, n) = 1$ and $m \not\equiv n \pmod 2$ produces **all** primitive triples, each exactly once;
- how a proof by infinite descent shows that an equation has no solutions;
- how a rational point on the unit circle gives an exact rotation of integer points.

**You will be able to:**

- generate primitive triples from $(m, n)$ and recover $(m, n)$ from a given triple;
- list all triples containing a given number as a leg;
- write a two-column proof of the parametrization theorem and of the non-existence theorem;
- decide with a counterexample whether claims such as "every integer greater than 2 is a leg of a Pythagorean triple" or "the hypotenuse of a primitive triple can be even" are true;
- generate triples in Python, verify the parametrization against a brute-force search, and rotate lattice points exactly.
```

## 7.1.1 Pythagorean triples

```{admonition} Definition 7.1.1 (Pythagorean triple)
A **Pythagorean triple** is a triple of positive integers $(a, b, c)$ with $a^2 + b^2 = c^2$. It is **primitive** if $\gcd(a, b) = 1$.
```

If $(a, b, c)$ is a triple and $k \ge 1$, then $(ka, kb, kc)$ is a triple (multiply the equation by $k^2$). Conversely, if $d = \gcd(a, b)$ then $d^2 \mid c^2$, so $d \mid c$ and $(a/d, b/d, c/d)$ is a primitive triple. So **every triple is a positive integer multiple of a primitive triple**, and it is enough to describe the primitive ones.

```{admonition} Lemma 7.1.2 (Coprimality inside a primitive triple)
If $(a, b, c)$ is primitive, then $\gcd(a, c) = \gcd(b, c) = 1$.
```

*Two-column proof.*

| Step | Statement | Reason |
|---|---|---|
| 1 | Suppose a prime $p$ divides both $a$ and $c$ | Assume the opposite |
| 2 | Then $p \mid c^2 - a^2 = b^2$ | $b^2 = c^2 - a^2$ |
| 3 | So $p \mid b$ | $p$ prime (Euclid's Lemma) |
| 4 | Then $p \mid \gcd(a, b) = 1$, a contradiction | Steps 1 and 3 |
| 5 | The case $\gcd(b, c)$ is the same with $a$ and $b$ exchanged | Symmetry |

```{admonition} Lemma 7.1.3 (Coprime factors of a square)
If $u, v$ are positive integers with $\gcd(u, v) = 1$ and $uv$ is a perfect square, then $u$ and $v$ are both perfect squares.
```

*Two-column proof.*

| Step | Statement | Reason |
|---|---|---|
| 1 | Let $uv = w^2$. For a prime $p$ write $v_p(\cdot)$ for the exponent of $p$ | Unique factorization |
| 2 | $v_p(u) + v_p(v) = 2v_p(w)$, which is even | Exponents add in a product |
| 3 | At most one of $v_p(u), v_p(v)$ is nonzero | $\gcd(u, v) = 1$ |
| 4 | So whichever is nonzero equals $2v_p(w)$, hence is even | Steps 2 and 3 |
| 5 | Every prime appears in $u$ and in $v$ with an even exponent, so both are squares | Step 4, unique factorization |

## 7.1.2 The parametrization of primitive triples

```{admonition} Theorem 7.1.4 (Primitive Pythagorean triples)
Let $a, b, c$ be positive integers with $a^2 + b^2 = c^2$ and $\gcd(a, b) = 1$, with $b$ even. (Exactly one of $a, b$ is even, so this is only a naming convention.) Then there are integers $m > n > 0$ with $\gcd(m, n) = 1$ and $m \not\equiv n \pmod 2$ such that

$$a = m^2 - n^2, \qquad b = 2mn, \qquad c = m^2 + n^2.$$

Conversely, every such pair $(m, n)$ gives a primitive Pythagorean triple, and distinct pairs give distinct triples.
```

*Two-column proof of the first statement.*

| Step | Statement | Reason |
|---|---|---|
| 1 | $a, b$ are not both even | $\gcd(a, b) = 1$ |
| 2 | $a, b$ are not both odd | Then $c^2 = a^2 + b^2 \equiv 2 \pmod 4$, but squares are $0$ or $1 \pmod 4$ |
| 3 | So exactly one of $a, b$ is even; take $b$ even, $a$ odd, and $c$ odd | Steps 1, 2; $c^2 = a^2 + b^2$ is odd |
| 4 | $b^2 = c^2 - a^2 = (c - a)(c + a)$, and $c \pm a$ are even | Factor; $c, a$ both odd |
| 5 | Put $u = \dfrac{c + a}{2}$ and $v = \dfrac{c - a}{2}$, positive integers with $\left(\dfrac b2\right)^2 = uv$ | Divide step 4 by 4; $c > a$ |
| 6 | $\gcd(u, v) = 1$ | If $d \mid u, v$ then $d \mid u + v = c$ and $d \mid u - v = a$, so $d \mid \gcd(a, c) = 1$ (Lemma 7.1.2) |
| 7 | $u = m^2$ and $v = n^2$ for positive integers $m, n$ | Step 5, 6 and Lemma 7.1.3 |
| 8 | $c = u + v = m^2 + n^2$, $a = u - v = m^2 - n^2$, and $(b/2)^2 = m^2n^2$ so $b = 2mn$ | Solve for $c, a$; take roots |
| 9 | $m > n$ since $a > 0$; $\gcd(m, n) = 1$ since $\gcd(u, v) = 1$ | Steps 5, 6 |
| 10 | $m, n$ have opposite parity | $c = m^2 + n^2$ is odd |

*Proof of the converse.* Given $m > n > 0$, $\gcd(m, n) = 1$, opposite parity, put $a = m^2 - n^2$, $b = 2mn$, $c = m^2 + n^2$. The identity $(m^2 - n^2)^2 + (2mn)^2 = (m^2 + n^2)^2$ expands to $m^4 + 2m^2n^2 + n^4$ on both sides. Primitivity: $a$ is odd (opposite parity), so a common prime $p$ of $a$ and $b = 2mn$ is odd and divides $m$ or $n$. If $p \mid m$, then $p \mid m^2 - a = n^2$, so $p \mid n$; if $p \mid n$, then $p \mid a + n^2 = m^2$, so $p \mid m$. Either way $p \mid \gcd(m, n) = 1$, a contradiction. Distinct pairs give distinct triples because $m^2 = (c + a)/2$ and $n^2 = (c - a)/2$ are recovered from the triple. $\blacksquare$

**Remark (why parity matters).** Taking $m, n$ both odd gives $a, b, c$ all even, hence a non-primitive triple ($m = 3$, $n = 1$ gives $(8, 6, 10)$). Taking $\gcd(m, n) > 1$ gives a multiple of a smaller triple.

**Geometric meaning.** Dividing $a^2 + b^2 = c^2$ by $c^2$ gives a point $(a/c,\, b/c)$ with *rational* coordinates on the unit circle. The parametrization says these are the points $\left(\dfrac{1 - t^2}{1 + t^2}, \dfrac{2t}{1 + t^2}\right)$ with $t = n/m$ rational. So rational points on the circle correspond to rational numbers $t$, the same idea that parametrizes the circle by the slope of a line through $(-1, 0)$.

## 7.1.3 Fermat's descent: $x^4 + y^4 = z^2$

```{admonition} Theorem 7.1.5 (Fermat)
There are no positive integers $x, y, z$ with $x^4 + y^4 = z^2$.
```

*Idea.* Assume a solution exists, take one with the smallest possible $z$, and use Theorem 7.1.4 twice to build a solution with a strictly smaller $z$. This contradicts the choice of $z$. This is called **infinite descent**: a positive integer cannot decrease forever.

*Two-column proof.*

| Step | Statement | Reason |
|---|---|---|
| 1 | Suppose solutions exist; choose one with $z$ minimal | Well-ordering |
| 2 | $\gcd(x, y) = 1$ | If a prime $p$ divides $x$ and $y$ then $p^4 \mid z^2$, so $p^2 \mid z$, and $(x/p, y/p, z/p^2)$ is a solution with smaller $z$ |
| 3 | $(x^2, y^2, z)$ is a primitive triple; relabel so $y^2$ is the even leg | Step 2 and Theorem 7.1.4 |
| 4 | $x^2 = m^2 - n^2$, $y^2 = 2mn$, $z = m^2 + n^2$ with $m > n > 0$, $\gcd(m, n) = 1$, opposite parity | Theorem 7.1.4 |
| 5 | $x^2 + n^2 = m^2$ with $\gcd(x, n) = 1$ | Step 4; a common prime of $x$ and $n$ divides $m^2$, hence $m$ |
| 6 | $x$ is odd, and $n$ is even | $x^2 = m^2 - n^2$ is odd (leg of a primitive triple); if $n$ were odd, $m$ even, then $x^2 \equiv 0 - 1 \equiv 3 \pmod 4$, impossible |
| 7 | $(x, n, m)$ is a primitive triple with $n$ even, so $x = r^2 - s^2$, $n = 2rs$, $m = r^2 + s^2$, $r > s > 0$, $\gcd(r, s) = 1$ | Theorem 7.1.4 |
| 8 | $\left(\dfrac y2\right)^2 = m \cdot \dfrac n2 = m\,r\,s$ | $y^2 = 2mn = 4m\,rs$ |
| 9 | $m, r, s$ are pairwise coprime | $\gcd(r, s) = 1$; a prime dividing $r$ and $m = r^2 + s^2$ divides $s^2$, so $s$; likewise for $s$ and $m$ |
| 10 | $m = w^2$, $r = u^2$, $s = v^2$ for positive integers $w, u, v$ | Step 8, 9 and Lemma 7.1.3 (applied twice) |
| 11 | $w^2 = m = r^2 + s^2 = u^4 + v^4$, so $(u, v, w)$ is a solution | Step 7, 10 |
| 12 | $w \le w^2 = m < m^2 + n^2 = z$ | $n > 0$ and $m \ge 1$ |
| 13 | This solution has $w < z$, contradicting the minimality of $z$. Hence no solution exists | Steps 1, 11, 12 |

**Corollary 7.1.6.** The equation $x^4 + y^4 = w^4$ has no solutions in positive integers. (If $(x, y, w)$ were a solution, then $(x, y, w^2)$ would solve $x^4 + y^4 = z^2$.) This is the case $n = 4$ of Fermat's Last Theorem; the cases $n = 3$ and $n \ge 5$ are much harder, and the general theorem was proved by Wiles (1995) and is **cited here, not proved**.

## 7.1.4 Do it by hand

**Example 7.1.1 (generating triples).** Take all $(m, n)$ with $m > n > 0$, coprime and of opposite parity, $m \le 5$:

| $(m, n)$ | $a = m^2 - n^2$ | $b = 2mn$ | $c = m^2 + n^2$ |
|---|---|---|---|
| $(2, 1)$ | 3 | 4 | 5 |
| $(3, 2)$ | 5 | 12 | 13 |
| $(4, 1)$ | 15 | 8 | 17 |
| $(4, 3)$ | 7 | 24 | 25 |
| $(5, 2)$ | 21 | 20 | 29 |
| $(5, 4)$ | 9 | 40 | 41 |

The pair $(3, 1)$ is excluded (both odd; it gives $(8, 6, 10) = 2(4, 3, 5)$) and so is $(4, 2)$ (not coprime; it gives $(12, 16, 20) = 4(3, 4, 5)$).

**Example 7.1.2 (recovering $(m, n)$).** For $(20, 21, 29)$: $c = 29$, $a = 21$ is odd, $b = 20$ is even. $m^2 = (c + a)/2 = 25$, $n^2 = (c - a)/2 = 4$, so $(m, n) = (5, 2)$, and indeed $2mn = 20$.

**Example 7.1.3 (all triples with a leg equal to 12).** Every triple is $k$ times a primitive one. If $12 = k\cdot b$ with $b = 2mn$ the even leg of a primitive triple: $kmn = 6$ with $m > n$ coprime of opposite parity gives $(m, n, k) = (6, 1, 1)$, $(3, 2, 1)$, $(2, 1, 3)$, i.e., $(35, 12, 37)$, $(5, 12, 13)$, $(9, 12, 15)$. If $12 = k\cdot a$ with $a = m^2 - n^2$ odd: $a \mid 12$ forces $a \in \{1, 3\}$ and only $a = 3$ occurs ($m = 2$, $n = 1$), with $k = 4$: $(12, 16, 20)$. So there are exactly four triples with a leg of $12$ (checked by computer in Section 7.1.6).

**Example 7.1.4 (a leg that never occurs primitively).** In a primitive triple the even leg is $2mn$, so it is divisible by $4$ (one of $m, n$ is even). Hence the even leg of a primitive triple is a multiple of $4$; the number $2$ is never a leg of a Pythagorean triple at all ($a^2 + 4 = c^2$ gives $(c - a)(c + a) = 4$, so $c - a = c + a = 2$, $a = 0$).

```{admonition} Common Mistakes
:class: warning
**Forgetting the conditions on $(m, n)$.** The formulas give a Pythagorean triple for *every* $m > n > 0$, but a *primitive* one only when $\gcd(m, n) = 1$ and $m, n$ have opposite parity.

**Believing the hypotenuse of a primitive triple can be even.** It is $m^2 + n^2$ with opposite parity, so it is odd.

**Believing every primitive triple has $a = m^2 - n^2$ as its *smaller* leg.** For $(m, n) = (4, 1)$ we get $a = 15 > b = 8$. The even leg is not always the shorter one.

**Dropping the ordering $m > n$.** Without it the formula gives a negative leg (swapping $m$ and $n$ changes the sign of $a$).

**Treating "no solutions" proofs as a search.** Theorem 7.1.5 is a proof for *all* sizes; a computer search only supports it up to its bound.
```

**Quick Check 1.** Which triple comes from $(m, n) = (7, 2)$?

**Quick Check 2.** Is $(9, 12, 15)$ primitive? Which $(m, n)$ gives $(3, 4, 5)$?

**Quick Check 3.** Can the hypotenuse of a primitive triple be $65$? $(m, n)$?

```{admonition} Answers to Quick Checks
:class: dropdown
**1.** $a = 49 - 4 = 45$, $b = 28$, $c = 53$: $(45, 28, 53)$. Check: $45^2 + 28^2 = 2025 + 784 = 2809 = 53^2$.

**2.** No: $\gcd(9, 12) = 3$; it is $3\cdot(3, 4, 5)$. $(3, 4, 5)$ comes from $(m, n) = (2, 1)$.

**3.** Yes: $65 = m^2 + n^2$ with $(m, n) = (8, 1)$ gives $(63, 16, 65)$ and $(7, 4)$ gives $(33, 56, 65)$. Both pairs are coprime with opposite parity.
```

## 7.1.5 Counterexamples and flawed proofs

```{admonition} Is the argument correct?
A student argues: *"Every integer $a \ge 3$ is a leg of some Pythagorean triple. If $a$ is odd, take $b = (a^2 - 1)/2$ and $c = (a^2 + 1)/2$. If $a$ is even, take $b = a^2/4 - 1$ and $c = a^2/4 + 1$."*

**Yes, the argument is correct.** Both formulas work: in the odd case $c - b = 1$ and $c + b = a^2$, so $c^2 - b^2 = a^2$; in the even case $c - b = 2$ and $c + b = a^2/2$, so again $c^2 - b^2 = a^2$. (For $a = 3$ the odd formula gives $(3, 4, 5)$; for $a = 4$ the even formula gives $b = 3$, $c = 5$.) The *mistake to avoid* is to read the claim as being about **primitive** triples: for even $a$ the formula gives a primitive triple only when $4 \mid a$ ($a = 6$ gives $b = 8$, $c = 10$, which is not primitive). Also $a = 1, 2$ are not legs of any triple, which is why the claim starts at $3$.
```

**Is it true?** "If $(a, b, c)$ is a Pythagorean triple, then $60 \mid abc$." True (a classical fact); it can be proved by checking divisibility by $3$, $4$ and $5$ separately with residues (Exercise 17 asks for the argument modulo 3), and we verify it for all triples with $c \le 1{,}000$ in Python.

**Is it true?** "The equation $x^2 + y^2 = z^2$ has no solutions with $x = y$." True: $2x^2 = z^2$ would make $\sqrt 2 = z/x$ rational (Lecture 6.1).

## 7.1.6 Now do it in Python

```python
import math
import random
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def primitive_triples(N):
    """All primitive triples with hypotenuse <= N, as (a, b, c, m, n) with a < b."""
    out = []
    m = 2
    while m * m + 1 <= N:
        for n in range(1, m):
            if (m - n) % 2 == 1 and math.gcd(m, n) == 1:
                c = m * m + n * n
                if c <= N:
                    a, b = m * m - n * n, 2 * m * n
                    out.append((min(a, b), max(a, b), c, m, n))
        m += 1
    return out

def brute_primitive(N):
    return sorted((a, b, math.isqrt(a * a + b * b))
                  for a in range(1, N) for b in range(a + 1, N)
                  if math.gcd(a, b) == 1 and math.isqrt(a * a + b * b) ** 2 == a * a + b * b
                  and math.isqrt(a * a + b * b) <= N)

# Theorem 7.1.4: compare with brute force for hypotenuse <= 300
formula = sorted((a, b, c) for a, b, c, m, n in primitive_triples(300))
brute = brute_primitive(300)
print("primitive triples with c <= 300:", len(formula), "| formula == brute force:", formula == brute)
print("distinct (m, n) -> distinct triples:", len({(m, n) for *_, m, n in primitive_triples(300)}) == len(formula))
print("first ten:", formula[:10])

# Example 7.1.3: all triples (not necessarily primitive) with a leg equal to 12
legs12 = sorted({(min(12, b), max(12, b), math.isqrt(144 + b * b)) for b in range(1, 2000)
                 if math.isqrt(144 + b * b) ** 2 == 144 + b * b})
print("triples with a leg equal to 12:", legs12)

# Is it true? 60 | abc for every triple with c <= 1000 (all triples = multiples of primitive ones)
bad = [(a, b, c) for a, b, c, *_ in primitive_triples(1000)
       for k in range(1, 1000 // c + 1) if (k**3 * a * b * c) % 60]
print("triples with c <= 1000 where 60 does not divide abc:", len(bad))
print("parity facts: hypotenuse always odd:", all(c % 2 == 1 for a, b, c, *_ in primitive_triples(2000)),
      "| even leg multiple of 4:", all(max(a, b) % 4 == 0 or min(a, b) % 4 == 0 for a, b, *_ in primitive_triples(2000)))

# Theorem 7.1.5: no x^4 + y^4 = z^2 for 1 <= x <= y <= 3000 (a search supports it up to that bound; the theorem proves all sizes)
xs = np.arange(1, 3001, dtype=np.int64)
found = 0
for x in range(1, 3001):
    s = x**4 + xs[x - 1:]**4
    r = np.rint(np.sqrt(s.astype(np.float64))).astype(np.int64)
    found += int(np.sum(r * r == s))
print("solutions of x^4 + y^4 = z^2 with x <= y <= 3000:", found)
```

The formulas agree with a brute-force search; every triple checked has an odd hypotenuse and an even leg divisible by $4$; the product $abc$ is always divisible by $60$ in the range tested; and the descent theorem is consistent with a search to $3{,}000$. (A search can never prove non-existence; the descent proof does.)

## 7.1.7 Data science connection

**Exact rotation of integer coordinates.** Data scientists rotate points all the time: aligning images, augmenting data, changing coordinates. With an arbitrary angle $\theta$ the matrix entries $\cos\theta, \sin\theta$ are irrational, so a computer stores approximations and each rotation introduces a tiny error. But if $(a, b, c)$ is a Pythagorean triple, then $\cos\theta = a/c$ and $\sin\theta = b/c$ are **rational**, and rotation by $\theta$ of the integer point $(x, y)$ is

$$\left(\frac{ax - by}{c},\ \frac{bx + ay}{c}\right),$$

a computation with integers and one exact division. Equivalently, treat the point as the complex number $z = x + iy$ and the rotation as multiplication by $(a + ib)/c$; since $a + ib$ has squared absolute value $c^2$, the rotation $z \mapsto (a + ib)z/c$ preserves lengths exactly. The matrix $\begin{pmatrix} a & -b \\ b & a\end{pmatrix}$ scales every length by exactly $c$, and applying it and then its transpose multiplies the original point by $c^2$: no information is lost.

We use *simulated* data: 5,000 pixel coordinates drawn uniformly from $\{-1000, \dots, 1000\}^2$ (seed 7101). We compare (1) a float rotation by $\theta = \operatorname{atan2}(b, a)$ followed by a float rotation by $-\theta$ against the original, (2) the exact integer version, and (3) what share of integer points land on integer points after one exact rotation. We also repeat the rotation $k$ times and compare the length of the float result with the exactly known length.

```python
rg = np.random.default_rng(7101)
pts = rg.integers(-1000, 1001, size=(5000, 2))
rows = []
for (a, b, c) in [(3, 4, 5), (5, 12, 13), (8, 15, 17), (20, 21, 29), (119, 120, 169), (4059, 4060, 5741)]:
    assert a * a + b * b == c * c
    th = math.atan2(b, a)
    R = np.array([[math.cos(th), -math.sin(th)], [math.sin(th), math.cos(th)]])
    fwd = pts @ R.T
    back = fwd @ R                                              # rotate by -theta
    float_exact_return = float(np.mean(np.all(back == pts, axis=1)))
    max_err = float(np.max(np.abs(back - pts)))
    M = np.array([[a, -b], [b, a]], dtype=np.int64)
    scaled = pts @ M.T                                          # c times the rotated point
    exact_back = scaled @ M                                     # c^2 times the original point
    ok_exact = bool(np.all(exact_back == c * c * pts))
    on_lattice = float(np.mean(np.all(scaled % c == 0, axis=1)))
    rows.append((c, float_exact_return, max_err, ok_exact, on_lattice, 1 / c))
rot = pd.DataFrame(rows, columns=["c", "float_return_exact", "float_max_error", "int_exact", "share_on_lattice", "1/c"])
print(rot.to_string(index=False, float_format=lambda v: f"{v:.3g}"))

# repeated rotation: exact integer power of (3 + 4i) against a float complex product
ks = [10, 100, 1000, 10_000, 100_000, 1_000_000]
w = complex(0.6, 0.8)
z = complex(1.0, 0.0)
float_norm_err = {}
step = 0
for k in range(1, ks[-1] + 1):
    z *= w
    if k in ks: float_norm_err[k] = abs(abs(z) - 1.0)
exact = {}
for k in [10, 100, 1000]:
    re, im = 1, 0
    for _ in range(k):
        re, im = 3 * re - 4 * im, 4 * re + 3 * im
    exact[k] = re * re + im * im == 25 ** k                     # |(3+4i)^k|^2 = 5^(2k), exactly
print("float |z_k| - 1 after k rotations:", {k: f"{v:.2e}" for k, v in float_norm_err.items()})
print("exact integer check |(3+4i)^k|^2 == 25^k:", exact)

# how many rational angles are available? primitive triples with hypotenuse <= N against N / (2 pi)
Ns = [10**2, 10**3, 10**4, 10**5, 10**6]
cnt = [len(primitive_triples(N)) for N in Ns]
print({N: (c_, round(c_ / (N / (2 * math.pi)), 3)) for N, c_ in zip(Ns, cnt)})

fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
kk = sorted(float_norm_err)
ax[0].loglog(kk, [max(float_norm_err[k], 1e-17) for k in kk], "o-", color="#C44E52", label="float rotation by (0.6 + 0.8i)")
ax[0].axhline(1e-17, color="#4C72B0", ls="--", label="exact integer rotation: error 0 (drawn at 1e-17)")
ax[0].set_xlabel("number of repeated rotations k"); ax[0].set_ylabel("| |z_k| - 1 |"); ax[0].legend(fontsize=8)
ax[0].set_title("Float drift versus exact rotation")
ax[1].semilogx(Ns, [c_ / (N / (2 * math.pi)) for c_, N in zip(cnt, Ns)], "o-", color="#4C72B0")
ax[1].axhline(1, color="gray", ls=":")
ax[1].set_xlabel("N (largest hypotenuse)"); ax[1].set_ylabel("primitive triples / (N / 2 pi)")
ax[1].set_title("How many exact rotation angles are there?")
plt.tight_layout(); plt.savefig("../figures/fig_7_1_rotation.png", dpi=130)
```

![Figure 7.1](figures/fig_7_1_rotation.png)

*Figure 7.1. Left: size error of a float rotation repeated $k$ times, against the exact integer computation (error exactly zero). Right: the number of primitive triples with hypotenuse at most $N$, divided by $N/(2\pi)$.*

**Reading the result.** A float round trip by the angle of any of the six triples returns the original integer point exactly for only about 21% to 40% of the points (the share varies by angle), and the largest error is $2.27\times 10^{-13}$ for every angle, which is two floating-point spacings for coordinates near 1000. The integer version returned $c^2$ times the original point for every point and every triple (`int_exact` is `True` in all six rows). For one exact rotation the share of lattice points that land on lattice points is close to $1/c$ in this sample (for $c = 5$: $0.194$ against $0.2$; for $c = 13$: $0.078$ against $0.077$; for $c = 5741$ the expected number of points is below one, so $0.0002$ is one point), so exact rotation keeps a sub-lattice and the integer method is best used for the scaled version. Repeating the float rotation by $0.6 + 0.8i$ makes the length drift from $1$ by $4.4\times 10^{-16}$ after 10 steps and $2.35\times 10^{-11}$ after $10^6$ steps, roughly in proportion to the number of steps, while the integer computation $|(3 + 4i)^k|^2 = 25^k$ checked exactly for $k = 10, 100, 1000$. Finally, the number of primitive triples with hypotenuse at most $N$ was $16, 158, 1593, 15919, 159139$ for $N = 10^2, \dots, 10^6$, which is within $0.7\%$ of $N/(2\pi)$ for every $N$ tested (ratios $1.005, 0.993, 1.001, 1.000, 1.000$). The asymptotic $N/(2\pi)$ is a classical result I am quoting from memory (attributed to D. N. Lehmer); the computation supports it but does not prove it.

**Looking ahead.** Lecture 7.2 asks which integers are sums of **two** squares, and the answer uses the Gaussian integers $a + bi$ that appeared here: $a^2 + b^2 = c^2$ says that the squared length of $a + bi$ is a square.

## 7.1.8 Exercises

### Quick Check

1. Generate the triple for $(m, n) = (6, 5)$ and check it.
2. Is $(8, 15, 17)$ primitive? Which $(m, n)$ gives it?
3. Is there a primitive triple with hypotenuse $15$?
4. True or false: in a primitive triple the two legs are never both prime.

### Basic Practice

5. List all primitive triples with hypotenuse at most $50$.
6. Find all Pythagorean triples (primitive or not) with hypotenuse $85$.
7. Find a primitive triple in which the two legs differ by $1$ and hypotenuse above $20$.
8. Find all triples with a leg equal to $20$.

### Intermediate Practice

9. Prove that in a primitive triple exactly one of the legs is divisible by $3$ (the hypotenuse is never).
10. Prove that in a primitive triple $(a, b, c)$ with $b$ even, $b$ is divisible by $4$ and $a + c$, $c - a$ are both of the form $2\cdot$(a square).
11. Prove that the area $ab/2$ of a primitive triangle is an integer divisible by $6$. (Use Exercises 9 and 10.)
12. Prove that if $(a, b, c)$ is primitive and $c$ is prime then $c \equiv 1 \pmod 4$.

### Conceptual Understanding

13. **Valid or invalid?** "The triple $(m^2 - n^2, 2mn, m^2 + n^2)$ is primitive for every $m > n > 0$." Find a counterexample.
14. **Is it true?** "If $a^2 + b^2 = c^2$ then $a^3 + b^3 = c^3$." Decide.
15. **Counterexample or proof?** "$x^2 + y^2 = z^2$ has no solutions in which $x$ and $y$ are consecutive integers." Decide.
16. **Where is the error?** "Since $(x^2, y^2, z)$ is a Pythagorean triple whenever $x^4 + y^4 = z^2$, and Pythagorean triples exist, $x^4 + y^4 = z^2$ has solutions." Find the logical mistake.

### Python Practice

17. Verify by computer that $60 \mid abc$ for all triples with $c \le 10{,}000$, then prove that $3 \mid abc$ using squares modulo $3$.
18. Count the primitive triples with hypotenuse at most $N$ for $N = 10^2, \dots, 10^6$ and compare with $N/(2\pi)$.
19. Find all integers $c \le 1000$ that are the hypotenuse of at least three different primitive triples.
20. Generate $1{,}000$ random lattice points, rotate them exactly by the angle of $(20, 21, 29)$ using Python integers, and verify the round trip.

### Visualization Practice

21. Plot the points $(a/c, b/c)$ of all primitive triples with $c \le 500$ (and their reflections in the axes) on the unit circle. What do you observe about their distribution?

### Challenge

22. Prove that every integer $a \ge 3$ is a leg of some Pythagorean triple.
23. Prove Corollary 7.1.6 from Theorem 7.1.5.

### Hints and Solutions

```{admonition} Solutions to Quick Check
:class: dropdown
1. $a = 36 - 25 = 11$, $b = 60$, $c = 61$: $(11, 60, 61)$; $121 + 3600 = 3721 = 61^2$.
2. Yes, $\gcd(8, 15) = 1$. $m^2 = (17 + 15)/2 = 16$, $n^2 = (17 - 15)/2 = 1$: $(m, n) = (4, 1)$.
3. No: $15 = 3\cdot 5$ and a hypotenuse of a primitive triple is a product of primes $\equiv 1 \pmod 4$ (Lecture 7.2); computer check agrees. (Without that result: check $m^2 + n^2 = 15$ has no solution: $15 - 1 = 14, 15 - 4 = 11, 15 - 9 = 6$ are not squares.)
4. True: the even leg is a multiple of $4$ (Example 7.1.4), so it is not prime.
```

```{admonition} Solutions to Basic Practice
:class: dropdown
5. Seven triples: $(3, 4, 5)$, $(5, 12, 13)$, $(8, 15, 17)$, $(7, 24, 25)$, $(20, 21, 29)$, $(12, 35, 37)$, $(9, 40, 41)$ (checked by computer).
6. $85 = 5\cdot 17$: primitive $(13, 84, 85)$ and $(36, 77, 85)$; non-primitive $5\cdot(8, 15, 17) = (40, 75, 85)$ and $17\cdot(3, 4, 5) = (51, 68, 85)$. So four triples (checked by computer).
7. $(20, 21, 29)$ has legs differing by one but $c = 29 > 20$: yes. Another: $(119, 120, 169)$.
8. $(15, 20, 25)$, $(20, 21, 29)$, $(20, 48, 52)$, $(20, 99, 101)$. (Confirm by computer.)
```

```{admonition} Solutions to Intermediate Practice
:class: dropdown
9. Squares are $0$ or $1 \pmod 3$. If $3 \nmid a$ and $3 \nmid b$ then $c^2 \equiv 2 \pmod 3$, impossible. Both divisible by 3 contradicts $\gcd(a, b) = 1$. So exactly one leg is divisible by 3; if $3 \mid c$ then $a^2 + b^2 \equiv 0$ forces $3 \mid a, b$, again impossible.
10. $b = 2mn$ with one of $m, n$ even, so $4 \mid b$. $c + a = 2m^2$ and $c - a = 2n^2$.
11. With $b$ even, $ab/2 = a\cdot(b/2)$ and $b/2$ is even by Exercise 10, so the area is an even integer. Exactly one leg is divisible by $3$ (Exercise 9), so $3 \mid ab/2$. Hence $6 \mid ab/2$. (Example: $(3, 4, 5)$ has area $6$; $(5, 12, 13)$ has area $30$.)
12. $c = m^2 + n^2$ with $m, n$ of opposite parity, so $c \equiv 1 \pmod 4$.
```

```{admonition} Solutions to Conceptual Understanding
:class: dropdown
13. False: $(m, n) = (3, 1)$ gives $(8, 6, 10)$; also $(4, 2)$ gives $(12, 16, 20)$.
14. False: $3^3 + 4^3 = 91 \ne 125 = 5^3$.
15. False: $(3, 4, 5)$, $(20, 21, 29)$ have consecutive legs. There are infinitely many such triples.
16. The implication "solution of $x^4 + y^4 = z^2$ $\Rightarrow$ Pythagorean triple $(x^2, y^2, z)$" is true, but its converse is not: a Pythagorean triple has to have *both legs perfect squares* to give a solution. Pythagorean triples exist, but by Theorem 7.1.5 none has two square legs.
```

```{admonition} Hints for Python, Visualization, and Challenge problems
:class: dropdown
**17.** Use `primitive_triples(10000)` and multiples $k$; for mod 3, apply Solution 9.

**18.** Reuse the code in Section 7.1.7.

**19.** Count how many $(m, n)$ give each $c$ with a dictionary.

**20.** Use integers: the point $p \mapsto (ax - by,\ bx + ay)$ and then the transpose; the result is $29^2 p$.

**21.** The points cluster nowhere special; they fill the circle with increasing density.

**22.** Use the formulas of the "Where is the error?" box.

**23.** If $x^4 + y^4 = w^4 = (w^2)^2$ then $(x, y, w^2)$ solves $x^4 + y^4 = z^2$.
```

## 7.1.9 Summary

Every Pythagorean triple is a multiple of a primitive one, and the primitive triples are **exactly** $(m^2 - n^2, 2mn, m^2 + n^2)$ with $m > n > 0$ coprime of opposite parity, each triple arising from exactly one pair $(m, n)$. The proof factors $b^2 = (c - a)(c + a)$ and uses the fact that coprime numbers with a square product are squares. The same tools, plus infinite descent, show that $x^4 + y^4 = z^2$ has no positive solutions. Rational points on the unit circle correspond to triples, and they give exact rotations of integer lattice points.

```{admonition} Say it out loud
:class: note
In 60 seconds, explain to a classmate how factoring $c^2 - a^2$ into $(c - a)(c + a)$ turns the equation $a^2 + b^2 = c^2$ into two squares $m^2, n^2$, and say which hypothesis (coprimality) is used to conclude that the factors are squares.
```

*Parallel reading:* Burton, *Elementary Number Theory*, Chapter 12 (Section 12.1 Pythagorean Triples, Section 12.2 Fermat's Last Theorem); Rosen, *Elementary Number Theory and Its Applications*, Section 11.1 (Pythagorean Triples) and Section 11.2 (Fermat's Last Theorem).
