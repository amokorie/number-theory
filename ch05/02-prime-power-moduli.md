# 5.2 Prime Power Moduli

Lecture 5.1 reduced a congruence modulo $n$ to congruences modulo prime powers $p^k$. Here we finish the recipe. The idea is the same as Newton's method in calculus: from an approximate root, correct it to a better one. If $r$ is a root modulo $p$, **Hensel's lemma** tells us how to improve it to a root modulo $p^2$, then $p^3$, and so on, provided the derivative does not vanish. When it does vanish, new behavior appears (for example, $x^2 \equiv 1 \pmod{2^k}$ has four roots). In the data application, Newton's iteration $x \leftarrow x(2 - ax)$ computes the inverse of an odd number modulo $2^{64}$ in five steps, which is how reversible integer scramblers and multiplicative hashes are inverted.

**Contents**

- 5.2.1 Lifting a root from $p$ to $p^2$
- 5.2.2 Hensel's lemma
- 5.2.3 When the derivative vanishes
- 5.2.4 The case $p = 2$
- 5.2.5 Do it by hand
- 5.2.6 Counterexamples and flawed proofs
- 5.2.7 Now do it in Python
- 5.2.8 Data science connection
- 5.2.9 Exercises
- 5.2.10 Summary

```{admonition} Objectives for this lecture
**You will understand:**

- how a root modulo $p^k$ can be lifted to a root modulo $p^{k+1}$ using the derivative $f'$;
- why the condition $f'(r) \not\equiv 0 \pmod p$ gives exactly one lift and why the condition cannot be dropped;
- that a root modulo $p$ with $f'(r) \not\equiv 0$ gives exactly one root modulo $p^k$ for every $k$;
- why $x^2 \equiv 1 \pmod{2^k}$ has 1, 2, 4, 4, ... roots;
- that Newton's iteration doubles the number of correct bits when computing an inverse modulo $2^k$.

**You will be able to:**

- lift a root from modulo $p$ to modulo $p^2$ and $p^3$ by hand;
- write a two-column proof of Hensel's lemma and of the doubling property of Newton's inverse iteration;
- count the roots of a polynomial congruence modulo any $n$ by combining Hensel's lemma and the CRT;
- find the four roots of $x^2 \equiv 1 \pmod{2^k}$, $k \ge 3$;
- compute the inverse of an odd integer modulo $2^{64}$ in Python with five Newton steps and verify it.
```

## 5.2.1 Lifting a root from $p$ to $p^2$

Suppose $f(r) \equiv 0 \pmod p$. We look for a root modulo $p^2$ of the form $r + tp$ with $t \in \{0, \dots, p-1\}$ (any root modulo $p^2$ that reduces to $r$ modulo $p$ has this form). Expand with the Binomial Theorem: each power $(r + tp)^j = r^j + j r^{j-1}tp + (\text{multiple of } p^2)$. Therefore

$$f(r + tp) \equiv f(r) + tp\,f'(r) \pmod{p^2},$$

where $f'$ is the derivative: $f'(x) = \sum j a_j x^{j-1}$ (computed formally, no limits needed). Since $p \mid f(r)$, divide by $p$: we need

$$\frac{f(r)}{p} + t\,f'(r) \equiv 0 \pmod p.$$

This is a **linear** congruence in $t$. If $f'(r) \not\equiv 0 \pmod p$, it has exactly one solution $t$.

**Example 5.2.1.** Solve $x^2 \equiv 2 \pmod{49}$. Modulo 7, $3^2 = 9 \equiv 2$, so $r = 3$ is a root ($4$ is the other). Here $f(x) = x^2 - 2$, $f'(x) = 2x$, $f(3) = 7$, $f'(3) = 6$. We need $7/7 + 6t \equiv 0 \pmod 7$, i.e., $6t \equiv -1 \equiv 6$, so $t = 1$ and $r + 7t = 10$. Check: $10^2 = 100 = 2\cdot 49 + 2$. ✓ The other root is $-10 \equiv 39 \pmod{49}$.

## 5.2.2 Hensel's lemma

