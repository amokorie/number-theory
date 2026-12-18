# 3.6 Möbius Inversion

Lecture 3.5 gave us the identity $\sum_{d \mid n}\varphi(d) = n$: if you *sum* $\varphi$ over the divisors of $n$, you get $n$. Can we go backwards and recover $\varphi$ from this sum? The Möbius function $\mu$ is exactly the tool that undoes a sum over divisors. In this lecture we define $\mu$, prove its key property, prove the Möbius inversion formula in both directions, and then use it to count integers that are relatively prime to a given number without ever scanning them. That gives us a new reason for the constant $6/\pi^2 \approx 0.6079$ that appeared in Lecture 3.5, and a cautionary tale about a famous conjecture that held up to a very large range of integers and is nonetheless false.

**Contents**

- 3.6.1 The Möbius function
- 3.6.2 The key identity
- 3.6.3 Möbius inversion
- 3.6.4 Consequences: $\varphi$, counting coprime integers
- 3.6.5 Do it by hand
- 3.6.6 Counterexamples and flawed proofs
- 3.6.7 Now do it in Python
- 3.6.8 Data science connection
- 3.6.9 Exercises
- 3.6.10 Summary

```{admonition} Objectives for this lecture
**You will understand:**

- that $\mu(n)$ records whether $n$ is squarefree and, if so, whether it has an even or odd number of prime factors;
- that the sum $\sum_{d \mid n}\mu(d)$ is 1 when $n = 1$ and 0 otherwise, and that this single fact is why inversion works;
- that Möbius inversion exchanges "sum over divisors" with "signed sum over divisors", just as subtraction undoes addition;
- that counting the integers up to $N$ that are coprime to $m$ is an inclusion–exclusion argument organized by the squarefree divisors of $m$;
- that the share of coprime pairs of integers is close to $6/\pi^2$, and that this is a statement supported by computation and by a theorem we state without proof;
- that a conjecture can hold on every case you can compute and still be false (the Mertens conjecture).

**You will be able to:**

- state the definition of $\mu(n)$ and compute it for small $n$;
- prove $\sum_{d\mid n}\mu(d) = [n = 1]$ and the Möbius inversion formula in both directions;
- use inversion to derive $\varphi(n) = \sum_{d\mid n}\mu(d)\,n/d$ and to express $n$ in terms of $\sigma$;
- count integers up to $N$ coprime to $m$ using $\sum_{d \mid m}\mu(d)\lfloor N/d \rfloor$, and count coprime pairs in a square grid;
- identify the error in an argument that treats evidence as proof;
- compute $\mu$ and the Mertens function in Python, verify inversion, and estimate the probability that two integers are coprime.
```

## 3.6.1 The Möbius function

```{admonition} Definition 3.6.1 (Möbius function)
$\mu(1) = 1$. For $n > 1$ with prime factorization $n = p_1^{e_1}\cdots p_k^{e_k}$:

$$\mu(n) = \begin{cases} 0 & \text{if some } e_i \ge 2 \ (n \text{ is not squarefree}),\\ (-1)^k & \text{if all } e_i = 1 \ (n \text{ is a product of } k \text{ distinct primes}).\end{cases}$$

```

The first values are $\mu(1), \dots, \mu(10) = 1, -1, -1, 0, -1, 1, -1, 0, 0, 1$. For example $\mu(6) = (-1)^2 = 1$, $\mu(30) = (-1)^3 = -1$, and $\mu(12) = 0$ because $12 = 2^2\cdot 3$ is divisible by the square 4.

The function $\mu$ is multiplicative: if $\gcd(m, n) = 1$, then $mn$ is squarefree exactly when both $m$ and $n$ are, and then the number of prime factors of $mn$ is the sum of the numbers for $m$ and $n$, so $(-1)^{k_m + k_n} = (-1)^{k_m}(-1)^{k_n}$. If either is not squarefree, both sides are 0. Its values on prime powers are $\mu(p) = -1$ and $\mu(p^e) = 0$ for $e \ge 2$.

## 3.6.2 The key identity

