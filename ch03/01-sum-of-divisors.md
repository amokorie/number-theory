# 3.1 The Sum of Divisors

In Module 2 we counted the divisors of $n$. Now we add them up. The sum of the divisors of $n$ is a number-theoretic function that is easy to compute from the prime factorization, and it leads to one of the oldest questions in mathematics: which numbers equal the sum of their proper divisors? This lecture defines the function, derives its formula, uses it to sort integers into three classes, and applies it to the real page counts of mathematics books.

**Contents**

- 3.1.1 Numerical functions
- 3.1.2 The sum of divisors
- 3.1.3 A formula from the factorization
- 3.1.4 Deficient, perfect, and abundant numbers
- 3.1.5 Do it by hand
- 3.1.6 Counterexamples and flawed proofs
- 3.1.7 Now do it in Python
- 3.1.8 Data science connection
- 3.1.9 Exercises
- 3.1.10 Summary

```{admonition} Objectives for this lecture
**You will understand:**

- that a *numerical function* is just a rule that assigns a number to every positive integer, and that $\tau(n)$ and $\sigma(n)$ are two of the most important ones;
- that $\sigma(n)$ can be computed from the exponents in the prime factorization, because expanding a product of geometric sums produces every divisor exactly once (this is unique factorization at work);
- that $\sigma(n)/n$ is the sum of the reciprocals of the divisors, so it measures how "rich in small divisors" $n$ is;
- that every integer greater than 1 is deficient, perfect, or abundant, and that the multiples of an abundant or perfect number are abundant;
- that $\sigma$ is *not* additive and not completely multiplicative, and that a formula can fail even when it holds in many examples.

**You will be able to:**

- state the definitions of $\tau(n)$, $\sigma(n)$, proper divisor, deficient, perfect, and abundant;
- derive and use the formula $\sigma(p^e) = \dfrac{p^{e+1}-1}{p-1}$ and the product formula for $\sigma(n)$;
- classify an integer as deficient, perfect, or abundant, by hand for small $n$;
- prove that prime powers are deficient and that multiples of abundant numbers are abundant;
- find a counterexample to a false claim about $\sigma$, and say whether a computer check is evidence or proof;
- compute $\sigma$ for a column of integers in Python, classify them, and summarize the result.
```

## 3.1.1 Numerical functions

```{admonition} Definition 3.1.1 (Numerical function)
A **numerical function** (or arithmetic function) is a function $f$ whose domain is the positive integers and whose values are real or complex numbers.
```

