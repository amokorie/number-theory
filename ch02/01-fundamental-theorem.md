# 2.1 The Fundamental Theorem of Arithmetic

Every whole number larger than 1 is either a prime or can be built by multiplying primes together. Chemists build every substance from the elements; number theorists build every integer from the primes. This lecture states that claim precisely, proves the half of it that says a factorization *exists*, proves the key property of primes that makes the other half work (Euclid's Lemma for primes), and then uses the idea on a real dataset: the populations of all 3,144 U.S. counties.

**Contents**

- 2.1.1 Primes and composites
- 2.1.2 Every integer has a prime factor
- 2.1.3 Every integer is a product of primes
- 2.1.4 The Fundamental Theorem of Arithmetic
- 2.1.5 Do it by hand
- 2.1.6 Counterexamples and flawed proofs
- 2.1.7 Now do it in Python
- 2.1.8 Data science connection
- 2.1.9 Exercises
- 2.1.10 Summary

```{admonition} Objectives for this lecture
**You will understand:**

- that a prime is defined by what divides it (only 1 and itself), and that this is a statement about *all* possible divisors, not about the ones you happen to try;
- that the existence of a prime factorization is proved by looking at the smallest counterexample, which is the Well-Ordering Principle again;
- that primes have a stronger property than their definition suggests: if a prime divides a product, it divides one of the factors;
- that the Fundamental Theorem of Arithmetic has two parts, existence and uniqueness, and that each needs its own argument;
- that trial division only needs to test divisors up to $\sqrt{n}$, and why that makes factoring practical for moderately large numbers but slow for very large ones.

**You will be able to:**

- state the definitions of prime and composite number and the statement of the Fundamental Theorem of Arithmetic;
- write a complete proof that every integer greater than 1 has a prime divisor and is a product of primes;
- prove Euclid's Lemma for primes from Euclid's Lemma (Theorem 1.4.3) and extend it to products of several factors;
- factor integers of moderate size by hand, using the $\sqrt{n}$ bound to know when to stop;
- decide whether an argument about primes is valid, and give counterexamples to false claims about primes;
- implement trial division and a smallest-prime-factor sieve in Python, and use them to summarize the factor structure of a real column of integers (U.S. county populations).
```

## 2.1.1 Primes and composites

```{admonition} Definition 2.1.1 (Prime and composite)
An integer $p > 1$ is **prime** if its only positive divisors are 1 and $p$. An integer $n > 1$ that is not prime is **composite**; that is, $n = ab$ for some integers with $1 < a < n$ and $1 < b < n$.
```

The number 1 is neither prime nor composite. This is a convention, but it is chosen on purpose: if 1 were prime, then $6 = 2\cdot 3 = 1\cdot 2\cdot 3 = 1\cdot 1 \cdot 2 \cdot 3$ would have infinitely many different factorizations, and the uniqueness part of the Fundamental Theorem would be false as stated.

The first primes are $2, 3, 5, 7, 11, 13, 17, 19, 23, 29, \dots$ The number 2 is the only even prime, because every larger even number is divisible by 2.

**Example 2.1.1.** Is 91 prime? It is odd, its digit sum is 10 (so 3 does not divide it), and it does not end in 0 or 5. Try 7: $91 = 7\cdot 13$. So 91 is composite. Notice that 91 *looks* prime, and that is the reason it is a favorite trap.

## 2.1.2 Every integer has a prime factor

```{admonition} Lemma 2.1.2
Every integer $n > 1$ has a prime divisor.
```

*Proof.* Suppose not. Then the set $S$ of integers greater than 1 with no prime divisor is nonempty. By the Well-Ordering Principle, $S$ has a smallest member $m$. Now $m$ is not prime (a prime divides itself, so it would have a prime divisor). So $m$ is composite: $m = ab$ with $1 < a < m$. Since $a < m$, $a$ is not in $S$, so $a$ has a prime divisor $p$. Then $p \mid a$ and $a \mid m$, so $p \mid m$ by transitivity (Theorem 1.1.2). That contradicts $m \in S$. $\blacksquare$

```{admonition} Theorem 2.1.3 (Where to stop looking)
If $n > 1$ is composite, then $n$ has a prime divisor $p$ with $p \le \sqrt{n}$.
```

*Proof.* Write $n = ab$ with $1 < a \le b < n$. Then $a^2 \le ab = n$, so $a \le \sqrt{n}$. By Lemma 2.1.2, $a$ has a prime divisor $p$, and $p \le a \le \sqrt{n}$. Also $p \mid a \mid n$. $\blacksquare$

This is the reason for the stopping rule in trial division: **to test whether $n$ is prime, divide by the primes up to $\sqrt{n}$.** If none divides $n$, then $n$ is prime.

## 2.1.3 Every integer is a product of primes

```{admonition} Theorem 2.1.4 (Existence of prime factorizations)
Every integer $n > 1$ can be written as a product of primes $n = p_1 p_2 \cdots p_k$ (a prime counts as a product with one factor).
```

*Two-column proof.* Prove every integer $n > 1$ is a product of primes.

| Step | Statement | Reason |
|---|---|---|
| 1 | Suppose some integer $>1$ is not a product of primes | Assumption for contradiction |
| 2 | Let $m$ be the smallest such integer | Well-Ordering Principle |
| 3 | $m$ is not prime | A prime is a product of one prime |
| 4 | $m = ab$ with $1 < a, b < m$ | Step 3, definition of composite |
| 5 | $a$ and $b$ are each products of primes | Minimality of $m$ (Step 2) |
| 6 | $m = ab$ is a product of primes | Multiply the products in Step 5 |
| 7 | Steps 2 and 6 contradict each other, so no such $m$ exists $\blacksquare$ | Contradiction |

The proof tells us nothing about *how* to find the primes; it only says that the process of splitting a composite number into smaller factors must end. Trial division, in Section 2.1.7, is the way to carry it out.

## 2.1.4 The Fundamental Theorem of Arithmetic

Existence is half of the story. Is the factorization *the only one*? Your first instinct is probably "obviously". But for other number systems it fails (Lecture 2.2 shows an example), so uniqueness is a real theorem that needs a real proof. It rests on one fact about primes.

```{admonition} Theorem 2.1.5 (Euclid's Lemma for primes)
Let $p$ be a prime. If $p \mid ab$, then $p \mid a$ or $p \mid b$. More generally, if $p \mid a_1 a_2 \cdots a_k$, then $p \mid a_i$ for at least one $i$.
```

*Two-column proof (two factors).* Assume $p$ is prime, $p \mid ab$ and $p \nmid a$. Prove $p \mid b$.

| Step | Statement | Reason |
|---|---|---|
| 1 | The positive divisors of $p$ are $1$ and $p$ | Definition of prime |
| 2 | $\gcd(p, a) \in \{1, p\}$ | Step 1 |
| 3 | $\gcd(p, a) \ne p$ | $p \nmid a$ |
| 4 | $\gcd(p, a) = 1$ | Steps 2 and 3 |
| 5 | $p \mid b$ | Steps 4, $p \mid ab$, Euclid's Lemma (Theorem 1.4.3) $\blacksquare$ |

For $p \mid a_1 \cdots a_k$, apply this repeatedly, using induction on $k$: if $p \mid (a_1 \cdots a_k)\,a_{k+1}$, then $p \mid a_{k+1}$ or $p \mid a_1 \cdots a_k$, and in the second case the induction hypothesis gives some $a_i$ with $p \mid a_i$.

Compare this with the false statement "$6 \mid 4\cdot 3$, so $6 \mid 4$ or $6 \mid 3$": the lemma needs $p$ *prime*. Primes are exactly the numbers for which the lemma holds.

```{admonition} Theorem 2.1.6 (Fundamental Theorem of Arithmetic)
Every integer $n > 1$ can be written as a product of primes, and this factorization is unique apart from the order of the factors. Equivalently, every $n > 1$ can be written in exactly one way as

$$n = p_1^{e_1} p_2^{e_2} \cdots p_r^{e_r}, \qquad p_1 < p_2 < \cdots < p_r \text{ primes},\ e_i \ge 1.$$

```

Existence is Theorem 2.1.4. The proof of uniqueness uses Theorem 2.1.5 and is the subject of Lecture 2.2. We will use the full theorem freely from now on.

## 2.1.5 Do it by hand

**Example 2.1.2 (factor by hand).** Factor 360. Divide out the smallest prime again and again:

$$360 = 2\cdot 180 = 2\cdot 2\cdot 90 = 2\cdot 2\cdot 2\cdot 45 = 2^3\cdot 3\cdot 15 = 2^3\cdot 3^2\cdot 5.$$

**Example 2.1.3 (use the $\sqrt{n}$ bound).** Factor 1001. Since $\sqrt{1001} < 32$, we only test the primes up to 31. It is odd; the digit sum is 2, so 3 fails; it does not end in 0 or 5. Try 7: $1001 = 7\cdot 143$. Now $\sqrt{143} < 12$, so test 11: $143 = 11\cdot 13$. Both 11 and 13 are primes, so $1001 = 7\cdot 11\cdot 13$.

**Example 2.1.4 (prove that a number is prime).** Show that 97 is prime. Since $\sqrt{97} < 10$, we only test 2, 3, 5, 7. It is odd, the digit sum is 16 (not divisible by 3), it does not end in 0 or 5, and $97 = 7\cdot 13 + 6$. None divides 97, so by Theorem 2.1.3 it is prime.

```{admonition} Common Mistakes
:class: warning
**Testing only a few small primes.** To show $n$ is prime you must test *every* prime up to $\sqrt{n}$. Skipping 7 is how 91 fools people.

**Testing past the end for no reason.** You never need to test beyond $\sqrt{n}$; a larger factor always pairs with a smaller one that you already tested.

**Calling 1 prime** or **calling 2 composite.** Neither is correct: 1 is neither prime nor composite, and 2 is prime.

**Using the lemma for composite numbers.** "$6 \mid 12 = 4\cdot 3$ so $6 \mid 4$ or $6 \mid 3$" is false. Euclid's Lemma for primes needs $p$ prime.
```

**Quick Check 1.** Factor 2024 into primes.

**Quick Check 2.** To decide whether 211 is prime, which primes must you test?

```{admonition} Answers to Quick Checks
:class: dropdown
**1.** $2024 = 2\cdot 1012 = 2^2 \cdot 506 = 2^3\cdot 253 = 2^3\cdot 11\cdot 23$.

**2.** $\sqrt{211} < 15$ (because $15^2 = 225$), so test 2, 3, 5, 7, 11, 13. None divides 211, so it is prime.
```

## 2.1.6 Counterexamples and flawed proofs

**Is it true?** "The number $n^2 + n + 41$ is prime for every nonnegative integer $n$." For $n = 0, 1, 2, \dots, 39$ it is prime (Euler noticed this). But for $n = 40$ we get $40^2 + 40 + 41 = 1681 = 41^2$, which is composite. One counterexample is enough. Forty successes are evidence; they are not a proof.

```{admonition} Where is the error?
A student writes: *"Every integer $n > 1$ has a prime factor $p \le \sqrt{n}$. Proof: by Theorem 2.1.3."*

**What is wrong?** Theorem 2.1.3 has the hypothesis that $n$ is **composite**. The claim is false for primes: $n = 13$ has $\sqrt{13} \approx 3.6$, and its only prime factor is 13 itself. The student dropped a hypothesis.
```

**Is it true?** "If $p$ and $q$ are different primes, then $pq + 1$ is prime." Try $2\cdot 7 + 1 = 15 = 3 \cdot 5$. One counterexample settles it.

## 2.1.7 Now do it in Python

**Trial division.** The function below is Theorem 2.1.3 turned into code: divide out each $d$ while $d^2 \le n$.

```python
import math
import numpy as np
import pandas as pd

def factorize_trial(n):
    """Prime factorization of n >= 2 as a sorted list, by trial division up to sqrt(n)."""
    factors, d = [], 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors

for n in [360, 1001, 2024, 7919, 65536, 600851475143]:
    f = factorize_trial(n)
    print(n, "=", " * ".join(map(str, f)), "| product check:", math.prod(f) == n)
```

The output reproduces $360 = 2^3 \cdot 3^2\cdot 5$, $1001 = 7\cdot 11\cdot 13$, and $2024 = 2^3\cdot 11 \cdot 23$. It shows that 7919 is prime, $65536 = 2^{16}$, and $600851475143 = 71\cdot 839\cdot 1471\cdot 6857$, found with about 1,500 trial divisions, not 600 billion.

**How much does the $\sqrt{n}$ bound save?** To certify that $n = 999{,}999{,}937$ is prime, trial division performs about 31,621 divisions; testing every number up to $n$ would need almost a billion:

```python
n = 999_999_937
cnt, d = 0, 2
while d * d <= n:
    cnt += 1
    if n % d == 0:
        break
    d += 1
print("trial divisions needed to certify 999999937 is prime:", cnt)
```

For a 300-digit number, $\sqrt{n}$ has 150 digits, far beyond any computer. This is why factoring large numbers is considered hard, and why Lecture 4.6 on cryptography can rely on it.

**A faster way for many numbers: the smallest-prime-factor sieve.** If we need to factor *every* number up to $N$, it is wasteful to run trial division on each. Instead we record, for each $k$, its smallest prime factor, by crossing out multiples of each prime:

```python
def spf_sieve(N):
    """spf[k] = smallest prime factor of k, for 2 <= k <= N."""
    spf = np.arange(N + 1)
    for p in range(2, int(N ** 0.5) + 1):
        if spf[p] == p:                         # p has not been crossed out: p is prime
            idx = np.arange(p * p, N + 1, p)
            mask = spf[idx] == idx              # multiples not yet marked
            spf[idx[mask]] = p
    return spf

N = 10_000
spf = spf_sieve(N)

def factorize_spf(n):
    out = []
    while n > 1:
        out.append(int(spf[n])); n //= int(spf[n])
    return out

agree = all(factorize_spf(n) == factorize_trial(n) for n in range(2, N + 1))
print("sieve and trial division agree for 2..10000:", agree)
print("primes up to 10000:", int(sum(spf[k] == k for k in range(2, N + 1))))
```

The two methods agree on every integer from 2 to 10,000, and there are 1,229 primes in that range. A check on 10,000 numbers is *evidence* that the code is right; Theorem 2.1.4 is the proof that factorizations exist.

## 2.1.8 Data science connection

The data for this section is **real**: the July 2024 population estimate for each of the 3,144 U.S. counties, from the U.S. Census Bureau (file `census_county_population_2024.xlsx`, sheet `counties`; the sheet `source` gives the file, the licence and the access date). A population count is an integer, so it has a prime factorization, and the factorization tells us exactly how a county's residents could be split into equal-size groups.

```python
cty = pd.read_excel("../data/census_county_population_2024.xlsx", sheet_name="counties",
                    dtype={"state_fips": str, "county_fips": str})
q = cty.rename(columns={"pop_estimate_2024": "quantity"})
print(len(q), "counties | smallest:", q["quantity"].min(), "| largest:", q["quantity"].max())
print(q[["county", "state", "quantity"]].head(3).to_string(index=False))
```

<!-- output: county_load -->
```text
3144 counties | smallest: 48 | largest: 9757179
        county   state  quantity
Autauga County Alabama     61464
Baldwin County Alabama    261608
Barbour County Alabama     24358
```

The largest population is close to $10^7$, so trial division needs divisors only up to $\sqrt{10^7} \approx 3{,}162$, and `factorize_trial` handles all 3,144 counties in a moment.

```python
q["factors"] = q["quantity"].apply(factorize_trial)
q["spf"] = q["factors"].str[0]
q["is_prime"] = q["factors"].str.len() == 1
q["omega"] = q["factors"].apply(lambda f: len(set(f)))   # distinct primes
q["Omega"] = q["factors"].str.len()                       # primes with repetition
print("populations that are prime:", int(q["is_prime"].sum()), "of", len(q))
print("smallest-prime-factor shares (%):",
      (100 * q["spf"].value_counts(normalize=True).head(5)).round(1).to_dict())
print("distinct primes per population:", q["omega"].value_counts().sort_index().to_dict())
smooth = q["factors"].apply(lambda f: set(f) <= {2, 3, 5})
print("populations whose only prime factors are 2, 3, 5:", int(smooth.sum()))
```

<!-- output: county_factors -->
```text
populations that are prime: 326 of 3144
smallest-prime-factor shares (%): {2: 50.8, 3: 16.3, 5: 6.9, 7: 4.0, 11: 1.7}
distinct primes per population: {1: 331, 2: 1040, 3: 1245, 4: 476, 5: 50, 6: 2}
populations whose only prime factors are 2, 3, 5: 16
```

A county whose population is prime cannot be divided into equal groups of any size other than 1 or everyone. About half of the populations are even, so the smallest prime factor 2 dominates, and most populations have two or three distinct prime factors.

![Figure 2.1](figures/fig_2_1_factors.png)

*Figure 2.1. Left: the number of distinct primes dividing each county's 2024 population. Right: the share of counties by smallest prime factor.*

**Reading the result.** Is 326 prime populations a lot? In Lecture 2.3 we will meet the Prime Number Theorem, which says that near a large number $x$ about one integer in $\ln x$ is prime. Adding $1/\ln n$ over all 3,144 populations gives the number of primes we would expect if the populations behaved like random integers of the same sizes:

```python
expected = (1 / np.log(q["quantity"])).sum()
print("expected number of primes if populations behaved like random integers:", round(float(expected), 1))
print(q.loc[q["is_prime"], ["county", "state", "quantity"]].head(5).to_string(index=False))
```

<!-- output: prime_expected -->
```text
expected number of primes if populations behaved like random integers: 312.8
           county   state  quantity
   Bullock County Alabama      9901
    Geneva County Alabama     27259
    Greene County Alabama      7127
    Mobile County Alabama    412339
Tallapoosa County Alabama     40699
```

The observed count is close to the prediction. As far as divisibility goes, population counts behave like random integers: nothing about how people settle prefers one prime over another. Lecture 2.2 shows a real dataset where that is *not* true.

**Looking ahead.** We have shown that factorizations exist but not that they are unique. Lecture 2.2 proves uniqueness and uses it to compute gcds, lcms, and the number of divisors from exponents.

## 2.1.9 Exercises

### Quick Check

1. List all primes less than 50.
2. Is 1 prime? Is 2 prime? Is 51 prime?
3. Factor 84 into primes.
4. Complete: to show $n$ is prime you need to test primes up to ____.

### Basic Practice

5. Factor 1001, 1155, and 2310 into primes.
6. Show that 211 and 221 are different kinds of numbers: one is prime and one is composite. Which is which, and how do you know?
7. Write $12!$ as a product of primes, finding the exponent of each prime.
8. How many primes must you test to prove that 1,009 is prime?

### Intermediate Practice

9. Prove that if $n > 1$ is not divisible by any prime $p \le \sqrt{n}$, then $n$ is prime.
10. Prove Theorem 2.1.5 for three factors without using induction: if $p \mid abc$, then $p \mid a$ or $p \mid b$ or $p \mid c$.
11. Prove that if $p$ is prime and $p \mid a^k$ for some $k \ge 1$, then $p \mid a$.
12. Prove that if $p$ is prime and $p \mid q$ for another prime $q$, then $p = q$.

### Conceptual Understanding

13. **Valid or invalid?** "Since $6 \mid 4 \cdot 15 = 60$, Euclid's Lemma says $6 \mid 4$ or $6 \mid 15$." Is this valid? Explain.
14. **Counterexample or proof?** Decide: "If $n$ is composite, then $n$ has a prime factor strictly less than $\sqrt{n}$." Prove or find a counterexample.
15. **Is it true?** Euler's polynomial $n^2 + n + 41$ is prime for $n = 0, \dots, 39$. Use Python to find the first $n$ where it fails, and explain why this does not prove it is always prime.
16. **Is it true?** "Every integer greater than 1 is the sum of two primes." Test it for all $n$ up to 100. If it fails, give the smallest counterexample. If it holds, say what you can and cannot conclude.

### Python Practice

17. Write `is_prime(n)` using trial division up to $\sqrt{n}$. Test it against `spf_sieve` for all $n \le 10^4$.
18. Using `census_county_population_2024.xlsx`, compute the number of county populations divisible by 7, and compare with $3144/7$.
19. Using `census_county_population_2024.xlsx`, list the five counties whose populations have the most distinct prime factors, with their factorizations.

### Visualization Practice

20. Plot a bar chart of $\omega(n)$ (the number of distinct prime factors) for $n = 2, \dots, 100$. What is the largest value, and which numbers reach it?

### Challenge

21. Prove that every prime $p > 3$ has the form $6k + 1$ or $6k + 5$ for some integer $k$. (Hint: Division Algorithm by 6, and rule out the other four remainders.)
22. Prove that for every integer $n \ge 2$ there are $n - 1$ consecutive composite integers. (Hint: look at $n! + 2, n!+3, \dots, n! + n$.)

### Hints and Solutions

```{admonition} Solutions to Quick Check
:class: dropdown
1. 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47.
2. 1 is neither prime nor composite; 2 is prime; 51 = 3·17 is composite.
3. $84 = 2^2\cdot 3\cdot 7$.
4. $\sqrt{n}$.
```

```{admonition} Solutions to Basic Practice
:class: dropdown
5. $1001 = 7\cdot 11\cdot 13$; $1155 = 3\cdot 5\cdot 7\cdot 11$; $2310 = 2\cdot 3\cdot 5\cdot 7\cdot 11$.
6. $\sqrt{211} < 15$: test 2, 3, 5, 7, 11, 13; none divides 211, so 211 is prime. $221 = 13\cdot 17$ is composite.
7. $12! = 2^{10}\cdot 3^5 \cdot 5^2\cdot 7\cdot 11$. (Count the factors of each prime: 2 appears in 2, 4, 6, 8, 10, 12 with exponents 1, 2, 1, 3, 1, 2 for a total of 10; 3 appears in 3, 6, 9, 12 with exponents 1, 1, 2, 1 for a total of 5; 5 in 5 and 10; 7 in 7; 11 in 11.)
8. $\sqrt{1009} < 32$ (since $32^2 = 1024$), so the primes up to 31: 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, which is 11 primes.
```

```{admonition} Solutions to Intermediate Practice
:class: dropdown
9. Suppose $n$ is not prime. Then $n$ is composite, and Theorem 2.1.3 gives a prime divisor $p \le \sqrt{n}$, contradicting the hypothesis. So $n$ is prime.
10. If $p \mid abc = (ab)c$, Theorem 2.1.5 (two factors) gives $p \mid ab$ or $p \mid c$. In the first case, apply it again to get $p \mid a$ or $p \mid b$.
11. By the general form of Theorem 2.1.5 with $a_1 = \dots = a_k = a$.
12. The only positive divisors of $q$ are 1 and $q$. Since $p > 1$ and $p \mid q$, $p = q$.
```

```{admonition} Solutions to Conceptual Understanding
:class: dropdown
13. Invalid. Euclid's Lemma for primes needs the divisor to be prime, and 6 is not. Indeed $6 \nmid 4$ and $6 \nmid 15$, yet $6 \mid 60$.
14. False. $n = 9$ is composite, but its only prime factor is 3, which equals $\sqrt{9}$, not less. (Theorem 2.1.3 says $\le$, and that is correct.)
15. The first failure is $n = 40$ ($40^2 + 40 + 41 = 41^2$). Forty successes are evidence; one failure is a disproof.
16. The smallest counterexample is $n = 2$ (the only way to write 2 as a sum of two positive integers is $1 + 1$, and 1 is not prime); $n = 3 = 1 + 2$ also fails. The statement fails at the start; the Goldbach conjecture is the version for even $n \ge 4$ (Lecture 2.3).
```

```{admonition} Hints for Python, Visualization, and Challenge problems
:class: dropdown
**17.** Return `False` for $n < 2$; loop $d$ from 2 while $d \cdot d \le n$.

**18.** Use `(q['quantity'] % 7 == 0).sum()` and compare with $3144/7 \approx 449$. Our run gives:

<!-- output: ex18 -->
```text
divisible by 7: 476 | len/7 = 449.1
```

The difference of 27 is within the range expected from chance for 3,144 counts (the standard deviation is about $\sqrt{3144 \cdot \tfrac17 \cdot \tfrac67} \approx 20$).

**19.** Sort by `omega` descending (ties by size) and show `factorize_trial`. Our run gives:

<!-- output: ex19 -->
```text
York County, Pennsylvania: 471240 = 2 * 2 * 2 * 3 * 3 * 5 * 7 * 11 * 17
San Francisco County, California: 827526 = 2 * 3 * 7 * 17 * 19 * 61
Wayne County, Nebraska: 9870 = 2 * 3 * 5 * 7 * 47
Candler County, Georgia: 11130 = 2 * 3 * 5 * 7 * 53
Bamberg County, South Carolina: 12870 = 2 * 3 * 3 * 5 * 11 * 13
```

**20.** Use `plt.bar(range(2,101), [len(set(factorize_trial(n))) for n in range(2,101)])`. The largest value is 3 (for example 30, 42, 60, 66, 70, 78, 84, 90).

**21.** Write $p = 6k + r$ with $r \in \{0, 1, 2, 3, 4, 5\}$. If $r = 0, 2, 4$ then $2 \mid p$; if $r = 3$ then $3 \mid p$. Since $p > 3$ is prime, none of these can happen, so $r = 1$ or $5$.

**22.** For $2 \le k \le n$, $k \mid n!$ and $k \mid k$, so $k \mid n! + k$. Since $n! + k > k$, each of the $n - 1$ numbers $n!+2, \dots, n!+n$ is composite.
```

## 2.1.10 Summary

A **prime** is an integer $p > 1$ whose only positive divisors are 1 and $p$. Every integer greater than 1 has a prime divisor (Lemma 2.1.2), a composite $n$ has one no larger than $\sqrt{n}$ (Theorem 2.1.3), and every integer greater than 1 is a product of primes (Theorem 2.1.4), all proved by looking at a smallest counterexample. Primes satisfy Euclid's Lemma: $p \mid ab$ implies $p \mid a$ or $p \mid b$, and this is the property that will give *uniqueness* of the factorization in the next lecture. In Python, trial division factors a single number in at most $\sqrt{n}$ steps, and a smallest-prime-factor sieve factors every number up to $N$ quickly. On the real populations of 3,144 U.S. counties, 326 were prime (close to the 313 that random integers of the same sizes would give) and about half had smallest prime factor 2.

```{admonition} Say it out loud
:class: note
In 60 seconds, explain to a classmate *why you only need to test divisors up to $\sqrt{n}$* when deciding whether $n$ is prime. Use $n = 97$ or $n = 91$ as your example, and mention what "composite" means in your explanation.
```

*Parallel reading:* Burton, *Elementary Number Theory*, Section 3.1 (The Fundamental Theorem of Arithmetic); Rosen, *Elementary Number Theory and Its Applications*, Section 1.5 (Prime Numbers) and Section 2.3 (The Fundamental Theorem of Arithmetic).
