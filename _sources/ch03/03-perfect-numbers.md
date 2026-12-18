# 3.3 Perfect Numbers

The number 6 equals the sum of its proper divisors: $1 + 2 + 3 = 6$. So does 28. Numbers like these were studied in ancient Greece, and one question about them is still open after more than two thousand years. In this lecture we prove the complete answer for *even* perfect numbers (Euclid proved one direction, Euler the other), see why the answer is tied to primes of the form $2^p - 1$, and then use the sum-of-proper-divisors map $n \mapsto \sigma(n) - n$ to explore how integers behave when we apply that map again and again.

**Contents**

- 3.3.1 Perfect numbers
- 3.3.2 Euclid's theorem
- 3.3.3 Euler's theorem
- 3.3.4 What is known and what is not
- 3.3.5 Do it by hand
- 3.3.6 Counterexamples and flawed proofs
- 3.3.7 Now do it in Python
- 3.3.8 Data science connection
- 3.3.9 Exercises
- 3.3.10 Summary

```{admonition} Objectives for this lecture
**You will understand:**

- that a perfect number satisfies $\sigma(n) = 2n$, and that the multiplicativity of $\sigma$ lets us check this quickly for numbers of the form $2^{p-1}(2^p - 1)$;
- that Euclid's theorem goes one way (a Mersenne prime gives a perfect number) and Euler's theorem goes the other way (every even perfect number arises this way), and that each needs its own proof;
- that the proof of Euler's theorem works by counting divisors of an odd number $m$ and showing that $m$ has only two of them, so $m$ is prime;
- that whether an odd perfect number exists is an open problem, and that a long computer search is evidence but not a proof;
- that the map $n \mapsto \sigma(n) - n$ turns the integers into a directed graph, where perfect numbers are fixed points and amicable pairs are cycles of length two.

**You will be able to:**

- state the definitions of perfect number and amicable pair, and the statements of Euclid's and Euler's theorems;
- prove Euclid's theorem using multiplicativity of $\sigma$;
- prove Euler's theorem by following the structure $n = 2^k m$ with $m$ odd;
- use these theorems to decide whether a given even number is perfect and to produce perfect numbers from Mersenne primes;
- distinguish a proved statement from one that is merely supported by computation, in particular for odd perfect numbers;
- compute the sum of proper divisors for every integer up to $N$ in Python, find perfect and amicable numbers, and follow the orbit of a starting value.
```

## 3.3.1 Perfect numbers

```{admonition} Definition 3.3.1 (Perfect number)
A positive integer $n$ is **perfect** if it equals the sum of its proper divisors, that is, $\sigma(n) - n = n$, or equivalently $\sigma(n) = 2n$.
```

The first four perfect numbers are

$$6 = 2\cdot 3,\quad 28 = 4\cdot 7,\quad 496 = 16\cdot 31,\quad 8128 = 64\cdot 127.$$

Look at the factorizations. In each case a power of two, $2^{p-1}$, multiplies the number $2^p - 1$, and $2^p - 1$ is prime: $3, 7, 31, 127$ for $p = 2, 3, 5, 7$. That is the pattern both theorems explain.

## 3.3.2 Euclid's theorem

```{admonition} Theorem 3.3.2 (Euclid)
If $2^p - 1$ is prime, then $n = 2^{p-1}(2^p - 1)$ is perfect.
```

*Two-column proof.* Let $q = 2^p - 1$ be prime and $n = 2^{p-1}q$. Prove $\sigma(n) = 2n$.

| Step | Statement | Reason |
|---|---|---|
| 1 | $q$ is odd, so $\gcd(2^{p-1}, q) = 1$ | $q = 2^p - 1$ is odd |
| 2 | $\sigma(n) = \sigma(2^{p-1})\,\sigma(q)$ | Step 1, Theorem 3.2.5 |
| 3 | $\sigma(2^{p-1}) = 2^p - 1 = q$ | Theorem 3.1.3 |
| 4 | $\sigma(q) = q + 1 = 2^p$ | $q$ is prime |
| 5 | $\sigma(n) = q \cdot 2^p = 2\cdot 2^{p-1} q$ | Steps 2, 3, 4 |
| 6 | $\sigma(n) = 2n$, so $n$ is perfect | Step 5 $\blacksquare$ |

