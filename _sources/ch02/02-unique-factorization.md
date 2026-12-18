# 2.2 Unique Factorization

Lecture 2.1 showed that every integer greater than 1 *can* be factored into primes. This lecture proves that it can be done in only one way, and then cashes in on that fact. Once factorizations are unique, a number is completely described by its list of exponents, and questions about divisors, gcds, and lcms become questions about comparing and counting exponents. We end with a number system where uniqueness *fails*, to see why the proof matters.

**Contents**

- 2.2.1 Uniqueness: the proof
- 2.2.2 Divisors from exponents
- 2.2.3 gcd and lcm from exponents
- 2.2.4 Counting divisors
- 2.2.5 Do it by hand
- 2.2.6 When uniqueness fails
- 2.2.7 Now do it in Python
- 2.2.8 Data science connection
- 2.2.9 Exercises
- 2.2.10 Summary

```{admonition} Objectives for this lecture
**You will understand:**

- that uniqueness of prime factorization does not follow from existence, and that it is a consequence of Euclid's Lemma for primes;
- that once factorization is unique, every positive integer corresponds to exactly one list of exponents, so arithmetic questions become questions about lists;
- that a divisor of $n$ is exactly a number whose exponents are at most those of $n$, and why this gives the gcd (minimum of exponents) and the lcm (maximum of exponents);
- that the number of divisors of $n$ depends only on its exponents, and that a number has an odd number of divisors exactly when it is a perfect square;
- that there are number systems in which every element factors into "irreducibles" in two different ways, and that this is a real failure, not a technicality.

**You will be able to:**

- write a complete proof of uniqueness of prime factorization by induction on the number of prime factors;
- write the prime factorization of a number in standard form and use it to list all of its divisors;
- compute $\gcd$, $\operatorname{lcm}$, and the number of divisors $\tau(n)$ from factorizations, and check with $\gcd(a,b)\operatorname{lcm}(a,b) = ab$;
- prove or disprove statements about divisibility using exponent vectors;
- explain how the failure of unique factorization in $\mathbb{Z}[\sqrt{-5}]$ is shown by a counterexample;
- compute $\tau(n)$ for a column of real counts in Python, use it to decide how many ways a set of items can be split into equal parts, and read divisibility patterns in data through prime factorization.
```

## 2.2.1 Uniqueness: the proof

Here is the statement from Lecture 2.1, with the proof it was waiting for.

```{admonition} Theorem 2.2.1 (Uniqueness of prime factorization)
If $n = p_1 p_2 \cdots p_r = q_1 q_2 \cdots q_s$ where all the $p_i$ and $q_j$ are primes, then $r = s$ and, after reordering, $p_i = q_i$ for every $i$.
```

*Two-column proof (induction on $r$).* Let $p_1 \cdots p_r = q_1 \cdots q_s$ with all factors prime.

