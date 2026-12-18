# 2.3 The Infinitude of Primes

Do the primes ever run out? A computer can list primes up to a billion and still say nothing about what lies beyond. Euclid answered the question around 300 BCE with an argument of four lines, and it is still the model of how a short proof can settle an infinite question. This lecture proves his theorem, a close variant, and a result about gaps between primes; it then counts primes with the Sieve of Eratosthenes, states two famous problems that evidence supports but no one has proved, and uses primes to size a hash table.

**Contents**

- 2.3.1 Euclid's theorem
- 2.3.2 What the proof does *not* say
- 2.3.3 Primes of the form $4k + 3$
- 2.3.4 Gaps between primes
- 2.3.5 Counting primes
- 2.3.6 Do it by hand
- 2.3.7 Counterexamples and flawed proofs
- 2.3.8 Now do it in Python
- 2.3.9 Data science connection
- 2.3.10 Exercises
- 2.3.11 Summary

```{admonition} Objectives for this lecture
**You will understand:**

- that Euclid's proof is a proof by contradiction that builds, from any finite list of primes, a number that must have a prime factor missing from the list;
- that the number the proof builds, $p_1 \cdots p_k + 1$, need not itself be prime, and that a common misreading of the proof assumes it is;
- that the same idea (build a number, look at its prime factors) proves other results, such as the infinitude of primes of the form $4k+3$ and the existence of arbitrarily long runs of composite numbers;
- that the primes thin out slowly: the number of primes up to $x$ behaves like $x/\ln x$, and that this is a *theorem* (the Prime Number Theorem) which we state but do not prove;
- the difference between a *proved* statement (infinitely many primes), a *numerically supported but unproved* one (Goldbach's conjecture, the twin prime conjecture), and a *false* one;
- that a prime-sized hash table spreads keys evenly even when the keys share a common factor, because of what we learned about gcds in Module 1.

**You will be able to:**

- state and prove Euclid's theorem on the infinitude of primes, and explain every step;
- prove that there are infinitely many primes congruent to 3 modulo 4;
- show that for every $n$ there are $n - 1$ consecutive composite integers;
- use the Sieve of Eratosthenes by hand for small $N$ and explain why it only needs primes up to $\sqrt{N}$;
- give a counterexample to a false statement about primes, and tell evidence from proof;
- in Python, build a sieve, count primes, compare $\pi(x)$ with $x/\ln x$, test Goldbach's conjecture for a range of even numbers, and choose a prime table size by examining bucket loads.
```

## 2.3.1 Euclid's theorem

```{admonition} Theorem 2.3.1 (Euclid)
There are infinitely many primes.
```

*Two-column proof.* Prove there are infinitely many primes.

| Step | Statement | Reason |
|---|---|---|
| 1 | Suppose the only primes are $p_1, \dots, p_k$ | Assumption for contradiction |
| 2 | Let $N = p_1 p_2 \cdots p_k + 1$, so $N > 1$ | Construction |
| 3 | $N$ has a prime divisor $q$ | Lemma 2.1.2 |
| 4 | $q = p_i$ for some $i$ | Step 1 lists all primes |
| 5 | $q \mid p_1 \cdots p_k$ | Step 4: $q$ is one of the factors |
| 6 | $q \mid N - p_1 \cdots p_k = 1$ | Steps 3, 5, Theorem 1.1.3 |
| 7 | No prime divides $1$, a contradiction; so there are infinitely many primes $\blacksquare$ | Definition of prime ($q \ge 2$) |

The proof is a template: *assume the list is complete, build a number that no member of the list can divide, and find a prime factor outside the list.* Pay attention to what is assumed (the list contains every prime), what is built ($N$), and where the contradiction occurs ($q \mid 1$).

## 2.3.2 What the proof does *not* say

A very common misreading is that the proof claims $p_1 \cdots p_k + 1$ is always prime. It does not, and the numbers can be checked:

