# 3.5 Euler's Phi Function

How many of the numbers $1, 2, \dots, n$ share no factor with $n$? That count, written $\varphi(n)$, is the third great function of this module, after $\tau$ and $\sigma$. It tells us how many fractions $k/n$ are in lowest terms, how many "units" there are when we compute modulo $n$, and (as we will see in Module 4) the exponent in Euler's theorem that powers all of public-key cryptography. This lecture defines $\varphi$, proves that it is multiplicative, derives a formula from the prime factorization, proves Gauss's identity $\sum_{d\mid n}\varphi(d) = n$, and applies the function to the problem of choosing a probing stride in a hash table.

**Contents**

- 3.5.1 Definition and first values
- 3.5.2 Multiplicativity
- 3.5.3 The formula for $\varphi(n)$
- 3.5.4 Gauss's identity
- 3.5.5 Do it by hand
- 3.5.6 Counterexamples and flawed proofs
- 3.5.7 Now do it in Python
- 3.5.8 Data science connection
- 3.5.9 Exercises
- 3.5.10 Summary

```{admonition} Objectives for this lecture
**You will understand:**

- that $\varphi(n)$ counts the integers from 1 to $n$ that are relatively prime to $n$, and that this is the same as counting the fractions $k/n$ already in lowest terms;
- that $\varphi$ is multiplicative, and that the proof works by showing that, inside each row of a $m \times n$ array, the numbers hit every residue class modulo $n$ exactly once;
- that $\varphi(n) = n\prod_{p \mid n}(1 - 1/p)$, so only the *set* of primes dividing $n$ matters for the ratio $\varphi(n)/n$;
- that $\sum_{d \mid n}\varphi(d) = n$ because the integers from 1 to $n$ can be sorted by their gcd with $n$;
- that the fraction of integers coprime to $n$ is small when $n$ has many small prime factors, and close to 1 when $n$ is prime.

**You will be able to:**

- state the definition of $\varphi(n)$ and compute it by hand from the definition for small $n$;
- derive and use $\varphi(p^e) = p^e - p^{e-1}$ and the product formula;
- prove that $\varphi$ is multiplicative and prove Gauss's identity;
- prove that $\varphi(n)$ is even for $n \ge 3$;
- find a counterexample to a false statement about $\varphi$;
- compute $\varphi$ for a column in Python and use it to decide which probe strides give a full cycle through a hash table.
```

## 3.5.1 Definition and first values

```{admonition} Definition 3.5.1 (Euler's totient function)
For a positive integer $n$, $\varphi(n)$ is the number of integers $k$ with $1 \le k \le n$ and $\gcd(k, n) = 1$.
```

**Example 3.5.1.** For $n = 12$ the numbers from 1 to 12 coprime to 12 are $1, 5, 7, 11$, so $\varphi(12) = 4$. For $n = 10$ they are $1, 3, 7, 9$, so $\varphi(10) = 4$. For $n = 1$, $\gcd(1, 1) = 1$, so $\varphi(1) = 1$.

Two immediate facts:

- If $p$ is prime, every $k$ with $1 \le k \le p - 1$ is coprime to $p$ and $\gcd(p, p) = p$, so $\varphi(p) = p - 1$.
- For $n > 1$, the number $n$ itself is not coprime to $n$, so $\varphi(n) \le n - 1$. If $n$ is composite, it has a divisor $d$ with $1 < d < n$, and $\gcd(d, n) = d \ne 1$, so $\varphi(n) \le n - 2$. Hence $\varphi(n) = n - 1$ **exactly when $n$ is prime**.

```{admonition} Theorem 3.5.2 (Prime powers)
For a prime $p$ and $e \ge 1$, $\varphi(p^e) = p^e - p^{e-1} = p^{e-1}(p - 1)$.
```

