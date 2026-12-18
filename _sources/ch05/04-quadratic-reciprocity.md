# 5.4 Quadratic Reciprocity

Euler's criterion decides whether $a$ is a square modulo $p$, but it needs a modular exponentiation. Is there a faster way, one that works like the Euclidean algorithm? **Yes.** Gauss's **law of quadratic reciprocity** relates $\left(\tfrac{p}{q}\right)$ to $\left(\tfrac{q}{p}\right)$ for distinct odd primes. Together with the supplementary laws for $-1$ and $2$, it lets us flip and reduce until the answer is obvious. Gauss called it the "golden theorem" and published several proofs. We give a self-contained proof through **Gauss's lemma** and a lattice-point count due to Eisenstein. The data science application is the **Solovay–Strassen primality test**, which uses the Jacobi symbol, a generalization computed by the reciprocity law, as a stronger test than Fermat's.

**Contents**

- 5.4.1 Gauss's lemma
- 5.4.2 The supplementary law for 2
- 5.4.3 The law of quadratic reciprocity
- 5.4.4 The Jacobi symbol
- 5.4.5 Do it by hand
- 5.4.6 Counterexamples and flawed proofs
- 5.4.7 Now do it in Python
- 5.4.8 Data science connection
- 5.4.9 Exercises
- 5.4.10 Summary

```{admonition} Objectives for this lecture
**You will understand:**

- Gauss's lemma and why it turns the question "is $a$ a square mod $p$?" into a counting problem;
- the supplementary laws: $2$ is a residue mod $p$ iff $p \equiv \pm 1 \pmod 8$, and $-1$ iff $p \equiv 1 \pmod 4$;
- the statement of quadratic reciprocity and how the lattice-point argument proves it;
- how the Jacobi symbol extends the Legendre symbol to odd composite bottoms, and why $\left(\tfrac{a}{n}\right) = 1$ does **not** imply that $a$ is a square mod $n$;
- why the Jacobi symbol gives a primality test with stronger guarantees than Fermat's.

**You will be able to:**

- write two-column proofs of Gauss's lemma, the parity lemma, and the law of quadratic reciprocity;
- compute Legendre and Jacobi symbols by flipping and reducing, without exponentiation;
- characterize the primes $p$ for which $3$ or $5$ is a quadratic residue;
- give a counterexample to "$\left(\tfrac{a}{n}\right) = 1 \Rightarrow$ $a$ is a square mod $n$";
- implement the Jacobi symbol and the Euler (Solovay–Strassen) test in Python and compare it with the Fermat and Miller–Rabin tests.
```

## 5.4.1 Gauss's lemma

Let $p$ be an odd prime and $p \nmid a$. Consider the $(p-1)/2$ numbers $a, 2a, 3a, \dots, \tfrac{p-1}{2}a$ and their least positive residues modulo $p$. Let $n$ be the number of them that are **greater than $p/2$**.

```{admonition} Theorem 5.4.1 (Gauss's lemma)
With $p$, $a$, $n$ as above, $\ \left(\tfrac{a}{p}\right) = (-1)^n$.
```

*Two-column proof.* Let $r_j$ be the least positive residue of $ja$ for $j = 1, \dots, (p-1)/2$. Let $s_1, \dots, s_k$ be those $r_j$ with $r_j < p/2$, and $l_1, \dots, l_n$ those with $r_j > p/2$ (none equals $p/2$ since $p$ is odd).

| Step | Statement | Reason |
|---|---|---|
| 1 | The $r_j$ are pairwise distinct | $r_i = r_j \Rightarrow ia \equiv ja \Rightarrow i \equiv j$ since $\gcd(a, p) = 1$ |
| 2 | No two satisfy $r_i + r_j = p$ (including $i = j$) | Else $(i + j)a \equiv 0$, but $2 \le i + j \le p - 1$ |
| 3 | So the $k + n = (p-1)/2$ numbers $s_1, \dots, s_k, p - l_1, \dots, p - l_n$ lie in $\{1, \dots, (p-1)/2\}$ | $s_i < p/2$ and $p - l_i < p/2$ |
| 4 | They are pairwise distinct | Steps 1 and 2 |
| 5 | Hence they are exactly $1, 2, \dots, (p-1)/2$ in some order | Pigeonhole: $(p-1)/2$ distinct numbers in a set of that size |
| 6 | $\prod_{j=1}^{(p-1)/2} (ja) = a^{(p-1)/2}\left(\tfrac{p-1}{2}\right)! \equiv \prod s_i \prod l_i \pmod p$ | Definition of the $r_j$ |
| 7 | $\prod s_i \prod l_i \equiv \prod s_i \prod\bigl(-(p - l_i)\bigr) = (-1)^n\left(\tfrac{p-1}{2}\right)! \pmod p$ | $l_i \equiv -(p - l_i)$ and Step 5 |
| 8 | $a^{(p-1)/2}\left(\tfrac{p-1}{2}\right)! \equiv (-1)^n\left(\tfrac{p-1}{2}\right)!$ | Steps 6 and 7 |
| 9 | $a^{(p-1)/2} \equiv (-1)^n \pmod p$ | $\left(\tfrac{p-1}{2}\right)!$ is invertible modulo $p$ |
| 10 | $\left(\tfrac{a}{p}\right) \equiv (-1)^n$, hence equal | Euler's criterion (Theorem 5.3.4) |

**Example 5.4.1.** $a = 3$, $p = 11$: the multiples $3, 6, 9, 12, 15$ for $j = 1, \dots, 5$ reduce to $3, 6, 9, 1, 4$. Those above $5.5$: $6, 9$, so $n = 2$ and $\left(\tfrac{3}{11}\right) = +1$ ✓ (we found $5^2 = 25 \equiv 3$).