```{admonition} Theorem 3.6.2
For every positive integer $n$,

$$\sum_{d \mid n}\mu(d) = \begin{cases} 1 & n = 1,\\ 0 & n > 1.\end{cases}$$

```

*Proof.* Let $F(n) = \sum_{d \mid n}\mu(d)$. Since $\mu$ is multiplicative, $F$ is multiplicative by Theorem 3.2.4. So it is enough to compute $F$ on prime powers. For $e \ge 1$,

$$F(p^e) = \mu(1) + \mu(p) + \mu(p^2) + \cdots + \mu(p^e) = 1 - 1 + 0 + \cdots + 0 = 0.$$

Hence $F(n) = 0$ whenever $n > 1$ (some prime power divides $n$, and $F$ is a product of its values on the prime powers), and $F(1) = \mu(1) = 1$. $\blacksquare$

**Example 3.6.1.** For $n = 12$ the divisors are $1, 2, 3, 4, 6, 12$ with $\mu$-values $1, -1, -1, 0, 1, 0$, which add to 0. For $n = 30$: the eight divisors have values $1, -1, -1, -1, 1, 1, 1, -1$ (for $d = 1, 2, 3, 5, 6, 10, 15, 30$), which also add to 0.

## 3.6.3 Möbius inversion

```{admonition} Theorem 3.6.3 (Möbius inversion formula)
Let $f$ and $g$ be numerical functions. Then

$$g(n) = \sum_{d \mid n} f(d)\ \text{ for all } n \quad\Longleftrightarrow\quad f(n) = \sum_{d \mid n}\mu(d)\,g\!\left(\frac nd\right)\ \text{ for all } n.$$

```

*Two-column proof ($\Rightarrow$).* Assume $g(n) = \sum_{e \mid n} f(e)$ for all $n$. Prove $f(n) = \sum_{d \mid n}\mu(d)g(n/d)$.

| Step | Statement | Reason |
|---|---|---|
| 1 | $\sum_{d \mid n}\mu(d)g(n/d) = \sum_{d \mid n}\mu(d)\sum_{e \mid n/d} f(e)$ | Hypothesis applied to $n/d$ |
| 2 | $= \sum_{e \mid n} f(e)\sum_{d \mid n/e}\mu(d)$ | Regroup the pairs $(d, e)$ with $de \mid n$ by $e$ |
| 3 | The inner sum is $1$ if $n/e = 1$ and $0$ otherwise | Theorem 3.6.2 |
| 4 | Only $e = n$ survives, so the total is $f(n)$ | Steps 2, 3 $\blacksquare$ |

*Proof ($\Leftarrow$).* Suppose $f(n) = \sum_{e \mid n}\mu(e)g(n/e)$. Then

$$\sum_{d \mid n} f(d) = \sum_{d \mid n}\sum_{e \mid d}\mu(e)\,g(d/e) = \sum_{j \mid n} g(j)\sum_{e \mid n/j}\mu(e),$$

where we regrouped the pairs $(e, d)$ by $j = d/e$. Again the inner sum is 1 only for $j = n$, so the total is $g(n)$. $\blacksquare$

**Example 3.6.2 ($\sigma$ inverted).** Since $\sigma(n) = \sum_{d\mid n} d$, inversion gives $n = \sum_{d \mid n}\mu(d)\sigma(n/d)$. For $n = 6$: $\sigma(6) - \sigma(3) - \sigma(2) + \sigma(1) = 12 - 4 - 3 + 1 = 6$.

```{admonition} Theorem 3.6.5 (Counting coprime integers)
For positive integers $N$ and $m$, the number of integers $k$ with $1 \le k \le N$ and $\gcd(k, m) = 1$ is

$$\sum_{d \mid m}\mu(d)\left\lfloor \frac Nd \right\rfloor.$$

Similarly, the number of pairs $(x, y)$ with $1 \le x, y \le K$ and $\gcd(x, y) = 1$ is $\displaystyle\sum_{d = 1}^{K}\mu(d)\left\lfloor\frac Kd\right\rfloor^2$.
```