*Proof.* Among $1, 2, \dots, p^e$, the integers *not* coprime to $p^e$ are exactly those divisible by $p$ (a common divisor greater than 1 of $k$ and $p^e$ must be a power of $p$, hence a multiple of $p$). The multiples of $p$ in the range are $p, 2p, \dots, p^{e-1}\cdot p$, which is $p^{e-1}$ numbers. So $\varphi(p^e) = p^e - p^{e-1}$. $\blacksquare$

## 3.5.2 Multiplicativity

```{admonition} Theorem 3.5.3
$\varphi$ is multiplicative: if $\gcd(m, n) = 1$ then $\varphi(mn) = \varphi(m)\varphi(n)$.
```

*Proof.* Arrange the integers $1, 2, \dots, mn$ in an array with $m$ columns and $n$ rows, row by row:

$$\begin{array}{cccc}
1 & 2 & \cdots & m\\
m+1 & m+2 & \cdots & 2m\\
\vdots & & & \vdots\\
(n-1)m + 1 & (n-1)m + 2 & \cdots & nm
\end{array}$$

The column headed by $r$ contains the numbers $r, r + m, r + 2m, \dots, r + (n-1)m$. We want to count the numbers $k$ in the array with $\gcd(k, mn) = 1$. A number is coprime to $mn$ exactly when it is coprime to $m$ **and** coprime to $n$ (a common prime factor with $mn$ divides $m$ or $n$).

*Coprime to $m$.* Since $\gcd(r + jm, m) = \gcd(r, m)$, a number is coprime to $m$ exactly when its column header $r$ is. So only the $\varphi(m)$ columns with $\gcd(r, m) = 1$ can contain good numbers, and *every* number in those columns is coprime to $m$.

*Coprime to $n$ within one column.* Fix such a column. We claim its $n$ entries $r + jm$ ($0 \le j \le n-1$) leave $n$ different remainders on division by $n$. Suppose $r + jm \equiv r + j'm \pmod n$. Then $n \mid (j - j')m$, and since $\gcd(n, m) = 1$, Euclid's Lemma gives $n \mid (j - j')$. As $|j - j'| < n$, $j = j'$. So the $n$ entries hit all $n$ remainders $0, 1, \dots, n - 1$ exactly once. Whether a number is coprime to $n$ depends only on its remainder modulo $n$ (because $\gcd(k, n) = \gcd(k \bmod n, n)$), and exactly $\varphi(n)$ of the remainders $0, 1, \dots, n-1$ are coprime to $n$. (Counting remainders $0, \dots, n-1$ instead of $1, \dots, n$ gives the same number: the remainder 0 and the number $n$ are both coprime to $n$ only when $n = 1$.) So each good column contains exactly $\varphi(n)$ numbers coprime to $n$.

Altogether there are $\varphi(m)\cdot\varphi(n)$ numbers in $1, \dots, mn$ coprime to both, so $\varphi(mn) = \varphi(m)\varphi(n)$. $\blacksquare$

## 3.5.3 The formula for $\varphi(n)$

```{admonition} Theorem 3.5.4 (Product formula)
If $n = p_1^{e_1}\cdots p_r^{e_r}$, then

$$\varphi(n) = \prod_{i=1}^r p_i^{e_i - 1}(p_i - 1) = n\prod_{i=1}^{r}\left(1 - \frac{1}{p_i}\right).$$

```

*Proof.* By multiplicativity (Theorem 3.2.2) and Theorem 3.5.2, $\varphi(n) = \prod \varphi(p_i^{e_i}) = \prod p_i^{e_i}\left(1 - \tfrac1{p_i}\right) = n\prod (1 - 1/p_i)$. $\blacksquare$

Notice that $\varphi(n)/n$ depends only on *which* primes divide $n$, not on their exponents. For example $\varphi(n)/n = \tfrac12$ for every power of 2, and $\varphi(n)/n = \tfrac12\cdot\tfrac23 = \tfrac13$ for every number whose only prime factors are 2 and 3.