| Primes used | $p_1\cdots p_k + 1$ | Prime? |
|---|---|---|
| 2 | 3 | yes |
| 2, 3 | 7 | yes |
| 2, 3, 7 | 43 | yes |
| 2, 3, 7, 43 | 1807 | no: $1807 = 13 \cdot 139$ |
| 2, 3, 7, 13, 43 | 23479 | no: $23479 = 53 \cdot 443$ |

Thus the proof gives a new prime *factor* of $N$, not necessarily $N$ itself. Starting from 2 and repeatedly adding the smallest prime factor of $p_1 \cdots p_k + 1$ generates a sequence of distinct primes (the *Euclid–Mullin sequence*) that begins $2, 3, 7, 43, 13, 53, 5, 6221671, \dots$

A second misreading is to treat the proof as a recipe for *finding* large primes quickly. It is not: factoring $N$ is the slow step we discussed in Lecture 2.1.

## 2.3.3 Primes of the form $4k + 3$

The same idea proves that the primes are infinite in a specific direction. Recall from Lecture 1.5 that two integers are congruent modulo 4 if they differ by a multiple of 4.

```{admonition} Lemma 2.3.2
If $a \equiv 1 \pmod 4$ and $b \equiv 1 \pmod 4$, then $ab \equiv 1 \pmod 4$.
```

*Proof.* Write $a = 4s + 1$ and $b = 4t + 1$. Then $ab = 16st + 4s + 4t + 1 = 4(4st + s + t) + 1$. $\blacksquare$

```{admonition} Theorem 2.3.3
There are infinitely many primes of the form $4k + 3$.
```

*Proof.* Suppose there are only finitely many such primes, $q_1, \dots, q_k$ (note that $3$ is one of them, so $k \ge 1$). Let

$$M = 4 q_1 q_2 \cdots q_k - 1.$$

Then $M \equiv 3 \pmod 4$, so $M$ is odd and $M > 1$. Write $M$ as a product of primes (Theorem 2.1.4). All of the primes are odd. If every prime factor of $M$ were of the form $4k+1$, then by Lemma 2.3.2 their product $M$ would be $\equiv 1 \pmod 4$, which is false. So at least one prime factor $r$ of $M$ is of the form $4k + 3$, hence $r = q_i$ for some $i$. Then $r \mid 4 q_1 \cdots q_k$ and $r \mid M$, so $r$ divides the difference, which is 1. Contradiction. $\blacksquare$