## 5.4.2 The supplementary law for 2

```{admonition} Theorem 5.4.2 (Is 2 a square?)
For an odd prime $p$: $\ \left(\tfrac{2}{p}\right) = (-1)^{(p^2-1)/8}$, so $2$ is a quadratic residue iff $p \equiv \pm 1 \pmod 8$ and a non-residue iff $p \equiv \pm 3 \pmod 8$.
```

*Two-column proof.*

| Step | Statement | Reason |
|---|---|---|
| 1 | Apply Gauss's lemma with $a = 2$: the numbers are $2, 4, \dots, p - 1$, all less than $p$, so they are their own least residues | $2j \le p - 1$ |
| 2 | $2j > p/2$ iff $j > p/4$ | Divide by 2 |
| 3 | $n = \#\{j : p/4 < j \le (p-1)/2\} = \tfrac{p-1}{2} - \lfloor p/4 \rfloor$ | Counting |
| 4 | $p = 8k + 1$: $n = 4k - 2k = 2k$ (even) | Step 3 |
| 5 | $p = 8k + 3$: $n = (4k+1) - 2k = 2k + 1$ (odd) | Step 3 |
| 6 | $p = 8k + 5$: $n = (4k+2) - (2k+1) = 2k + 1$ (odd) | Step 3 |
| 7 | $p = 8k + 7$: $n = (4k+3) - (2k+1) = 2k + 2$ (even) | Step 3 |
| 8 | So $\left(\tfrac{2}{p}\right) = 1$ iff $p \equiv 1, 7 \pmod 8$ | Gauss's lemma |
| 9 | $(p^2 - 1)/8$ is even for $p \equiv \pm 1$ and odd for $p \equiv \pm 3 \pmod 8$ | Direct check, e.g., $p = 3, 5, 7, 11$ give $1, 3, 6, 15$ |

(This is the fact used as a hint in Exercise 22 of Lecture 4.3: if $q \equiv \pm 1 \pmod 8$, then $2$ is a square modulo $q$.)

## 5.4.3 The law of quadratic reciprocity

We need one more lemma, which converts the count $n$ of Gauss's lemma into a sum of integer parts that is easy to count geometrically.

```{admonition} Lemma 5.4.3 (Parity lemma)
Let $p$ be an odd prime, $a$ an **odd** integer with $p \nmid a$, and $T(a, p) = \sum_{j=1}^{(p-1)/2} \left\lfloor \tfrac{ja}{p} \right\rfloor$. Then $\left(\tfrac{a}{p}\right) = (-1)^{T(a, p)}$.
```

*Two-column proof.* Keep the notation $s_i$, $l_i$, $n$ of Gauss's lemma. Write $ja = p\lfloor ja/p\rfloor + r_j$.

| Step | Statement | Reason |
|---|---|---|
| 1 | Sum over $j$: $\ a\sum j = pT + \sum s_i + \sum l_i$ | Division with remainder, summed |
| 2 | $\sum_{j} j = \sum s_i + \sum (p - l_i) = \sum s_i + np - \sum l_i$ | Step 5 of Gauss's lemma |
| 3 | Subtract Step 2 from Step 1: $(a - 1)\sum j = p(T - n) + 2\sum l_i$ | Algebra |
| 4 | $a$ odd means $a - 1$ even, so the left side is even; $2\sum l_i$ is even | Hypothesis |
| 5 | Hence $p(T - n)$ is even, and since $p$ is odd, $T \equiv n \pmod 2$ | Step 4 |
| 6 | $\left(\tfrac{a}{p}\right) = (-1)^n = (-1)^T$ | Gauss's lemma |

```{admonition} Theorem 5.4.4 (Law of quadratic reciprocity)
Let $p$ and $q$ be distinct odd primes. Then

$$\left(\frac{p}{q}\right)\left(\frac{q}{p}\right) = (-1)^{\frac{p-1}{2}\cdot\frac{q-1}{2}}.$$

Equivalently: if $p \equiv 1 \pmod 4$ or $q \equiv 1 \pmod 4$, then $\left(\tfrac{p}{q}\right) = \left(\tfrac{q}{p}\right)$; if $p \equiv q \equiv 3 \pmod 4$, then $\left(\tfrac{p}{q}\right) = -\left(\tfrac{q}{p}\right)$.
```