```{admonition} Theorem 3.5.5 ($\varphi(n)$ is even)
For $n \ge 3$, $\varphi(n)$ is even.
```

*Proof.* If $\gcd(k, n) = 1$ then $\gcd(n - k, n) = \gcd(k, n) = 1$, so $k \mapsto n - k$ pairs up the integers in $1, \dots, n - 1$ that are coprime to $n$. A number is paired with itself only if $k = n - k$, i.e. $n = 2k$, so $k = n/2$; but then $\gcd(k, n) = n/2 > 1$ for $n \ge 3$ (for $n > 2$ we have $n/2 > 1$), so $k$ is not coprime to $n$. Hence the coprime numbers split into pairs, and $\varphi(n)$ is even. $\blacksquare$

## 3.5.4 Gauss's identity

```{admonition} Theorem 3.5.6 (Gauss)
For every positive integer $n$, $\displaystyle\sum_{d \mid n}\varphi(d) = n$.
```

*Two-column proof.* Prove $\sum_{d \mid n}\varphi(d) = n$.

| Step | Statement | Reason |
|---|---|---|
| 1 | For each $d \mid n$ let $S_d = \{k : 1 \le k \le n,\ \gcd(k, n) = d\}$ | Definition |
| 2 | Each $k \in \{1, \dots, n\}$ lies in exactly one $S_d$ | $\gcd(k, n)$ is a unique divisor of $n$ |
| 3 | $n = \sum_{d \mid n}\lvert S_d\rvert$ | Step 2 |
| 4 | $k \in S_d \iff k = dj$ with $1 \le j \le n/d$ and $\gcd(j, n/d) = 1$ | $\gcd(dj, n) = d\gcd(j, n/d)$ |
| 5 | $\lvert S_d\rvert = \varphi(n/d)$ | Step 4, definition of $\varphi$ |
| 6 | $n = \sum_{d \mid n}\varphi(n/d) = \sum_{d \mid n}\varphi(d)$ | Steps 3, 5; $n/d$ runs over all divisors as $d$ does $\blacksquare$ |

For $n = 12$: $\varphi(1) + \varphi(2) + \varphi(3) + \varphi(4) + \varphi(6) + \varphi(12) = 1 + 1 + 2 + 2 + 2 + 4 = 12$.

## 3.5.5 Do it by hand

**Example 3.5.2.** Compute $\varphi(360)$. Since $360 = 2^3\cdot 3^2\cdot 5$,

$$\varphi(360) = 2^2\cdot 1\cdot 3\cdot 2\cdot 4 = 4\cdot 6\cdot 4 = 96,$$

or $360\cdot\tfrac12\cdot\tfrac23\cdot\tfrac45 = 96$.

**Example 3.5.3.** Compute $\varphi(1000) = \varphi(2^3)\varphi(5^3) = 4\cdot 100 = 400$.

**Example 3.5.4 (lowest-terms fractions).** The number of fractions $k/30$ with $1 \le k \le 30$ already in lowest terms is $\varphi(30) = 1\cdot 2\cdot 4 = 8$: namely $k = 1, 7, 11, 13, 17, 19, 23, 29$.

```{admonition} Common Mistakes
:class: warning
**Using $\varphi(ab) = \varphi(a)\varphi(b)$ when $\gcd(a, b) > 1$.** $\varphi(4) = 2$ but $\varphi(2)^2 = 1$. Split into prime powers first.

**Writing $\varphi(p^e) = p^e - 1$.** That counts all numbers below $p^e$; the multiples of $p$ must be removed too: $\varphi(p^e) = p^e - p^{e-1}$.

**Forgetting that the product formula uses distinct primes once.** The factor $(1 - 1/p)$ appears once for each *distinct* prime, regardless of the exponent.

**Counting 0 instead of $n$.** The range for $\varphi(n)$ is $1, \dots, n$. For $n > 1$ this makes no difference, but for $n = 1$ we get $\varphi(1) = 1$.
```

