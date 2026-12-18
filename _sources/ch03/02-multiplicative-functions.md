# 3.2 Multiplicative Functions

The formulas for $\tau(n)$ and $\sigma(n)$ in Module 2 and Lecture 3.1 both have the same shape: a product over the prime powers of $n$. That is not an accident. Both functions have a property called *multiplicativity*, which says that a function can be computed on pieces that share no prime factor and then multiplied together. This lecture defines the property, proves that it is preserved when we sum a function over divisors, and shows how to use it both to compute and to test code.

**Contents**

- 3.2.1 Definition and examples
- 3.2.2 A multiplicative function is determined by prime powers
- 3.2.3 Divisors of a product of coprime numbers
- 3.2.4 Sums over divisors
- 3.2.5 Do it by hand
- 3.2.6 Counterexamples and flawed proofs
- 3.2.7 Now do it in Python
- 3.2.8 Data science connection
- 3.2.9 Exercises
- 3.2.10 Summary

```{admonition} Objectives for this lecture
**You will understand:**

- that "multiplicative" means $f(mn) = f(m)f(n)$ *only when $m$ and $n$ are relatively prime*, and that this restriction is what makes the idea fit divisors;
- that a multiplicative function is completely determined by its values on prime powers;
- that the divisors of $mn$, when $\gcd(m,n) = 1$, correspond exactly to pairs of a divisor of $m$ and a divisor of $n$, and that this correspondence is the engine of every proof in this lecture;
- that summing a multiplicative function over the divisors of $n$ gives another multiplicative function, which is why $\tau$ and $\sigma$ have product formulas;
- that testing a property on thousands of random cases can reveal a counterexample but cannot prove the property.

**You will be able to:**

- state the definitions of multiplicative and completely multiplicative functions, and give examples and non-examples;
- prove that a multiplicative function is determined by its values on prime powers;
- prove that if $f$ is multiplicative then $F(n) = \sum_{d \mid n} f(d)$ is multiplicative;
- use multiplicativity to compute $\tau$, $\sigma$, and related functions of composite numbers by hand;
- find counterexamples to false claims about multiplicative functions;
- write Python code that computes a numerical function for every integer up to $N$, and that tests multiplicativity on random coprime pairs.
```

## 3.2.1 Definition and examples

```{admonition} Definition 3.2.1 (Multiplicative function)
A numerical function $f$ is **multiplicative** if $f(1) = 1$ and

$$f(mn) = f(m)\,f(n) \quad \text{whenever } \gcd(m, n) = 1.$$

It is **completely multiplicative** if $f(mn) = f(m) f(n)$ for *all* positive integers $m, n$.
```

(Some books only require $f$ not to be identically zero. For such an $f$, choose $n$ with $f(n) \ne 0$; then $f(n) = f(n\cdot 1) = f(n)f(1)$ forces $f(1) = 1$, so the two definitions agree on nonzero functions.)

**Examples.**

- $f(n) = n^k$ for a fixed $k$ is completely multiplicative, since $(mn)^k = m^k n^k$.
- $f(n) = 1$ for all $n$ is completely multiplicative.
- $\tau(n)$ and $\sigma(n)$ are multiplicative (Theorem 3.2.5 below), but not completely: $\tau(2\cdot 2) = 3 \ne \tau(2)^2 = 4$ and $\sigma(2\cdot 2) = 7 \ne 9$.
- Euler's $\varphi$ and the Möbius function $\mu$ (Lectures 3.5 and 3.6) are multiplicative.

**Non-examples.**

- $f(n) = n + 1$: $f(1) = 2 \neq 1$, and $f(2\cdot 3) = 7 \ne f(2)f(3) = 12$.
- $\omega(n)$, the number of distinct prime factors: $\omega(2\cdot 3) = 2$ but $\omega(2)\omega(3) = 1$. It is *additive* on coprime pairs, $\omega(mn) = \omega(m) + \omega(n)$, not multiplicative.