For example $p = 13$ gives $2^{13} - 1 = 8191$, which is prime, so $2^{12}\cdot 8191 = 33{,}550{,}336$ is perfect.

## 3.3.3 Euler's theorem

```{admonition} Theorem 3.3.3 (Euler)
If $n$ is an even perfect number, then $n = 2^{p-1}(2^p - 1)$ where $2^p - 1$ is prime.
```

*Two-column proof.* Let $n$ be an even perfect number.

| Step | Statement | Reason |
|---|---|---|
| 1 | $n = 2^k m$ with $k \ge 1$, $m$ odd | Pull out all factors of 2 |
| 2 | $\sigma(n) = (2^{k+1} - 1)\sigma(m)$ | Multiplicativity, Theorem 3.1.3 |
| 3 | $\sigma(n) = 2n = 2^{k+1} m$ | $n$ is perfect |
| 4 | $(2^{k+1} - 1)\sigma(m) = 2^{k+1} m$ | Steps 2 and 3 (call this (1)) |
| 5 | $\gcd(2^{k+1} - 1, 2^{k+1}) = 1$ | $2^{k+1} - 1$ is odd |
| 6 | $(2^{k+1} - 1) \mid m$; write $m = (2^{k+1} - 1)M$ | Steps 4, 5, Euclid's Lemma (Theorem 1.4.3) |
| 7 | $\sigma(m) = 2^{k+1} M = m + M$ | Substitute Step 6 into (1) and cancel; expand $m + M$ |
| 8 | $1$, $M$, $m$ are divisors of $m$, so $\sigma(m) \ge 1 + M + m$ if they are distinct | Definition of $\sigma$ |
| 9 | $M = 1$ | If $M \ne 1$ then $1 < M < m$ (as $2^{k+1} - 1 \ge 3$), so $\sigma(m) > m + M$, contradicting Step 7 |
| 10 | $m = 2^{k+1} - 1$ and $\sigma(m) = m + 1$ | Steps 6, 7, 9 |
| 11 | $m$ is prime | Its only divisors are $1$ and $m$ |
| 12 | With $p = k + 1$: $n = 2^{p-1}(2^p - 1)$, and $2^p - 1$ is prime | Steps 1, 11 $\blacksquare$ |

Together, Theorems 3.3.2 and 3.3.3 say:

> **Even perfect numbers correspond exactly to Mersenne primes $2^p - 1$.**

Which exponents $p$ give a prime $2^p - 1$ is the subject of Lecture 3.4. Two things are already clear: $p$ must itself be prime (Lecture 3.4 proves it), and not every prime $p$ works (for $p = 11$, $2^{11} - 1 = 2047 = 23\cdot 89$).

## 3.3.4 What is known and what is not

- Every even perfect number is of Euclid's form. So the question about even perfect numbers is exactly the question "which $2^p - 1$ are prime?"
- It is **unknown** whether there is any *odd* perfect number. No odd perfect number has been found, and computer searches reported by Ochem and Rao (2012) show that any odd perfect number would have to be larger than $10^{1500}$. This is evidence that none exists; it is not a proof.
- It is also unknown whether there are infinitely many even perfect numbers, because it is unknown whether there are infinitely many Mersenne primes.

This is a good place to remember the difference between *proved*, *supported but open*, and *false*: Theorems 3.3.2 and 3.3.3 are proved; the nonexistence of odd perfect numbers is open, however long the search.

## 3.3.5 Do it by hand

**Example 3.3.1.** Check that 496 is perfect two ways. By listing: the divisors are 1, 2, 4, 8, 16, 31, 62, 124, 248, 496, and $1 + 2 + 4 + 8 + 16 + 31 + 62 + 124 + 248 = 496$. By Euclid: $496 = 2^4\cdot 31 = 2^{5-1}(2^5 - 1)$ and $31$ is prime.

**Example 3.3.2.** Is 120 perfect? $120 = 2^3\cdot 3\cdot 5$, so $\sigma(120) = 15\cdot 4\cdot 6 = 360 \ne 240$. Not perfect; it is abundant.