**Quick Check 1.** Compute $\varphi(36)$.

**Quick Check 2.** What is $\varphi(p)$ for a prime $p$, and what is $\varphi(p^2)$?

```{admonition} Answers to Quick Checks
:class: dropdown
**1.** $36 = 2^2\cdot 3^2$, so $\varphi(36) = 2\cdot 6 = 12$ (or $36\cdot\tfrac12\cdot\tfrac23 = 12$).

**2.** $\varphi(p) = p - 1$ and $\varphi(p^2) = p^2 - p = p(p - 1)$.
```

## 3.5.6 Counterexamples and flawed proofs

```{admonition} Where is the error?
A student writes: *"$\varphi(8) = \varphi(2)\varphi(4) = 1\cdot 2 = 2$."*

**What is wrong?** The factors 2 and 4 are not coprime, so multiplicativity does not apply. The correct value is $\varphi(8) = 2^3 - 2^2 = 4$ (the numbers 1, 3, 5, 7).
```

**Is it true?** "If $\varphi(m) = \varphi(n)$ then $m = n$." False: $\varphi(3) = \varphi(4) = \varphi(6) = 2$. So $\varphi$ is not one-to-one.

**Is it true?** "$\varphi(n)$ divides $n$." Test: $\varphi(8) = 4 \mid 8$, $\varphi(12) = 4 \mid 12$, $\varphi(6) = 2 \mid 6$, $\varphi(9) = 6 \nmid 9$. So it is false, and the true cases are rare.

## 3.5.7 Now do it in Python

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

def phi_def(n):                       # straight from the definition
    return sum(1 for k in range(1, n + 1) if math.gcd(k, n) == 1)

def phi(n):                           # product formula
    return math.prod(p**(e - 1) * (p - 1) for p, e in factor_counts(n).items()) if n > 1 else 1

for n in [1, 9, 10, 12, 36, 97, 360, 1000, 1009]:
    print(f"phi({n}) = {phi_def(n)} (definition), {phi(n)} (formula)")
print("formula = definition for n <= 2000:", all(phi(n) == phi_def(n) for n in range(1, 2001)))
print("sum_{d|n} phi(d) = n for n <= 500:",
      all(sum(phi(d) for d in range(1, n + 1) if n % d == 0) == n for n in range(1, 501)))
print("phi(n) even for 3 <= n <= 2000:", all(phi(n) % 2 == 0 for n in range(3, 2001)))
print("phi(n) = phi(2n) for odd n <= 1000:", all(phi(n) == phi(2 * n) for n in range(1, 1001, 2)))
```

For example $\varphi(12) = 4$, $\varphi(36) = 12$, $\varphi(97) = 96$ (97 is prime), $\varphi(360) = 96$, $\varphi(1000) = 400$, $\varphi(1009) = 1008$ (1009 is prime). The formula agrees with the definition for every $n \le 2000$; Gauss's identity holds for all $n \le 500$; $\varphi(n)$ is even for $3 \le n \le 2000$; and $\varphi(n) = \varphi(2n)$ for every odd $n \le 1000$ (a pattern you will prove in Exercise 11). These checks give evidence; the proofs above cover every $n$.

**Testing multiplicativity.**

```python
rng = np.random.default_rng(11)
ok = tot = 0
while tot < 2000:
    a, b = int(rng.integers(2, 500)), int(rng.integers(2, 500))
    if math.gcd(a, b) == 1:
        tot += 1
        ok += phi(a * b) == phi(a) * phi(b)