*Two-column proof (Eisenstein's lattice-point argument).* Consider the rectangle with corners $(0,0)$ and $(p/2, q/2)$ and the **lattice points** $(x, y)$ with integer coordinates $1 \le x \le \tfrac{p-1}{2}$, $1 \le y \le \tfrac{q-1}{2}$.

| Step | Statement | Reason |
|---|---|---|
| 1 | The rectangle contains $\tfrac{p-1}{2}\cdot\tfrac{q-1}{2}$ lattice points | Product of the two ranges |
| 2 | No lattice point lies on the diagonal $y = qx/p$ | $py = qx$ would force $p \mid x$ (Euclid's Lemma, $p \nmid q$), impossible for $0 < x < p$ |
| 3 | For fixed $x = j$, the lattice points below the diagonal have $1 \le y \le \lfloor qj/p\rfloor$, which is at most $(q-1)/2$ since $qj/p < q/2$ | Counting |
| 4 | So the number of lattice points below the diagonal is $T(q, p) = \sum_{j=1}^{(p-1)/2}\lfloor qj/p \rfloor$ | Step 3 |
| 5 | Similarly the points above the diagonal satisfy $x < py/q$; for fixed $y = i$ there are $\lfloor pi/q \rfloor$ of them (and $x \le (p-1)/2$ automatically). Their number is $T(p, q)$ | Same argument with the roles of $p, q$ exchanged |
| 6 | Hence $T(q, p) + T(p, q) = \tfrac{p-1}{2}\cdot\tfrac{q-1}{2}$ | Steps 1, 2, 4, 5 |
| 7 | If $p, q$ are odd, the parity lemma gives $\left(\tfrac{q}{p}\right) = (-1)^{T(q,p)}$ and $\left(\tfrac{p}{q}\right) = (-1)^{T(p,q)}$ | Lemma 5.4.3 (applied with $a = q$, then with $a = p$, both odd) |
| 8 | Multiply: $\left(\tfrac{p}{q}\right)\left(\tfrac{q}{p}\right) = (-1)^{T(p,q) + T(q,p)} = (-1)^{\frac{p-1}{2}\frac{q-1}{2}}$ | Steps 6 and 7 |

The exponent $\tfrac{p-1}{2}\cdot\tfrac{q-1}{2}$ is odd exactly when both factors are odd, i.e., when $p \equiv q \equiv 3 \pmod 4$. $\blacksquare$

**Reading the law.** Whether $p$ is a square modulo $q$ and whether $q$ is a square modulo $p$ are the same question, except for a sign flip when both primes are $3 \bmod 4$. Combined with $\left(\tfrac{a}{p}\right)$ depending only on $a \bmod p$, this gives a Euclid-like algorithm.

**Application: when is 3 a square?** By reciprocity, for a prime $p > 3$: $\left(\tfrac{3}{p}\right) = \left(\tfrac{p}{3}\right)(-1)^{(p-1)/2}$. Cases by $p \bmod 12$: $p \equiv 1$: $\left(\tfrac{1}{3}\right)(+1) = 1$; $p \equiv 5$: $\left(\tfrac{2}{3}\right)(+1) = -1$; $p \equiv 7$: $\left(\tfrac{1}{3}\right)(-1) = -1$; $p \equiv 11$: $\left(\tfrac{2}{3}\right)(-1) = 1$. So **3 is a residue modulo $p$ iff $p \equiv \pm 1 \pmod{12}$.**

## 5.4.4 The Jacobi symbol

To compute $\left(\tfrac{a}{p}\right)$ with the law above we would have to factor $a$ into primes at every flip. The **Jacobi symbol** removes this obstacle.

```{admonition} Definition 5.4.5 (Jacobi symbol)
Let $n$ be an odd positive integer with prime factorization $n = p_1^{e_1}\cdots p_r^{e_r}$. For any integer $a$,

$$\left(\frac{a}{n}\right) = \prod_{i=1}^r\left(\frac{a}{p_i}\right)^{e_i},$$

a product of Legendre symbols. For $n = 1$ the value is $1$.
```

It has the properties (for odd positive $m, n$): $\left(\tfrac{ab}{n}\right) = \left(\tfrac{a}{n}\right)\left(\tfrac{b}{n}\right)$; $\left(\tfrac{a}{mn}\right) = \left(\tfrac{a}{m}\right)\left(\tfrac{a}{n}\right)$; $\left(\tfrac{a}{n}\right)$ depends only on $a \bmod n$; $\left(\tfrac{-1}{n}\right) = (-1)^{(n-1)/2}$; $\left(\tfrac{2}{n}\right) = (-1)^{(n^2-1)/8}$; and **reciprocity**: if $m, n$ are odd, positive and coprime, $\left(\tfrac{m}{n}\right)\left(\tfrac{n}{m}\right) = (-1)^{\frac{m-1}{2}\frac{n-1}{2}}$. These follow from the prime case by multiplying over the prime factors (we use them without further proof; Exercise 12 asks for one).

With them we compute $\left(\tfrac{a}{n}\right)$ *without factoring*: reduce $a$ modulo $n$, pull out factors of 2 using the law for 2, flip with reciprocity, repeat. This is the Euclidean algorithm with signs.

```{admonition} Common Mistakes
:class: warning
**Believing $\left(\tfrac{a}{n}\right) = 1$ means $a$ is a square mod $n$.** For composite $n$ this is false: $\left(\tfrac{2}{15}\right) = \left(\tfrac{2}{3}\right)\left(\tfrac{2}{5}\right) = (-1)(-1) = 1$, yet $x^2 \equiv 2 \pmod{15}$ has no solution (2 is a non-residue mod 3). Only $\left(\tfrac{a}{n}\right) = -1$ proves that $a$ is a non-square.

**Forgetting the sign flip when both are $3 \bmod 4$.** $\left(\tfrac{7}{19}\right) = -\left(\tfrac{19}{7}\right)$.

**Flipping when the numbers are not coprime or the top is even.** Reciprocity needs both numbers odd. Remove factors of 2 first with $\left(\tfrac{2}{n}\right)$.

**Applying reciprocity before reducing.** Always reduce the top modulo the bottom first, otherwise the numbers grow.

**Using the symbol with an even bottom.** Defined only for odd positive $n$.
```

**Quick Check 1.** Is $3$ a quadratic residue modulo $37$? ($37 \equiv 1 \pmod{12}$.)

**Quick Check 2.** Compute $\left(\tfrac{2}{17}\right)$ and $\left(\tfrac{2}{19}\right)$.

```{admonition} Answers to Quick Checks
:class: dropdown
**1.** Yes: $37 \equiv 1 \pmod{12}$, so $\left(\tfrac{3}{37}\right) = 1$. Indeed $15^2 = 225 = 6\cdot 37 + 3$.

**2.** $17 \equiv 1 \pmod 8$, so $\left(\tfrac{2}{17}\right) = 1$ ($6^2 = 36 \equiv 2$). $19 \equiv 3 \pmod 8$, so $\left(\tfrac{2}{19}\right) = -1$.
```

## 5.4.5 Do it by hand

**Example 5.4.2.** Compute $\left(\tfrac{7}{19}\right)$. Both $\equiv 3 \pmod 4$, so $\left(\tfrac{7}{19}\right) = -\left(\tfrac{19}{7}\right) = -\left(\tfrac{5}{7}\right)$. The residues modulo 7 are $\{1, 2, 4\}$, so $\left(\tfrac{5}{7}\right) = -1$ and $\left(\tfrac{7}{19}\right) = +1$. Check: $8^2 = 64 = 3\cdot 19 + 7$ ✓.

**Example 5.4.3.** Is $219$ a quadratic residue modulo the prime $383$? $219 = 3\cdot 73$. For $\left(\tfrac{3}{383}\right)$: both $\equiv 3 \pmod 4$, so $= -\left(\tfrac{383}{3}\right) = -\left(\tfrac{2}{3}\right) = 1$. For $\left(\tfrac{73}{383}\right)$: $73 \equiv 1 \pmod 4$, so $= \left(\tfrac{383}{73}\right) = \left(\tfrac{18}{73}\right) = \left(\tfrac{2}{73}\right)\left(\tfrac{9}{73}\right) = 1\cdot 1$ since $73 \equiv 1 \pmod 8$. So $\left(\tfrac{219}{383}\right) = 1\cdot 1 = 1$: yes.

**Example 5.4.4 (Jacobi algorithm).** $\left(\tfrac{105}{317}\right)$ where 317 is prime. $105 = 3\cdot 5\cdot 7$ but with the Jacobi rules we don't factor: flip directly (the top 105 is odd, bottom 317; $317 \equiv 1 \pmod 4$): $\left(\tfrac{105}{317}\right) = \left(\tfrac{317}{105}\right) = \left(\tfrac{2}{105}\right)$ since $317 - 3\cdot 105 = 2$. $105 \equiv 1 \pmod 8$, so $\left(\tfrac{2}{105}\right) = 1$. So $\left(\tfrac{105}{317}\right) = 1$.

## 5.4.6 Counterexamples and flawed proofs

```{admonition} Where is the error?
A student computes: *"$\left(\tfrac{5}{21}\right) = \left(\tfrac{21}{5}\right) = \left(\tfrac{1}{5}\right) = 1$, so 5 is a square modulo 21."*

**What is wrong?** The reciprocity step is correct for the Jacobi symbol ($21 \equiv 1 \pmod 4$), giving $\left(\tfrac{5}{21}\right) = 1$. But for composite $n = 21$ this does not mean that 5 is a square modulo 21. Modulo 3: $5 \equiv 2$ is a non-residue ($\left(\tfrac{5}{3}\right) = -1$), and modulo 7: $5$ is a non-residue ($\left(\tfrac{5}{7}\right) = -1$). The product is $+1$, but $x^2 \equiv 5$ has no solution mod 3.
```

**Is it true?** "$\left(\tfrac{a}{n}\right) = -1$ implies $a$ is not a square modulo $n$." True: if $a \equiv x^2 \pmod n$ then $a$ is a square (or divisible by $p$) modulo every prime factor, so every Legendre factor is $+1$ or $0$, and the product cannot be $-1$.

**Is it true?** "If $\left(\tfrac{a}{p}\right) = \left(\tfrac{b}{p}\right) = -1$, then $\left(\tfrac{a+b}{p}\right) = 1$." False: modulo 11 the non-residues are $2, 6, 7, 8, 10$, and $2 + 6 = 8$ is again a non-residue. (Modulo 7 the statement happens to hold for every pair, which is why one small example is not a proof.)

## 5.4.7 Now do it in Python

```python
import math
import random
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def is_prime(n):
    return n > 1 and all(n % q for q in range(2, int(n**0.5) + 1))

def legendre(a, p):
    a %= p
    if a == 0: return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1

def jacobi(a, n):
    """Jacobi symbol (a/n) for odd n > 0, by reduce / remove 2s / flip."""
    assert n > 0 and n % 2 == 1
    a %= n; result = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5): result = -result
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3: result = -result
        a %= n
    return result if n == 1 else 0

print("(7/19) =", jacobi(7, 19), "| (219/383) =", jacobi(219, 383), "| (105/317) =", jacobi(105, 317), "| (5/21) =", jacobi(5, 21), "| (2/15) =", jacobi(2, 15))
print("squares mod 15:", sorted({x * x % 15 for x in range(15)}), "| squares mod 21:", sorted({x * x % 21 for x in range(21)}))

# reciprocity for all pairs of odd primes below 200
ps = [p for p in range(3, 200) if is_prime(p)]
viol = sum(legendre(p, q) * legendre(q, p) != (-1) ** (((p - 1) // 2) * ((q - 1) // 2)) for p in ps for q in ps if p != q)
print("odd prime pairs checked:", len(ps) * (len(ps) - 1), "| violations of reciprocity:", viol)
print("2 is a residue iff p = +-1 mod 8 (primes < 2000):", all((legendre(2, p) == 1) == (p % 8 in (1, 7)) for p in range(3, 2000) if is_prime(p)))
print("3 is a residue iff p = +-1 mod 12 (primes 5..2000):", all((legendre(3, p) == 1) == (p % 12 in (1, 11)) for p in range(5, 2000) if is_prime(p)))
print("Jacobi = Legendre for prime n:", all(jacobi(a, p) == legendre(a, p) for p in ps for a in range(0, 3 * p)))
print("Jacobi multiplicative in a and in n (random tests):",
      all(jacobi(a * b, n) == jacobi(a, n) * jacobi(b, n) for n in range(1, 400, 2) for a in range(1, 30) for b in range(1, 30))
      and all(jacobi(a, m * n) == jacobi(a, m) * jacobi(a, n) for m in range(1, 40, 2) for n in range(1, 40, 2) for a in range(1, 40)))
rr = [(m, n) for m in range(1, 200, 2) for n in range(1, 200, 2) if math.gcd(m, n) == 1 and m > 1 and n > 1]
print("Jacobi reciprocity holds for", len(rr), "coprime odd pairs:", all(jacobi(m, n) * jacobi(n, m) == (-1) ** (((m - 1) // 2) * ((n - 1) // 2)) for m, n in rr))
```

All the identities check out: Legendre reciprocity for all 1,980 ordered pairs of distinct odd primes below 200, the laws for 2 and 3, the Jacobi properties, and Jacobi reciprocity for coprime odd pairs. The hand computations $(7/19) = 1$, $(219/383) = 1$, $(105/317) = 1$ are confirmed, and $(5/21) = (2/15) = 1$ although neither is a square (squares mod 15 are $\{0, 1, 4, 6, 9, 10\}$, mod 21 are $\{0, 1, 4, 7, 9, 15, 16, 18\}$).

## 5.4.8 Data science connection

**Beyond Fermat: the Solovay–Strassen test.** In Lecture 4.5 we tested whether a candidate $n$ is prime by Fermat's test ($a^{n-1} \equiv 1$) and the stronger Miller–Rabin test. The Jacobi symbol gives a third test. For an odd prime $n$, Euler's criterion says $a^{(n-1)/2} \equiv \left(\tfrac{a}{n}\right) \pmod n$. For composite $n$ this usually fails. An odd composite $n$ with $a^{(n-1)/2} \equiv \left(\tfrac{a}{n}\right) \pmod n$ (and $\gcd(a, n) = 1$) is an **Euler pseudoprime to base $a$**, and $a$ is called an **Euler liar**. The Solovay–Strassen test with $k$ random bases accepts a composite with probability at most $2^{-k}$, because (a known theorem, not proved here; see Rosen's section on Euler pseudoprimes) for every odd composite $n$ at most half of the bases $a$ are Euler liars. This is a **guaranteed** error bound for every composite, unlike the Fermat test, for which Carmichael numbers fool all coprime bases.

We compare three tests on all odd composites below $10^3$, $10^4$, $10^5$ with the single base $a = 2$, and also test the guarantee of "at most half liars" on every odd composite below 3,000, and then run the tests on two **real** sets of numbers from earlier modules: the 1,342 prime odd timestamps of the 2025 earthquakes (Lecture 4.3, file `ch01/data/usgs_earthquakes_2025.xlsx`), which every correct test must accept, and the 750 Fermat pseudoprimes to base 2 below $10^7$ listed by the OEIS (sequence A001567, file `ch04/data/oeis_A001567_pseudoprimes_base2.xlsx`), the composites that already fool the Fermat test.

```python
def fermat_ok(n, a): return pow(a, n - 1, n) == 1
def euler_ok(n, a):
    j = jacobi(a, n)
    return j != 0 and pow(a, (n - 1) // 2, n) == j % n
def strong_ok(n, a):
    d, s = n - 1, 0
    while d % 2 == 0: d //= 2; s += 1
    x = pow(a, d, n)
    if x in (1, n - 1): return True
    for _ in range(s - 1):
        x = x * x % n
        if x == n - 1: return True
    return False

rows = []
nested = True
for N in [10**3, 10**4, 10**5]:
    comp = [n for n in range(3, N, 2) if not is_prime(n)]
    F = {n for n in comp if fermat_ok(n, 2)}
    E = {n for n in comp if euler_ok(n, 2)}
    S = {n for n in comp if strong_ok(n, 2)}
    nested &= (S <= E <= F)
    rows += [(N, "Fermat", len(F)), (N, "Euler", len(E)), (N, "strong (Miller-Rabin)", len(S))]
cnt = pd.DataFrame(rows, columns=["bound", "test", "composites_passing_base_2"])
print(cnt.pivot(index="bound", columns="test", values="composites_passing_base_2"))
print("strong pseudoprimes subset of Euler pseudoprimes subset of Fermat pseudoprimes (n < 10^5, base 2):", nested)

# share of Euler liars among a = 1..n-1 for every odd composite n < 3000
liar_share = []
for n in range(9, 3000, 2):
    if is_prime(n): continue
    liars = sum(euler_ok(n, a) for a in range(1, n))
    liar_share.append((n, liars / (n - 1)))
ls = pd.DataFrame(liar_share, columns=["n", "share"])
print("odd composites n < 3000:", len(ls), "| maximum share of Euler liars:", round(float(ls.share.max()), 3), "| at n =", int(ls.n[ls.share.idxmax()]), "| never above 1/2:", bool((ls.share <= 0.5).all()))

eq = pd.read_excel("../../ch01/data/usgs_earthquakes_2025.xlsx", sheet_name="events")
primes_c = [n for n in sorted(set(int(t) for t in eq.unix_seconds if t % 2 == 1)) if is_prime(n)]
psp = pd.read_excel("../../ch04/data/oeis_A001567_pseudoprimes_base2.xlsx", sheet_name="pseudoprimes")
comp_c = [int(n) for n in psp.n]
print("prime timestamps:", len(primes_c), "| OEIS base-2 pseudoprimes:", len(comp_c), "| any of them prime?", any(is_prime(n) for n in comp_c))
print("pseudoprimes passing Fermat base 2:", sum(fermat_ok(n, 2) for n in comp_c),
      "| Euler base 2:", sum(euler_ok(n, 2) for n in comp_c),
      "| strong base 2:", sum(strong_ok(n, 2) for n in comp_c))
print("prime timestamps failing Euler base 2 (should be 0):", sum(not euler_ok(n, 2) for n in primes_c))
rg = random.Random(5404)
fooled = sum(all(euler_ok(n, rg.randrange(2, n - 1)) for _ in range(10)) for n in comp_c)
print("pseudoprimes accepted by 10 random Euler bases:", fooled)

fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
x = np.arange(3); w = 0.26
for i, (t, c) in enumerate([("Fermat", "#999999"), ("Euler", "#4C72B0"), ("strong (Miller-Rabin)", "#C44E52")]):
    ax[0].bar(x + (i - 1) * w, cnt[cnt.test == t].composites_passing_base_2.values, w, label=t, color=c)
ax[0].set_xticks(x); ax[0].set_xticklabels(["< 10^3", "< 10^4", "< 10^5"])
ax[0].set_ylabel("composites passing the base 2 test"); ax[0].legend(); ax[0].set_title("Strong < Euler < Fermat")
ax[1].scatter(ls.n, ls.share, s=5, color="#4C72B0")
ax[1].axhline(0.5, color="k", ls="--", lw=1, label="theorem: at most 1/2")
ax[1].set_xlabel("odd composite n"); ax[1].set_ylabel("share of bases that are Euler liars"); ax[1].legend()
ax[1].set_title("Euler liars never exceed half")
plt.tight_layout(); plt.savefig("../figures/fig_5_4_euler.png", dpi=130)
```

<!-- output: euler -->
```text
test    Euler  Fermat  strong (Miller-Rabin)
bound                                       
1000        1       3                      0
10000      12      22                      5
100000     36      78                     16
strong pseudoprimes subset of Euler pseudoprimes subset of Fermat pseudoprimes (n < 10^5, base 2): True
odd composites n < 3000: 1070 | maximum share of Euler liars: 0.375 | at n = 1729 | never above 1/2: True
prime timestamps: 1342 | OEIS base-2 pseudoprimes: 750 | any of them prime? False
pseudoprimes passing Fermat base 2: 750 | Euler base 2: 375 | strong base 2: 162
prime timestamps failing Euler base 2 (should be 0): 0
pseudoprimes accepted by 10 random Euler bases: 0
```

![Figure 5.4](figures/fig_5_4_euler.png)

*Figure 5.4. Left: number of odd composites that pass each base 2 test below $10^3$, $10^4$, $10^5$. Every strong pseudoprime is an Euler pseudoprime, and every Euler pseudoprime is a Fermat pseudoprime, in this range. Right: for every odd composite below 3,000, the share of bases that are Euler liars.*

**Reading the result.** The three tests are nested in this range, and the order of strictness matches the theory: Fermat accepts the most composites, Miller–Rabin the fewest. The guarantee "at most half of the bases lie" holds for all 1,070 odd composites below 3,000 that we checked; the largest share of liars is 0.375, at $n = 1729$ (a Carmichael number). On the real numbers, no prime timestamp fails the Euler test, as Euler's criterion guarantees. All 750 OEIS pseudoprimes fool the Fermat test with base 2 by definition, but only 375 of them (exactly half) also pass the Euler test with base 2, and 162 pass the strong test (the same 162 found in Lecture 4.5). None of the 750 survives 10 random Euler bases. The practical conclusion, as an opinion based on these numbers: the Euler test is a clear improvement over Fermat, but the Miller–Rabin test is stronger still (its liar share is at most $1/4$ for composites, Lecture 4.5), which is why it is the one used in practice. The Jacobi symbol is nonetheless the right tool when we need a *fast quadratic residuosity* check without a modular exponentiation, and it appears in cryptographic protocols.

## 5.4.9 Exercises

### Quick Check

1. Compute $\left(\tfrac{2}{31}\right)$ and $\left(\tfrac{2}{29}\right)$.
2. State quadratic reciprocity.
3. For which $p$ is $-1$ a square, for which $p$ is $2$ a square?
4. Is $\left(\tfrac{a}{15}\right) = 1$ enough to conclude that $a$ is a square mod 15?

### Basic Practice

5. Compute $\left(\tfrac{11}{23}\right)$, $\left(\tfrac{13}{37}\right)$, and $\left(\tfrac{29}{53}\right)$ by reciprocity.
6. Is $-42$ a square modulo $97$? (Hint: $-42 = -1\cdot 2\cdot 3\cdot 7$.)
7. Use Gauss's lemma to compute $\left(\tfrac{5}{13}\right)$ by counting the residues $>6.5$ among $5, 10, 15, 20, 25, 30$.
8. Find all primes $p > 5$ for which $5$ is a quadratic residue: use reciprocity to show that it is iff $p \equiv \pm 1 \pmod 5$.

### Intermediate Practice

9. Prove, as a two-column proof, that for an odd prime $p$ and $a = -1$, Gauss's lemma gives $\left(\tfrac{-1}{p}\right) = (-1)^{(p-1)/2}$. (Hint: $-j \equiv p - j$.)
10. Complete the proof that $\left(\tfrac{3}{p}\right) = 1$ iff $p \equiv \pm 1 \pmod{12}$ by checking the four cases $p \equiv 1, 5, 7, 11 \pmod{12}$ of Section 5.4.3.
11. Prove that if $n$ is an odd composite and $\left(\tfrac{a}{n}\right) = -1$, then $a$ is not a square modulo $n$.
12. Prove that the Jacobi symbol is multiplicative in the top: $\left(\tfrac{ab}{n}\right) = \left(\tfrac{a}{n}\right)\left(\tfrac{b}{n}\right)$.

### Conceptual Understanding

13. **Valid or invalid?** "Since $\left(\tfrac{3}{11}\right) = 1$ and $\left(\tfrac{11}{3}\right) = -1$, reciprocity is false." Check which prime classes are involved and decide.
14. **Is it true?** "If $\left(\tfrac{a}{n}\right) = 1$ for an odd composite $n$ then $a$ is a square modulo $n$." Use $n = 15$.
15. **Counterexample or proof?** "For every odd composite $n$ there is $a$ with $\left(\tfrac{a}{n}\right) = 1$ but $a$ not a square." Find the example for $n = 21$.
16. **Where is the error?** A student writes $\left(\tfrac{14}{23}\right) = \left(\tfrac{23}{14}\right)$. Why can't reciprocity be applied directly here, and how do you fix it?

### Python Practice

17. Verify the supplementary law for $-1$ using `jacobi(-1, n)` for all odd $n < 500$ (it holds for Jacobi, not only primes).
18. Count, for $n < 2000$, the number of odd composite $n$ that pass the Euler test for *all* bases coprime to $n$. Compare with the Carmichael numbers below 2000 (561, 1105, 1729).
19. Implement a full Solovay–Strassen test with $k$ random bases and run it on 500 random odd 40-bit candidates; report the share of primes among them and compare with $1/\ln(2^{40})$.
20. Time `jacobi(a, n)` and `pow(a, (n-1)//2, n)` for 1,000 random 512-bit odd $n$ and compare. (Both are correct; which is faster in Python? Report your measurement, don't assume.)

### Visualization Practice

21. Make a $60 \times 60$ image of $\left(\tfrac{a}{p}\right)$ for $a = 0, \dots, 59$ against the 60 first odd primes and look for the bands predicted by reciprocity.

### Challenge

22. Prove that there are infinitely many primes $p \equiv 1 \pmod 4$. (Hint: let $N = (2 q_1\cdots q_k)^2 + 1$ and use that $-1$ is a square modulo every prime divisor of $N$.)
23. Prove that if $q$ is a prime divisor of $x^2 + 1$, then $q = 2$ or $q \equiv 1 \pmod 4$.

### Hints and Solutions

```{admonition} Solutions to Quick Check
:class: dropdown
1. $31 \equiv 7 \pmod 8$: $\left(\tfrac{2}{31}\right) = 1$ ($8^2 = 64 = 2\cdot 31 + 2$). $29 \equiv 5 \pmod 8$: $\left(\tfrac{2}{29}\right) = -1$.
2. See Theorem 5.4.4.
3. $-1$ is a square iff $p \equiv 1 \pmod 4$; $2$ is a square iff $p \equiv \pm 1 \pmod 8$.
4. No; $\left(\tfrac{2}{15}\right) = 1$ but 2 is not a square mod 15.
```

```{admonition} Solutions to Basic Practice
:class: dropdown
5. $\left(\tfrac{11}{23}\right)$: both $\equiv 3 \pmod 4$, so $= -\left(\tfrac{23}{11}\right) = -\left(\tfrac{1}{11}\right) = -1$. $\left(\tfrac{13}{37}\right) = \left(\tfrac{37}{13}\right) = \left(\tfrac{11}{13}\right) = \left(\tfrac{13}{11}\right) = \left(\tfrac{2}{11}\right) = -1$. $\left(\tfrac{29}{53}\right) = \left(\tfrac{53}{29}\right) = \left(\tfrac{24}{29}\right) = \left(\tfrac{2}{29}\right)^3\left(\tfrac{3}{29}\right) = (-1)\left(\tfrac{3}{29}\right)$; $\left(\tfrac{3}{29}\right) = \left(\tfrac{29}{3}\right) = \left(\tfrac{2}{3}\right) = -1$. So the answer is $(-1)(-1) = 1$.
6. $\left(\tfrac{-1}{97}\right) = 1$ ($97 \equiv 1 \pmod 4$). $\left(\tfrac{2}{97}\right) = 1$ ($97 \equiv 1 \pmod 8$). $\left(\tfrac{3}{97}\right) = \left(\tfrac{97}{3}\right) = \left(\tfrac{1}{3}\right) = 1$. $\left(\tfrac{7}{97}\right) = \left(\tfrac{97}{7}\right) = \left(\tfrac{6}{7}\right) = \left(\tfrac{2}{7}\right)\left(\tfrac{3}{7}\right) = 1\cdot(-1) = -1$. Product: $-1$. So $-42$ is **not** a square modulo 97.
7. The residues of $5j$ mod 13: $5, 10, 2, 7, 12, 4$. Above $6.5$: $10, 7, 12$, so $n = 3$ and $\left(\tfrac{5}{13}\right) = -1$. (Check: the squares mod 13 are $\{1, 3, 4, 9, 10, 12\}$ and $5$ is not among them.)
8. $\left(\tfrac{5}{p}\right) = \left(\tfrac{p}{5}\right)$ since $5 \equiv 1 \pmod 4$. The residues modulo 5 are $1, 4$, so 5 is a square mod $p$ iff $p \equiv 1, 4 \pmod 5$.
```

```{admonition} Solutions to Intermediate Practice
:class: dropdown
9. The numbers $-1, -2, \dots, -(p-1)/2$ reduce to $p - 1, \dots, p - (p-1)/2$, all greater than $p/2$, so $n = (p-1)/2$.
10. $\left(\tfrac{3}{p}\right) = \left(\tfrac{p}{3}\right)(-1)^{(p-1)/2}$. For $p \equiv 1, 5, 7, 11 \pmod{12}$ the two factors are $(+1)(+1)$, $(-1)(+1)$, $(+1)(-1)$, $(-1)(-1)$ respectively, because $p \bmod 3 = 1, 2, 1, 2$ and $p \bmod 4 = 1, 1, 3, 3$.
11. If $a \equiv x^2 \pmod n$, then $a$ is a square (or $0$) modulo every prime $p \mid n$, so each factor $\left(\tfrac{a}{p}\right) \in \{0, 1\}$ and the product cannot be $-1$.
12. Multiply the Legendre symbols over the prime factors of $n$ and use $\left(\tfrac{ab}{p}\right) = \left(\tfrac{a}{p}\right)\left(\tfrac{b}{p}\right)$ for each factor.
```

```{admonition} Solutions to Conceptual Understanding
:class: dropdown
13. Valid check: $3 \equiv 3 \pmod 4$ and $11 \equiv 3 \pmod 4$: both are $3 \bmod 4$, so reciprocity predicts opposite signs. $\left(\tfrac{3}{11}\right) = 1$, $\left(\tfrac{11}{3}\right) = \left(\tfrac{2}{3}\right) = -1$: they are opposite, as predicted. Reciprocity is not contradicted.
14. False, e.g., $\left(\tfrac{2}{15}\right) = 1$, but squares mod 15 are $\{0, 1, 4, 6, 9, 10\}$.
15. For $n = 21$: $a = 5$ has $\left(\tfrac{5}{21}\right) = (-1)(-1) = 1$, but 5 is not a square mod 3.
16. The bottom of the symbol must be an odd positive integer, and the top should first be made odd by removing factors of 2: $\left(\tfrac{14}{23}\right) = \left(\tfrac{2}{23}\right)\left(\tfrac{7}{23}\right) = (1)\left(\tfrac{7}{23}\right) = -\left(\tfrac{23}{7}\right) = -\left(\tfrac{2}{7}\right) = -1$. (Here $23 \equiv 7 \pmod 8$ gives $\left(\tfrac{2}{23}\right) = 1$.)
```

```{admonition} Hints for Python, Visualization, and Challenge problems
:class: dropdown
**17.** `all(jacobi(-1, n) == (-1) ** ((n - 1) // 2) for n in range(1, 500, 2))`.

**18.** For each odd composite, test `euler_ok(n, a)` for all $a$ coprime to $n$. Expect that none passes for all bases, in contrast to the Carmichael numbers for Fermat's test.

**19.** Use `random.getrandbits(40) | 1`; among all integers near $2^{40}$ the prime density is about $1/\ln(2^{40}) \approx 3.6\%$, so about $7.2\%$ of odd candidates.

**20.** Use `time.perf_counter()` and report your own measurement.

**21.** Use `plt.imshow` with the matrix of symbols.

**22.** Suppose the primes $q_1, \dots, q_k$ are all the primes $\equiv 1 \pmod 4$. $N = (2q_1\cdots q_k)^2 + 1$ is odd and every prime divisor $r$ of $N$ has $-1$ as a square mod $r$, so $r \equiv 1 \pmod 4$ by Corollary 5.3.6, but $r$ divides none of the $q_i$: contradiction.

**23.** If $q \mid x^2 + 1$ and $q$ is odd, then $x^2 \equiv -1 \pmod q$, so $-1$ is a quadratic residue and $q \equiv 1 \pmod 4$ (Corollary 5.3.6).
```

## 5.4.10 Summary

**Gauss's lemma**: $\left(\tfrac{a}{p}\right) = (-1)^n$ with $n$ the number of least residues of $a, 2a, \dots, \tfrac{p-1}{2}a$ above $p/2$. It yields the supplementary laws: $\left(\tfrac{-1}{p}\right) = (-1)^{(p-1)/2}$ and $\left(\tfrac{2}{p}\right) = (-1)^{(p^2-1)/8}$. With the parity lemma and a lattice-point count it gives **quadratic reciprocity**: $\left(\tfrac{p}{q}\right)\left(\tfrac{q}{p}\right) = (-1)^{\frac{p-1}{2}\frac{q-1}{2}}$. The **Jacobi symbol** extends the Legendre symbol to odd composite bottoms, is computable like the Euclidean algorithm, and $-1$ proves a non-square, while $+1$ proves nothing when the bottom is composite. The Euler (Solovay–Strassen) test built on it accepts a composite for at most half of the bases and is stricter than Fermat's test but weaker than Miller–Rabin.

```{admonition} Say it out loud
:class: note
In 60 seconds, explain to a classmate how to decide whether 219 is a square modulo the prime 383 without a computer, naming each rule you use (reduce, remove factors of 2, flip with a possible sign change).
```

*Parallel reading:* Burton, *Elementary Number Theory*, Section 9.3 (Quadratic Reciprocity) and Section 9.4 (Quadratic Congruences with Composite Moduli); Rosen, *Elementary Number Theory and Its Applications*, Section 9.2 (The Law of Quadratic Reciprocity), Section 9.3 (The Jacobi Symbol), and Section 9.4 (Euler Pseudoprimes).