*Proof.* By Theorem 3.6.2 applied to $n = \gcd(k, m)$, the quantity $\sum_{d \mid \gcd(k, m)}\mu(d)$ equals 1 if $\gcd(k, m) = 1$ and 0 otherwise. Adding over $k = 1, \dots, N$:

$$\#\{k \le N: \gcd(k, m) = 1\} = \sum_{k=1}^{N}\ \sum_{d \mid k,\ d \mid m}\mu(d) = \sum_{d \mid m}\mu(d)\,\#\{k \le N: d \mid k\} = \sum_{d \mid m}\mu(d)\Big\lfloor\frac Nd\Big\rfloor.$$

For pairs, use $\gcd(x, y)$ in place of $\gcd(k, m)$: the number of pairs with $d \mid x$ and $d \mid y$ is $\lfloor K/d\rfloor^2$. $\blacksquare$

This is *inclusion–exclusion*: start with $N$ integers, subtract those divisible by each prime of $m$, add back those divisible by two primes, and so on.

**The density $6/\pi^2$.** Dividing the pair count by $K^2$ gives $\sum_{d \le K}\mu(d)\lfloor K/d\rfloor^2/K^2 \approx \sum_{d \ge 1}\mu(d)/d^2$. It is a known result (not proved in this course; it uses Euler's evaluation $\sum 1/d^2 = \pi^2/6$) that this infinite sum equals $6/\pi^2 \approx 0.6079$. So the probability that two randomly chosen large integers are relatively prime is about $0.6079$. This is the same constant as the mean of $\varphi(n)/n$ and the share of squarefree integers, which we saw in Lecture 3.5 and will see again below.

## 3.6.5 Do it by hand

**Example 3.6.3.** Use Corollary 3.6.4 to compute $\varphi(12)$. Divisors with $\mu(d) \ne 0$: $1, 2, 3, 6$. So $\varphi(12) = 12 - 6 - 4 + 2 = 4$.

**Example 3.6.4.** How many integers from 1 to 100 are coprime to 30? The squarefree divisors of 30 are $1, 2, 3, 5, 6, 10, 15, 30$ with $\mu = 1, -1, -1, -1, 1, 1, 1, -1$:

$$100 - 50 - 33 - 20 + 16 + 10 + 6 - 3 = 26.$$

Check: in each block of 30 consecutive integers there are $\varphi(30) = 8$ coprime ones; three blocks (1 to 90) give 24, and 91 and 97 add 2 more.

**Example 3.6.5 (a count of pairs).** The number of pairs $(x, y)$ with $1 \le x, y \le 10$ and $\gcd = 1$ is $100 - 25 - 9 - 4 + 1 - 1 + 1 = 63$ (terms for $d = 1, 2, 3, 5, 6, 7, 10$; the other $d \le 10$ have $\mu(d) = 0$).

```{admonition} Common Mistakes
:class: warning
**Using $\mu(mn) = \mu(m)\mu(n)$ without checking coprimality.** $\mu(2\cdot 2) = 0$ but $\mu(2)^2 = 1$.

**Forgetting that $\mu(n) = 0$ for non-squarefree $n$.** Every divisor with a repeated prime drops out of the sums.

**Mixing up the two directions of inversion.** Starting from $g = \sum f$, we recover $f(n) = \sum_{d \mid n}\mu(d)\,g(n/d)$, with $g$ evaluated at $n/d$, not at $d$.

**Calling $\sum_{d \mid n}\mu(d) = 0$ true for all $n$.** For $n = 1$ the sum is 1.
```

**Quick Check 1.** Compute $\mu(30)$, $\mu(12)$, and $\mu(17)$.

**Quick Check 2.** Verify that $\sum_{d \mid 6}\mu(d) = 0$.

```{admonition} Answers to Quick Checks
:class: dropdown
**1.** $\mu(30) = (-1)^3 = -1$; $\mu(12) = 0$ (divisible by 4); $\mu(17) = -1$.

**2.** The divisors of 6 are 1, 2, 3, 6 with $\mu = 1, -1, -1, 1$, which sum to 0.
```

## 3.6.6 Counterexamples and flawed proofs

```{admonition} Where is the error?
A student argues: *"For $n = 12$, $\sum_{d \mid n}\mu(d) = 0$. For $n = 30$ it is also 0. For $n = 6$ it is 0 too. So $\sum_{d \mid n}\mu(d) = 0$ for every positive integer $n$."*

**What is wrong?** The pattern fails for $n = 1$: the only divisor is 1 and $\mu(1) = 1$. Theorem 3.6.2 has two cases. A proof must handle every $n$, including the smallest.
```

**Is it true?** "$|M(x)| < \sqrt{x}$ for every $x \ge 2$," where $M(x) = \sum_{n \le x}\mu(n)$ is the **Mertens function**. In Python below we check this for every $x$ from 2 to 10,000, and it holds. Mertens conjectured it in 1897. It is **false**: Odlyzko and te Riele proved in 1985 that it fails for some (astronomically large) $x$, using methods well beyond this course, and no explicit counterexample has been computed. Ten thousand cases, or even billions, are not a proof, and here they were not even correct evidence about the whole infinite range.

**Is it true?** "The probability that two random integers are coprime is $1/2$." Python shows 0.6084 for a $1000 \times 1000$ grid, which is not close to $1/2$.

## 3.6.7 Now do it in Python

```python
import math
from collections import Counter
import numpy as np
import pandas as pd

def factor_counts(n):
    f, d = Counter(), 2
    while d * d <= n:
        while n % d == 0:
            f[d] += 1; n //= d
        d += 1
    if n > 1: f[n] += 1
    return f

def mu(n):
    f = factor_counts(n)
    return 0 if any(e > 1 for e in f.values()) else (-1) ** len(f)

def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]

def phi(n):
    return math.prod(p**(e - 1) * (p - 1) for p, e in factor_counts(n).items()) if n > 1 else 1

print("mu(1..30):", [mu(n) for n in range(1, 31)])
print("sum_{d|n} mu(d) = [n=1] for n <= 1000:",
      all(sum(mu(d) for d in divisors(n)) == (1 if n == 1 else 0) for n in range(1, 1001)))
```

The first 30 values are $1, -1, -1, 0, -1, 1, -1, 0, 0, 1, -1, 0, -1, 1, 1, 0, -1, 0, -1, 0, 1, 1, -1, 0, 0, 1, 0, 0, -1, -1$ and Theorem 3.6.2 holds for every $n \le 1000$ (evidence, on top of the proof).

**Testing inversion on a function we invent.**

```python
f = lambda n: (n * n) % 7 + n                       # an arbitrary function
g = lambda n: sum(f(d) for d in divisors(n))        # its sum over divisors
print("inversion recovers f for n <= 500:",
      all(f(n) == sum(mu(d) * g(n // d) for d in divisors(n)) for n in range(1, 501)))
print("phi(n) = sum mu(d) n/d for n <= 500:",
      all(phi(n) == sum(mu(d) * (n // d) for d in divisors(n)) for n in range(1, 501)))
```

Both checks print `True`: the inversion formula recovers an arbitrary $f$ from its divisor sums, and $\varphi(n) = \sum_{d\mid n}\mu(d)\,n/d$ for all $n \le 500$.

**Squarefree numbers and the Mertens function.**

```python
sqf = [n for n in range(1, 101) if mu(n) != 0]
print("squarefree n <= 100:", len(sqf), "| first few:", sqf[:15])
N = 10**5
share = sum(1 for n in range(1, N + 1) if mu(n) != 0) / N
print("squarefree share up to 10^5:", round(share, 4), "| 6/pi^2:", round(6 / math.pi**2, 4))

M = np.cumsum([0] + [mu(n) for n in range(1, 10001)])
print("Mertens M(10), M(100), M(1000), M(10000):", [int(M[x]) for x in (10, 100, 1000, 10000)])
x = np.arange(2, 10001)
print("max |M(x)|/sqrt(x) for 2 <= x <= 10000:", round(float((np.abs(M[2:]) / np.sqrt(x)).max()), 3))
```

There are 61 squarefree integers up to 100. The squarefree share up to $10^5$ is 0.6079, which matches $6/\pi^2 = 0.6079$ (a striking third appearance of that constant). The Mertens function takes the values $M(10) = -1$, $M(100) = 1$, $M(1000) = 2$, $M(10000) = -23$, and $|M(x)|/\sqrt{x}$ never exceeds 0.894 in this range, so the conjecture $|M(x)| < \sqrt{x}$ holds on all of it. As discussed above, it is nonetheless false for some far larger $x$.

**Counting coprime integers.**

```python
def count_coprime(N, m):
    return sum(mu(d) * (N // d) for d in divisors(m))

print("integers <= 100 coprime to 30 (Mobius):", count_coprime(100, 30),
      "| brute:", sum(1 for k in range(1, 101) if math.gcd(k, 30) == 1))
print("integers <= 1000 coprime to 30 (Mobius):", count_coprime(1000, 30),
      "| brute:", sum(1 for k in range(1, 1001) if math.gcd(k, 30) == 1))
```

The two methods agree: 26 for $N = 100$ and 266 for $N = 1000$.

## 3.6.8 Data science connection

**Counting without scanning.** Suppose a dataset has IDs $1, \dots, N$ and we want to know how many IDs are coprime to a number $m$ (for example, how many keys would avoid every shard-count factor in a configuration). The direct way scans all $N$ IDs. Theorem 3.6.5 answers the query using only the squarefree divisors of $m$: at most $2^{\omega(m)}$ terms, where $\omega(m)$ is the number of distinct primes of $m$ (Lecture 3.2).

```python
N, m = 10**6, 2310
via_mobius = count_coprime(N, m)
ks = np.arange(1, N + 1)
via_scan = int((np.gcd(ks, m) == 1).sum())
print("integers <= 10^6 coprime to 2310: Mobius", via_mobius, "| scan", via_scan,
      "| N * phi(m)/m =", round(N * phi(m) / m, 1))
print("number of terms in the Mobius sum:", sum(1 for d in divisors(m) if mu(d) != 0),
      "(vs 10^6 integers scanned)")
```

Both methods give 207,792, and $N\varphi(m)/m = 207{,}792.2$ is close. The Möbius sum has only $2^5 = 32$ nonzero terms (2310 has five distinct primes) against a million integers scanned. The scan is easy with NumPy at this size, but the Möbius count does not depend on $N$ at all; it is what you use when $N$ is $10^{15}$.

**Coprime pairs in data.** If two integers were chosen at random, the chance that their gcd is exactly $d$ would be $(6/\pi^2)/d^2$, and in particular they would be coprime with probability $6/\pi^2 \approx 0.608$ (we prove the count behind this below). Real pairs need not behave that way. We test the **real** (width, height) pairs of the 300 Art Institute of Chicago images from Lecture 1.1 (file `ch01/data/aic_artwork_images.xlsx`):

```python
art = pd.read_excel("../../ch01/data/aic_artwork_images.xlsx", sheet_name="images")
a, b = art["width"].values, art["height"].values
g = np.gcd(a, b)
print(len(art), "image sizes | share of (width, height) pairs with gcd 1:", round(float((g == 1).mean()), 4),
      "| 6/pi^2:", round(6 / math.pi**2, 4))
gc = pd.Series(g).value_counts(normalize=True)
print("gcd shares for gcd = 1, 2, 3, 4 (%):", {d: round(100 * float(gc.get(d, 0)), 1) for d in (1, 2, 3, 4)})
print("theory 100 * (6/pi^2)/d^2 for d = 1..4:", [round(100 * 6 / math.pi**2 / d**2, 1) for d in (1, 2, 3, 4)])
print("pairs with gcd >= 10:", int((g >= 10).sum()), "| largest gcds:", [int(x) for x in sorted(g)[-3:]])
print("images with a 3000-pixel side:", int(((a == 3000) | (b == 3000)).sum()))
```

<!-- output: pairs -->
```text
300 image sizes | share of (width, height) pairs with gcd 1: 0.4433 | 6/pi^2: 0.6079
gcd shares for gcd = 1, 2, 3, 4 (%): {1: 44.3, 2: 13.3, 3: 9.0, 4: 4.0}
theory 100 * (6/pi^2)/d^2 for d = 1..4: [60.8, 15.2, 6.8, 3.8]
pairs with gcd >= 10: 53 | largest gcds: [4080, 5792, 6578]
images with a 3000-pixel side: 45
```

Far fewer image sizes are coprime than random pairs would be, and many pairs share a large common factor. Lecture 1.1 explained why: images are often scanned or resized to standard aspect ratios such as $4:5$ or $3:4$, or to a fixed long side such as 3,000 pixels, and a pair $(4k, 5k)$ has gcd at least $k$. The formula $(6/\pi^2)/d^2$ is a statement about *random* pairs; when data come from a process with structure, the gap between the formula and the data measures that structure. (With only 300 pairs, differences of a few percentage points for $d = 2, 3, 4$ could also be chance.)

**The coprime-pair count converges to $6/\pi^2$.**

```python
for K in (10, 50, 100, 500, 1000):
    pairs = sum(mu(d) * (K // d) ** 2 for d in range(1, K + 1))
    print(f"K = {K:4d}: coprime pairs {pairs:8d}, share {pairs / K**2:.4f}")
K = 200
brute = sum(1 for a in range(1, K + 1) for b in range(1, K + 1) if math.gcd(a, b) == 1)
print("K = 200 brute-force coprime pairs:", brute)
```

For $K = 10, 50, 100, 500, 1000$ the shares are 0.6300, 0.6188, 0.6087, 0.6089, and 0.6084, settling toward $0.6079$. For $K = 200$ the Möbius count and brute force agree at 24,463 pairs.

![Figure 3.6](figures/fig_3_6_mobius.png)

*Figure 3.6. Left: the Mertens function $M(x)$ for $x \le 10000$ stays well inside the dashed curves $\pm\sqrt{x}$. Right: the observed share of table-size/stride pairs with each gcd (bars) compared with $(6/\pi^2)/d^2$ (dots).*

**Reading the result.** Möbius inversion is a general idea in data work: if you only observe *cumulative* quantities over divisor structure (like the totals $g(n)$), it recovers the per-level quantity $f(n)$ exactly. And the Mertens example is a reminder for data work too: a clean pattern on all the data you can compute is not a theorem.

**Looking ahead.** Module 3 is complete. In Module 4 we use $\varphi$ and congruences to prove Euler's theorem, solve systems of congruences, and build the RSA cryptosystem.

## 3.6.9 Exercises

### Quick Check

1. Compute $\mu(1), \dots, \mu(10)$.
2. Compute $\mu(30)$ and $\mu(60)$.
3. What is $\sum_{d \mid 12}\mu(d)$?
4. True or false: $\mu(mn) = \mu(m)\mu(n)$ for all positive integers $m, n$.

### Basic Practice

5. Use $\varphi(n) = \sum_{d \mid n}\mu(d)\,n/d$ to compute $\varphi(12)$ and $\varphi(30)$.
6. Count the integers from 1 to 100 coprime to 30 using Theorem 3.6.5, and check with the block argument.
7. Verify $n = \sum_{d \mid n}\mu(d)\sigma(n/d)$ for $n = 12$.
8. Compute the number of coprime pairs $(x, y)$ with $1 \le x, y \le 6$ by Theorem 3.6.5 and by listing.

### Intermediate Practice

9. Prove that $\mu$ is multiplicative.
10. Prove that $\sum_{d \mid n}|\mu(d)| = 2^{\omega(n)}$, where $\omega(n)$ is the number of distinct prime factors of $n$.
11. Prove that $\sum_{d \mid n}\mu(d)\,\tau(n/d) = 1$ for every $n$. (Hint: $\tau(n) = \sum_{d\mid n} 1$.)
12. Prove that $\sum_{d \mid n}\mu(d)\,\sigma(n/d) = n$ for every $n$.

### Conceptual Understanding

13. **Valid or invalid?** "$\mu(mn) = \mu(m)\mu(n)$, so $\mu(12) = \mu(2)\mu(6) = (-1)(1) = -1$." Find the error.
14. **Counterexample or proof?** Decide: "$\sum_{d \mid n}\mu(d) = 0$ for every positive integer $n$."
15. **Is it true?** "$|M(x)| < \sqrt{x}$ for all $x \ge 2$." What can you conclude from a check up to 10,000, and what can't you conclude?
16. **Is it true?** "Two random integers are coprime with probability $1/2$." Use a $K \times K$ count to test it.

### Python Practice

17. Write a sieve that computes $\mu(n)$ for all $n \le 10^6$ and use it to compute $M(10^6)$ and $\max_{x \le 10^6}|M(x)|/\sqrt{x}$.
18. For several choices of $m$ and $N$, verify the count of integers $\le N$ coprime to $m$ by the Möbius formula and by brute force with `np.gcd`.
19. Sample $10^5$ random pairs of integers between 1 and $10^6$ and estimate the probability that they are coprime. Compare with $6/\pi^2$.

### Visualization Practice

20. Plot the Mertens function $M(x)$ for $x \le 10^5$ together with $\pm\sqrt{x}$. Describe the pattern in one sentence.

### Challenge

21. Prove that every positive integer $n$ can be written uniquely as $n = a^2 b$ with $b$ squarefree, and use it to show that $\sum_{d^2 \mid n}\mu(d)$ equals 1 if $n$ is squarefree and 0 otherwise. Deduce that the number of squarefree integers up to $N$ is $\sum_{d \le \sqrt N}\mu(d)\lfloor N/d^2\rfloor$, and compute it for $N = 100$.
22. Prove the pair-counting formula in Theorem 3.6.5 and use it to count the coprime pairs in $\{1,\dots,10\}^2$.

### Hints and Solutions

```{admonition} Solutions to Quick Check
:class: dropdown
1. $1, -1, -1, 0, -1, 1, -1, 0, 0, 1$.
2. $\mu(30) = -1$; $\mu(60) = 0$ because $60 = 2^2\cdot 3\cdot 5$.
3. 0.
4. False: $\mu(4) = 0 \ne \mu(2)^2 = 1$. It holds only for coprime $m, n$.
```

```{admonition} Solutions to Basic Practice
:class: dropdown
5. $\varphi(12) = 12 - 6 - 4 + 2 = 4$. $\varphi(30) = 30 - 15 - 10 - 6 + 5 + 3 + 2 - 1 = 8$.
6. $100 - 50 - 33 - 20 + 16 + 10 + 6 - 3 = 26$. Block check: 24 from three blocks of 30, plus 91 and 97.
7. The divisors $d$ of 12 with $\mu(d) \ne 0$ are $1, 2, 3, 6$, so $\sum_{d\mid 12}\mu(d)\sigma(12/d) = \sigma(12) - \sigma(6) - \sigma(4) + \sigma(2) = 28 - 12 - 7 + 3 = 12$.
8. Formula: $36 - 9 - 4 - 1 + 1 = 23$ (terms $d = 1, 2, 3, 5, 6$ with $\lfloor 6/d\rfloor^2 = 36, 9, 4, 1, 1$ and signs $+, -, -, -, +$). Listing gives 23.
```

```{admonition} Solutions to Intermediate Practice
:class: dropdown
9. See Section 3.6.1: $mn$ is squarefree iff both are (when coprime), and the prime counts add.
10. A squarefree divisor of $n$ is a product of a subset of the distinct primes of $n$, and there are $2^{\omega(n)}$ subsets; $|\mu(d)| = 1$ exactly for squarefree $d$.
11. $\tau(n) = \sum_{d \mid n} 1$, so inversion gives $1 = \sum_{d \mid n}\mu(d)\,\tau(n/d)$.
12. $\sigma(n) = \sum_{d \mid n} d$, so inversion gives $n = \sum_{d \mid n}\mu(d)\,\sigma(n/d)$.
```

```{admonition} Solutions to Conceptual Understanding
:class: dropdown
13. The factors 2 and 6 are not coprime, so multiplicativity does not apply. In fact $\mu(12) = 0$ since $12$ is divisible by 4.
14. False for $n = 1$, where the sum is $\mu(1) = 1$.
15. From a check up to 10,000 you can conclude only that the inequality holds on that range. The statement is false for some very large $x$ (Odlyzko and te Riele, 1985), so a check, however large, is not a proof.
16. False: the share is about 0.608 for $K = 1000$ (0.6084).
```

```{admonition} Hints for Python, Visualization, and Challenge problems
:class: dropdown
**17.** Start with an array of ones and an array marking primes; for each prime $p$ flip signs of multiples of $p$ and zero the multiples of $p^2$. Check against `mu` for $n \le 1000$.

**18.** Use `np.gcd(np.arange(1, N + 1), m) == 1` and sum; compare with `count_coprime`.

**19.** Use `rng.integers(1, 10**6 + 1, size=(10**5, 2))` and `np.gcd`; the estimate is near 0.608 with a standard error of about 0.0015.

**20.** Use `np.cumsum` of $\mu$ and `plt.plot` the curves $\pm\sqrt{x}$ as dashed lines. $M(x)$ fluctuates irregularly but stays inside the curves for this range.

**21.** Write $n = \prod p^{e_p}$ and put $a = \prod p^{\lfloor e_p/2\rfloor}$, $b = \prod p^{e_p \bmod 2}$; uniqueness follows from unique factorization. Then $d^2 \mid n$ iff $d \mid a$ (because $b$ is squarefree), so $\sum_{d^2 \mid n}\mu(d) = \sum_{d \mid a}\mu(d) = [a = 1] = [n \text{ squarefree}]$. Summing over $n \le N$ gives $\sum_{d}\mu(d)\lfloor N/d^2\rfloor$. For $N = 100$: $100 - 25 - 11 - 4 + 2 - 2 + 1 = 61$ (terms $d = 1, 2, 3, 5, 6, 7, 10$).

**22.** For a pair $(x, y)$ with $g = \gcd(x, y)$, $\sum_{d \mid g}\mu(d)$ equals 1 if $g = 1$ and 0 otherwise (Theorem 3.6.2). Summing over all pairs and swapping the sums gives $\sum_d \mu(d)\cdot\#\{(x, y): d \mid x, d \mid y\} = \sum_d\mu(d)\lfloor K/d\rfloor^2$. For $K = 10$: $100 - 25 - 9 - 4 + 1 - 1 + 1 = 63$.
```

## 3.6.10 Summary

The **Möbius function** $\mu$ is $0$ on non-squarefree integers and $(-1)^k$ on a product of $k$ distinct primes; it is multiplicative, and $\sum_{d \mid n}\mu(d)$ equals 1 for $n = 1$ and 0 otherwise. This identity proves the **Möbius inversion formula**: $g(n) = \sum_{d \mid n} f(d)$ for all $n$ if and only if $f(n) = \sum_{d \mid n}\mu(d)\,g(n/d)$. Applied to Gauss's identity it gives $\varphi(n) = \sum_{d\mid n}\mu(d)\,n/d = n\prod_{p \mid n}(1 - 1/p)$, and the same idea counts integers up to $N$ coprime to $m$ by inclusion–exclusion, or coprime pairs in a grid, using only the squarefree divisors. The share of coprime pairs, the mean of $\varphi(n)/n$, and the share of squarefree integers all approach $6/\pi^2 \approx 0.6079$. In Python, the inversion identities held for all tested $n$, the Möbius count of integers up to $10^6$ coprime to 2310 used 32 terms instead of a million, and the Mertens conjecture held for every $x \le 10000$ but is false in general, which is a sharp reminder that evidence is not proof.

```{admonition} Say it out loud
:class: note
In 60 seconds, explain to a classmate *how Möbius inversion lets you recover $\varphi$ from the identity $\sum_{d \mid n}\varphi(d) = n$*. Your explanation should include the sentence "the sum of $\mu$ over the divisors is zero except at $n = 1$" and say why that makes the other terms cancel.
```

*Parallel reading:* Burton, *Elementary Number Theory*, Section 6.2 (The Möbius Inversion Formula); Rosen, *Elementary Number Theory and Its Applications*, Section 6.1 (The Euler Phi-function); Rosen introduces the Möbius function and the inversion formula in the end-of-section problems of Section 6.1.