## 3.2.2 A multiplicative function is determined by prime powers

```{admonition} Theorem 3.2.2
If $f$ is multiplicative and $n = p_1^{e_1}\cdots p_r^{e_r}$ is the prime factorization of $n$, then

$$f(n) = f(p_1^{e_1})\, f(p_2^{e_2}) \cdots f(p_r^{e_r}).$$

If $f$ is completely multiplicative, then moreover $f(n) = f(p_1)^{e_1}\cdots f(p_r)^{e_r}$.
```

*Proof.* We use induction on the number $r$ of distinct primes. For $r = 1$ there is nothing to prove (and for $n = 1$, $f(1) = 1$ is the empty product). Suppose the claim holds for $r - 1$ primes, and write $n = (p_1^{e_1}\cdots p_{r-1}^{e_{r-1}})\cdot p_r^{e_r}$. The two factors share no prime, so they are coprime, and $f(n) = f(p_1^{e_1}\cdots p_{r-1}^{e_{r-1}})f(p_r^{e_r})$. Apply the induction hypothesis to the first factor. If $f$ is completely multiplicative, $f(p^e) = f(p)^e$ by repeated use of $f(ab) = f(a)f(b)$. $\blacksquare$

So to *define* or *compute* a multiplicative function, it is enough to specify its values at prime powers. For $\sigma$, that value is $\sigma(p^e) = (p^{e+1} - 1)/(p - 1)$ from Theorem 3.1.3.

## 3.2.3 Divisors of a product of coprime numbers

```{admonition} Lemma 3.2.3
Let $\gcd(m, n) = 1$. Then the map $(d_1, d_2) \mapsto d_1 d_2$ is a bijection from the set of pairs ($d_1$ a positive divisor of $m$, $d_2$ a positive divisor of $n$) onto the set of positive divisors of $mn$. Moreover, $\gcd(d_1, d_2) = 1$ for every such pair.
```

*Proof.* If $d_1 \mid m$ and $d_2 \mid n$, then $d_1 d_2 \mid mn$, so the map lands in the divisors of $mn$. Any common divisor of $d_1$ and $d_2$ divides both $m$ and $n$, hence divides $\gcd(m, n) = 1$; so $\gcd(d_1, d_2) = 1$.