print("phi(ab) = phi(a)phi(b) on", ok, "of", tot, "coprime pairs")
print("non-coprime: phi(4) =", phi(4), "but phi(2)^2 =", phi(2)**2)
```

All 2,000 random coprime pairs satisfy the identity, and the non-coprime pair $(2, 2)$ fails it, as expected.

## 3.5.8 Data science connection

A hash table with $m$ slots using **open addressing with a fixed probing stride** looks at slots $h, h + s, h + 2s, \dots$ (all modulo $m$) until it finds an empty one. If $\gcd(s, m) = g > 1$, the probe sequence only ever visits $m/g$ of the $m$ slots, so the table can look full when it is not. When $\gcd(s, m) = 1$, the sequence visits every slot (we will prove this with congruences in Lecture 4.1; Exercise 17 asks you to confirm it for small tables). The number of strides $s \in \{1, \dots, m\}$ that work is therefore $\varphi(m)$.

Where do table sizes come from in practice? Often from the data: a pipeline that builds one table per day might size it to that day's number of records. We use **real** daily counts, the number of earthquakes per day in the 2025 USGS catalog (Module 1, file `ch01/data/usgs_earthquakes_2025.xlsx`), as the table sizes $m$, and for each day we ask what share of the strides $s = 1, \dots, m$ reach every slot. That share is exactly $\varphi(m)/m$, so no sampling is needed.

```python
eq = pd.read_excel("../../ch01/data/usgs_earthquakes_2025.xlsx", sheet_name="events")
t = (eq["unix_seconds"] // 86400).value_counts().sort_index().rename("table_size").reset_index(drop=True).to_frame()
t["phi_m"] = t.table_size.apply(phi)
t["good_share"] = t.phi_m / t.table_size           # share of strides 1..m that visit every slot
print(len(t), "daily tables, sizes", int(t.table_size.min()), "to", int(t.table_size.max()))
print("mean share of strides that reach every slot:", round(float(t.good_share.mean()), 3), "| 6/pi^2:", round(6 / math.pi**2, 3))
print("worst three days (m, phi(m), share):")
print(t.sort_values("good_share").head(3)[["table_size", "phi_m", "good_share"]].round(3).to_string(index=False))
```

<!-- output: tables -->
```text
365 daily tables, sizes 35 to 685
mean share of strides that reach every slot: 0.611 | 6/pi^2: 0.608
worst three days (m, phi(m), share):
 table_size  phi_m  good_share
         90     24       0.267
         60     16       0.267
         90     24       0.267
```

On average about 61% of strides work, very close to $6/\pi^2 \approx 0.608$, the average of $\varphi(n)/n$ over all integers (we explain this constant in Lecture 3.6). But the worst days are much worse: on a day with 90 events only 24 of the 90 strides reach every slot. We confirm that count by brute force and look at a few strides:

```python
m = int(t.sort_values("good_share").iloc[0].table_size)
full = [s_ for s_ in range(1, m + 1) if len({(i * s_) % m for i in range(m)}) == m]
print(f"m = {m}: strides that visit all slots, counted by brute force: {len(full)} | phi({m}) = {phi(m)}")
for s_ in (2, 3, 7, 11):
    g_ = math.gcd(s_, m)
    print(f"  stride {s_}: gcd = {g_}, slots visited = {m // g_}")
```

<!-- output: tables_check -->
```text
m = 90: strides that visit all slots, counted by brute force: 24 | phi(90) = 24
  stride 2: gcd = 2, slots visited = 45
  stride 3: gcd = 3, slots visited = 30
  stride 7: gcd = 1, slots visited = 90
  stride 11: gcd = 1, slots visited = 90
```

A stride of 3 sees only a third of the table. Prime table sizes avoid the problem almost entirely:

```python
t["prime_size"] = t.table_size.apply(lambda m: len(factor_counts(m)) == 1 and list(factor_counts(m).values())[0] == 1)
print("days with a prime count:", int(t.prime_size.sum()),
      "| mean share among them:", round(float(t[t.prime_size].good_share.mean()), 3),
      "| among the others:", round(float(t[~t.prime_size].good_share.mean()), 3))
```

<!-- output: tables_prime -->
```text
days with a prime count: 79 | mean share among them: 0.986 | among the others: 0.507
```

For a prime $m$, the only bad stride in $1, \dots, m$ is $s = m$ itself, so the share is $(m-1)/m$, nearly 1. For composite sizes it is about one half. This is why many hash-table implementations round their size up to a prime.

![Figure 3.5](figures/fig_3_5_phi.png)

*Figure 3.5. Left: $\varphi(n)$ for $n \le 2000$. The points on the dashed line $n - 1$ are the primes; many other points lie far below it. Right: for the 365 daily tables sized by real 2025 earthquake counts, the share $\varphi(m)/m$ of strides that reach every slot.*

**How small can $\varphi(n)/n$ get?** The ratio depends only on the distinct primes of $n$, so it is smallest for products of the first few primes:

```python
ns = np.arange(2, 20001)
ph = np.array([phi(int(n)) for n in ns])
r = ph / ns
print("min phi(n)/n for n <= 20000:", round(float(r.min()), 4), "at n =", int(ns[r.argmin()]))
print("mean phi(n)/n:", round(float(r.mean()), 4), "| 6/pi^2:", round(6 / math.pi**2, 4))
```

The smallest value for $n \le 20000$ is $0.2078$, at $n = 2310 = 2\cdot 3\cdot 5\cdot 7\cdot 11$, exactly $\tfrac12\cdot\tfrac23\cdot\tfrac45\cdot\tfrac67\cdot\tfrac{10}{11} = \tfrac{480}{2310}$. The mean of $\varphi(n)/n$ is $0.6079$, matching $6/\pi^2 \approx 0.6079$; we will see in Lecture 3.6 why this constant shows up (it is also the probability that two random integers are coprime). We state the connection here as an observation, and Lecture 3.6 gives the reasoning.

**Reading the result.** If you pick a stride at random, you succeed with probability $\varphi(m)/m$, which is about 0.6 on average but can be as low as 0.2; choosing a prime table size makes a failure essentially impossible. That is the practical reason hash table sizes are often prime (compare Lecture 2.3).

**Looking ahead.** Lecture 3.6 introduces the Möbius function, which inverts sums over divisors and gives yet another formula for $\varphi(n)$. In Lecture 4.4 you will meet Euler's theorem $a^{\varphi(n)} \equiv 1 \pmod n$.

## 3.5.9 Exercises

### Quick Check

1. Compute $\varphi(10)$ and list the numbers counted.
2. What is $\varphi(p)$ for a prime $p$?
3. Compute $\varphi(2^k)$ for $k = 1, 2, 3, 4$.
4. True or false: $\varphi(n) = n - 1$ exactly when $n$ is prime.

### Basic Practice

5. Compute $\varphi(36)$, $\varphi(360)$, and $\varphi(1000)$ using the product formula.
6. List the integers in $1, \dots, 30$ coprime to 30 and confirm $\varphi(30) = 8$.
7. Verify Gauss's identity for $n = 12$ and for $n = 30$.
8. Find all $n$ with $\varphi(n) = 4$. (Hint: there are exactly four of them, and all are at most 12.)

### Intermediate Practice

9. Prove Theorem 3.5.2 carefully: that $\varphi(p^e) = p^e - p^{e-1}$.
10. Prove that $\varphi(n)$ is even for $n \ge 3$ in a second way, using the product formula.
11. Prove that if $n$ is odd, then $\varphi(2n) = \varphi(n)$.
12. Prove that $\varphi(n^2) = n\,\varphi(n)$ for every positive integer $n$.

### Conceptual Understanding

13. **Valid or invalid?** "$\varphi(ab) = \varphi(a)\varphi(b)$ for all positive integers $a, b$." Find the error.
14. **Counterexample or proof?** Decide: "If $\varphi(n) = n - 1$ then $n$ is prime." Prove it or find a counterexample.
15. **Is it true?** "If $\varphi(m) = \varphi(n)$ then $m = n$." Test it for $m, n \le 10$.
16. **Is it true?** "If $n$ has exactly $k$ distinct odd prime factors, then $2^k$ divides $\varphi(n)$." Test on three examples, then prove it.

### Python Practice

17. For every table size $m \le 60$ and every stride $1 \le s \le m$, verify that the probe sequence $0, s, 2s, \dots \pmod m$ visits all $m$ slots if and only if $\gcd(s, m) = 1$. Count the pairs.
18. Using the daily earthquake counts as table sizes, find the five distinct table sizes with the smallest $\varphi(m)/m$ and report their factorizations.
19. Compute $\varphi(n)/n$ for all $n \le 10^5$. Which $n$ first achieves the minimum? Compare with $\prod_{p \le 13}(1 - 1/p)$.

### Visualization Practice

20. Plot $\varphi(n)$ for $n \le 2000$ with the lines $y = n - 1$ and $y = n/2$. Describe the pattern, and say which points lie on the top line.

### Challenge

21. Prove that for $n > 1$, the sum of the integers in $1, \dots, n$ that are coprime to $n$ equals $n\varphi(n)/2$.
22. Prove that $\varphi(n) = n/2$ if and only if $n$ is a power of 2.

### Hints and Solutions

```{admonition} Solutions to Quick Check
:class: dropdown
1. $\varphi(10) = 4$: the numbers are 1, 3, 7, 9.
2. $p - 1$.
3. $\varphi(2) = 1$, $\varphi(4) = 2$, $\varphi(8) = 4$, $\varphi(16) = 8$ (each is $2^{k-1}$).
4. True (Section 3.5.1).
```

```{admonition} Solutions to Basic Practice
:class: dropdown
5. $\varphi(36) = 12$, $\varphi(360) = 96$, $\varphi(1000) = 400$.
6. The numbers are 1, 7, 11, 13, 17, 19, 23, 29: eight of them.
7. $n = 12$: $1 + 1 + 2 + 2 + 2 + 4 = 12$. $n = 30$: the divisors are 1, 2, 3, 5, 6, 10, 15, 30 with $\varphi$-values 1, 1, 2, 4, 2, 4, 8, 8, which sum to 30.
8. $\varphi(5) = 4$, $\varphi(8) = 4$, $\varphi(10) = 4$, $\varphi(12) = 4$. No other $n$ works.
```

```{admonition} Solutions to Intermediate Practice
:class: dropdown
9. See the proof in the text: the numbers in $1, \dots, p^e$ with a common factor with $p^e$ are exactly the multiples of $p$, and there are $p^{e-1}$ of them.
10. If $n = 2^a$ with $a \ge 2$, $\varphi(n) = 2^{a-1}$ is even. Otherwise $n$ has an odd prime factor $p$, and the factor $\varphi(p^e) = p^{e-1}(p - 1)$ is even because $p - 1$ is even; the product $\varphi(n)$ contains it, hence is even.
11. $\gcd(2, n) = 1$, so $\varphi(2n) = \varphi(2)\varphi(n) = 1\cdot\varphi(n)$.
12. $\varphi(n^2) = n^2\prod(1 - 1/p)$ over the same primes as $n$, which equals $n\cdot\big(n\prod(1 - 1/p)\big) = n\varphi(n)$.
```

```{admonition} Solutions to Conceptual Understanding
:class: dropdown
13. This requires $\gcd(a, b) = 1$. For $a = b = 2$: $\varphi(4) = 2$ but $\varphi(2)^2 = 1$.
14. True. If $n > 1$ is composite, then $\varphi(n) \le n - 2$ (Section 3.5.1). And $n = 1$ has $\varphi(1) = 1 \ne 0$. So $\varphi(n) = n - 1$ forces $n$ to be prime.
15. False: $\varphi(3) = \varphi(4) = \varphi(6) = 2$.
16. True. Each odd prime power contributes a factor $\varphi(p^e) = p^{e-1}(p - 1)$, which is even; multiplicativity gives a product of $k$ even numbers, so $2^k$ divides $\varphi(n)$. For example $n = 105 = 3\cdot 5\cdot 7$: $\varphi = 2\cdot 4\cdot 6 = 48$, divisible by $2^3 = 8$.
```

```{admonition} Hints for Python, Visualization, and Challenge problems
:class: dropdown
**17.** Use `len({(i * s) % m for i in range(m)}) == m`. The visited set has exactly $m/\gcd(s, m)$ elements, so it equals $m$ exactly when $\gcd(s, m) = 1$.

**18.** Sort by `good_share`, drop repeated sizes, and factor each size. Our run gives:

<!-- output: ex18 -->
```text
90 = 2 * 3^2 * 5 | phi(m)/m = 0.267
60 = 2^2 * 3 * 5 | phi(m)/m = 0.267
150 = 2 * 3 * 5^2 | phi(m)/m = 0.267
84 = 2^2 * 3 * 7 | phi(m)/m = 0.286
66 = 2 * 3 * 11 | phi(m)/m = 0.303
```

The smallest ratios belong to sizes divisible by 2, 3 and 5, since $\varphi(m)/m = \prod_{p \mid m}(1 - 1/p)$ depends only on the distinct primes.

**19.** The ratio is $\prod_{p \le 13}(1 - 1/p) \approx 0.1918$ and is first reached at $n = 30030 = 2\cdot 3\cdot 5\cdot 7\cdot 11\cdot 13$.

**20.** The points on the line $y = n - 1$ are the primes; the points near $y = n/2$ are powers of 2 (exactly) and numbers like $2p$ for large primes $p$ are close to it.

**21.** The map $k \mapsto n - k$ is a bijection on the integers in $1, \dots, n - 1$ coprime to $n$ (see the proof of Theorem 3.5.5), so the sum $S$ satisfies $2S = \sum (k + (n - k)) = n\varphi(n)$.

**22.** $\varphi(n)/n = \prod_{p \mid n}(1 - 1/p) = \tfrac12$. If $n$ is odd, then writing this as $2\prod(p - 1) = \prod p$ gives an even number equal to an odd one, impossible. So $2 \mid n$; the prime 2 already contributes the factor $\tfrac12$, so the product over the remaining primes must equal 1, but each factor is less than 1, so there are no remaining primes. Hence $n$ is a power of 2. Conversely $\varphi(2^k) = 2^{k-1} = 2^k/2$.
```

## 3.5.10 Summary

$\varphi(n)$ counts the integers in $1, \dots, n$ coprime to $n$. It satisfies $\varphi(p^e) = p^{e-1}(p - 1)$ and is **multiplicative** (proved by arranging $1, \dots, mn$ in an array whose columns hit every residue modulo $n$ once), so $\varphi(n) = n\prod_{p \mid n}(1 - 1/p)$. It is even for $n \ge 3$, and Gauss's identity $\sum_{d \mid n}\varphi(d) = n$ holds because the integers up to $n$ can be sorted by their gcd with $n$. A probing stride $s$ visits every slot of an $m$-slot table exactly when $\gcd(s, m) = 1$, so $\varphi(m)$ strides are good; for 365 tables sized by the real daily earthquake counts of 2025, on average 61% of strides were good (close to $6/\pi^2$), against about 99% for the prime-sized tables. The ratio $\varphi(n)/n$ is smallest for products of small primes, such as 2310.

```{admonition} Say it out loud
:class: note
In 60 seconds, explain to a classmate *why $\varphi(360) = 96$*, and why you cannot compute it as $\varphi(6)\varphi(60)$. Include the words "coprime" and "prime power".
```

*Parallel reading:* Burton, *Elementary Number Theory*, Section 7.2 (Euler's Phi-Function) and Section 7.4 (Some Properties of the Phi-Function); Rosen, *Elementary Number Theory and Its Applications*, Section 6.1 (Euler's Phi-function).