We have already met some: $\tau(n)$ = the number of positive divisors of $n$, and $\gcd(n, 12)$ as a function of $n$. In this module we meet $\sigma$ (sum of divisors), $\varphi$ (Euler's totient), and $\mu$ (Möbius), and study how they behave on products.

## 3.1.2 The sum of divisors

```{admonition} Definition 3.1.2 (The functions $\tau$ and $\sigma$)
For a positive integer $n$,

$$\tau(n) = \sum_{d \mid n} 1, \qquad \sigma(n) = \sum_{d \mid n} d,$$

where the sums run over all positive divisors $d$ of $n$.
```

**Example 3.1.1.** The divisors of 12 are 1, 2, 3, 4, 6, 12, so $\tau(12) = 6$ and $\sigma(12) = 1+2+3+4+6+12 = 28$.

Two immediate facts. First, $\sigma(1) = 1$. Second, for a prime $p$ the divisors are 1 and $p$, so $\sigma(p) = p + 1$. Every integer $n > 1$ has the divisors 1 and $n$, so $\sigma(n) \ge n + 1$, with equality exactly when $n$ is prime (Exercise 11).

## 3.1.3 A formula from the factorization

Listing divisors works for 12 and is hopeless for $10^{12}$. The factorization gives a shortcut. Start with a prime power.

```{admonition} Theorem 3.1.3 (Prime powers)
For a prime $p$ and $e \ge 1$, the divisors of $p^e$ are $1, p, p^2, \dots, p^e$, so

$$\sigma(p^e) = 1 + p + p^2 + \cdots + p^e = \frac{p^{e+1} - 1}{p - 1}.$$

```

*Proof.* By Theorem 2.2.2 the divisors of $p^e$ are exactly the numbers $p^k$ with $0 \le k \le e$. The sum is a geometric series; multiplying it by $p - 1$ gives a telescoping sum $(p-1)(1 + p + \cdots + p^e) = p^{e+1} - 1$. $\blacksquare$

```{admonition} Theorem 3.1.4 (The formula for $\sigma$)
If $n = p_1^{e_1} p_2^{e_2}\cdots p_r^{e_r}$ is the prime factorization, then

$$\sigma(n) = \prod_{i=1}^{r} \left(1 + p_i + p_i^2 + \cdots + p_i^{e_i}\right) = \prod_{i=1}^{r} \frac{p_i^{e_i + 1} - 1}{p_i - 1}.$$

```

*Proof.* Expand the product on the right. Each term of the expansion is obtained by choosing one power $p_i^{k_i}$ with $0 \le k_i \le e_i$ from each factor and multiplying: $p_1^{k_1}\cdots p_r^{k_r}$. By Theorem 2.2.2 these are exactly the divisors of $n$, and by uniqueness of factorization (Theorem 2.2.1) different choices give different divisors. So the expansion is the sum of all divisors of $n$, each appearing once. $\blacksquare$

This is the same counting idea that gave $\tau(n) = \prod (e_i + 1)$ in Lecture 2.2: there we counted the terms of the expansion, here we add them.

## 3.1.4 Deficient, perfect, and abundant numbers

A **proper divisor** of $n$ is a positive divisor other than $n$ itself. The sum of the proper divisors is $\sigma(n) - n$. Ancient Greek mathematicians compared this sum with $n$.

```{admonition} Definition 3.1.5 (Deficient, perfect, abundant)
A positive integer $n$ is **deficient** if $\sigma(n) < 2n$, **perfect** if $\sigma(n) = 2n$, and **abundant** if $\sigma(n) > 2n$. Equivalently, the sum of the proper divisors of $n$ is smaller than, equal to, or greater than $n$.
```

The ratio $\sigma(n)/n$ is called the **abundancy index**. It has a useful form:

$$\frac{\sigma(n)}{n} = \sum_{d \mid n} \frac{d}{n} = \sum_{d \mid n} \frac{1}{n/d} = \sum_{d \mid n} \frac{1}{d},$$

because as $d$ runs over the divisors of $n$, so does $n/d$. So $n$ is abundant exactly when the reciprocals of its divisors add up to more than 2.

```{admonition} Theorem 3.1.6
(a) Every prime power $p^e$ is deficient.

(b) If $n$ is perfect or abundant and $k > 1$, then $kn$ is abundant.
```

*Proof.* (a) The proper divisors of $p^e$ are $1, p, \dots, p^{e-1}$, with sum $\dfrac{p^e - 1}{p - 1} \le p^e - 1 < p^e$ (since $p \ge 2$).

(b) Let $m = kn$. Every divisor of $n$ is a divisor of $m$, and $m$ itself is a divisor of $m$ that does not divide $n$ (since $m > n$). Using the reciprocal form, $\sigma(m)/m = \sum_{d \mid m} 1/d > \sum_{d \mid n} 1/d = \sigma(n)/n \ge 2$. So $m$ is abundant. $\blacksquare$

It follows that the smallest abundant number is 12 (6 is perfect, and its multiples 12, 18, 24, ... are abundant), and that there are infinitely many abundant numbers.

## 3.1.5 Do it by hand

**Example 3.1.2.** Compute $\sigma(360)$. Since $360 = 2^3\cdot 3^2\cdot 5$,

$$\sigma(360) = (1+2+4+8)(1+3+9)(1+5) = 15\cdot 13\cdot 6 = 1170.$$

So $\sigma(360)/360 = 3.25$, and 360 is abundant.

**Example 3.1.3.** Compute $\sigma(1001)$. Since $1001 = 7\cdot 11\cdot 13$, $\sigma(1001) = 8\cdot 12\cdot 14 = 1344$, which is less than $2\cdot 1001 = 2002$, so 1001 is deficient.

**Example 3.1.4 (classify small numbers).** For $n = 6$: $\sigma(6) = 12 = 2\cdot 6$, perfect. For $n = 8$: $\sigma(8) = 15 < 16$, deficient. For $n = 12$: $\sigma(12) = 28 > 24$, abundant. For $n = 28$: $1 + 2 + 4 + 7 + 14 + 28 = 56 = 2\cdot 28$, perfect.

```{admonition} Common Mistakes
:class: warning
**Using $\sigma(ab) = \sigma(a)\sigma(b)$ for all $a$ and $b$.** It is true only when $\gcd(a, b) = 1$ (Lecture 3.2). For $a = b = 2$: $\sigma(4) = 7$ but $\sigma(2)^2 = 9$.

**Forgetting that $\sigma$ includes $n$ itself.** The sum of *all* divisors includes 1 and $n$. For perfect numbers the proper-divisor sum equals $n$, so $\sigma(n) = 2n$.

**Stopping the geometric sum one term early.** $\sigma(p^e)$ has $e + 1$ terms, from $p^0$ to $p^e$.

**Thinking "abundant" means "even".** There are odd abundant numbers; the smallest is 945.
```

**Quick Check 1.** Compute $\sigma(100)$ using the formula.

**Quick Check 2.** Is 20 deficient, perfect, or abundant?

```{admonition} Answers to Quick Checks
:class: dropdown
**1.** $100 = 2^2\cdot 5^2$, so $\sigma(100) = (1+2+4)(1+5+25) = 7\cdot 31 = 217$.

**2.** $20 = 2^2\cdot 5$, $\sigma(20) = 7\cdot 6 = 42 > 40$: abundant.
```

## 3.1.6 Counterexamples and flawed proofs

**Is it true?** "$\sigma(a + b) = \sigma(a) + \sigma(b)$." For $a = 1$, $b = 2$ both sides equal 4, so a single check seems to agree. But for $a = b = 2$: $\sigma(4) = 7$ while $\sigma(2) + \sigma(2) = 6$. One counterexample disproves the claim, and the first agreement shows why a single check proves nothing.

```{admonition} Where is the error?
A student argues: *"$\sigma(12) = 28$, and $12 = 3\cdot 4$, with $\sigma(3) = 4$ and $\sigma(4) = 7$. So $\sigma(12) = \sigma(3)\sigma(4)$. Hence $\sigma(ab) = \sigma(a)\sigma(b)$ for all $a, b$."*

**What is wrong?** The student generalized from one example. The equation holds for $(3, 4)$ because $\gcd(3, 4) = 1$, but fails for $(2, 2)$: $\sigma(4) = 7 \ne 9$. The correct statement needs the hypothesis $\gcd(a, b) = 1$.
```

**Is it true?** "Every abundant number is even." We showed that 945 $= 3^3\cdot 5\cdot 7$ is abundant: $\sigma(945) = 40\cdot 6\cdot 8 = 1920 > 1890$. So the statement is false, and 945 is the smallest counterexample (Python will confirm that no smaller odd number is abundant).

## 3.1.7 Now do it in Python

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

def sigma_brute(n):
    return sum(d for d in range(1, n + 1) if n % d == 0)

def sigma(n):
    return math.prod((p ** (e + 1) - 1) // (p - 1) for p, e in factor_counts(n).items())

def tau(n):
    return math.prod(e + 1 for e in factor_counts(n).values())

for n in [12, 28, 360, 1001, 7919, 2**10]:
    print(n, "sigma_brute", sigma_brute(n), "sigma formula", sigma(n), "tau", tau(n))
print("formula = brute for n<=2000:", all(sigma(n) == sigma_brute(n) for n in range(1, 2001)))
```

The values are $\sigma(12) = 28$, $\sigma(28) = 56$, $\sigma(360) = 1170$, $\sigma(1001) = 1344$, $\sigma(7919) = 7920$ (so 7919 is prime), and $\sigma(2^{10}) = 2047$. The formula matches brute force for every $n \le 2000$. As always, that is evidence for the code; Theorem 3.1.4 is the proof.

**Classifying integers.**

```python
def cls(n):
    s = sigma(n) - n          # sum of proper divisors
    return "perfect" if s == n else ("abundant" if s > n else "deficient")

counts = Counter(cls(n) for n in range(2, 10001))
print("n in 2..10000:", dict(counts))
print("perfect:", [n for n in range(2, 10001) if cls(n) == "perfect"])
print("first abundant numbers:", [n for n in range(2, 100) if cls(n) == "abundant"][:10])
print("smallest odd abundant below 1000:", [n for n in range(1, 1000, 2) if cls(n) == "abundant"][:3])
print("sigma(4)*sigma(9) =", sigma(4) * sigma(9), "| sigma(36) =", sigma(36), "| sigma(2)*sigma(4) =", sigma(2) * sigma(4), "| sigma(8) =", sigma(8))
```

Among $2 \le n \le 10000$ there are 7,507 deficient numbers, 2,488 abundant numbers, and 4 perfect numbers: 6, 28, 496, and 8128. The first abundant numbers are 12, 18, 20, 24, 30, 36, 40, 42, 48, 54, and the only odd abundant number below 1000 is 945. The last line shows the coprime case working ($\sigma(4)\sigma(9) = 91 = \sigma(36)$) and the non-coprime case failing ($\sigma(2)\sigma(4) = 21 \ne 15 = \sigma(8)$).

## 3.1.8 Data science connection

An instructor who assigns a book in equal daily readings can use any reading length that divides the page count $n$. The abundancy index $\sigma(n)/n = \sum_{d\mid n} 1/d$ is large when $n$ has many small divisors, so we use it as a rough *flexibility score* for how many ways $n$ can be split evenly. (This interpretation is a modeling choice for this lecture, not a standard metric.)

The data is **real**: the page counts of mathematics books from the Open Library catalog that we used in Lecture 2.2 (file `ch02/data/openlibrary_math_page_counts.xlsx`), filtered to 16 to 2000 pages.

```python
books = pd.read_excel("../../ch02/data/openlibrary_math_page_counts.xlsx", sheet_name="books")
b = books[(books["pages"] >= 16) & (books["pages"] <= 2000)].copy()
b["sigma"] = b["pages"].apply(sigma)
b["index"] = b["sigma"] / b["pages"]
b["class"] = b["pages"].apply(cls)
print(len(b), "books | classes:", b["class"].value_counts().to_dict())
print("perfect page counts:", sorted(set(b.loc[b["class"] == "perfect", "pages"])))
print(b.sort_values("index", ascending=False).drop_duplicates("pages").head(4)[["pages", "sigma", "index"]].round(3).to_string(index=False))
```

<!-- output: pages_classes -->
```text
2760 books | classes: {'deficient': 1659, 'abundant': 1091, 'perfect': 10}
perfect page counts: [496]
 pages  sigma  index
   840   2880  3.429
   720   2418  3.358
  1080   3600  3.333
   360   1170  3.250
```

Ten books have exactly 496 pages, a perfect number. The most flexible page counts are products of small primes such as $840 = 2^3\cdot 3\cdot 5\cdot 7$ and $720 = 2^4\cdot 3^2\cdot 5$, as the product formula predicts.

**Are books more abundant than integers?** Compare with all integers in the same range:

```python
rng_cls = Counter(cls(n) for n in range(16, 2001))
print("share abundant, books (%):", round(float((b["class"] == "abundant").mean() * 100), 1),
      "| all integers 16..2000 (%):", round(100 * rng_cls["abundant"] / 1985, 1))
odd = b["pages"] % 2 == 1
print("share abundant among odd page counts (%):", round(float((b.loc[odd, "class"] == "abundant").mean() * 100), 1),
      "| among even page counts (%):", round(float((b.loc[~odd, "class"] == "abundant").mean() * 100), 1))
print("mean index, books:", round(float(b["index"].mean()), 3),
      "| integers 16..2000:", round(float(np.mean([sigma(n) / n for n in range(16, 2001)])), 3))
```

<!-- output: pages_vs_integers -->
```text
share abundant, books (%): 39.5 | all integers 16..2000 (%): 24.8
share abundant among odd page counts (%): 0.1 | among even page counts (%): 58.1
mean index, books: 1.865 | integers 16..2000: 1.644
```

![Figure 3.1](figures/fig_3_1_sigma.png)

*Figure 3.1. Left: the abundancy index $\sigma(n)/n$ for $n \le 1000$; points above the dashed line at 2 are abundant. Right: the same index for real book page counts.*

**Reading the result.** About a quarter of all integers in this range are abundant, but well over a third of the book page counts are. The reason is the one we found in Lecture 2.2: printed books favor multiples of 8, 16 and 32, and a large power of 2 pushes $\sigma(n)/n$ up, since $\sigma(2^k)/2^k = (2^{k+1}-1)/2^k$ is almost 2 already. Odd page counts are almost never abundant (the smallest odd abundant number is 945). By Theorem 3.1.6 (b), multiples of an abundant number are abundant, so any page count that is a multiple of 12 is abundant.

**Looking ahead.** Lecture 3.2 proves that $\sigma$ and $\tau$ are *multiplicative*: $f(ab) = f(a)f(b)$ when $\gcd(a, b) = 1$. That one property explains why the product formula works.

## 3.1.9 Exercises

### Quick Check

1. Compute $\tau(10)$ and $\sigma(10)$.
2. Is 28 perfect? Show the sum of its proper divisors.
3. What is $\sigma(p)$ for a prime $p$?
4. True or false: $\sigma(n) \ge n + 1$ for every $n > 1$.

### Basic Practice

5. Compute $\sigma(360)$ and $\sigma(1001)$ and compare with the text.
6. Classify each of 12, 18, 20, 28, 30, and 100 as deficient, perfect, or abundant.
7. Compute $\sigma(2^k)$ for $k = 1, \dots, 6$. What pattern do you see?
8. Find $\sigma(10!)$ using the factorization $10! = 2^8\cdot 3^4\cdot 5^2\cdot 7$.

### Intermediate Practice

9. Prove that $\sigma(2^k) = 2^{k+1} - 1$ for $k \ge 0$.
10. Prove that if $n$ is abundant, then so is $2n$ (a special case of Theorem 3.1.6(b), proved directly using the reciprocal form).
11. Prove that for $n > 1$, $\sigma(n) = n + 1$ if and only if $n$ is prime.
12. Prove that $\sigma(n)/n = \sum_{d \mid n} 1/d$ and use it to show $\sigma(n)/n < \tau(n)$.

### Conceptual Understanding

13. **Valid or invalid?** "Since $\sigma(2)=3$, $\sigma(3)=4$, and $\sigma(6)=12=3\cdot 4$, we get $\sigma(ab)=\sigma(a)\sigma(b)$ for every $a,b$." Explain what is wrong.
14. **Counterexample or proof?** Decide: "$\sigma(n)$ is even for every $n \ge 2$." Prove it or find a counterexample.
15. **Is it true?** "Every multiple of 6 other than 6 is abundant." Test it on 12, 18, 24, 30, 36, 42, and then prove or disprove it using Theorem 3.1.6.
16. **Is it true?** "If $n$ is deficient, then every divisor of $n$ is deficient." Test it on a few deficient numbers, then prove it or find a counterexample. (Hint: contrapositive of Theorem 3.1.6(b).)

### Python Practice

17. Using the page counts (16 to 2000 pages) in `openlibrary_math_page_counts.xlsx`, list the page counts that are perfect, and the five largest deficient page counts. Are any of the ten highest-index page counts odd?
18. Count how many integers up to $10^5$ are abundant, and compare with the share up to $10^4$.
19. For $n \le 5000$, find all odd abundant numbers. What do you notice about their factorizations?

### Visualization Practice

20. Plot $\sigma(n)/n$ for $n \le 1000$ with a horizontal line at 2, coloring points by whether they are deficient, perfect, or abundant. Describe the pattern in one sentence.

### Challenge

21. Prove that $\sigma(n)$ is odd if and only if $n$ is a perfect square or twice a perfect square.
22. Prove that every positive multiple of 12 is abundant, and conclude that there are infinitely many abundant numbers.

### Hints and Solutions

```{admonition} Solutions to Quick Check
:class: dropdown
1. Divisors 1, 2, 5, 10: $\tau(10) = 4$, $\sigma(10) = 18$.
2. Yes: $1 + 2 + 4 + 7 + 14 = 28$.
3. $p + 1$.
4. True: 1 and $n$ are distinct divisors.
```

```{admonition} Solutions to Basic Practice
:class: dropdown
5. $\sigma(360) = 15\cdot 13\cdot 6 = 1170$; $\sigma(1001) = 8\cdot 12\cdot 14 = 1344$.
6. 12: $\sigma = 28 > 24$, abundant. 18: $\sigma = 3\cdot 13 = 39 > 36$, abundant. 20: $\sigma = 42 > 40$, abundant. 28: $\sigma = 56$, perfect. 30: $\sigma = 3\cdot 4\cdot 6 = 72 > 60$, abundant. 100: $\sigma = 217 > 200$, abundant.
7. $\sigma(2^k) = 3, 7, 15, 31, 63, 127$; each is $2^{k+1} - 1$.
8. $\sigma(2^8) = 511$, $\sigma(3^4) = 121$, $\sigma(5^2) = 31$, $\sigma(7) = 8$, so $\sigma(10!) = 511\cdot 121\cdot 31\cdot 8 = 15{,}334{,}088$.
```

```{admonition} Solutions to Intermediate Practice
:class: dropdown
9. This is Theorem 3.1.3 with $p = 2$: $1 + 2 + \cdots + 2^k = (2^{k+1} - 1)/(2 - 1)$.
10. $\sigma(2n)/(2n) = \sum_{d \mid 2n} 1/d \ge \sum_{d \mid n} 1/d + 1/(2n) > \sigma(n)/n > 2$, because the divisors of $n$ are among the divisors of $2n$ and $2n$ is an extra divisor.
11. If $n$ is prime, $\sigma(n) = n + 1$. If $n$ is composite, it has a divisor $d$ with $1 < d < n$, so $\sigma(n) \ge 1 + d + n > n + 1$.
12. The identity is shown in the text. The sum $\sum_{d\mid n} 1/d$ has $\tau(n)$ terms, each at most 1, and for $n > 1$ the term $d = n$ equals $1/n < 1$. So $\sigma(n)/n < \tau(n)$ for $n > 1$.
```

```{admonition} Solutions to Conceptual Understanding
:class: dropdown
13. The student checked one case where $\gcd(2, 3) = 1$. For $a = b = 2$, $\sigma(4) = 7 \ne 9$. The identity needs $\gcd(a, b) = 1$.
14. False: $\sigma(2) = 3$ is odd. (In fact $\sigma(n)$ is odd exactly for squares and twice squares; see Exercise 21.)
15. True. $6$ is perfect, so by Theorem 3.1.6(b) every multiple $6k$ with $k > 1$ is abundant.
16. True. Let $d \mid n$ with $d < n$. If $d$ were perfect or abundant, Theorem 3.1.6(b) with $k = n/d > 1$ would make $n$ abundant, contradicting that $n$ is deficient. So every proper divisor of a deficient number is deficient (and $d = n$ is trivially deficient).
```

```{admonition} Hints for Python, Visualization, and Challenge problems
:class: dropdown
**17.** Filter `b[b["class"] == "perfect"]`. Our run gives:

<!-- output: ex17 -->
```text
perfect page counts: [496, 496, 496, 496, 496, 496, 496, 496, 496, 496]
five largest deficient page counts: [1324, 1437, 1592, 1714, 1883]
odd page counts among the ten highest indices: []
```

The highest indices all belong to even page counts, because an odd number has no factor 2 to push $\sigma(n)/n$ up.

**18.** Use a divisor-sum sieve or `sigma`. The share is about 24.9% up to $10^4$ and about 24.8% up to $10^5$.

**19.** The odd abundant numbers below 5000 are 945, 1575, 2205, 2835, 3465, 4095, 4725. All seven are odd multiples (3 through 15) of $315 = 3^2\cdot 5\cdot 7$, so each has the small odd primes 3, 5, and 7 in its factorization.

**20.** Use `plt.scatter` with a color for each class; the points cluster below 2 with a spread of abundant points above, rising for numbers with many small prime factors.

**21.** $\sigma(n)$ is odd iff each $\sigma(p^e)$ is odd. For $p = 2$, $\sigma(2^e) = 2^{e+1} - 1$ is odd. For odd $p$, $\sigma(p^e)$ is a sum of $e + 1$ odd numbers, which is odd iff $e + 1$ is odd, i.e. $e$ even. So $\sigma(n)$ is odd iff every odd prime has an even exponent, i.e. $n = 2^a m^2$ with $m$ odd: a square if $a$ is even, twice a square if $a$ is odd.

**22.** $12$ is abundant ($\sigma(12) = 28 > 24$), so by Theorem 3.1.6(b) every multiple $12k$ with $k > 1$ is abundant; the multiple with $k = 1$ is 12 itself. Hence all multiples of 12 are abundant, and there are infinitely many.
```

## 3.1.10 Summary

A **numerical function** assigns a number to every positive integer. The function $\sigma(n)$ is the sum of the divisors of $n$, and for $n = p_1^{e_1}\cdots p_r^{e_r}$ it equals $\prod (p_i^{e_i+1} - 1)/(p_i - 1)$, because expanding the product lists every divisor exactly once. The ratio $\sigma(n)/n$ equals $\sum_{d \mid n} 1/d$. An integer is **deficient**, **perfect**, or **abundant** according to whether $\sigma(n)$ is below, equal to, or above $2n$; prime powers are deficient, and every multiple (other than itself) of a perfect or abundant number is abundant. The formula fails for non-coprime products, so $\sigma(ab) = \sigma(a)\sigma(b)$ needs $\gcd(a, b) = 1$. In Python, `sigma` agreed with brute force up to 2,000 and found 4 perfect numbers (6, 28, 496, 8128) up to 10,000; among 2,760 real book page counts, 39.5% were abundant (against 24.8% of all integers in the same range, because printers favor multiples of powers of 2), ten books had exactly 496 pages, and the highest-index page count was 840.

```{admonition} Say it out loud
:class: note
In 60 seconds, explain to a classmate *how to compute $\sigma(360)$ without listing the divisors*, and why the formula lists each divisor exactly once. Use the words "geometric sum", "expand", and "unique factorization".
```

*Parallel reading:* Burton, *Elementary Number Theory*, Section 6.1 (The Sum and Number of Divisors); Rosen, *Elementary Number Theory and Its Applications*, Section 6.2 (The Sum and Number of Divisors).