(There are also infinitely many primes of the form $4k + 1$, and more generally in every progression $an + b$ with $\gcd(a, b) = 1$. That is Dirichlet's theorem, whose proof needs analysis and is beyond this course. The $4k+1$ case has an elementary proof, but not by this same trick.)

## 2.3.4 Gaps between primes

Euclid's theorem says there is always another prime, but it does not say how far away it is. The primes 3 and 5 are two apart; are there places where the primes leave a long gap?

```{admonition} Theorem 2.3.4 (Arbitrarily long gaps)
For every integer $n \ge 2$ there are $n - 1$ consecutive composite integers. Consequently the gap between consecutive primes can be as large as we like.
```

*Proof.* Consider the $n - 1$ consecutive integers $n! + 2,\ n! + 3,\ \dots,\ n! + n$. For $2 \le k \le n$, $k$ divides $n!$ and $k$ divides $k$, so $k \mid n! + k$. Since $n! + k > k$, the number $n! + k$ has a divisor strictly between 1 and itself, so it is composite. $\blacksquare$

For $n = 10$ this says that the nine numbers $10! + 2, \dots, 10! + 10$ (that is, 3628802 to 3628810) are all composite. The bound is far from sharp: a run of nine consecutive composites already occurs at 114 to 122, between the primes 113 and 127, and the largest gap below $10^6$ is 114 (found in Python below). The theorem matters because it guarantees that gaps can be as large as we like, not because it locates the first one.

## 2.3.5 Counting primes

Write $\pi(x)$ for the number of primes $p \le x$. So $\pi(10) = 4$ (the primes 2, 3, 5, 7) and $\pi(100) = 25$. Euclid says $\pi(x) \to \infty$; how fast?

The **Sieve of Eratosthenes** finds all primes up to $N$: list $2, 3, \dots, N$, take the smallest number not crossed out (it is prime), cross out all its multiples, and repeat. We only need to sieve with primes $p \le \sqrt{N}$, by Theorem 2.1.3: every composite number up to $N$ has a prime factor at most $\sqrt{N}$, so it is crossed out by then. Crossing out can start at $p^2$, because $p \cdot m$ with $m < p$ was already crossed out by a smaller prime.

**The Prime Number Theorem** (stated, not proved in this course) says that $\pi(x)$ grows like $x / \ln x$: the ratio $\pi(x)/(x/\ln x)$ approaches 1 as $x \to \infty$. It was proved independently by Hadamard and de la Vallée Poussin in 1896. A consequence is that the "chance" that a random integer near $x$ is prime is about $1/\ln x$.

**Two problems that numerical evidence supports but nobody has proved.**

- *Goldbach's conjecture:* every even integer greater than 2 is the sum of two primes. It has been verified by computer for all even numbers up to about $4\times 10^{18}$ (as reported by Oliveira e Silva, Herzog, and Pardi in 2013), yet no proof is known.
- *Twin prime conjecture:* there are infinitely many primes $p$ with $p + 2$ also prime.

These are good examples of the difference between *evidence* and *proof*. In this course, "I checked up to $10^5$" is an observation that suggests a conjecture, and a proof is something that covers every integer.

## 2.3.6 Do it by hand

**Example 2.3.1 (sieve to 50).** Write the numbers 2 to 50. Since $\sqrt{50} < 8$, we sieve with 2, 3, 5, 7. Cross out multiples of 2 from 4; of 3 from 9; of 5 from 25; of 7 from 49. What remains are the 15 primes up to 50: 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47. So $\pi(50) = 15$.

**Example 2.3.2 (a prime gap by hand).** Find a run of 5 consecutive composite numbers. Use Theorem 2.3.4 with $n = 6$: $6! = 720$, so the numbers $722, 723, 724, 725, 726$ are composite, divisible by $2, 3, 4, 5, 6$ respectively. (There are shorter runs, such as 24 to 28, but Theorem 2.3.4 *constructs* one.)

**Example 2.3.3.** Use Euclid's construction on the list $2, 5$: $N = 2\cdot 5 + 1 = 11$ is prime, a new prime not in the list.

```{admonition} Common Mistakes
:class: warning
**Believing $p_1\cdots p_k + 1$ is always prime.** It is not (Section 2.3.2). The proof only needs a prime *factor* of it.

**Proving by example.** Listing a million primes does not prove there are infinitely many. The proof must argue about an arbitrary finite list.

**Forgetting the contradiction.** The last step "so $q$ divides 1" is what makes the proof work. A proof that never states where the assumption fails is incomplete.

**Treating "checked up to $10^{18}$" as a proof.** Goldbach's conjecture is checked to enormous bounds and still unproven.
```

**Quick Check 1.** In Euclid's argument starting from the list $\{2, 3, 5, 7, 11, 13\}$, compute $N$ and find its smallest prime factor.

**Quick Check 2.** Is it true that every even number greater than 2 is a sum of two primes? Which part of your answer is a proof?

```{admonition} Answers to Quick Checks
:class: dropdown
**1.** $N = 30030 + 1 = 30031 = 59\cdot 509$, so the smallest prime factor is 59 (not on the list, and $N$ itself is composite).

**2.** Nobody knows; it is Goldbach's conjecture. Checking small cases gives *evidence*, but no proof exists. A single even number that is not a sum of two primes would disprove it; none has been found.
```

## 2.3.7 Counterexamples and flawed proofs

```{admonition} Where is the error?
A student writes: *"Suppose $p_1, \dots, p_k$ are all the primes. Then $N = p_1 \cdots p_k + 1$ is not divisible by any $p_i$, so $N$ is a prime not on the list. Contradiction."*

**What is wrong?** The conclusion "$N$ is prime" does not follow. We only know that $N$ is not divisible by any prime on the list; it could still be composite with all its prime factors *outside* the list (as $1807 = 13\cdot 139$ shows). The correct step is: $N$ has *some* prime factor $q$, and $q$ is not on the list.
```

**Is it true?** "The number $n^2 + 1$ is prime for infinitely many $n$." This is *unknown* (it is an open problem). Checking a few cases is not a proof, and the failure to find a counterexample is not a proof either.

**Is it true?** "There are infinitely many primes $p$ such that $p + 2$ is also prime." This is the twin prime conjecture. We have many twin pairs (3,5), (5,7), (11,13), and computers find thousands more, but nobody has a proof. The honest answer to "is it true?" is "unknown", and "I checked a lot of cases" is not an answer a proof can replace.

## 2.3.8 Now do it in Python

**Euclid's construction.** We repeat the process from Section 2.3.2: multiply the primes found so far, add one, and record the smallest prime factor.

```python
import math
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def spf_trial(n):
    """Smallest prime factor of n >= 2."""
    d = 2
    while d * d <= n:
        if n % d == 0:
            return d
        d += 1
    return n

primes_so_far = [2]
for k in range(1, 8):
    N = math.prod(primes_so_far) + 1
    p = spf_trial(N)
    print(f"{' * '.join(map(str, primes_so_far))} + 1 = {N:<8} smallest prime factor: {p:<6} N itself prime: {p == N}")
    if p not in primes_so_far:
        primes_so_far.append(p)
    primes_so_far = sorted(primes_so_far)

chain = [2]
while len(chain) < 8:
    chain.append(spf_trial(math.prod(chain) + 1))
print("Euclid-Mullin sequence start:", chain)
```

The first three steps give 3, 7, 43, all prime; at the fourth, $N = 1807$ is composite and the new prime is its smallest factor, 13. Always adding the smallest prime factor yields the sequence $2, 3, 7, 43, 13, 53, 5, 6221671$. The next term requires factoring $2\cdot 3\cdot 7\cdot 43\cdot 13\cdot 53\cdot 5\cdot 6221671 + 1$, a number of about $3.9\times 10^{13}$, and the numbers keep growing very quickly, which is why Euclid's argument is a proof and not a practical prime-finding method.

**The sieve of Eratosthenes.** The Boolean array `is_p[k]` records whether $k$ is prime:

```python
def sieve(N):
    """Boolean array is_p[0..N] by the Sieve of Eratosthenes."""
    is_p = np.ones(N + 1, dtype=bool)
    is_p[:2] = False
    for p in range(2, int(N ** 0.5) + 1):
        if is_p[p]:
            is_p[p * p::p] = False
    return is_p

is_p = sieve(1_000_000)
primes = np.flatnonzero(is_p)
print("number of primes below 10^6:", len(primes))
print("primes with remainder 1 and 3 mod 4:", int((primes % 4 == 1).sum()), int((primes % 4 == 3).sum()))
```

There are 78,498 primes up to $10^6$. They split almost evenly between the two classes modulo 4: 39,175 with remainder 1 and 39,322 with remainder 3 (the remaining prime is 2). Theorem 2.3.3 proves that the second class is infinite; the data suggest the two classes are about equally large. That is an observation here; Dirichlet's theorem (mentioned above) is what makes it a true pattern in general.

**Gaps and twin primes.**

```python
gaps = np.diff(primes)
print("largest gap between primes below 10^6:", int(gaps.max()), "after the prime", int(primes[gaps.argmax()]))
print("twin prime pairs below 10^6:", int((gaps == 2).sum()))

n = 10
run = list(range(math.factorial(n) + 2, math.factorial(n) + n + 1))
print(f"{n}!+2 .. {n}!+{n}: {len(run)} consecutive integers; each k divides n!+k:",
      all((math.factorial(n) + k) % k == 0 for k in range(2, n + 1)))
```

The largest gap below $10^6$ is 114 (after the prime 492,113), and there are 8,169 pairs of twin primes. The construction $10! + 2, \dots, 10! + 10$ gives nine consecutive composites near 3.6 million, a much cruder bound than the actual gaps.

**Counting primes: $\pi(x)$ against $x/\ln x$.**

```python
big = sieve(10_000_000)
cum = np.cumsum(big)
rows = []
for k in range(2, 8):
    x = 10 ** k
    pi = int(cum[x])
    rows.append((x, pi, x / math.log(x), pi / (x / math.log(x))))
pi_df = pd.DataFrame(rows, columns=["x", "pi(x)", "x/ln x", "ratio"])
print(pi_df.round(3).to_string(index=False))
```

For $x = 10^2, \dots, 10^7$ the counts are 25, 168, 1229, 9592, 78498, and 664579, and the ratio $\pi(x)/(x/\ln x)$ falls slowly from 1.151 to 1.071. It is moving toward 1, as the Prime Number Theorem says, but slowly. The table is evidence for the theorem; the theorem itself is a separate fact with a deep proof.

**Goldbach's conjecture, tested.**

```python
def has_goldbach(n):
    ps = np.flatnonzero(is_p[:n // 2 + 1])
    return bool(is_p[n - ps].any())

print("every even number 4..100000 is a sum of two primes:",
      all(has_goldbach(int(n)) for n in range(4, 100001, 2)))
```

The test returns `True`: every even number from 4 to 100,000 is a sum of two primes. This is a check of 49,999 cases, and it is not a proof that the conjecture holds for the next even number. Note how the code searches for a witness (a prime $p \le n/2$ with $n - p$ prime), so a failure would be a *counterexample*.

## 2.3.9 Data science connection

**Why hash tables use prime sizes.** A hash table with $m$ buckets stores a key $x$ in bucket $x \bmod m$. If keys are not random (product IDs that are multiples of 12, for instance), a common factor between the keys and $m$ wastes buckets. By Lecture 1.5, the multiples of $d$ modulo $m$ fall in only $m/\gcd(d, m)$ buckets. A prime $m$ has $\gcd(d, m) = 1$ unless $m \mid d$, so it avoids this problem. We test it with 2,000 keys $12, 24, \dots, 24000$:

```python
keys = 12 * np.arange(1, 2001)
for m in (1000, 1009):
    cnt = np.bincount(keys % m, minlength=m)
    print(f"m = {m}: buckets used = {int((cnt > 0).sum())}, largest bucket = {int(cnt.max())}, gcd(12, m) = {math.gcd(12, m)}")

def next_prime(n):
    while spf_trial(n) != n:
        n += 1
    return n
print("next prime at or above 1000, 5000, 100000:", [next_prime(v) for v in (1000, 5000, 100000)])
```

With $m = 1000$ (where $\gcd(12, 1000) = 4$) only $1000/4 = 250$ buckets are used and the largest holds 8 keys; with the prime $m = 1009$ all 1,009 buckets are used and no bucket holds more than 2. The next primes at or above 1,000, 5,000, and 100,000 are 1,009, 5,003, and 100,003.

**How often is a real timestamp prime?** The Prime Number Theorem predicts that about $1/\ln x$ of the integers near $x$ are prime. We test it on **real** integers: the Unix timestamps (seconds since 1970) of all 29,336 earthquakes in the 2025 USGS catalog from Module 1 (file `ch01/data/usgs_earthquakes_2025.xlsx`). The timestamps are about $1.75 \times 10^9$, so trial division by the primes up to $\sqrt{1.77 \times 10^9} \approx 42{,}000$ decides each one:

```python
eq = pd.read_excel("../../ch01/data/usgs_earthquakes_2025.xlsx", sheet_name="events")
ts = eq["unix_seconds"].to_numpy()
small_primes = np.flatnonzero(sieve(int(ts.max() ** 0.5) + 1))
composite = np.zeros(len(ts), dtype=bool)
for p in small_primes:
    composite |= (ts % p == 0) & (ts != p)
print(len(ts), "timestamps from", ts.min(), "to", ts.max())
print("share that are prime:", round(float((~composite).mean()), 4),
      "| prime count:", int((~composite).sum()))
print("prediction 1/ln(x) averaged over the timestamps:", round(float(np.mean(1 / np.log(ts))), 4))
print("first three prime timestamps:")
print(eq.loc[~composite, ["time_utc", "unix_seconds"]].head(3).to_string(index=False))
```

<!-- output: ts_primes -->
```text
29336 timestamps from 1735690402 to 1767225425
share that are prime: 0.0459 | prime count: 1346
prediction 1/ln(x) averaged over the timestamps: 0.047
first three prime timestamps:
           time_utc  unix_seconds
2025-01-01 06:47:31    1735714051
2025-01-01 07:05:53    1735715153
2025-01-01 07:27:29    1735716449
```

The observed share (about 4.6%) is close to the prediction (about 4.7%). Earthquakes have no reason to prefer prime seconds, so their timestamps behave like random integers of that size, and the Prime Number Theorem describes them well. (The prediction is an average of $1/\ln x$ over the actual timestamps; since they all lie within a narrow range, it is nearly $1/\ln(1.75\times 10^9)$.)

![Figure 2.3](figures/fig_2_3_primes.png)

*Figure 2.3. Left: $\pi(x)$ and $x/\ln x$ for $x \le 200{,}000$; the actual count stays above the approximation but the two curves have the same shape. Right: how many times each gap size occurs between consecutive primes below $10^6$. Apart from the first gap (2 to 3), every gap is even, and the most common gap is 6.*

**Looking ahead.** In Module 3 we study functions defined on divisors, such as $\tau(n)$ here and the sum of divisors $\sigma(n)$. Their formulas come straight from the prime factorization.

## 2.3.10 Exercises

### Quick Check

1. In Euclid's proof, what is assumed at the start, and where is the contradiction?
2. Is $2\cdot 3 \cdot 5 \cdot 7 + 1 = 211$ prime?
3. How many primes are there below 50?
4. True or false: "$N = p_1\cdots p_k + 1$ is always prime."

### Basic Practice

5. Use the sieve to list all primes up to 100. How many are there? (Compare with $\pi(100) = 25$.)
6. Starting from the list $\{2, 3, 5, 7, 11\}$, apply Euclid's construction. Is $N$ prime?
7. Find five consecutive composite numbers using $6! + k$, and name the divisor of each.
8. List all pairs of twin primes below 100.

### Intermediate Practice

9. Prove that the product of two numbers of the form $6k+1$ has the form $6k+1$, and then prove that there are infinitely many primes of the form $6k + 5$, using $M = 6 r_1\cdots r_k - 1$.
10. Adapt the proof of Theorem 2.3.4 to show that for $n \ge 3$ the $n - 1$ integers $n! - n, n! - n + 1, \dots, n! - 2$ are all composite.
11. Prove that if $2^n - 1$ is prime, then $n$ is prime. (Hint: if $n = ab$, factor $2^{ab} - 1$.)
12. Prove that there are infinitely many primes by showing that the numbers $F_k = 2^{2^k} + 1$ are pairwise relatively prime. (Hint: $F_k - 2 = F_0 F_1\cdots F_{k-1}$, and use induction.)

### Conceptual Understanding

13. **Valid or invalid?** "Let $p_1, \dots, p_k$ be all the primes. Then $p_1 \cdots p_k + 1$ is prime, so we have found a new prime." Find the error and fix it.
14. **Counterexample or proof?** Decide: "For every $n \ge 1$, the number $n^2 - n + 41$ is prime." Prove it or find a counterexample.
15. **Is it true?** "Every even integer greater than 2 is the sum of two primes." Test it for all even $n \le 1000$. What can you conclude, and what can you not conclude?
16. **Is it true?** "If $n$ is composite then $2^n - 1$ is composite." Prove it or find a counterexample. What about the converse?

### Python Practice

17. Count the primes up to $10^6$ in each residue class modulo 10 (1, 3, 7, 9). Do they look equal?
18. For each even $n \le 10^4$, count the number of ways to write $n = p + q$ with $p \le q$ prime. What does the smallest count look like? Plot the counts against $n$.
19. Generate 5,000 random keys that are multiples of 100 in the range $10^6$ to $10^7$ and compare bucket usage for $m = 1000$ and $m = 1009$.

### Visualization Practice

20. Plot the ratio $\pi(x)/(x/\ln x)$ for $x$ from $10^3$ to $10^7$ on a log-scaled horizontal axis. Add a horizontal line at 1. Describe the trend in one sentence.

### Challenge

21. Prove that the gap between consecutive primes is *not* bounded: for every $G$ there are consecutive primes whose difference exceeds $G$. (Use Theorem 2.3.4.)
22. Prove Bertrand-style bound by hand in a small case: for each $n$ with $2 \le n \le 20$, check that there is a prime $p$ with $n < p \le 2n$. Why is a computer check not a proof of the general statement?

### Hints and Solutions

```{admonition} Solutions to Quick Check
:class: dropdown
1. We assume that the list $p_1, \dots, p_k$ contains *all* the primes. The contradiction is that a prime $q$ on the list would divide both $N$ and $p_1 \cdots p_k$, hence divide 1.
2. Yes: $211$ is prime ($\sqrt{211} < 15$, and none of 2, 3, 5, 7, 11, 13 divides it).
3. 15.
4. False: $2\cdot3\cdot5\cdot7\cdot11\cdot13 + 1 = 30031 = 59\cdot 509$.
```

```{admonition} Solutions to Basic Practice
:class: dropdown
5. 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97: 25 primes.
6. $N = 2310 + 1 = 2311$, which is prime ($\sqrt{2311} < 49$; none of the primes up to 47 divides it).
7. $722 = 2\cdot 361$, $723 = 3\cdot 241$, $724 = 4\cdot 181$, $725 = 5\cdot 145$, $726 = 6\cdot 121$.
8. $(3,5), (5,7), (11,13), (17,19), (29,31), (41,43), (59,61), (71,73)$.
```

```{admonition} Solutions to Intermediate Practice
:class: dropdown
9. Every prime $> 3$ is $6k+1$ or $6k+5$ (Exercise 21 in Lecture 2.1), and $(6s+1)(6t+1) = 6(6st + s + t) + 1$, so a product of numbers $\equiv 1 \pmod 6$ is $\equiv 1 \pmod 6$. Suppose only finitely many primes $\equiv 5 \pmod 6$: $r_1, \dots, r_k$ (with $r_1 = 5$). Let $M = 6 r_1\cdots r_k - 1 \equiv 5 \pmod 6$. Then $M$ is not divisible by 2 or 3. If all its prime factors were $\equiv 1 \pmod 6$, so would $M$ be, a contradiction; so some prime factor $r \equiv 5 \pmod 6$ divides $M$ and is on the list, so $r$ divides $6 r_1\cdots r_k - M = 1$, impossible.
10. For $2 \le k \le n$, $k \mid n!$ and $k \mid k$, so $k \mid n! - k$; and $n! - k > k$ when $n \ge 3$ and $k \le n$ (since $n! \ge 2n$ for $n \ge 3$). So $n! - n, \dots, n! - 2$ are composite.
11. If $n = ab$ with $1 < a, b < n$, then $2^{ab} - 1 = (2^a - 1)(2^{a(b-1)} + \cdots + 2^a + 1)$ with both factors greater than 1, so $2^n - 1$ is composite.
12. From $F_k - 2 = F_0\cdots F_{k-1}$ (induction), a common divisor $d$ of $F_k$ and some $F_j$ with $j < k$ divides $F_k - F_0\cdots F_{k-1} = 2$; but all Fermat numbers are odd, so $d = 1$. Each $F_k$ has a prime factor, and these prime factors are all different, giving infinitely many primes.
```

```{admonition} Solutions to Conceptual Understanding
:class: dropdown
13. The error is "$N$ is prime". We only know that $N$ has a prime factor not on the list; e.g., $2\cdot 3\cdot 5\cdot 7\cdot 11\cdot 13 + 1 = 59\cdot 509$.
14. False: $n = 41$ gives $41^2 - 41 + 41 = 41^2$, which is composite. (The polynomial gives primes for $n = 1, \dots, 40$.)
15. It holds for every even $n \le 1000$. That is evidence, not a proof: finitely many cases cannot cover every even integer.
16. True. If $n = ab$ with $1 < a, b < n$, then $2^a - 1$ divides $2^n - 1$, as in Exercise 11. The converse is false: $2^{11} - 1 = 2047 = 23\cdot 89$ is composite although 11 is prime.
```

```{admonition} Hints for Python, Visualization, and Challenge problems
:class: dropdown
**17.** Use `np.bincount(primes % 10)`; the four classes 1, 3, 7, 9 are nearly equal in size.

**18.** For each even $n$, count primes $p \le n/2$ with $n - p$ prime. The counts grow irregularly but trend upward, and the smallest counts occur at small $n$.

**19.** With $m = 1000$ and keys that are multiples of 100, $\gcd(100, 1000) = 100$, so only 10 buckets are used; with $m = 1009$ most of the 1,009 buckets are used.

**20.** Use `plt.semilogx` and `plt.axhline(1)`. The curve decreases slowly toward 1.

**21.** Take the run $G!+2, \dots, G!+G$ of composites. The prime just before the run and the first prime after the run are consecutive primes with a difference of more than $G$.

**22.** For each $n$ list the primes between $n$ and $2n$; the first few are $n=2$: 3; $n=3$: 5; $n=4$: 5, 7. Bertrand's postulate (a prime always exists between $n$ and $2n$) was proved by Chebyshev; a computer check for $n \le 20$ covers 19 cases and says nothing about $n = 21$.
```

## 2.3.11 Summary

**Euclid's theorem** says there are infinitely many primes. The proof assumes a finite list, forms $N = p_1\cdots p_k + 1$, and shows that any prime factor of $N$ is a prime not on the list; $N$ itself need not be prime. The same idea proves that infinitely many primes are $\equiv 3 \pmod 4$, and the numbers $n!+2, \dots, n!+n$ give arbitrarily long runs of composite integers. The Sieve of Eratosthenes finds all primes up to $N$ using the primes up to $\sqrt{N}$; the Prime Number Theorem says $\pi(x) \sim x/\ln x$, which numerical data support. Goldbach's conjecture and the twin prime conjecture are supported by computation but unproved, a sharp reminder that evidence is not proof. In Python, we reproduced the Euclid–Mullin sequence, counted 78,498 primes below $10^6$, checked Goldbach up to 100,000, and found that a prime-sized hash table used all 1,009 buckets where a table of size 1,000 used only 250 on the same keys.

```{admonition} Say it out loud
:class: note
In 60 seconds, explain to a classmate *why Euclid's proof shows there are infinitely many primes*, without saying that $p_1\cdots p_k + 1$ is prime. Your explanation should include the phrase "a prime factor not on the list" and the number $2\cdot3\cdot5\cdot7\cdot11\cdot13 + 1 = 59\cdot 509$.
```

*Parallel reading:* Burton, *Elementary Number Theory*, Section 3.1 (Euclid's theorem), Section 3.2 (The Sieve of Eratosthenes) and Section 3.3 (The Goldbach Conjecture); Rosen, *Elementary Number Theory and Its Applications*, Section 1.5 (Prime Numbers) and Section 2.4 (Factorization Methods and the Fermat Numbers).