```{admonition} Theorem 5.2.2 (Hensel's lemma)
Let $f$ have integer coefficients, $p$ prime, $k \ge 1$. Suppose $f(r) \equiv 0 \pmod{p^k}$ and $f'(r) \not\equiv 0 \pmod p$. Then there is exactly one residue class $r' \pmod{p^{k+1}}$ with $r' \equiv r \pmod{p^k}$ and $f(r') \equiv 0 \pmod{p^{k+1}}$. It is $r' = r + tp^k$, where $t$ is the unique solution modulo $p$ of

$$\frac{f(r)}{p^k} + t\,f'(r) \equiv 0 \pmod p.$$

```

*Two-column proof.*

| Step | Statement | Reason |
|---|---|---|
| 1 | Every $r'$ with $r' \equiv r \pmod{p^k}$ has the form $r + tp^k$, and $t$ matters only modulo $p$ | $r' \bmod p^{k+1}$ is determined by $t \bmod p$ |
| 2 | $(r + tp^k)^j = r^j + j r^{j-1}tp^k + (\text{multiple of } p^{2k})$ | Binomial Theorem |
| 3 | $2k \ge k + 1$ because $k \ge 1$, so the last term is $\equiv 0 \pmod{p^{k+1}}$ | Arithmetic |
| 4 | $f(r + tp^k) \equiv f(r) + tp^k f'(r) \pmod{p^{k+1}}$ | Add Step 2 over all terms of $f$ |
| 5 | $p^k \mid f(r)$, so write $f(r) = p^k c$ | Hypothesis |
| 6 | $f(r + tp^k) \equiv 0 \pmod{p^{k+1}}$ iff $p^k(c + tf'(r)) \equiv 0 \pmod{p^{k+1}}$ | Steps 4 and 5 |
| 7 | iff $c + t f'(r) \equiv 0 \pmod p$ | Divide by $p^k$ (Theorem 4.1.5) |
| 8 | $p \nmid f'(r)$, so this linear congruence in $t$ has exactly one solution modulo $p$ | Theorem 4.1.4 |
| 9 | Hence exactly one lift $r' \pmod{p^{k+1}}$ exists | Steps 1, 7, 8 |

Repeating the lemma from $k = 1$ shows: **if $f(r) \equiv 0 \pmod p$ and $f'(r) \not\equiv 0 \pmod p$, then there is exactly one root modulo $p^k$ congruent to $r$ modulo $p$, for every $k$.** Because $f'(r')\equiv f'(r) \pmod p$ for a lift $r' \equiv r \pmod p$, the hypothesis is preserved at every step.

```{admonition} Theorem 5.2.3 (Counting roots modulo a prime power)
Let $p$ be prime and suppose every root $r$ of $f(x) \equiv 0 \pmod p$ satisfies $f'(r) \not\equiv 0 \pmod p$. Then for every $k \ge 1$ the number of roots of $f(x) \equiv 0 \pmod{p^k}$ equals the number of roots modulo $p$.
```

*Proof.* Every root modulo $p^k$ reduces to a root modulo $p$ (reduce the congruence modulo $p$), and by Hensel's lemma each root modulo $p$ has exactly one lift to modulo $p^k$. So the map "reduce modulo $p$" is a bijection between roots modulo $p^k$ and roots modulo $p$. $\blacksquare$

**Example 5.2.2.** For $x^2 \equiv 2 \pmod{7^k}$, both roots modulo 7 have $f'(r) = 2r \not\equiv 0$, so there are exactly two roots for every $k$. Modulo $343$ they are $108$ and $235$ (check: $108^2 = 11664 = 34\cdot 343 + 2$).

Combined with the CRT, Theorem 5.2.3 solves many congruences completely.

**Example 5.2.3.** Solve $x^2 \equiv 2 \pmod{7^3\cdot 17}$. Modulo $17$: $6^2 = 36 \equiv 2$, so the roots are $6, 11$ (two roots; $f' = 2x \not\equiv 0$). Modulo $343$ two roots. CRT gives $2\cdot 2 = 4$ roots modulo $5831$.

## 5.2.3 What happens when $f'(r) \equiv 0 \pmod p$

If $f'(r) \equiv 0 \pmod p$, the linear congruence in the proof becomes $c \equiv 0 \pmod p$. Then **either every** $t \in \{0, \dots, p-1\}$ **works** (when $p \mid c$, i.e., $p^{k+1} \mid f(r)$) **or none does**. So a root can have $p$ lifts or none.

**Example 5.2.4.** Take $f(x) = x^2$ modulo $p^2$: $r = 0$ has $f'(0) = 0$ and $f(0) = 0$, so *all* $t$ work: $x = tp$ for $t = 0, \dots, p-1$, giving $p$ roots, not 1 (compare Common Mistakes in 5.1).

## 5.2.4 The case $p = 2$

For $p = 2$ the derivative of $x^2 - a$ is $2x$, always even, so Hensel's lemma never applies to squares modulo $2^k$. We analyze $x^2 \equiv 1 \pmod{2^k}$ directly.

```{admonition} Theorem 5.2.4 (Square roots of 1 modulo $2^k$)
The congruence $x^2 \equiv 1 \pmod{2^k}$ has 1 root for $k = 1$, 2 roots for $k = 2$, and exactly 4 roots for every $k \ge 3$, namely $\pm 1$ and $\pm 1 + 2^{k-1}$.
```

*Two-column proof for $k \ge 3$.*

| Step | Statement | Reason |
|---|---|---|
| 1 | Suppose $x^2 \equiv 1 \pmod{2^k}$, i.e., $2^k \mid (x-1)(x+1)$ | Definition |
| 2 | $x$ is odd, so $x - 1$ and $x + 1$ are both even | $x^2$ odd |
| 3 | Their difference is 2, so $\gcd(x-1, x+1) = 2$ | $\gcd(a, a+2) \mid 2$ and both even |
| 4 | So exactly one of $x - 1$, $x + 1$ is $\equiv 2 \pmod 4$, that is, has exactly one factor 2 | Two consecutive even numbers: one is $2 \bmod 4$, the other $0 \bmod 4$ |
| 5 | The other factor must be divisible by $2^{k-1}$ | $2^k \mid$ product and Step 4 |
| 6 | So $x \equiv \pm 1 \pmod{2^{k-1}}$ | Step 5 |
| 7 | Modulo $2^k$ this gives the four classes $1,\ -1,\ 1 + 2^{k-1},\ -1 + 2^{k-1}$ | Each class modulo $2^{k-1}$ splits into 2 classes modulo $2^k$ |
| 8 | All four satisfy $x^2 \equiv 1$: $(\pm 1 + 2^{k-1})^2 = 1 \pm 2^k + 2^{2k-2} \equiv 1$ since $2k - 2 \ge k$ for $k \ge 2$ | Expansion |
| 9 | The four classes are distinct modulo $2^k$ when $k \ge 3$ (since $2^{k-1} \ne 2$ and $1 \not\equiv -1$) | $k \ge 3$ |

For $k = 1$: only $x = 1$. For $k = 2$: $x = 1, 3$.

## 5.2.5 Do it by hand

**Example 5.2.5.** Solve $x^2 + x + 7 \equiv 0 \pmod{27}$. Modulo 3: $f(0) = 7 \equiv 1$, $f(1) = 9 \equiv 0$, $f(2) = 13 \equiv 1$. Only $r = 1$. $f'(x) = 2x + 1$, $f'(1) = 3 \equiv 0 \pmod 3$. The derivative vanishes, so Hensel's lemma does not apply directly. Check modulo 9: $r = 1 + 3t$: $f(1) = 9 \equiv 0 \pmod 9$, so all $t \in \{0, 1, 2\}$ work: $1, 4, 7$ are roots modulo 9 ($f(4) = 27$, $f(7) = 63 = 7\cdot 9$). Modulo 27: $f(1) = 9$, $f(4) = 27 \equiv 0$, $f(7) = 63 \equiv 9$, and lifts $r + 9s$: $f(4 + 9s) \equiv 27 + 9s\cdot 9 \equiv 0 \pmod{27}$ for all $s$, so $4, 13, 22$ are roots; $1$ and $7$ lift to nothing. The roots modulo 27 are $4, 13, 22$: three roots from one root modulo 3.

**Example 5.2.6.** Solve $x^2 \equiv 1 \pmod{120}$. $120 = 8\cdot 3\cdot 5$. Modulo 8: 4 roots; modulo 3: 2; modulo 5: 2. Total $4\cdot 2\cdot 2 = 16$ roots.

**Example 5.2.7 (inverse modulo a prime power by Hensel).** The inverse of $a$ modulo $p^k$ is the root of $f(x) = ax - 1$, $f' = a$. If $p \nmid a$, Hensel applies at every step. The Newton form of the step is $x \leftarrow x(2 - ax)$, derived next.

## 5.2.6 Counterexamples and flawed proofs

```{admonition} Where is the error?
A student claims: *"$f(x) = x^2 - 1$ has the root $r = 1$ modulo 8. Since $f'(1) = 2$, Hensel's lemma says $r$ has exactly one lift to modulo 16, so $x^2 \equiv 1 \pmod{16}$ has exactly two roots."*

**What is wrong?** Hensel's lemma requires $f'(r) \not\equiv 0 \pmod p$. Here $p = 2$ and $f'(1) = 2 \equiv 0 \pmod 2$. The condition fails and $x^2 \equiv 1 \pmod{16}$ has four roots: $1, 7, 9, 15$ (Theorem 5.2.4).
```

**Is it true?** "A root modulo $p$ always lifts to a root modulo $p^2$." False. A counterexample needs $f'(r) \equiv 0 \pmod p$ and $p^2 \nmid f(r)$. For $f(x) = x^2 + 3$ modulo 3: $r = 0$ is a root, $f'(0) = 0$, and $f(0 + 3t) = 9t^2 + 3 \equiv 3 \not\equiv 0 \pmod 9$. So $r = 0$ has no lift to modulo 9.

## 5.2.7 Now do it in Python

```python
import math
import random
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def f(x): return x * x - 2
def df(x): return 2 * x

def hensel_lift(f, df, r, p, k):
    """Lift a root r mod p^k to a root mod p^(k+1) when df(r) is not divisible by p."""
    c = (f(r) // p**k) % p
    inv = pow(df(r) % p, -1, p)
    t = (-c * inv) % p
    return r + t * p**k

for r0 in [3, 4]:
    r, p = r0, 7
    chain = [r]
    for k in range(1, 6):
        r = hensel_lift(f, df, r, p, k)
        chain.append(r % p**(k + 1))
    print("start", r0, "-> roots mod 7, 7^2, ...:", chain)

def count_roots_pk(p, k):
    m = p**k
    return sum((x * x - 2) % m == 0 for x in range(m))
print("number of roots of x^2 = 2 mod 7^k, k = 1..4:", [count_roots_pk(7, k) for k in range(1, 5)])

# vanishing derivative examples
print("x^2+x+7 mod 27:", [x for x in range(27) if (x * x + x + 7) % 27 == 0])
print("x^2-1 mod 2^k, k = 1..8:", [sum((x * x - 1) % 2**k == 0 for x in range(2**k)) for k in range(1, 9)])
print("x^2-1 mod 16:", [x for x in range(16) if (x * x - 1) % 16 == 0], "| mod 120 count:", sum((x * x - 1) % 120 == 0 for x in range(120)))
print("x^2+3 mod 3 and mod 9:", [x for x in range(3) if (x * x + 3) % 3 == 0], [x for x in range(9) if (x * x + 3) % 9 == 0])
print("x^2 = 2 mod 5831 (7^3 * 17): count =", sum((x * x - 2) % 5831 == 0 for x in range(5831)))
```

The chain for start 3 shows $3, 10, 108, \dots$, and the chain for start 4 gives the negatives ($4$, $39 = 49 - 10$, $235 = 343 - 108$, ...) modulo each power. The number of roots of $x^2 \equiv 2 \pmod{7^k}$ is 2 for every $k$ tested (Theorem 5.2.3). The congruence $x^2 + x + 7 \equiv 0 \pmod{27}$ has roots $4, 13, 22$. The counts for $x^2 \equiv 1 \pmod{2^k}$ are $1, 2, 4, 4, \dots$ as Theorem 5.2.4 says, and modulo 120 there are 16 roots.

## 5.2.8 Data science connection

**Inverting a scrambler modulo $2^{64}$.** Computers do integer arithmetic modulo $2^{64}$ automatically. Multiplying a 64-bit ID by an **odd** constant $a$ is a bijection modulo $2^{64}$ because $\gcd(a, 2^{64}) = 1$: it scrambles sequential IDs (useful for hiding order, and in multiplicative hashing) while remaining reversible. To reverse it we need $a^{-1} \bmod 2^{64}$. The Extended Euclidean Algorithm works, but **Newton's iteration** is faster and uses only multiplications. Take $f(x) = ax - 1$ and iterate

$$x_{j+1} = x_j(2 - a x_j) \pmod{2^{64}}.$$

```{admonition} Theorem 5.2.5 (Newton's iteration doubles the correct bits)
Let $a$ be odd. If $a x \equiv 1 \pmod{2^k}$ then $x' = x(2 - ax)$ satisfies $ax' \equiv 1 \pmod{2^{2k}}$. Moreover $x_0 = a$ satisfies $a x_0 \equiv 1 \pmod 8$.
```

*Two-column proof.*

| Step | Statement | Reason |
|---|---|---|
| 1 | Write $ax = 1 + u2^k$ for an integer $u$ | Hypothesis |
| 2 | $ax' = ax(2 - ax) = (1 + u2^k)(1 - u2^k)$ | Substitute $2 - ax = 1 - u2^k$ |
| 3 | $ax' = 1 - u^2 2^{2k}$ | Difference of squares |
| 4 | So $ax' \equiv 1 \pmod{2^{2k}}$ | Step 3 |
| 5 | For odd $a$, $a^2 \equiv 1 \pmod 8$ | Odd squares are $1 \bmod 8$ (Theorem 5.2.4 type argument: $(2m+1)^2 = 4m(m+1) + 1$) |
| 6 | So $a\cdot a \equiv 1 \pmod 8$, i.e., $x_0 = a$ is correct to $3$ bits | Step 5 |

Starting from 3 correct bits, the numbers of correct bits are $3, 6, 12, 24, 48, 96$: **five iterations** reach 64 bits. This is exactly the Hensel step, with the correction written as a multiplication.

```python
MASK = (1 << 64) - 1
def inv_newton(a, iters=5):
    x = a
    for _ in range(iters):
        x = (x * (2 - a * x)) & MASK
    return x

rng = random.Random(5202)
odds = [rng.getrandbits(64) | 1 for _ in range(10000)]
ok = all((a * inv_newton(a)) & MASK == 1 for a in odds)
print("odd 64-bit multipliers tested:", len(odds), "| all inverses correct after 5 iterations:", ok)
print("agree with pow(a, -1, 2**64):", all(inv_newton(a) == pow(a, -1, 1 << 64) for a in odds[:1000]))
print("after 4 iterations (should fail for some):", sum((a * inv_newton(a, 4)) & MASK != 1 for a in odds), "of", len(odds))

# number of correct low bits after each iteration
def correct_bits(a, x):
    d = (a * x - 1) & MASK
    return 64 if d == 0 else (d & -d).bit_length() - 1
bits = np.array([[correct_bits(a, inv_newton(a, j)) for j in range(0, 6)] for a in odds[:2000]])
print("minimum correct bits after 0..5 iterations:", bits.min(axis=0).tolist())
print("mean correct bits after 0..5 iterations:", np.round(bits.mean(axis=0), 2).tolist())

# scrambling IDs: multiply by an odd constant, then unscramble
A = 0x9E3779B97F4A7C15            # an odd 64-bit constant (the golden-ratio constant used in multiplicative hashing)
ids = list(range(1, 100001))
scr = [(A * i) & MASK for i in ids]
print("A is odd:", A % 2 == 1, "| 100,000 sequential IDs map to distinct values:", len(set(scr)) == len(ids))
Ainv = inv_newton(A)
print("unscrambled correctly:", all((s * Ainv) & MASK == i for s, i in zip(scr, ids)))

fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
js = np.arange(0, 6)
ax[0].plot(js, np.minimum(3 * 2.0**js, 64), "k--", label="guaranteed: 3 * 2^j (capped at 64)")
ax[0].plot(js, bits.mean(axis=0), "o-", color="#4C72B0", label="mean over 2,000 random odd a")
ax[0].plot(js, bits.min(axis=0), "s-", color="#C44E52", label="minimum over 2,000 random odd a")
ax[0].set_xlabel("Newton iterations j"); ax[0].set_ylabel("correct low bits of the inverse"); ax[0].legend(fontsize=7); ax[0].set_title("Bits of accuracy double each step")
ax[1].scatter(ids[:300], [s / 2**64 for s in scr[:300]], s=6, color="#4C72B0")
ax[1].set_xlabel("sequential ID i"); ax[1].set_ylabel("(A * i mod 2^64) / 2^64"); ax[1].set_title("Scrambled IDs: reversible, but lattice-like")
plt.tight_layout(); plt.savefig("../figures/fig_5_2_newton.png", dpi=130)
```

![Figure 5.2](figures/fig_5_2_newton.png)

*Figure 5.2. Left: the number of correct low bits after each Newton iteration, compared with the guaranteed $3\cdot 2^j$. Right: the first 300 sequential IDs after multiplication by an odd 64-bit constant, plotted as fractions of $2^{64}$. The points fall on a visible lattice.*

**Reading the result.** The theorem says that five iterations always suffice, and in the simulation all 10,000 random odd multipliers were inverted correctly. The minimum number of correct bits never fell below the guaranteed $3\cdot 2^j$; on average the number of correct bits is about $4\cdot 2^j$ (3.99, 7.97, 15.95, 31.68, 56.02, 64), one bit better than the guarantee, because $a^2 \equiv 1 \pmod{16}$ for about half of the odd $a$ and the extra bit doubles at each step. Four iterations are not enough for about half of the multipliers (4,997 of 10,000 failed), so five is the right count. The scrambling of IDs is a permutation, so no two IDs collide, and it is undone by one multiplication with $A^{-1}$. Figure 5.2 (right) also shows that the scrambled values are far from random: consecutive IDs fall on a regular lattice, which is why this map is a reasonable hash for tables but not a random-looking identifier. A caution (opinion, not a theorem): this scrambler is *not* a security mechanism; anyone who sees a few pairs $(i, A i)$ can recover $A$ with one inversion, as we did. (These numbers come from simulated data.)

**Looking ahead.** Lecture 5.3 studies quadratic congruences $x^2 \equiv a \pmod p$: which $a$ have square roots at all.

## 5.2.9 Exercises

### Quick Check

1. State the hypothesis of Hensel's lemma.
2. How many roots does $x^2 \equiv 1 \pmod{32}$ have?
3. True or false: every root modulo $p$ lifts to a root modulo $p^2$.
4. Why is multiplication by an odd number a bijection modulo $2^{64}$?

### Basic Practice

5. Lift the root $x \equiv 2$ of $x^2 + 1 \equiv 0 \pmod 5$ to a root modulo 25 and modulo 125.
6. Solve $x^2 \equiv 2 \pmod{49}$ completely.
7. Solve $x^3 \equiv 2 \pmod{25}$ (hint: first modulo 5).
8. Find all roots of $x^2 \equiv 1 \pmod{48}$.

### Intermediate Practice

9. Prove, as a two-column proof, that $(r + tp^k)^j \equiv r^j + jr^{j-1}tp^k \pmod{p^{2k}}$.
10. Prove that $x^2 \equiv a \pmod{2^k}$, $k \ge 3$, has exactly four roots if $a \equiv 1 \pmod 8$ and none if $a$ is odd and $a \not\equiv 1 \pmod 8$. (Hint: for $k = 3$ check the odd squares; then use induction with $r + 2^{k-1}t$.)
11. Show that the number of roots of $x^2 \equiv 0 \pmod{p^k}$ is $p^{\lfloor k/2 \rfloor}$.
12. Prove that if $x_0 \equiv a^{-1} \pmod{p}$ for an odd prime $p$ with $p \nmid a$, then Newton's step $x_1 = x_0(2 - ax_0)$ satisfies $ax_1 \equiv 1 \pmod{p^2}$.

### Conceptual Understanding

13. **Valid or invalid?** "$f'(r) \equiv 0 \pmod p$ implies $f$ has no root modulo $p^2$ above $r$." Decide and give a counterexample if invalid (use Example 5.2.5).
14. **Is it true?** "If $x^2 \equiv a \pmod p$ has two roots, then $x^2 \equiv a \pmod{p^k}$ has two roots for $p$ an odd prime not dividing $a$." Prove or disprove.
15. **Is it true?** "$x^2 \equiv 1 \pmod{2^k}$ has the roots $\pm 1$ only." Find the counterexample.
16. **Where is the error?** A student computes the inverse of 7 modulo 16 by Newton: $x_0 = 7$, $x_1 = 7(2 - 49) = -329 \equiv 7 \pmod{16}$, and concludes that Newton's method fails. Find the error.

### Python Practice

17. Implement Hensel lifting for $f(x) = x^3 - 2$ modulo 5 up to $5^6$ and confirm that your lifted root satisfies the congruence.
18. For primes $p < 40$ and $k = 1, 2, 3$, count the roots of $x^2 + x + 1$ modulo $p^k$. Verify Theorem 5.2.3 (the count does not depend on $k$ when $f'$ does not vanish at any root).
19. Compute inverses of 1,000 random odd 32-bit numbers modulo $2^{32}$ with Newton's iteration and find the smallest number of iterations that always works.
20. Using $A$ from the lecture, scramble IDs $1, \dots, 10^6$ and test the distribution of the top 8 bits of the outputs, counting how many land in each of the 256 buckets.

### Visualization Practice

21. Plot, for $k = 1, \dots, 12$, the number of roots of $x^2 \equiv 1 \pmod{2^k}$ and the number of roots of $x^2 \equiv 1 \pmod{3^k}$ on one chart.

### Challenge

22. Prove that for an odd prime $p$ and $p \nmid a$, if $x^2 \equiv a \pmod p$ is solvable, then $x^2 \equiv a \pmod{p^k}$ has exactly two solutions for every $k$.
23. Prove that the product of all residues $x$ modulo $2^k$ with $x$ odd and $x^2 \equiv 1$ is congruent to $1$ modulo $2^k$ for $k \ge 3$, using the four roots.

### Hints and Solutions

```{admonition} Solutions to Quick Check
:class: dropdown
1. $f(r) \equiv 0 \pmod{p^k}$ and $f'(r) \not\equiv 0 \pmod p$.
2. Four roots: $1, 15, 17, 31$.
3. False; Example 5.2.5 ($r = 1$ for $x^2 + x + 7$ lifts for no $t$ modulo 27 although it lifts modulo 9) and Section 5.2.6 ($x^2 + 3$ modulo 3).
4. An odd number is coprime to $2^{64}$, so it has an inverse and multiplication is reversible.
```

```{admonition} Solutions to Basic Practice
:class: dropdown
5. $f(2) = 5$, $f'(2) = 4$. $5/5 + 4t \equiv 0 \pmod 5$, $4t \equiv 4$, $t = 1$, $r = 7$ (check: $49 + 1 = 50$). Next: $f(7) = 50$, $f'(7) = 14 \equiv 4$; $50/25 + 4t \equiv 0 \pmod 5$ gives $2 + 4t \equiv 0$, $t = 2$, $r = 7 + 25\cdot 2 = 57$ (check: $57^2 + 1 = 3250 = 26\cdot 125$).
6. $x \equiv 10$ and $x \equiv 39 \pmod{49}$.
7. Modulo 5: cubing is a bijection ($\gcd(3, 4) = 1$): $3^3 = 27 \equiv 2$, so $r = 3$. $f' = 3x^2$, $f'(3) = 27 \equiv 2 \ne 0$. Here $f(3) = 25$ is already divisible by 25, so $c = f(3)/5 = 5 \equiv 0 \pmod 5$, which gives $t = 0$: the unique root modulo 25 is $x \equiv 3$ (check: $27 - 2 = 25$).
8. $48 = 16\cdot 3$: 4 roots modulo 16, 2 modulo 3, so 8 roots: $1, 7, 17, 23, 25, 31, 41, 47$.
```

```{admonition} Solutions to Intermediate Practice
:class: dropdown
9. Binomial Theorem: all terms with $(tp^k)^i$, $i \ge 2$, are multiples of $p^{2k}$.
10. Odd squares are $\equiv 1 \pmod 8$. If $a \equiv 1 \pmod 8$, one root exists modulo 8 and Theorem 5.2.4-style lifting adds $2^{k-1}$ choices; in total four roots.
11. $p^k \mid x^2$ iff $p^{\lceil k/2 \rceil} \mid x$, so $x$ ranges over multiples of $p^{\lceil k/2\rceil}$ modulo $p^k$, giving $p^{k - \lceil k/2 \rceil} = p^{\lfloor k/2 \rfloor}$ roots.
12. Same two-column proof as Theorem 5.2.5 with $2^k$ replaced by $p$ and $2^{2k}$ by $p^2$.
```

```{admonition} Solutions to Conceptual Understanding
:class: dropdown
13. Invalid. For $x^2 + x + 7$, $r = 4$ has $f'(4) = 9 \equiv 0 \pmod 3$ yet lifts to $4, 13, 22$ modulo 27. The lift exists or not depending on $f(r)/p^k$.
14. True; Hensel applies since $f'(r) = 2r \not\equiv 0$ (both roots are nonzero because $p \nmid a$ and $p$ is odd).
15. False; there are four roots for $k \ge 3$ (e.g., $x = 3$ modulo 8).
16. Newton's step from $x_0 = 7$: $7\cdot 7 = 49 \equiv 1 \pmod{16}$, so $7$ is *already* its own inverse modulo 16 and the iteration correctly stays at 7. A fixed point is success, not failure.
```

```{admonition} Hints for Python, Visualization, and Challenge problems
:class: dropdown
**17.** $f' = 3x^2$; at $r$ (cube root of 2 modulo 5 is 3), $f'(3) = 27 \not\equiv 0$.

**18.** Reuse `hensel_lift` or brute force for small moduli.

**19.** Starting from $x_0 = a$ (3 bits) you need $3\cdot 2^j \ge 32$, so $j = 4$.

**20.** Use `s >> 56` as the bucket and `collections.Counter`.

**21.** Use the brute force counters from the lecture.

**22.** This is Theorem 5.2.3 applied to $f(x) = x^2 - a$.

**23.** The product of the four roots is $1\cdot(-1)(1 + 2^{k-1})(-1 + 2^{k-1}) = -(2^{2k-2} - 1) = 1 - 2^{2k-2}$; since $2k - 2 \ge k$ for $k \ge 2$, this is $\equiv 1$.
```

## 5.2.10 Summary

Hensel's lemma: a root $r$ of $f$ modulo $p^k$ with $f'(r) \not\equiv 0 \pmod p$ lifts to exactly one root modulo $p^{k+1}$, found by solving a linear congruence $f(r)/p^k + tf'(r) \equiv 0 \pmod p$. If the derivative never vanishes at the roots modulo $p$, the number of roots modulo $p^k$ is the same for all $k$. When $f'(r) \equiv 0$ a root has either $p$ lifts or none (e.g., $x^2 + x + 7$ modulo 27). For $p = 2$, $x^2 \equiv 1 \pmod{2^k}$ has $1, 2, 4, 4, \dots$ roots. Newton's iteration $x \leftarrow x(2 - ax)$ doubles the number of correct bits of the inverse of an odd $a$ modulo $2^k$ ($x_0 = a$ gives 3 bits, so five steps give 64), which makes multiplicative scramblers modulo $2^{64}$ easily reversible.

```{admonition} Say it out loud
:class: note
In 60 seconds, explain to a classmate how knowing a root modulo 7 helps you find a root modulo 49, and what can go wrong if $f'(r) \equiv 0 \pmod 7$.
```

*Parallel reading:* Burton, *Elementary Number Theory*, Chapter 4 (congruences; higher degree congruences modulo prime powers) and Section 8.3 (composite numbers having primitive roots) for related lifting arguments; Rosen, *Elementary Number Theory and Its Applications*, Sections 3.1 and 9.1 (and the exercises on $x^2 \equiv a \pmod{p^k}$ in Chapter 9). I cannot confirm exact page references for the lifting results in either book; use the index under "Hensel's lemma" and "congruences modulo prime powers".