**Example 3.3.3 (using Euler's theorem to rule out).** Is $2^5\cdot 7 = 224$ perfect? By Euler's theorem an even perfect number must have the form $2^{p-1}(2^p-1)$. With $p - 1 = 5$ we need $2^6 - 1 = 63 = 9\cdot 7$, which is not prime and is not 7. So 224 is not perfect. (Direct check: $\sigma(224) = 63\cdot 8 = 504 \ne 448$.)

**Example 3.3.4 (amicable pairs).** Two different numbers $a \ne b$ are **amicable** if the sum of the proper divisors of each equals the other. For $a = 220 = 2^2\cdot 5\cdot 11$: $\sigma(220) - 220 = 7\cdot 6\cdot 12 - 220 = 504 - 220 = 284$. For $b = 284 = 2^2\cdot 71$: $\sigma(284) - 284 = 7\cdot 72 - 284 = 504 - 284 = 220$. So 220 and 284 are amicable. (A perfect number is "amicable with itself".)

```{admonition} Common Mistakes
:class: warning
**Using the wrong form.** The number is $2^{p-1}(2^p - 1)$, not $2^p(2^p - 1)$. For $p = 3$ that is $4\cdot 7 = 28$.

**Forgetting that $2^p - 1$ must be prime.** $p = 11$ gives $2^{10}\cdot 2047$, which is not perfect since $2047 = 23\cdot 89$.

**Using Euler's theorem for odd numbers.** Euler's theorem only classifies *even* perfect numbers. Nothing is known about odd ones beyond what computers have ruled out.

**Treating "none found" as "none exist".** No odd perfect number has been found; that is not a theorem.
```

**Quick Check 1.** Use Euclid's theorem to produce the perfect number for $p = 5$.

**Quick Check 2.** Is 12 perfect? Is 20?

```{admonition} Answers to Quick Checks
:class: dropdown
**1.** $2^5 - 1 = 31$ is prime, so $2^4\cdot 31 = 496$ is perfect.

**2.** No to both. $\sigma(12) = 28 \ne 24$ and $\sigma(20) = 42 \ne 40$; both are abundant.
```

## 3.3.6 Counterexamples and flawed proofs

```{admonition} Where is the error?
A student argues: *"Since $2^2 - 1 = 3$, $2^3 - 1 = 7$, $2^5 - 1 = 31$, $2^7 - 1 = 127$ are all prime, $2^p - 1$ is prime for every prime $p$. So $2^{p-1}(2^p - 1)$ is perfect for every prime $p$."*

**What is wrong?** The pattern fails at $p = 11$: $2^{11} - 1 = 2047 = 23\cdot 89$. Four examples do not prove a statement about all primes. Euclid's theorem needs the hypothesis that $2^p - 1$ is prime, and that hypothesis is not automatic.
```

**Is it true?** "Every perfect number is even." This is **unknown**: no odd perfect number has been found, but none has been ruled out either. A student who writes "true, since we found none" has confused evidence with proof.

**Is it true?** "If $n$ is perfect then $2n$ is perfect." False: $\sigma(12) = 28 \ne 24$. (By Theorem 3.1.6(b), $2n$ is abundant for every perfect $n$.)

## 3.3.7 Now do it in Python

**The sum of proper divisors for every $n \le 10^6$.** We add each $d$ to all of its multiples (a divisor sieve), then subtract $n$:

```python
import math
from collections import Counter
import numpy as np
import pandas as pd

N = 1_000_000
sig = np.zeros(N + 1, dtype=np.int64)
for d in range(1, N + 1):
    sig[d::d] += d
n = np.arange(N + 1)
s = sig - n                      # s[k] = sum of proper divisors of k

perfect = np.flatnonzero((s == n) & (n > 1))
print("perfect numbers up to 10^6:", perfect.tolist())
```

The only perfect numbers up to one million are 6, 28, 496, and 8128. That fits Euclid's form for $p = 2, 3, 5, 7$; the next one, for $p = 13$, is 33,550,336, beyond the search.

**Checking Euclid's construction.**

```python
def is_prime(m):
    if m < 2: return False
    d = 2
    while d * d <= m:
        if m % d == 0: return False
        d += 1
    return True

print("2^(p-1)(2^p-1) with 2^p-1 prime, p <= 20:",
      [(p, 2**(p - 1) * (2**p - 1)) for p in range(2, 21) if is_prime(2**p - 1)])
p = 13
M13 = 2**(p - 1) * (2**p - 1)
print("p=13:", M13, "sigma =", (2**p - 1) * (1 + (2**p - 1)), "= 2n:", (2**p - 1) * (1 + (2**p - 1)) == 2 * M13)
```

For $p \le 20$ the prime values of $2^p - 1$ occur at $p = 2, 3, 5, 7, 13, 17, 19$, giving the perfect numbers 6, 28, 496, 8128, 33,550,336, 8,589,869,056, and 137,438,691,328. For $p = 13$ the computation $\sigma(n) = (2^{13} - 1)\cdot 2^{13} = 67{,}100{,}672 = 2n$ is exactly the proof of Theorem 3.3.2.

**How common are abundant numbers?**

```python
cls = np.where(s == n, 0, np.where(s > n, 1, -1))
cls[:2] = -1
for X in (10**3, 10**4, 10**5, 10**6):
    print(f"n<={X}: abundant {100 * np.mean(cls[2:X + 1] == 1):.2f}%  "
          f"deficient {100 * np.mean(cls[2:X + 1] == -1):.2f}%  perfect: {int((cls[2:X + 1] == 0).sum())}")
odd_ab = [k for k in range(1, 5001, 2) if s[k] > k]
print("odd abundant numbers below 5000:", odd_ab)
```

The abundant share is 24.62%, 24.88%, 24.80%, and 24.75% for $X = 10^3, \dots, 10^6$, so it appears to settle near 24.8% (evidence; we have not proved that it converges). The odd abundant numbers below 5000 are 945, 1575, 2205, 2835, 3465, 4095, and 4725.

**Amicable pairs.**

```python
am = [(a, int(s[a])) for a in range(2, 100000)
      if a < int(s[a]) <= N and int(s[int(s[a])]) == a]
print("amicable pairs with smaller member below 100000:", am)
```

There are 13 amicable pairs with smaller member below 100,000, beginning with $(220, 284)$, $(1184, 1210)$, $(2620, 2924)$, $(5020, 5564)$, and $(6232, 6368)$, and ending with $(79750, 88730)$.

## 3.3.8 Data science connection

The map $a(n) = \sigma(n) - n$ sends each integer to another integer, so it defines a **functional graph**: each node $n$ has exactly one outgoing arrow, to $a(n)$. Following arrows from a starting value gives an *orbit*. This is a standard structure in data science (state transitions, pointer chasing, Markov chains with deterministic steps), and we can analyze it with the usual tools: fixed points, cycles, and cycle detection.

- A **perfect number** is a *fixed point*: $a(n) = n$.
- An **amicable pair** is a *cycle of length 2*: $a(a(n)) = n$.
- Every prime $p$ satisfies $a(p) = 1$, and we stop at 1.

```python
def orbit(start, cap=N, steps=60):
    seen = [start]; cur = start
    for _ in range(steps):
        if cur > cap: return seen, "escaped (value above 10^6)"
        cur = int(s[cur])
        if cur in (0, 1): return seen + [cur], "reaches 1"
        if cur in seen:
            L = len(seen) - seen.index(cur)
            return seen + [cur], f"cycle of length {L}"
        seen.append(cur)
    return seen, "unresolved within 60 steps"

for start in (12, 220, 6):
    path, how = orbit(start)
    print(start, "->", path, how)
res = Counter(orbit(k)[1] for k in range(2, 1001))
print("endings for starting values 2..1000:", dict(res))
```

The orbit of 12 is $12 \to 16 \to 15 \to 9 \to 4 \to 3 \to 1$, ending at 1. The orbit of 220 is $220 \to 284 \to 220$, a cycle of length 2, and 6 is a fixed point. Among starting values $2 \le k \le 1000$, 945 reach 1, 19 end in a fixed point (a perfect number), 3 end in a 2-cycle, and 32 are not resolved: 30 escape above $10^6$ (the cap we set) and 2 are unresolved after 60 steps. The most famous unresolved starting value is 276 (it appears in this list), whose orbit is not known to end.

We can also classify **real** integers. Lecture 3.1 found that book page counts are abundant far more often than integers in general, because of their powers of 2. Do U.S. county populations (Census Bureau, July 2024 estimates, from Lecture 2.1) behave like ordinary integers? They are too large for our sieve, so we compute $\sigma$ from the factorization:

```python
def sigma_f(m):
    """sigma(m) from the factorization, for m beyond the sieve range."""
    total, d = 1, 2
    while d * d <= m:
        if m % d == 0:
            pk, term = 1, 1
            while m % d == 0:
                m //= d; pk *= d; term += pk
            total *= term
        d += 1
    return total * (m + 1) if m > 1 else total

cty = pd.read_excel("../../ch02/data/census_county_population_2024.xlsx", sheet_name="counties")
pop = cty["pop_estimate_2024"]
sp = pop.apply(sigma_f) - pop                       # sum of proper divisors
c = np.where(sp == pop, "perfect", np.where(sp > pop, "abundant", "deficient"))
print(len(pop), "counties:", pd.Series(c).value_counts().to_dict())
print("share abundant (%):", round(100 * float(np.mean(c == "abundant")), 1),
      "| even populations that are abundant (%):", round(100 * float(np.mean(c[pop % 2 == 0] == "abundant")), 1))
print("odd abundant populations:", int(((pop % 2 == 1) & (c == "abundant")).sum()), "of", int((pop % 2 == 1).sum()), "odd")
```

<!-- output: county_classes -->
```text
3144 counties: {'deficient': 2360, 'abundant': 784}
share abundant (%): 24.9 | even populations that are abundant (%): 48.7
odd abundant populations: 5 of 1546 odd
```

The share of abundant populations is almost exactly the long-run share of about 25% for all integers (left panel of Figure 3.3), so populations behave like random integers here, unlike page counts. No county population is perfect, which is no surprise: perfect numbers are extremely rare. Every county has between 48 and about 9.8 million residents, and the only perfect numbers in that range are 496 and 8,128 (the next one, 33,550,336, is larger than any county). Almost all abundant populations are even; odd abundant numbers exist, but they need several small odd prime factors.

![Figure 3.3](figures/fig_3_3_perfect.png)

*Figure 3.3. Left: the share of abundant numbers up to $x$ (log scale on the horizontal axis) rises from about 22% at $x = 100$ and then stays near 25%. Right: $\sigma(n)/n$ for $2 \le n \le 3000$; the perfect numbers 6, 28, and 496 sit exactly on the dashed line at height 2.*

**Reading the result.** Treating the integers as a graph gives a different kind of question: not "is $n$ perfect?" but "where does $n$ end up?". The same iterate-and-detect-cycles code works on any functional graph, such as a deterministic state machine in a pipeline.

**Looking ahead.** Lecture 3.4 studies the numbers $2^p - 1$ (Mersenne) and $2^{2^k} + 1$ (Fermat) that appeared here, and a fast test, the Lucas–Lehmer test, to decide when $2^p - 1$ is prime.

## 3.3.9 Exercises

### Quick Check

1. Is 6 perfect? Is 12 perfect?
2. Write 28 in the form $2^{p-1}(2^p - 1)$ and identify $p$.
3. Is $2^4(2^5 - 1) = 496$ perfect? Why?
4. True or false: every perfect number is even.

### Basic Practice

5. Verify that 8128 is perfect by using $\sigma$ and the form $2^6\cdot 127$.
6. Use Euclid's theorem to find the perfect number for $p = 7$ and for $p = 13$.
7. Compute $a(n) = \sigma(n) - n$ for $n = 12, 16, 15, 9, 4, 3$. What do you notice?
8. Show that 220 and 284 are amicable by computing $\sigma$ for each.

### Intermediate Practice

9. Prove that every even perfect number is a triangular number, $n = 1 + 2 + \cdots + (2^p - 1)$.
10. Prove that the sum of the reciprocals of all the divisors of a perfect number is 2.
11. Prove that a perfect number cannot be a prime power.
12. Prove that if $n$ is an even perfect number greater than 6, then $n \equiv 1 \pmod 9$. (Hint: use $n = 2^{p-1}(2^p - 1)$ with $p$ odd.)

### Conceptual Understanding

13. **Valid or invalid?** "Euclid proved that every perfect number has the form $2^{p-1}(2^p - 1)$." Is that what Euclid's theorem says? What does Euler's theorem add, and what is still unknown?
14. **Counterexample or proof?** Decide: "If $p$ is prime, then $2^p - 1$ is prime." Prove it or find a counterexample.
15. **Is it true?** "$2n$ is perfect whenever $n$ is perfect." Test with $n = 6$, then prove or disprove.
16. **Is it true?** "There are no odd perfect numbers." What can you say, and what can you not say, given a computer search up to $10^{18}$ finding none?

### Python Practice

17. Using the divisor sieve, list all numbers $n \le 10^5$ with $\sigma(n) - n = 1$. What kind of numbers are these? Compare with your answer to Exercise 11.
18. Find all numbers up to $10^5$ with $a(a(n)) = n$ and $a(n) \ne n$. How many amicable pairs do you find? (Compare with the list above.)
19. Write a function that follows the orbit of $n$ under $a$ and returns the length of the orbit before it repeats or reaches 1. Use it to find which starting value $\le 200$ has the longest orbit.

### Visualization Practice

20. Plot $\sigma(n)/n$ for $n \le 5000$, circling the points where it equals 2 exactly. Describe in one sentence what the plot suggests about the perfect numbers.

### Challenge

21. Prove that if $2^n - 1$ is prime, then $n$ is prime. (This is why only prime exponents matter.)
22. Prove that no even perfect number is a square, and that no even perfect number is of the form $p^k$.

### Hints and Solutions

```{admonition} Solutions to Quick Check
:class: dropdown
1. 6 is perfect; 12 is not ($\sigma(12) = 28 \ne 24$).
2. $28 = 2^2\cdot 7 = 2^{3-1}(2^3 - 1)$, so $p = 3$.
3. Yes: $2^5 - 1 = 31$ is prime, so Euclid's theorem applies.
4. Unknown: no odd perfect number is known, and none has been ruled out by proof.
```

```{admonition} Solutions to Basic Practice
:class: dropdown
5. $\sigma(2^6) = 127$ and $\sigma(127) = 128$; so $\sigma(8128) = 127\cdot 128 = 16256 = 2\cdot 8128$.
6. $p = 7$: $2^6\cdot 127 = 8128$. $p = 13$: $2^{12}\cdot 8191 = 4096\cdot 8191 = 33{,}550{,}336$.
7. The values are $a(12) = 16$, $a(16) = 15$, $a(15) = 9$, $a(9) = 4$, $a(4) = 3$, $a(3) = 1$: each is the next in the orbit of 12.
8. $\sigma(220) = 7\cdot 6\cdot 12 = 504$, so $a(220) = 284$; $\sigma(284) = 7\cdot 72 = 504$, so $a(284) = 220$.
```

```{admonition} Solutions to Intermediate Practice
:class: dropdown
9. $1 + 2 + \cdots + N = N(N + 1)/2$ with $N = 2^p - 1$ gives $(2^p - 1)2^p/2 = 2^{p-1}(2^p - 1)$.
10. $\sum_{d \mid n} 1/d = \sigma(n)/n = 2n/n = 2$ (Section 3.1.4).
11. For a prime power $p^e$, the sum of the proper divisors is $(p^e - 1)/(p - 1) \le p^e - 1 < p^e$, so $p^e$ is deficient (Theorem 3.1.6(a)).
12. Check $n = 28 = 27 + 1$. For $p \ge 5$ prime, $p \equiv 1$ or $5 \pmod 6$. The powers of 2 modulo 9 repeat with period 6: $2, 4, 8, 7, 5, 1, \dots$, so $2^p \equiv 2 \pmod 9$ when $p \equiv 1 \pmod 6$, and $2^p \equiv 5 \pmod 9$ when $p \equiv 5 \pmod 6$. Since $2\cdot 5 \equiv 1 \pmod 9$, dividing by 2 means multiplying by 5, so $2^{p-1} \equiv 1$ (first case) or $2^{p-1} \equiv 7$ (second case). Then $n = 2^{p-1}(2^p - 1) \equiv 1\cdot 1 = 1$ or $7\cdot 4 = 28 \equiv 1 \pmod 9$. (Lecture 1.5 gives the tools for congruences.)
```

```{admonition} Solutions to Conceptual Understanding
:class: dropdown
13. Invalid as stated. Euclid proved that numbers of the form $2^{p-1}(2^p - 1)$ with $2^p - 1$ prime are perfect. Euler proved that every *even* perfect number has that form. Whether an odd perfect number exists is still unknown.
14. False: $2^{11} - 1 = 2047 = 23\cdot 89$ with $p = 11$ prime. (The converse of Exercise 21 fails.)
15. False: $\sigma(12) = 28 \ne 24$. If $n$ is perfect then $2n$ is abundant.
16. You can say that any odd perfect number must exceed the searched bound (here $10^{18}$). You cannot say that none exists: the search covers only finitely many integers.
```

```{admonition} Hints for Python, Visualization, and Challenge problems
:class: dropdown
**17.** $\sigma(n) - n = 1$ exactly when the only proper divisor is 1, i.e. when $n$ is prime. This agrees with Exercise 11: a prime has $a(p) = 1 < p$, so a prime is deficient.

**18.** Use `a = s[n]` and test `s[a] == n and a != n`, taking only pairs with $n < a$. You should find the 13 pairs listed in this lecture (with smaller member below $10^5$).

**19.** Reuse `orbit`. Record `len(path)` for each start and take `max`.

**20.** Use `plt.scatter(n, sig[n] / n)`, then `plt.scatter(perfect, [2] * len(perfect), facecolors='none', edgecolors='r')`. The perfect numbers lie on the line at height 2, and they are very rare.

**21.** If $n = ab$ with $a, b > 1$, then $2^a - 1 \mid 2^{ab} - 1$ because $2^{ab} - 1 = (2^a - 1)(2^{a(b-1)} + 2^{a(b-2)} + \cdots + 1)$, and $1 < 2^a - 1 < 2^{ab} - 1$; so $2^n - 1$ is composite.

**22.** A square has an odd number of divisors; for an even perfect number $2^{p-1}(2^p - 1)$ the number of divisors is $p\cdot 2 = 2p$, which is even, so it is not a square. It is not a prime power because it has two different prime factors ($2$ and $2^p - 1$).
```

## 3.3.10 Summary

A number is **perfect** if $\sigma(n) = 2n$. **Euclid's theorem:** if $2^p - 1$ is prime, then $2^{p-1}(2^p - 1)$ is perfect, by multiplicativity of $\sigma$. **Euler's theorem:** every even perfect number arises this way; the proof writes $n = 2^k m$ with $m$ odd, shows $m = (2^{k+1} - 1)M$, and then shows $M = 1$ and $m$ prime by counting divisors. So even perfect numbers correspond exactly to Mersenne primes. Odd perfect numbers have never been found, and whether they exist is an open problem. In Python, a divisor sieve found the perfect numbers 6, 28, 496, 8128 below $10^6$, the abundant share settled near 24.8%, there are 13 amicable pairs below $10^5$, and the map $n \mapsto \sigma(n) - n$ turns the integers into a functional graph in which perfect numbers are fixed points and amicable pairs are 2-cycles.

```{admonition} Say it out loud
:class: note
In 60 seconds, explain to a classmate *what Euclid proved and what Euler proved about perfect numbers*, and why the odd case is still open. Use 28 as your example, and include the words "Mersenne prime" and "even".
```

*Parallel reading:* Burton, *Elementary Number Theory*, Section 11.2 (Perfect Numbers) and Section 11.3 (Mersenne Primes and Amicable Numbers); Rosen, *Elementary Number Theory and Its Applications*, Section 6.3 (Perfect Numbers and Mersenne Primes).