*One-to-one.* Suppose $d_1 d_2 = d_1' d_2'$ with $d_1, d_1' \mid m$ and $d_2, d_2' \mid n$. Then $d_1 \mid d_1' d_2'$, and $\gcd(d_1, d_2') = 1$ (they divide the coprime numbers $m$ and $n$), so Euclid's Lemma (Theorem 1.4.3) gives $d_1 \mid d_1'$. By symmetry $d_1' \mid d_1$, so $d_1 = d_1'$ (both positive), and cancelling gives $d_2 = d_2'$.

*Onto.* Let $d \mid mn$, and write $d = \prod_p p^{v_p}$. Every prime $p$ dividing $d$ divides $mn$, so it divides $m$ or $n$, and not both because $\gcd(m, n) = 1$. Let $d_1$ be the product of the prime powers $p^{v_p}$ over the primes dividing $m$, and $d_2$ the product over the primes dividing $n$. Then $d = d_1 d_2$. For a prime $p$ dividing $m$ we have $v_p \le v_p(mn) = v_p(m)$ (because $p \nmid n$), so $d_1 \mid m$ by Theorem 2.2.2; likewise $d_2 \mid n$. $\blacksquare$

**Example 3.2.1.** Take $m = 4$, $n = 9$. The divisors of 4 are $\{1, 2, 4\}$ and of 9 are $\{1, 3, 9\}$. The nine products $d_1 d_2$ are 1, 3, 9, 2, 6, 18, 4, 12, 36, which are exactly the nine divisors of 36, each once.

## 3.2.4 Sums over divisors

```{admonition} Theorem 3.2.4
If $f$ is multiplicative, then $F(n) = \sum_{d \mid n} f(d)$ is multiplicative.
```

*Two-column proof.* Let $f$ be multiplicative and $F(n) = \sum_{d \mid n} f(d)$. Prove $F$ is multiplicative.

| Step | Statement | Reason |
|---|---|---|
| 1 | $F(1) = f(1) = 1$ | Definition of $F$; $f$ multiplicative |
| 2 | Let $\gcd(m, n) = 1$ | Setup |
| 3 | Each divisor of $mn$ is $d_1 d_2$ for exactly one pair $d_1 \mid m$, $d_2 \mid n$, with $\gcd(d_1, d_2) = 1$ | Lemma 3.2.3 |
| 4 | $F(mn) = \sum_{d_1 \mid m}\sum_{d_2 \mid n} f(d_1 d_2)$ | Steps 2, 3 |
| 5 | $f(d_1 d_2) = f(d_1) f(d_2)$ | $f$ multiplicative, $\gcd(d_1, d_2) = 1$ |
| 6 | $F(mn) = \big(\sum_{d_1 \mid m} f(d_1)\big)\big(\sum_{d_2 \mid n} f(d_2)\big)$ | Steps 4, 5, factor the double sum |
| 7 | $F(mn) = F(m)F(n)$ | Definition of $F$ $\blacksquare$ |

```{admonition} Theorem 3.2.5 ($\tau$ and $\sigma$ are multiplicative)
The functions $\tau(n) = \sum_{d \mid n} 1$ and $\sigma(n) = \sum_{d \mid n} d$ are multiplicative. Consequently, if $n = p_1^{e_1}\cdots p_r^{e_r}$,

$$\tau(n) = \prod (e_i + 1), \qquad \sigma(n) = \prod \frac{p_i^{e_i + 1} - 1}{p_i - 1}.$$

```

*Proof.* $f(n) = 1$ and $f(n) = n$ are multiplicative, so Theorem 3.2.4 applies. The product formulas follow from Theorem 3.2.2 and the values at prime powers: $\tau(p^e) = e + 1$ and $\sigma(p^e) = 1 + p + \cdots + p^e$. $\blacksquare$

This gives a second, cleaner proof of the formulas in Lecture 2.2 and Lecture 3.1. The same proof works for $\sigma_k(n) = \sum_{d \mid n} d^k$, since $d \mapsto d^k$ is multiplicative.

## 3.2.5 Do it by hand

**Example 3.2.2.** Compute $\sigma(504)$ and $\tau(504)$. We have $504 = 8\cdot 9\cdot 7 = 2^3\cdot 3^2\cdot 7$ with pairwise coprime factors, so $\sigma(504) = \sigma(8)\sigma(9)\sigma(7) = 15\cdot 13\cdot 8 = 1560$ and $\tau(504) = 4\cdot 3\cdot 2 = 24$.

**Example 3.2.3 (a new multiplicative function).** Let $g(n) = \sum_{d \mid n} d^2$. It is multiplicative by Theorem 3.2.4, and $g(p^e) = 1 + p^2 + \cdots + p^{2e}$. So $g(12) = g(4)g(3) = (1 + 4 + 16)(1 + 9) = 21\cdot 10 = 210$. Check by listing: $1 + 4 + 9 + 16 + 36 + 144 = 210$.

**Example 3.2.4 (defining a function by its prime-power values).** Define a multiplicative function $f$ by $f(p^e) = e$. Then $f(360) = f(2^3)f(3^2)f(5) = 3\cdot 2\cdot 1 = 6$. Since $f(n)$ is the product of the exponents, $f(n) = 1$ exactly when every prime exponent is 1, that is, when $n$ is squarefree (for example $f(30) = 1$).

```{admonition} Common Mistakes
:class: warning
**Forgetting the coprime condition.** $\tau(4)\ne\tau(2)\tau(2)$. Always split $n$ into prime powers *before* multiplying.

**Splitting into non-coprime pieces.** $360 = 6\cdot 60$ is not a valid split for $\sigma$ because $\gcd(6, 60) = 6$. Use $360 = 8\cdot 9\cdot 5$.

**Calling an additive function multiplicative.** $\omega(mn) = \omega(m) + \omega(n)$ for coprime $m, n$; it is not multiplicative.

**Assuming that "multiplicative" means "completely multiplicative".** Most useful functions ($\tau$, $\sigma$, $\varphi$, $\mu$) are only multiplicative.
```

**Quick Check 1.** Use multiplicativity to compute $\sigma(56)$.

**Quick Check 2.** Is $f(n) = n^2$ multiplicative? Completely multiplicative?

```{admonition} Answers to Quick Checks
:class: dropdown
**1.** $56 = 8\cdot 7$, so $\sigma(56) = 15\cdot 8 = 120$. Check: $1 + 2 + 4 + 7 + 8 + 14 + 28 + 56 = 120$.

**2.** Yes to both: $f(1) = 1$ and $(mn)^2 = m^2 n^2$ for all $m, n$.
```

## 3.2.6 Counterexamples and flawed proofs

```{admonition} Where is the error?
A student writes: *"$\sigma$ is multiplicative, so $\sigma(360) = \sigma(6)\sigma(60) = 12\cdot 168 = 2016$."*

**What is wrong?** The factors 6 and 60 are not coprime ($\gcd(6, 60) = 6$), so multiplicativity does not apply. The correct value is $\sigma(360) = \sigma(8)\sigma(9)\sigma(5) = 15\cdot 13\cdot 6 = 1170$.
```

**Is it true?** "If $f$ is multiplicative then $f(n^2) = f(n)^2$ for every $n$." For $n = 1$ it holds, and for completely multiplicative functions it holds, but for $\tau$ and $n = 2$: $\tau(4) = 3 \ne \tau(2)^2 = 4$. So the statement is false for multiplicative functions in general.

**Is it true?** "The sum of two multiplicative functions is multiplicative." Take $f(n) = 1$ and $g(n) = n$; then $(f + g)(n) = n + 1$, which is not multiplicative ($f(1) + g(1) = 2$). False.

## 3.2.7 Now do it in Python

**Computing $\tau$ and $\sigma$ for every $n \le N$ at once.** Instead of factoring each number, add each $d$ to all of its multiples. NumPy slices do this fast:

```python
import math, time
from collections import Counter
import numpy as np
import pandas as pd

N = 200_000
def divisor_sieve(N):
    """tau[n], sigma[n] for all n <= N: add each d to its multiples."""
    tau = np.zeros(N + 1, dtype=np.int64)
    sig = np.zeros(N + 1, dtype=np.int64)
    for d in range(1, N + 1):
        tau[d::d] += 1
        sig[d::d] += d
    return tau, sig

t0 = time.perf_counter()
tau, sig = divisor_sieve(N)
t1 = time.perf_counter()
print("tau(360), sigma(360):", int(tau[360]), int(sig[360]))

def factor_counts(n):
    f, d = Counter(), 2
    while d * d <= n:
        while n % d == 0:
            f[d] += 1; n //= d
        d += 1
    if n > 1: f[n] += 1
    return f

def sigma_f(n):
    return math.prod((p**(e + 1) - 1) // (p - 1) for p, e in factor_counts(n).items())

rng = np.random.default_rng(7)
sample = rng.integers(2, N + 1, 2000)
print("sieve agrees with the product formula on 2000 random n:",
      all(int(sig[n]) == sigma_f(int(n)) for n in sample))
```

For $n = 360$ we get $\tau = 24$ and $\sigma = 1170$ as in Lecture 3.1, and the sieve agrees with the product formula on all 2,000 random values.

**Testing multiplicativity.** A multiplicative function should satisfy $f(ab) = f(a)f(b)$ on *every* coprime pair. We cannot test every pair, but we can test thousands of random ones, which is a good way to catch a wrong formula (and a bad way to prove a right one).

```python
def phi(n):
    return math.prod(p**(e - 1) * (p - 1) for p, e in factor_counts(n).items()) if n > 1 else 1

def mu(n):
    f = factor_counts(n)
    return 0 if any(e > 1 for e in f.values()) else (-1) ** len(f)

def omega(n):
    return len(factor_counts(n))

pairs = []
while len(pairs) < 3000:
    a, b = int(rng.integers(2, 400)), int(rng.integers(2, 400))
    if math.gcd(a, b) == 1 and a * b <= N:
        pairs.append((a, b))

tests = {"tau": lambda n: int(tau[n]), "sigma": lambda n: int(sig[n]), "phi": phi, "mu": mu,
         "n^2": lambda n: n * n, "omega": omega, "n+1": lambda n: n + 1}
for name, f in tests.items():
    ok = sum(f(a * b) == f(a) * f(b) for a, b in pairs)
    print(f"{name:6s} satisfies f(ab) = f(a) f(b) on {ok}/{len(pairs)} coprime pairs")
```

The functions $\tau$, $\sigma$, $\varphi$, $\mu$, and $n^2$ pass on all 3,000 pairs, which is evidence (not proof) that they are multiplicative. The function $\omega$ passes on only 793 of the 3,000 pairs, and $n + 1$ on none, so both are rejected. Because one failing pair disproves the property, the *failures* are conclusive and the *passes* are not.

**Sums over divisors.** Theorem 3.2.4 says $F(n) = \sum_{d \mid n} f(d)$ is multiplicative if $f$ is. We can look at two examples of $F$ values, using the Möbius function and Euler's $\varphi$ that we meet in Lectures 3.5 and 3.6:

```python
def F_of(f, n):
    return sum(f(d) for d in range(1, n + 1) if n % d == 0)

print("sum_{d|n} mu(d) for n = 1..12:", [F_of(mu, n) for n in range(1, 13)])
print("sum_{d|n} phi(d) for n = 1..12:", [F_of(phi, n) for n in range(1, 13)])
```

The first list is $[1, 0, 0, \dots, 0]$ and the second is $[1, 2, 3, \dots, 12]$, which are two remarkable identities we will prove later. Both are multiplicative functions of $n$, by Theorem 3.2.4.

## 3.2.8 Data science connection

Suppose each record in a pipeline carries an integer key, and we want, for every key up to $N$, the number of ways to split it into equal parts ($\tau$) and the abundancy index ($\sigma(n)/n$). Computing these for every key up to $N$ is a column computation, and the divisor sieve above does it in a single pass. We compare two approaches:

```python
t2 = time.perf_counter()
_ = [sigma_f(int(n)) for n in range(2, 20001)]
t3 = time.perf_counter()
print("per-number factor formula, 20,000 values (s):", round(t3 - t2, 2))
print("divisor sieve, 200,000 values (s):", round(t1 - t0, 2))

ids = np.arange(1, 10001)
df = pd.DataFrame({"n": ids, "tau": tau[ids], "sigma_over_n": sig[ids] / ids})
print("mean tau(n) for n <= 10^4:", round(float(df["tau"].mean()), 3), "| ln(10^4):", round(math.log(10**4), 3))
print("mean tau(n) for n <= 200000:", round(float(tau[1:].mean()), 3), "| ln(200000):", round(math.log(200000), 3))
print("max tau for n <= 10^4:", int(df["tau"].max()), "at n =", int(df.loc[df["tau"].idxmax(), "n"]))
```

Timings vary from run to run and from computer to computer. In our runs the per-number method took roughly 0.1 s for 20,000 values and the sieve roughly 0.6 to 0.8 s for 200,000 values, so both cost a few microseconds per value. The sieve's advantage is not speed but simplicity, and the fact that it fills the whole table at once.

The *average* number of divisors is a useful planning number. For $n \le 10^4$ the mean of $\tau(n)$ is 9.367, and for $n \le 200{,}000$ it is 12.361, in each case a little above $\ln N$ (9.210 and 12.206). This matches a classical result of Dirichlet that the average of $\tau(n)$ up to $x$ is $\ln x + (2\gamma - 1) + \dots$, where $\gamma \approx 0.5772$ is Euler's constant, so $2\gamma - 1 \approx 0.154$: the observed gaps are 0.157 and 0.155. (We state this result without proof.) The largest value of $\tau$ up to $10^4$ is 64, at $n = 7560$.

![Figure 3.2](figures/fig_3_2_multiplicative.png)

*Figure 3.2. Left: the running average of $\tau(n)$ up to $x$ (solid) hugs $\ln x$ (dashed) from slightly above. Right: $\tau(n)$ against $\sigma(n)/n$ for $n \le 2000$. Numbers with many divisors tend to have a large abundancy index, but the relationship is not exact.*

**Reading the result.** On average a key has about $\ln N$ divisors, so a typical integer around $10^5$ offers about a dozen equal splits. A few special numbers, such as 7,560 with 64 divisors, offer many more.

**A practical use of multiplicativity: property-based testing.** When you write a data-pipeline function that is supposed to satisfy a mathematical property, a random test like the one above is a cheap way to find bugs. If your implementation of $\sigma$ fails the coprime test on any pair, it has a bug; if it passes thousands of pairs, you have *evidence* but still rely on the proof for certainty.

**Looking ahead.** Lecture 3.3 uses $\sigma$ to study perfect numbers: the even ones turn out to be completely classified by Mersenne primes.

## 3.2.9 Exercises

### Quick Check

1. Is $f(n) = n^2$ multiplicative? Completely multiplicative?
2. Compute $\sigma(56)$ from $\sigma(8)$ and $\sigma(7)$.
3. True or false: $\tau(4) = \tau(2)\tau(2)$.
4. What are $\tau(p^e)$ and $\sigma(p^e)$ for a prime $p$?

### Basic Practice

5. Compute $\sigma(504)$ and $\tau(504)$ and check $504 = 2^3\cdot 3^2\cdot 7$.
6. Let $g(n) = \sum_{d \mid n} d^2$. Compute $g(12)$ both by listing divisors and from multiplicativity.
7. Let $f$ be multiplicative with $f(p^e) = e$. Compute $f(360)$ and $f(2310)$.
8. Verify Lemma 3.2.3 for $m = 5$ and $n = 12$ by listing all pairs $(d_1, d_2)$ and their products.

### Intermediate Practice

9. Prove that if $f$ is completely multiplicative, then $f(n) = \prod f(p_i)^{e_i}$ (the second statement of Theorem 3.2.2).
10. Prove that if $f$ and $g$ are multiplicative, then so is the pointwise product $h(n) = f(n) g(n)$.
11. Prove that $g(n) = \sum_{d \mid n} d^2$ is multiplicative and compute $g(100)$.
12. Prove that $f(n) = \gcd(n, 12)$ is multiplicative.

### Conceptual Understanding

13. **Valid or invalid?** "$f(n) = n + 1$ is multiplicative because $f(2 \cdot 3) = 7$ and $f(2) + f(3) - 1 = 7$." Explain the error.
14. **Counterexample or proof?** Decide: "$\omega(n)$ is multiplicative." Prove or find a counterexample, and say what property it does satisfy.
15. **Is it true?** "If $f$ is multiplicative, then $f(n^2) = f(n)^2$ for all $n$." Test with $f = \sigma$ and $f = \tau$.
16. **Is it true?** "The sum of two multiplicative functions is multiplicative." Prove or give a counterexample.

### Python Practice

17. Using `sig` and `tau` from the divisor sieve, verify that $\sigma(ab) = \sigma(a)\sigma(b)$ for all coprime pairs $a < b \le 100$. How many pairs are there?
18. Compute the mean of $\tau(n)$ for $n \le 10^3, 10^4, 10^5$ and subtract $\ln N$. Describe the values.
19. Write a function `test_multiplicative(f, trials)` that tests random coprime pairs and returns the fraction that pass. Test it on $\sigma_2(n) = \sum_{d \mid n} d^2$ and on $f(n) = n \bmod 7$.

### Visualization Practice

20. Plot $\tau(n)$ for $n \le 2000$ and mark the numbers where $\tau(n)$ sets a new record. Describe the pattern.

### Challenge

21. Prove Liouville's identity: $\sum_{d \mid n} \tau(d)^3 = \Big(\sum_{d \mid n} \tau(d)\Big)^2$. (Hint: both sides are multiplicative, so check prime powers.)
22. Let $f, g$ be multiplicative and define $h(n) = \sum_{d \mid n} f(d)\,g(n/d)$. Prove that $h$ is multiplicative. (This generalizes Theorem 3.2.4: take $g(n) = 1$.)

### Hints and Solutions

```{admonition} Solutions to Quick Check
:class: dropdown
1. Yes to both.
2. $15\cdot 8 = 120$.
3. False: $\tau(4) = 3$ and $\tau(2)^2 = 4$.
4. $\tau(p^e) = e + 1$ and $\sigma(p^e) = (p^{e+1} - 1)/(p - 1)$.
```

```{admonition} Solutions to Basic Practice
:class: dropdown
5. $\sigma(504) = 15\cdot 13\cdot 8 = 1560$; $\tau(504) = 4\cdot 3\cdot 2 = 24$.
6. Listing: $1 + 4 + 9 + 16 + 36 + 144 = 210$. Multiplicativity: $g(4) = 1 + 4 + 16 = 21$, $g(3) = 10$, product 210.
7. $f(360) = 3\cdot 2\cdot 1 = 6$; $f(2310) = 1$ (all exponents are 1).
8. The divisors of 5 are 1, 5 and of 12 are 1, 2, 3, 4, 6, 12. The 12 products are 1, 2, 3, 4, 6, 12, 5, 10, 15, 20, 30, 60: exactly the 12 divisors of 60, each once.
```

```{admonition} Solutions to Intermediate Practice
:class: dropdown
9. Write $n = p_1^{e_1}\cdots p_r^{e_r}$. By Theorem 3.2.2, $f(n) = \prod f(p_i^{e_i})$. Complete multiplicativity gives $f(p^e) = f(p)f(p^{e-1}) = \dots = f(p)^e$.
10. $h(1) = f(1)g(1) = 1$. If $\gcd(m, n) = 1$: $h(mn) = f(mn)g(mn) = f(m)f(n)g(m)g(n) = h(m)h(n)$.
11. The function $d \mapsto d^2$ is multiplicative, so Theorem 3.2.4 applies. $g(100) = g(4)g(25) = 21\cdot 651 = 13{,}671$ (since $g(25) = 1 + 25 + 625 = 651$).
12. If $\gcd(a, b) = 1$, then $\gcd(ab, 12) = \gcd(a, 12)\gcd(b, 12)$. Only the primes 2 and 3 matter. If $p \in \{2, 3\}$ divides $a$, then $p \nmid b$, so the exponent of $p$ in $\gcd(ab, 12)$ equals that in $\gcd(a, 12)$, while $\gcd(b, 12)$ contributes $p^0$; the case where $p \mid b$ is symmetric, and if $p$ divides neither both sides have $p^0$. Also $\gcd(1, 12) = 1$.
```

```{admonition} Solutions to Conceptual Understanding
:class: dropdown
13. The correct test is $f(mn) = f(m)f(n)$, not $f(mn) = f(m) + f(n) - 1$; and $f(2)f(3) = 3\cdot 4 = 12 \ne 7$. Also $f(1) = 2 \ne 1$.
14. False: $\omega(6) = 2$ but $\omega(2)\omega(3) = 1$. It satisfies $\omega(mn) = \omega(m) + \omega(n)$ for coprime $m, n$ (it is *additive*).
15. False: $\tau(2^2) = 3 \ne 4 = \tau(2)^2$ and $\sigma(2^2) = 7 \ne 9$.
16. False: with $f = 1$ and $g(n) = n$, $(f+g)(1) = 2 \ne 1$ and $(f+g)(6) = 7 \ne 3\cdot 4 = 12$.
```

```{admonition} Hints for Python, Visualization, and Challenge problems
:class: dropdown
**17.** Loop over pairs with `math.gcd(a, b) == 1`; there are 3,043 such pairs with $a < b \le 100$ (this equals $\varphi(2) + \cdots + \varphi(100)$), and the identity holds for all of them.

**18.** The differences are 0.161, 0.156, and 0.155 for $N = 10^3, 10^4, 10^5$, settling near $2\gamma - 1 \approx 0.154$.

**19.** $\sigma_2$ should pass every trial (it is multiplicative); $n \bmod 7$ should fail on most trials (for example $f(2\cdot 3) = 6$ but $f(2)f(3) = 6$ passes, while $f(3\cdot 5) = 1$ and $f(3)f(5) = 15$ fails).

**20.** Use `np.maximum.accumulate(tau[1:2001])` to find records, and plot them as larger points.

**21.** For a prime power $p^e$: $\sum_{k=0}^{e}(k+1)^3 = \big(\tfrac{(e+1)(e+2)}{2}\big)^2 = \big(\sum_{k=0}^e (k+1)\big)^2$. The left side is $F(n)$ for $f = \tau^3$ (multiplicative) and the right side is the square of $\sum_{d \mid n}\tau(d)$, which is multiplicative by Theorem 3.2.4 (applied to $\tau$); squares of multiplicative functions are multiplicative. Two multiplicative functions that agree on all prime powers agree everywhere.

**22.** For $\gcd(m, n) = 1$, each divisor $d$ of $mn$ is $d_1 d_2$ uniquely, and $mn/d = (m/d_1)(n/d_2)$ with $\gcd(d_1, n/d_2) = 1$ and $\gcd(d_2, m/d_1) = 1$, so $f(d)g(mn/d) = f(d_1)f(d_2)g(m/d_1)g(n/d_2)$. Summing over $(d_1, d_2)$ gives $h(m)h(n)$.
```

## 3.2.10 Summary

A numerical function is **multiplicative** if $f(1) = 1$ and $f(mn) = f(m)f(n)$ whenever $\gcd(m, n) = 1$, and **completely multiplicative** if the identity holds for all $m, n$. A multiplicative function is determined by its values on prime powers (Theorem 3.2.2). When $\gcd(m, n) = 1$ the divisors of $mn$ are exactly the products $d_1 d_2$ with $d_1 \mid m$, $d_2 \mid n$, each arising once (Lemma 3.2.3), and this shows that $\sum_{d \mid n} f(d)$ is multiplicative whenever $f$ is (Theorem 3.2.4); in particular $\tau$ and $\sigma$ are multiplicative, with the product formulas from earlier lectures. In Python, a divisor sieve computed $\tau$ and $\sigma$ for every $n \le 200{,}000$, random tests accepted $\tau, \sigma, \varphi, \mu, n^2$ and rejected $\omega$ and $n + 1$, and the average of $\tau$ up to $N$ was a little above $\ln N$, as a classical theorem predicts.

```{admonition} Say it out loud
:class: note
In 60 seconds, explain to a classmate *why $\sigma(360) = \sigma(8)\sigma(9)\sigma(5)$ but $\sigma(360) \ne \sigma(6)\sigma(60)$*. Your explanation should include the words "coprime" and "divisors", and say what the pairs of divisors look like when the factors are coprime.
```

*Parallel reading:* Burton, *Elementary Number Theory*, Section 6.1 (The Sum and Number of Divisors); Rosen, *Elementary Number Theory and Its Applications*, Section 6.2 (The Sum and Number of Divisors).