| Step | Statement | Reason |
|---|---|---|
| 1 | Base case $r = 1$: $p_1 = q_1 \cdots q_s$ | Given |
| 2 | $s = 1$ and $p_1 = q_1$ | A prime has no divisor strictly between $1$ and itself |
| 3 | Inductive step: assume the claim for $r - 1$ factors; let $r \ge 2$ | Induction hypothesis |
| 4 | $p_1 \mid q_1 \cdots q_s$ | Given |
| 5 | $p_1 \mid q_j$ for some $j$; reorder so $j = 1$ | Theorem 2.1.5 (Euclid's Lemma for primes) |
| 6 | $p_1 = q_1$ | $q_1$ is prime and $p_1 > 1$ |
| 7 | $p_2 \cdots p_r = q_2 \cdots q_s$ | Cancel $p_1$ |
| 8 | $s \ge 2$ | If $s = 1$ the right side is $1$ but the left side is at least $2$ |
| 9 | $r - 1 = s - 1$ and the remaining primes match after reordering | Induction hypothesis on Step 7 |
| 10 | $r = s$ and $p_i = q_i$ for all $i$ | Steps 6 and 9 $\blacksquare$ |

Notice where the proof used something special about primes: Euclid's Lemma. If we try to prove "uniqueness of factorization into *composite* factors" the same way, it falls apart, and indeed $36 = 4\cdot 9 = 6\cdot 6$ is not unique when the factors are allowed to be composite.

## 2.2.2 Divisors from exponents

Write each positive integer in **standard form** $n = p_1^{e_1} \cdots p_r^{e_r}$ with $p_1 < \dots < p_r$ and $e_i \ge 1$. It is convenient to allow zero exponents and to write $n = \prod_p p^{e_p(n)}$ over all primes $p$, where $e_p(n) = 0$ for all but finitely many $p$. By Theorem 2.2.1 the list of exponents $(e_p(n))_p$ determines $n$ and is determined by $n$.

```{admonition} Theorem 2.2.2 (Divisors and exponents)
Let $n = \prod_p p^{\alpha_p}$ and let $d$ be a positive integer. Then $d \mid n$ if and only if $d = \prod_p p^{\delta_p}$ with $0 \le \delta_p \le \alpha_p$ for every prime $p$.
```

*Proof.* If $d = \prod p^{\delta_p}$ with $\delta_p \le \alpha_p$, then $n = d \cdot \prod p^{\alpha_p - \delta_p}$, so $d \mid n$. Conversely suppose $n = dm$. Write $d = \prod p^{\delta_p}$ and $m = \prod p^{\mu_p}$. Then $n = \prod p^{\delta_p + \mu_p}$, and by uniqueness (Theorem 2.2.1) $\alpha_p = \delta_p + \mu_p \ge \delta_p$ for every $p$. $\blacksquare$

**Example 2.2.1.** The divisors of $360 = 2^3\cdot 3^2\cdot 5$ are the numbers $2^a 3^b 5^c$ with $a \in \{0,1,2,3\}$, $b \in \{0,1,2\}$, $c \in \{0,1\}$. For example $2^2\cdot 3\cdot 5 = 60$ divides 360, but $2^4 = 16$ does not, because 4 exceeds the exponent 3 of 2 in 360.

## 2.2.3 gcd and lcm from exponents

```{admonition} Theorem 2.2.3 (gcd and lcm by exponents)
Let $a = \prod p^{\alpha_p}$ and $b = \prod p^{\beta_p}$. Then

$$\gcd(a, b) = \prod_p p^{\min(\alpha_p, \beta_p)}, \qquad \operatorname{lcm}(a, b) = \prod_p p^{\max(\alpha_p, \beta_p)}.$$

Consequently $\gcd(a, b)\cdot\operatorname{lcm}(a, b) = ab$.
```

*Proof.* By Theorem 2.2.2, a positive integer $d$ divides both $a$ and $b$ exactly when each exponent $\delta_p$ of $d$ satisfies $\delta_p \le \alpha_p$ and $\delta_p \le \beta_p$, that is, $\delta_p \le \min(\alpha_p, \beta_p)$. The largest such $d$ takes $\delta_p = \min(\alpha_p, \beta_p)$ for every $p$. For the lcm, a positive $m$ is a common multiple exactly when $a \mid m$ and $b \mid m$; by Theorem 2.2.2 applied to $m$, this means each exponent $\mu_p$ of $m$ satisfies $\mu_p \ge \alpha_p$ and $\mu_p \ge \beta_p$, and the smallest such $m$ takes $\mu_p = \max(\alpha_p, \beta_p)$. Finally, $\min(x, y) + \max(x, y) = x + y$ for any two numbers, so the exponent of $p$ in $\gcd\cdot\operatorname{lcm}$ is $\alpha_p + \beta_p$, the exponent of $p$ in $ab$. $\blacksquare$

This gives a second proof of $\gcd(a,b)\operatorname{lcm}(a,b) = ab$ (Lecture 1.4 proved it without factoring). The exponent method is easy by hand for small numbers; for large numbers Euclid's Algorithm is far faster, because factoring is slow while Euclid's Algorithm is not.

## 2.2.4 Counting divisors

```{admonition} Theorem 2.2.4 (Number of divisors)
If $n = p_1^{e_1}\cdots p_r^{e_r}$, then the number of positive divisors of $n$ is

$$\tau(n) = (e_1 + 1)(e_2 + 1)\cdots(e_r + 1).$$

Moreover, $\tau(n)$ is odd if and only if $n$ is a perfect square.
```

*Proof.* By Theorem 2.2.2, choosing a divisor means choosing an exponent $\delta_i \in \{0, 1, \dots, e_i\}$ for each prime, which can be done in $e_i + 1$ ways, and different choices give different divisors (uniqueness again). By the multiplication principle there are $\prod (e_i + 1)$ divisors.

A product of integers is odd exactly when every factor is odd, so $\tau(n)$ is odd exactly when every $e_i + 1$ is odd, that is, every $e_i$ is even. That happens exactly when $n = \left(\prod p_i^{e_i/2}\right)^2$ is a perfect square. $\blacksquare$

**A second explanation of the square statement.** Divisors come in pairs $(d, n/d)$. The two members of a pair are equal only when $d^2 = n$. So the divisors split into pairs, with a single unpaired divisor exactly when $n$ is a square.

## 2.2.5 Do it by hand

**Example 2.2.2.** Compute $\gcd(48, 180)$ and $\operatorname{lcm}(48, 180)$. We have $48 = 2^4\cdot 3$ and $180 = 2^2\cdot 3^2\cdot 5$. Taking minimum exponents: $2^2\cdot 3^1\cdot 5^0 = 12$. Taking maximum exponents: $2^4\cdot 3^2\cdot 5 = 720$. Check: $12\cdot 720 = 8640 = 48\cdot 180$.

**Example 2.2.3.** How many divisors does 360 have? $360 = 2^3\cdot 3^2\cdot 5^1$ so $\tau(360) = 4\cdot 3\cdot 2 = 24$. And 720 $= 2^4\cdot 3^2\cdot 5$ has $5\cdot 3\cdot 2 = 30$.

**Example 2.2.4 (a proof using exponents).** Prove that if $\gcd(a, b) = 1$ and $ab$ is a perfect square, then $a$ and $b$ are both perfect squares (for positive $a, b$). Since $\gcd(a,b) = 1$, no prime divides both, so each prime of $ab$ has all of its exponent in $a$ or all in $b$. Since $ab$ is a square, every exponent in $ab$ is even; so every exponent in $a$ is even and every exponent in $b$ is even. By the argument in Theorem 2.2.4, both are squares. $\blacksquare$

```{admonition} Common Mistakes
:class: warning
**Using maximum for the gcd.** The gcd takes the *minimum* exponent of each prime (primes missing from one number count as exponent 0); the lcm takes the maximum.

**Forgetting primes that appear in only one number.** For $\gcd(48, 180)$ the prime 5 appears only in 180, so its exponent in 48 is 0 and the minimum is 0.

**Counting divisors as $e_1 + e_2 + \cdots$.** The number of divisors is the *product* of the $(e_i + 1)$, not the sum.

**Forgetting the "+1".** The exponent 0 is always allowed. A prime $p = p^1$ has $1 + 1 = 2$ divisors.
```

**Quick Check 1.** Find $\gcd(84, 126)$ and $\operatorname{lcm}(84, 126)$ using exponents.

**Quick Check 2.** How many positive divisors does $2^5\cdot 7^2$ have?

```{admonition} Answers to Quick Checks
:class: dropdown
**1.** $84 = 2^2\cdot 3\cdot 7$ and $126 = 2\cdot 3^2\cdot 7$. $\gcd = 2\cdot 3\cdot 7 = 42$, $\operatorname{lcm} = 2^2\cdot 3^2\cdot 7 = 252$. Check: $42 \cdot 252 = 10584 = 84\cdot 126$.

**2.** $(5+1)(2+1) = 18$.
```

## 2.2.6 When uniqueness fails

Unique factorization is a property of the integers, not a law of nature. Consider the set

$$\mathbb{Z}[\sqrt{-5}] = \{a + b\sqrt{-5} : a, b \in \mathbb{Z}\},$$

which we can add and multiply (using $\sqrt{-5}^{\,2} = -5$). In this system,

$$6 = 2\cdot 3 = (1 + \sqrt{-5})(1 - \sqrt{-5}).$$

Indeed $(1 + \sqrt{-5})(1 - \sqrt{-5}) = 1 - (-5) = 6$. Are these really two different factorizations, or is one just a rearrangement of the other? We use the **norm** $N(a + b\sqrt{-5}) = a^2 + 5b^2$. If $\overline{x} = a - b\sqrt{-5}$ is the conjugate, then $N(x) = x\overline{x}$, and because conjugation respects multiplication, $N(xy) = N(x)N(y)$. The norms are

$$N(2) = 4, \quad N(3) = 9, \quad N(1 \pm \sqrt{-5}) = 6.$$

Suppose $2 = xy$ with neither $x$ nor $y$ equal to $\pm 1$. Then $N(x)N(y) = 4$ with $N(x), N(y) > 1$ (the only elements of norm 1 are $\pm 1$), so $N(x) = 2$. But $a^2 + 5b^2 = 2$ has no integer solutions, since $b = 0$ gives $a^2 = 2$ and $b \neq 0$ gives at least 5. So 2 cannot be split any further: it is an "irreducible" element. In the same way $N(x) = 3$ has no solution, so 3 and $1 \pm \sqrt{-5}$ (norm 6, which would have to split as $2\cdot 3$) cannot be split either. All four factors are irreducible, and 2 is not a unit multiple of $1 \pm\sqrt{-5}$ since their norms differ. So $6$ has two genuinely different factorizations into irreducibles.

This shows what the proof of Theorem 2.2.1 relied on. In $\mathbb{Z}[\sqrt{-5}]$ the element 2 divides $6 = (1+\sqrt{-5})(1-\sqrt{-5})$ but divides neither factor (check the norms: a factor of norm 6 cannot be a multiple of an element of norm 4). So Euclid's Lemma fails, and with it uniqueness.

## 2.2.7 Now do it in Python

**gcd and lcm from exponent dictionaries.** A `Counter` stores the exponent of each prime (and reports 0 for primes that are absent), which is exactly the rule "missing prime means exponent 0":

```python
import math
from collections import Counter
import numpy as np
import pandas as pd

def factor_counts(n):
    """Prime factorization as a dict {prime: exponent}."""
    f, d = Counter(), 2
    while d * d <= n:
        while n % d == 0:
            f[d] += 1; n //= d
        d += 1
    if n > 1: f[n] += 1
    return f

def gcd_lcm_from_exponents(a, b):
    fa, fb = factor_counts(a), factor_counts(b)
    primes = set(fa) | set(fb)
    g = math.prod(p ** min(fa[p], fb[p]) for p in primes)
    l = math.prod(p ** max(fa[p], fb[p]) for p in primes)
    return g, l

for a, b in [(48, 180), (84, 126), (1001, 2024), (360, 7560)]:
    g, l = gcd_lcm_from_exponents(a, b)
    print(f"a={a}, b={b}: gcd={g}, lcm={l} | agrees with math: {g == math.gcd(a, b) and l == math.lcm(a, b)}")
```

The results are $(12, 720)$, $(42, 252)$, $(11, 184184)$, and $(360, 7560)$, and every one agrees with `math.gcd` and `math.lcm`.

**Counting divisors.** We implement Theorem 2.2.4 and compare it with brute force:

```python
def tau(n):
    return math.prod(e + 1 for e in factor_counts(n).values())

def tau_brute(n):
    return sum(1 for d in range(1, n + 1) if n % d == 0)

print("tau(360) =", tau(360), "| tau(720) =", tau(720), "| tau(7919) =", tau(7919))
print("formula matches brute force for n <= 2000:", all(tau(n) == tau_brute(n) for n in range(1, 2001)))
odd_tau = [n for n in range(1, 2001) if tau(n) % 2 == 1]
print("n <= 2000 with an odd number of divisors are exactly the squares:",
      odd_tau == [k * k for k in range(1, 45)])
```

We get $\tau(360) = 24$, $\tau(720) = 30$, and $\tau(7919) = 2$ (so 7919 is prime), the formula matches brute force for every $n \le 2000$, and the numbers with an odd divisor count are exactly $1, 4, 9, \dots, 44^2 = 1936$. That is evidence for Theorem 2.2.4; the proof above covers all $n$.

**Highly composite numbers.** Which numbers set a new record for the number of divisors?

```python
best, record = 0, []
for n in range(1, 10001):
    t = tau(n)
    if t > best:
        best = t; record.append((n, t))
print("record-setting tau up to 10000:", record[-8:])
```

The last eight records are $(360, 24)$, $(720, 30)$, $(840, 32)$, $(1260, 36)$, $(1680, 40)$, $(2520, 48)$, $(5040, 60)$, and $(7560, 64)$. Numbers like these are built from many small primes with moderate exponents, which is what makes them easy to split evenly.

**Failure of uniqueness, computed.** We represent $a + b\sqrt{-5}$ by the pair $(a, b)$:

```python
def mul(x, y):
    (a, b), (c, d) = x, y
    return (a * c - 5 * b * d, a * d + b * c)

def norm(x):
    return x[0] ** 2 + 5 * x[1] ** 2

print("2*3 =", mul((2, 0), (3, 0)), "| (1+sqrt-5)(1-sqrt-5) =", mul((1, 1), (1, -1)))
print("norms of 2, 3, 1+sqrt(-5), 1-sqrt(-5):", norm((2, 0)), norm((3, 0)), norm((1, 1)), norm((1, -1)))
hits = [(a, b) for a in range(-3, 4) for b in range(-2, 3) if norm((a, b)) in (2, 3)]
print("elements with norm 2 or 3:", hits)
```

Both products equal $(6, 0)$, the norms are 4, 9, 6, 6, and the search finds no element of norm 2 or 3 (the proof above shows there are none at all, not just in the search window).

## 2.2.8 Data science connection

A data scientist often wants to split $n$ items into $k$ equal parts (folds, shards, batches), and that is possible exactly when $k \mid n$. By Theorem 2.2.4, the number of ways to split into equal parts (including one part and $n$ parts) is $\tau(n)$. Printers face the same question. A book is printed on large sheets that are folded into *signatures*, usually of 8, 16 or 32 pages, so a printed book's page count is most economical when it is a multiple of the signature size (see ["Even working"](https://en.wikipedia.org/wiki/Even_working) for the publishing practice).

The data for this section is **real**: the page counts of 2,772 mathematics books in the Open Library catalog (file `openlibrary_math_page_counts.xlsx`, sheet `books`; the sheet `source` gives the query, the licence and the access date). Each count is the median over the book's catalogued editions. Library catalogs contain typing errors, so we keep only counts between 16 and 2000 pages.

```python
books = pd.read_excel("../data/openlibrary_math_page_counts.xlsx", sheet_name="books")
rc = books[(books["pages"] >= 16) & (books["pages"] <= 2000)].copy()   # drop impossible catalog values
rc = rc.rename(columns={"pages": "n_rows"})
print(len(books), "works with a page count;", len(rc), "between 16 and 2000 pages")
print(rc[["title", "n_rows"]].head(3).to_string(index=False))
```

<!-- output: pages_load -->
```text
2772 works with a page count; 2760 between 16 and 2000 pages
                                 title  n_rows
    Introductory Mathematical Analysis     849
Discrete Mathematics with Applications     918
                  What is mathematics?     521
```

If page counts behaved like random integers, about $1/k$ of them would be divisible by $k$, as the county populations of Lecture 2.1 were. Let us check:

```python
ks = [2, 3, 4, 5, 6, 8, 10, 16, 32]
rc["tau"] = rc["n_rows"].apply(tau)
for k in ks:
    rc[f"div_{k}"] = rc["n_rows"] % k == 0
print("observed % divisible by k:", {k: round(float(100 * rc[f"div_{k}"].mean()), 1) for k in ks})
print("random-integer value 100/k:", {k: round(100 / k, 1) for k in ks})
```

<!-- output: pages_divisible -->
```text
observed % divisible by k: {2: 67.9, 3: 33.0, 4: 45.5, 5: 21.5, 6: 22.1, 8: 33.1, 10: 15.3, 16: 22.2, 32: 12.1}
random-integer value 100/k: {2: 50.0, 3: 33.3, 4: 25.0, 5: 20.0, 6: 16.7, 8: 12.5, 10: 10.0, 16: 6.2, 32: 3.1}
```

**Reading the result with unique factorization.** For $k = 3$ and $k = 5$ the observed shares match $1/k$: printing has no reason to prefer the primes 3 or 5. For the powers of 2 the shares are far above $1/k$: more than one book in five has a page count divisible by 16, against $1/16 \approx 6\%$ for random integers, and the effect grows with the power of 2. The composite moduli 6 and 10 are raised too, and unique factorization explains why: $6 \mid n$ means $2 \mid n$ and $3 \mid n$, so the extra factor 2 lifts the share, while the factor 3 contributes its usual $1/3$. The *exponent of 2* in a page count carries information about how the book was made; the exponents of the other primes do not.

```python
print(rc.sort_values(["tau", "n_rows"], ascending=[False, True]).head(4)[["n_rows", "tau"]].to_string(index=False))
print("books with a prime page count:", int((rc["tau"] == 2).sum()))
print("median tau:", float(rc["tau"].median()), "| tau(2520) =", tau(2520))
```

<!-- output: pages_tau -->
```text
 n_rows  tau
    840   32
    840   32
   1080   32
    720   30
books with a prime page count: 284
median tau: 8.0 | tau(2520) = 48
```

The page counts with the most equal splits are highly composite numbers such as $840 = 2^3\cdot 3\cdot 5\cdot 7$ ($\tau = 32$). A prime page count has only the two trivial splits. By Theorem 2.2.3, a count that can be split into $k$ equal parts for *every* $k$ from 2 to 10 must be a multiple of $\operatorname{lcm}(1, \dots, 10) = 2^3\cdot 3^2\cdot 5\cdot 7 = 2520$, which is longer than any book in this filtered data.

![Figure 2.2](figures/fig_2_2_divisors.png)

*Figure 2.2. Left: $\tau(n)$ for $n \le 2000$; the points on the lowest line are the primes ($\tau = 2$). Right: the share of real book page counts divisible by $k$ (bars), compared with $1/k$ (dots); the powers of 2 stand out.*

**Practical consequence.** When you have $n$ items and want $k$ equal folds, you can check divisibility in one line. If $k \nmid n$, you must drop or duplicate items, or use unequal folds. And when a column of integers shows divisibility shares far from $1/k$, the prime factorization of $k$ points to the process that produced the data.

## 2.2.9 Exercises

### Quick Check

1. Write $180$ in standard form and list all its divisors.
2. Find $\tau(1001)$ and $\tau(2^{10})$.
3. True or false: $4 \cdot 9 = 6 \cdot 6$ shows that prime factorization is not unique.
4. Which numbers have an odd number of divisors?

### Basic Practice

5. Use exponents to find $\gcd(360, 7560)$ and $\operatorname{lcm}(360, 7560)$.
6. How many divisors does $5040 = 2^4\cdot 3^2\cdot 5\cdot 7$ have? How many of them are even?
7. Find the smallest positive integer with exactly 12 divisors.
8. List all the positive divisors of $72$ and verify that they pair up as $(d, 72/d)$.

### Intermediate Practice

9. Prove that $\gcd(a, b) = 1$ if and only if $a$ and $b$ have no prime factor in common.
10. Prove that if $\gcd(a, b) = 1$, then $\tau(ab) = \tau(a)\,\tau(b)$.
11. Prove that $\sqrt{2}$ is irrational using unique factorization: if $2b^2 = a^2$, compare the exponent of 2 on both sides.
12. Prove that if $n = a^2$ for a positive integer $a$, then every prime exponent of $n$ is even; and prove the converse.

### Conceptual Understanding

13. **Valid or invalid?** A student claims: "$\gcd(a,b) + \operatorname{lcm}(a,b) = a + b$." Test it with $a = 12$, $b = 18$. Is the claim valid? What relation between gcd, lcm, $a$, and $b$ *is* true?
14. **Counterexample or proof?** Decide whether this is true for all positive integers: "$\gcd(a, b)\mid\operatorname{lcm}(a, b)$." Prove it or find a counterexample.
15. **Is it true?** "If $a \mid c$ and $b \mid c$ then $ab \mid c$." Test it with $a = 4$, $b = 6$, $c = 12$. What additional hypothesis repairs the statement, and why does the exponent view show that it works?
16. **Is it true?** In $\mathbb{Z}[\sqrt{-5}]$, is $2$ a divisor of $1 + \sqrt{-5}$? Use the norm to answer.

### Python Practice

17. For all $n \le 10^4$, find those with $\tau(n) = 12$ and report the smallest. Compare with Exercise 7.
18. Using `openlibrary_math_page_counts.xlsx` (filtered to 16 to 2000 pages), find the books whose page count is divisible by 6 but not by 4. How many are there, and how does that compare with what random integers would give?
19. Write a function `divisors(n)` that generates all divisors from the exponent vector. Check it against brute force for $n \le 500$.

### Visualization Practice

20. Plot $\tau(n)$ for $n \le 2000$ on a log scale for the vertical axis, and mark the record holders. Describe the shape in one sentence.

### Challenge

21. Prove that the product of all positive divisors of $n$ equals $n^{\tau(n)/2}$. (Hint: pair $d$ with $n/d$.)
22. Show that $\operatorname{lcm}(1, 2, \dots, 10) = 2520$ using exponents, and explain why $\operatorname{lcm}(1, \dots, n)$ is at most $n^{\pi(n)}$, where $\pi(n)$ is the number of primes up to $n$.

### Hints and Solutions

```{admonition} Solutions to Quick Check
:class: dropdown
1. $180 = 2^2\cdot 3^2\cdot 5$; divisors: 1, 2, 3, 4, 5, 6, 9, 10, 12, 15, 18, 20, 30, 36, 45, 60, 90, 180 (18 of them, since $3\cdot 3\cdot 2 = 18$).
2. $\tau(1001) = 2\cdot 2\cdot 2 = 8$; $\tau(2^{10}) = 11$.
3. False. $4$, $9$, and $6$ are composite, so these are not prime factorizations. In primes both sides are $2^2\cdot 3^2$.
4. Exactly the perfect squares (Theorem 2.2.4).
```

```{admonition} Solutions to Basic Practice
:class: dropdown
5. $360 = 2^3\cdot 3^2\cdot 5$ and $7560 = 2^3\cdot 3^3\cdot 5\cdot 7$. $\gcd = 2^3\cdot 3^2\cdot 5 = 360$ (so $360 \mid 7560$) and $\operatorname{lcm} = 7560$.
6. $\tau = 5\cdot 3\cdot 2\cdot 2 = 60$. The odd divisors are the divisors of $3^2\cdot 5\cdot 7 = 315$, which has $3\cdot 2\cdot 2 = 12$, so $60 - 12 = 48$ are even.
7. We want $\prod(e_i + 1) = 12$ with the smallest $n$. The options are $2^{11} = 2048$, $2^5\cdot 3 = 96$, $2^3\cdot 3^2 = 72$, $2^2\cdot 3\cdot 5 = 60$, and $2\cdot 3\cdot 5\cdot 7$ has 16 divisors. The smallest is $60 = 2^2\cdot 3\cdot 5$ (check: $3\cdot 2\cdot 2 = 12$).
8. 1, 2, 3, 4, 6, 8, 9, 12, 18, 24, 36, 72. Pairs: $(1,72), (2,36), (3,24), (4,18), (6,12), (8,9)$; six pairs, 12 divisors, and 72 is not a square.
```

```{admonition} Solutions to Intermediate Practice
:class: dropdown
9. By Theorem 2.2.3, $\gcd(a, b) = \prod p^{\min(\alpha_p, \beta_p)}$, which equals 1 exactly when $\min(\alpha_p, \beta_p) = 0$ for every $p$, that is, no prime appears in both.
10. A divisor of $ab$ splits uniquely as $d_1 d_2$ with $d_1 \mid a$ and $d_2 \mid b$, because no prime is shared (Theorem 2.2.3). So the divisors of $ab$ correspond to pairs of divisors. Or: the exponent list of $ab$ is the union of the two lists, so the product formula factors.
11. Suppose $a^2 = 2b^2$ with positive integers. The exponent of 2 in $a^2$ is even; in $2b^2$ it is odd. By uniqueness these cannot be equal, a contradiction.
12. If $n = a^2$ and $a = \prod p^{\alpha_p}$, then $n = \prod p^{2\alpha_p}$, with all exponents even by uniqueness. Conversely, if all exponents are even, $n = (\prod p^{e_p/2})^2$.
```

```{admonition} Solutions to Conceptual Understanding
:class: dropdown
13. Invalid. For $12 = 2^2\cdot 3$ and $18 = 2\cdot 3^2$: $\gcd = 6$, $\operatorname{lcm} = 36$, and $6 + 36 = 42 \ne 30 = 12 + 18$. The true relation is for *products*: $6\cdot 36 = 216 = 12\cdot 18$, because $\min(\alpha,\beta) + \max(\alpha,\beta) = \alpha + \beta$ for exponents.
14. True. $\gcd(a,b) \mid a \mid \operatorname{lcm}(a,b)$, by transitivity. In exponents, $\min(\alpha_p,\beta_p) \le \max(\alpha_p,\beta_p)$ for every $p$.
15. $4 \mid 12$ and $6 \mid 12$ but $24 \nmid 12$. The statement is repaired by $\gcd(a, b) = 1$ (Theorem 1.4.4): then $a$ and $b$ share no primes, so the exponents of $c$ at the primes of $a$ and the primes of $b$ are independent, and $ab \mid c$.
16. No. If $1 + \sqrt{-5} = 2x$, then $N(1+\sqrt{-5}) = 6 = N(2)N(x) = 4N(x)$, but $N(x)$ is an integer and $6/4$ is not.
```

```{admonition} Hints for Python, Visualization, and Challenge problems
:class: dropdown
**17.** Loop over $n$ and test `tau(n) == 12`. The smallest is 60; the next are 72, 84, 90, 96, 108.

**18.** Use `(rc['n_rows'] % 6 == 0) & (rc['n_rows'] % 4 != 0)`. A multiple of 6 that is not a multiple of 4 is $2 \cdot$ (odd multiple of 3), so for random integers we expect $1/6 - 1/12 = 1/12$ of the data, about 230 of 2,760. Our run gives:

<!-- output: ex18 -->
```text
divisible by 6 but not by 4: 181 of 2760
```

The count is *below* the random-integer value, because so many page counts are multiples of 4 (signatures again).

**19.** Use `itertools.product(*[range(e + 1) for e in exponents])` and `math.prod(p ** k ...)`.

**20.** Use `plt.yscale('log')`; the points lie between the primes (at $\tau = 2$) and the record holders, which grow slowly.

**21.** Pair each divisor $d$ with $n/d$; each pair has product $n$, and there are $\tau(n)/2$ pairs. If $n$ is a square, the middle divisor $\sqrt{n}$ is paired with itself, and it contributes $\sqrt{n} = n^{1/2}$, so the formula still gives $n^{\tau(n)/2}$.

**22.** The exponent of a prime $p \le 10$ in $\operatorname{lcm}(1..10)$ is the largest $e$ with $p^e \le 10$: $2^3, 3^2, 5, 7$, so $8\cdot 9\cdot 5\cdot 7 = 2520$. For general $n$, each prime $p \le n$ contributes $p^{e}$ with $p^e \le n$, so each prime contributes at most $n$, and there are $\pi(n)$ primes.
```

## 2.2.10 Summary

The **Fundamental Theorem of Arithmetic** says every integer greater than 1 factors into primes in exactly one way, apart from order. Existence was proved in Lecture 2.1; uniqueness (Theorem 2.2.1) follows by induction from Euclid's Lemma for primes. Unique factorization turns each positive integer into a list of exponents. A divisor of $n$ has exponents no larger than those of $n$; the gcd takes the minimum exponent and the lcm the maximum; the number of divisors is $\tau(n) = \prod(e_i + 1)$, which is odd exactly for squares. In the system $\mathbb{Z}[\sqrt{-5}]$, $6 = 2\cdot 3 = (1+\sqrt{-5})(1-\sqrt{-5})$ shows that uniqueness can fail when Euclid's Lemma fails. In Python, `factor_counts` and `tau` computed gcds, lcms, and divisor counts from exponents, and on 2,760 real book page counts they showed that divisibility by 3 or 5 follows the random-integer rate $1/k$ while divisibility by powers of 2 is far more common, a trace of how books are printed.

```{admonition} Say it out loud
:class: note
In 60 seconds, explain to a classmate *why $\gcd(48, 180)$ can be read off from exponents*. Your explanation should include the words "divisor", "minimum", and "unique", and say what goes wrong in a number system where factorization is not unique.
```

*Parallel reading:* Burton, *Elementary Number Theory*, Section 3.1 (The Fundamental Theorem of Arithmetic); Rosen, *Elementary Number Theory and Its Applications*, Section 2.3 (The Fundamental Theorem of Arithmetic) and Section 6.2 (The Sum and Number of Divisors).
