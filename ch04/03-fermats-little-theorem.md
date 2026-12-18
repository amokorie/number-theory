# 4.3 Fermat's Little Theorem

Take any integer not divisible by 7, raise it to the sixth power, and divide by 7. The remainder is always 1: $2^6 = 64 = 9\cdot 7 + 1$, $3^6 = 729 = 104\cdot 7 + 1$, $10^6 = 142857\cdot 7 + 1$. This is **Fermat's Little Theorem**, and it is far more than a curiosity. It lets us compute huge powers modulo a prime by hand, gives a formula for inverses, says something about which numbers can divide Mersenne and Fermat numbers (finishing the story begun in Lecture 3.4), and supplies a quick test that detects most composite numbers. It also has a famous failure, the Carmichael numbers, which shows exactly why "passes the test" is evidence and not proof.

**Contents**

- 4.3.1 The theorem
- 4.3.2 Consequences: inverses and reducing exponents
- 4.3.3 The order of an element and factors of $2^p - 1$
- 4.3.4 Wilson's theorem
- 4.3.5 Do it by hand
- 4.3.6 Counterexamples and flawed proofs
- 4.3.7 Now do it in Python
- 4.3.8 Data science connection
- 4.3.9 Exercises
- 4.3.10 Summary

```{admonition} Objectives for this lecture
**You will understand:**

- that for a prime $p$ and an integer $a$ not divisible by $p$, $a^{p-1} \equiv 1 \pmod p$, and that the proof works because multiplying all the nonzero residues by $a$ only rearranges them;
- that the converse is false: some composite numbers (Carmichael numbers) satisfy $a^{n-1} \equiv 1 \pmod n$ for every $a$ coprime to $n$;
- that the *order* of $a$ modulo $n$ divides every exponent $e$ with $a^e \equiv 1$;
- that every prime factor $q$ of $2^p - 1$ ($p$ an odd prime) satisfies $q \equiv 1 \pmod{2p}$;
- that Wilson's theorem characterizes primes exactly, but is far too slow to use as a test.

**You will be able to:**

- reduce $a^e \bmod p$ by reducing the exponent modulo $p - 1$;
- find an inverse modulo a prime as $a^{p-2}$;
- write a two-column proof of Fermat's Little Theorem and of Wilson's theorem;
- use the form $2kp + 1$ to factor small Mersenne numbers;
- implement fast modular exponentiation and a Fermat primality test in Python, and explain what a pass and a fail each tell you.
```

## 4.3.1 The theorem

```{admonition} Lemma 4.3.1 (Multiplying by a unit permutes the residues)
Let $p$ be prime and $p \nmid a$. Then the numbers $a, 2a, 3a, \dots, (p-1)a$ are congruent modulo $p$ to $1, 2, \dots, p - 1$ in some order.
```

*Proof.* None of $ja$ ($1 \le j \le p - 1$) is divisible by $p$: $p$ does not divide $a$ or $j$, and a prime that divides a product divides one of the factors. So each $ja$ is congruent to a value in $\{1, \dots, p - 1\}$. They are all different modulo $p$: if $ja \equiv ka$ then, since $\gcd(a, p) = 1$, we can cancel $a$ to get $j \equiv k$, and $1 \le j, k \le p - 1$ forces $j = k$. A list of $p - 1$ distinct values in a set of $p - 1$ values must use each value once. $\blacksquare$

```{admonition} Theorem 4.3.2 (Fermat's Little Theorem)
If $p$ is prime and $p \nmid a$, then $a^{p-1} \equiv 1 \pmod p$. Consequently $a^p \equiv a \pmod p$ for every integer $a$.
```

*Two-column proof.*

| Step | Statement | Reason |
|---|---|---|
| 1 | $p$ is prime and $p \nmid a$ | Hypothesis |
| 2 | $a, 2a, \dots, (p-1)a$ are congruent to $1, 2, \dots, p-1$ in some order | Lemma 4.3.1 |
| 3 | $a\cdot 2a\cdots(p-1)a \equiv 1\cdot 2\cdots(p-1) \pmod p$ | Step 2; multiply congruences (Theorem 4.1.3) |
| 4 | $a^{p-1}(p-1)! \equiv (p-1)! \pmod p$ | Collect the $p - 1$ factors of $a$ on the left |
| 5 | $p \nmid (p-1)!$ | Each factor $1, \dots, p - 1$ is not divisible by the prime $p$ |
| 6 | $\gcd((p-1)!, p) = 1$ | Step 5, $p$ prime |
| 7 | $a^{p-1} \equiv 1 \pmod p$ | Cancel $(p-1)!$ in Step 4 (allowed, Step 6) |
| 8 | If $p \mid a$ then $a^p \equiv 0 \equiv a \pmod p$ | Both sides are multiples of $p$ |
| 9 | If $p \nmid a$ then multiply Step 7 by $a$: $a^p \equiv a$ | Step 7 |
| 10 | So $a^p \equiv a \pmod p$ for all $a$ | Steps 8 and 9 |

## 4.3.2 Consequences: inverses and reducing exponents

**Inverses.** If $p \nmid a$ then $a\cdot a^{p-2} = a^{p-1} \equiv 1$, so $a^{-1} \equiv a^{p-2} \pmod p$.

**Reducing exponents.** If $p \nmid a$ and $e = (p - 1)q + r$ with $0 \le r < p - 1$, then

$$a^e = \big(a^{p-1}\big)^q a^r \equiv a^r \pmod p.$$

So *the exponent can be reduced modulo $p - 1$* (while the base is reduced modulo $p$).

**Example 4.3.1.** Compute $3^{200} \bmod 7$. Since $200 = 6\cdot 33 + 2$, $3^{200} \equiv 3^2 = 9 \equiv 2 \pmod 7$.

**Example 4.3.2.** Find the inverse of 5 modulo 13: $5^{11} \bmod 13$. Powers: $5^2 = 25 \equiv 12 \equiv -1$, so $5^4 \equiv 1$, $5^{8} \equiv 1$, $5^{11} = 5^8\cdot 5^2\cdot 5 \equiv 1\cdot(-1)\cdot 5 = -5 \equiv 8$. Check: $5\cdot 8 = 40 = 3\cdot 13 + 1$. ✓

**Fast exponentiation.** To compute $a^e \bmod n$ you never form $a^e$. Write $e$ in binary and square repeatedly, reducing mod $n$ after each step; the number of multiplications is about $2\log_2 e$ at most, instead of $e - 1$. Python's `pow(a, e, n)` does exactly this.

## 4.3.3 The order of an element and factors of $2^p - 1$

```{admonition} Definition 4.3.3 (Order)
If $\gcd(a, n) = 1$, the **order** of $a$ modulo $n$ is the smallest positive integer $k$ with $a^k \equiv 1 \pmod n$. We write $\operatorname{ord}_n(a) = k$. (It exists: by Lecture 4.4 for $n$ in general; for a prime $n = p$ it divides $p - 1$ by Fermat's theorem.)
```

```{admonition} Lemma 4.3.4 (The order divides every exponent that gives 1)
If $\operatorname{ord}_n(a) = k$ and $a^e \equiv 1 \pmod n$, then $k \mid e$.
```

*Two-column proof.*

| Step | Statement | Reason |
|---|---|---|
| 1 | Divide $e$ by $k$: $e = kq + r$ with $0 \le r < k$ | Division algorithm |
| 2 | $a^e = (a^k)^q a^r$ | Laws of exponents |
| 3 | $a^k \equiv 1$ and $a^e \equiv 1$ | Hypothesis and definition of order |
| 4 | So $1 \equiv 1^q a^r = a^r \pmod n$ | Steps 2 and 3 |
| 5 | $0 \le r < k$ and $a^r \equiv 1$ | Steps 1 and 4 |
| 6 | $r = 0$, otherwise $r$ would be a positive exponent smaller than $k$ with $a^r \equiv 1$, contradicting minimality of $k$ | Definition of order |
| 7 | $e = kq$, so $k \mid e$ | Steps 1 and 6 |

```{admonition} Theorem 4.3.5 (Prime factors of Mersenne numbers)
Let $p$ be an odd prime and let $q$ be a prime dividing $2^p - 1$. Then $q \equiv 1 \pmod{2p}$, that is, $q = 2kp + 1$ for some $k \ge 1$.
```

*Proof.* Since $q \mid 2^p - 1$ we have $2^p \equiv 1 \pmod q$, and $q$ is odd (as $2^p - 1$ is odd), so $\gcd(2, q) = 1$. Let $k = \operatorname{ord}_q(2)$. By Lemma 4.3.4, $k \mid p$, so $k = 1$ or $k = p$. If $k = 1$ then $2 \equiv 1 \pmod q$, impossible. So $k = p$. By Fermat's theorem $2^{q-1} \equiv 1 \pmod q$, so $p \mid q - 1$ (Lemma 4.3.4 again). Since $q - 1$ is even and $p$ is odd, $2p \mid q - 1$. $\blacksquare$

This is the promise made in Lecture 3.4. For $p = 11$: any prime factor of $2^{11} - 1 = 2047$ has the form $22k + 1$, and indeed $23 = 22 + 1$ and $89 = 4\cdot 22 + 1$. It also saves enormous work in a search for factors: only $q \equiv 1 \pmod{2p}$ need be tried.

```{admonition} Theorem 4.3.6 (Prime factors of Fermat numbers)
If $q$ is a prime dividing $F_k = 2^{2^k} + 1$, then $q \equiv 1 \pmod{2^{k+1}}$.
```

*Proof.* $2^{2^k} \equiv -1 \pmod q$, so $2^{2^{k+1}} \equiv 1$ and $q$ is odd. Let $d = \operatorname{ord}_q(2)$. By Lemma 4.3.4, $d \mid 2^{k+1}$, so $d$ is a power of 2. If $d \le 2^k$, then $d \mid 2^k$ and $2^{2^k} \equiv 1$, which together with $2^{2^k} \equiv -1$ gives $1 \equiv -1$, so $q = 2$, impossible. So $d = 2^{k+1}$. By Fermat, $2^{k+1} \mid q - 1$. $\blacksquare$

For $F_5$ this says every prime factor is $\equiv 1 \pmod{64}$; and $641 = 64\cdot 10 + 1$, $6700417 = 64\cdot 104694 + 1$. (A refinement for $k \ge 2$ gives $2^{k+2}$, see Exercise 22.)

## 4.3.4 Wilson's theorem

```{admonition} Theorem 4.3.7 (Wilson's theorem)
An integer $n > 1$ is prime if and only if $(n - 1)! \equiv -1 \pmod n$.
```

*Proof that primes satisfy it, two-column.* Let $p$ be an odd prime ($p = 2$: $1! = 1 \equiv -1 \pmod 2$).

| Step | Statement | Reason |
|---|---|---|
| 1 | Each $a \in \{1, \dots, p-1\}$ has an inverse $a'$ in $\{1, \dots, p - 1\}$ with $aa' \equiv 1$ | Theorem 4.1.4 ($\gcd(a, p) = 1$) |
| 2 | $a' = a$ iff $a^2 \equiv 1 \pmod p$ | Definition of $a'$ |
| 3 | $a^2 \equiv 1$ iff $p \mid (a - 1)(a + 1)$ | Factor $a^2 - 1$ |
| 4 | So $p \mid a - 1$ or $p \mid a + 1$, hence $a \equiv \pm 1$, i.e., $a = 1$ or $a = p - 1$ | $p$ prime (Euclid's Lemma) |
| 5 | The numbers $2, 3, \dots, p - 2$ split into pairs $\{a, a'\}$ with $a \ne a'$ and $aa' \equiv 1$ | Steps 1, 2, 4; inverse of $a'$ is $a$ |
| 6 | $2\cdot 3\cdots(p-2) \equiv 1 \pmod p$ | Each pair multiplies to 1 (Step 5) |
| 7 | $(p-1)! = 1\cdot\big(2\cdots(p-2)\big)\cdot(p-1) \equiv 1\cdot 1\cdot(p-1) \equiv -1 \pmod p$ | Step 6 and $p - 1 \equiv -1$ |

*Proof of the converse.* Suppose $n > 1$ is composite, with a divisor $d$ satisfying $1 < d < n$. Then $d \mid (n-1)!$ (it is one of the factors $1, \dots, n-1$). If $(n-1)! \equiv -1 \pmod n$, then $d \mid n$ and $d \mid (n-1)! + 1$ would give $d \mid 1$. Contradiction. $\blacksquare$

Wilson's theorem is an exact primality criterion, but computing $(n-1)!$ takes about $n$ multiplications, far worse than trial division. It is a theorem to *understand*, not to use.

```{admonition} Common Mistakes
:class: warning
**Applying Fermat when $p \mid a$.** If $p \mid a$ then $a^{p-1} \equiv 0$, not 1. The correct general statement is $a^p \equiv a \pmod p$.

**Reducing the exponent modulo $p$ instead of $p - 1$.** $3^{200} \bmod 7$ uses $200 \bmod 6 = 2$, not $200 \bmod 7$.

**Believing the converse.** "$2^{n-1} \equiv 1 \pmod n$ implies $n$ is prime" is false ($n = 341 = 11\cdot 31$). A failing test proves compositeness; a passing test proves nothing.

**Using Fermat when the modulus is not prime.** For composite $n$ the exponent is $\varphi(n)$ (Lecture 4.4), not $n - 1$.
```

**Quick Check 1.** What is $2^{100} \bmod 11$?

**Quick Check 2.** Find $3^{-1} \bmod 11$ using Fermat's theorem.

```{admonition} Answers to Quick Checks
:class: dropdown
**1.** $2^{10} \equiv 1 \pmod{11}$, so $2^{100} = (2^{10})^{10} \equiv 1$.

**2.** $3^9 \bmod 11$: $3^2 = 9$, $3^3 = 27 \equiv 5$, $3^6 \equiv 25 \equiv 3$, $3^9 = 3^6\cdot 3^3 \equiv 3\cdot 5 = 15 \equiv 4$. Check $3\cdot 4 = 12 \equiv 1$. ✓
```

## 4.3.5 Do it by hand

**Example 4.3.3.** Find the last digit of $7^{2026}$, i.e., $7^{2026} \bmod 10$. Use CRT: modulo 2, $7^{2026} \equiv 1$. Modulo 5, $7 \equiv 2$ and by Fermat $2^4 \equiv 1$, so $2^{2026} = 2^{4\cdot 506 + 2} \equiv 2^2 = 4$. The number is odd and $\equiv 4 \pmod 5$, so it is $\equiv 9 \pmod{10}$. The last digit is 9.

**Example 4.3.4.** Show that $13 \mid 2^{70} + 3^{70}$. Modulo 13, Fermat gives $2^{12} \equiv 3^{12} \equiv 1$. $70 = 12\cdot 5 + 10$, so $2^{70} \equiv 2^{10} = 1024 = 78\cdot 13 + 10 \equiv 10$ and $3^{70} \equiv 3^{10} = 59049 = 4542\cdot 13 + 3 \equiv 3$. Sum: $10 + 3 = 13 \equiv 0$. ✓

**Example 4.3.5 (Factoring a Mersenne number).** Factor $2^{11} - 1 = 2047$. Candidates $q = 22k + 1$: $23$, $45$, $67$, $89$, … The first one, $q = 23$, divides: $2047 = 23\cdot 89$. And $89 = 22\cdot 4 + 1$ also has the required form.

## 4.3.6 Counterexamples and flawed proofs

```{admonition} Where is the error?
A student writes: *"$2^{340} \equiv 1 \pmod{341}$ by Fermat's Little Theorem since $341 - 1 = 340$, so 341 is prime."*

**What is wrong?** Fermat's theorem requires a prime modulus, and 341 is exactly what we are trying to decide. The congruence $2^{340} \equiv 1 \pmod{341}$ is *true*, but $341 = 11\cdot 31$, so 341 is composite. It is a *Fermat pseudoprime to base 2*. A different base exposes it: $3^{340} \equiv 56 \pmod{341}$.
```

**Is it true?** "If $a^{n-1} \equiv 1 \pmod n$ for every $a$ coprime to $n$, then $n$ is prime." False: $n = 561 = 3\cdot 11\cdot 17$ is composite but satisfies it for every $a$ coprime to 561. Such numbers are called **Carmichael numbers**; the next ones are 1105, 1729, 2465, 2821, 6601, 8911.

**Is it true?** "If $p$ is prime then $2^p \equiv 2 \pmod p$ and $p \mid 2^p - 2$." True (Fermat), but "if $p \mid 2^p - 2$ then $p$ is prime" is false for $p = 341$.

## 4.3.7 Now do it in Python

```python
import math
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def is_prime(n):
    if n < 2: return False
    i = 2
    while i * i <= n:
        if n % i == 0: return False
        i += 1
    return True

print("3^200 mod 7 =", pow(3, 200, 7), "| 5^-1 mod 13 =", pow(5, 11, 13), "| last digit of 7^2026 =", pow(7, 2026, 10))
print("2^70 + 3^70 mod 13 =", (pow(2, 70, 13) + pow(3, 70, 13)) % 13)

# Fermat's Little Theorem for all primes p < 200 and all a coprime to p
ok = all(pow(a, p - 1, p) == 1 for p in range(2, 200) if is_prime(p) for a in range(1, p))
print("a^(p-1) = 1 (mod p) for all primes p < 200 and 1 <= a < p:", ok)

# The converse fails: base-2 pseudoprimes and Carmichael numbers below 10000
pseudo = [n for n in range(3, 10000, 2) if not is_prime(n) and pow(2, n - 1, n) == 1]
carm = [n for n in range(3, 10000, 2)
        if not is_prime(n) and all(pow(a, n - 1, n) == 1 for a in range(2, n) if math.gcd(a, n) == 1)]
print("odd composites below 10000 passing the base-2 test:", len(pseudo), "| first ten:", pseudo[:10])
print("Carmichael numbers below 10000:", carm)
print("3^340 mod 341 =", pow(3, 340, 341), "| 341 =", 11, "*", 31)

# Wilson's theorem for n < 200
wilson = [n for n in range(2, 200) if math.factorial(n - 1) % n == n - 1]
print("n < 200 with (n-1)! = -1 (mod n) are exactly the primes:", wilson == [n for n in range(2, 200) if is_prime(n)])
```

Fermat's theorem holds for every prime below 200 and every base. Below 10,000 there are 22 odd composite numbers that pass the base-2 test (the first ten are 341, 561, 645, 1105, 1387, 1729, 1905, 2047, 2465, 2701); of those, 7 are Carmichael numbers and pass the test for *every* base coprime to them: 561, 1105, 1729, 2465, 2821, 6601, and 8911. Wilson's criterion picks out exactly the primes below 200, although it is slow.

**Factors of Mersenne and Fermat numbers.**

```python
def factor(n):
    f, d = [], 2
    while d * d <= n:
        while n % d == 0:
            f.append(d); n //= d
        d += 1
    if n > 1: f.append(n)
    return f

for p in [11, 23, 29, 37]:
    fs = factor(2**p - 1)
    print(f"2^{p} - 1 = {' * '.join(map(str, fs))};  q mod 2p:", [q % (2 * p) for q in fs])
for k in [2, 3, 4]:
    print(f"F_{k} =", 2**(2**k) + 1, "prime:", is_prime(2**(2**k) + 1))
f5 = [641, 6700417]
print("F_5 =", 2**32 + 1, "| 641 * 6700417 =", 641 * 6700417, "| factors mod 64:", [q % 64 for q in f5], "| mod 128:", [q % 128 for q in f5])
```

Each prime factor $q$ of these Mersenne numbers is $\equiv 1 \pmod{2p}$, as Theorem 4.3.5 says ($2^{11} - 1 = 23\cdot 89$, $2^{23} - 1 = 47\cdot 178481$, $2^{29} - 1 = 233\cdot 1103\cdot 2089$, $2^{37} - 1 = 223\cdot 616318177$), and the two factors of $F_5$ are $\equiv 1 \pmod{64}$ and in fact also $\equiv 1 \pmod{128}$ (the refinement of Exercise 22).

## 4.3.8 Data science connection

**Fast modular exponentiation.** Cryptography, hashing, and randomized algorithms all need $a^e \bmod n$ for exponents with hundreds of digits. Computing $a^e$ and then reducing is impossible (the number has about $e\log_{10} a$ digits). Repeated squaring needs only about $2\log_2 e$ multiplications of numbers smaller than $n$.

```python
def modpow_count(a, e, n):
    """Square-and-multiply. Returns (a^e mod n, number of modular multiplications)."""
    result, base, mults = 1, a % n, 0
    while e:
        if e & 1:
            result = result * base % n; mults += 1
        base = base * base % n; mults += 1
        e >>= 1
    return result, mults

n = 1_000_003
tests = [(2, 10), (3, 1000), (5, 10**6), (7, 10**9), (11, 10**12)]
for a, e in tests:
    r, m = modpow_count(a, e, n)
    print(f"a={a}, e={e}: result {r}, matches pow: {r == pow(a, e, n)}, multiplications {m} (naive: {e - 1})")
```

For $e = 10^{12}$ the square-and-multiply method uses only 53 modular multiplications, where the naive method needs $10^{12} - 1$.

**The Fermat test on real numbers.** A *Fermat test with base $a$* declares $n$ "probably prime" if $a^{n-1} \equiv 1 \pmod n$ and "composite" otherwise. We screen two **real** sets of numbers.

The first is a set of ordinary integers: the odd Unix timestamps of the 2025 earthquakes from Module 1 (file `ch01/data/usgs_earthquakes_2025.xlsx`), about $1.75 \times 10^9$ each. Trial division tells us which are really prime.

```python
eq = pd.read_excel("../../ch01/data/usgs_earthquakes_2025.xlsx", sheet_name="events")
cand = pd.DataFrame({"n": sorted(set(int(t) for t in eq.unix_seconds if t % 2 == 1))})
cand["prime"] = cand.n.apply(is_prime)
cand["pass2"] = [pow(2, n - 1, n) == 1 for n in cand.n]
print("odd timestamps:", len(cand), "| primes (trial division):", int(cand.prime.sum()), "| composites:", int((~cand.prime).sum()))
print("primes failing base 2:", int((cand.prime & ~cand.pass2).sum()),
      "| composites passing base 2:", int((~cand.prime & cand.pass2).sum()))
```

<!-- output: ts_fermat -->
```text
odd timestamps: 14715 | primes (trial division): 1342 | composites: 13373
primes failing base 2: 0 | composites passing base 2: 0
```

The test is perfect on these numbers: every prime passes (Fermat's theorem guarantees that), and every one of the composites fails. Composites that fool the test exist, but they are rare, and none happens to be among these timestamps.

The second set is exactly the hard cases. The On-Line Encyclopedia of Integer Sequences (OEIS) keeps a table of every **Fermat pseudoprime to base 2**, a composite $n$ with $2^{n-1} \equiv 1 \pmod n$ (sequence [A001567](https://oeis.org/A001567)). The file `oeis_A001567_pseudoprimes_base2.xlsx` has the terms below $10^7$; the sheet `source` gives the licence (CC BY-SA 4.0) and access date.

```python
psp = pd.read_excel("../data/oeis_A001567_pseudoprimes_base2.xlsx", sheet_name="pseudoprimes")
def carmichael_like(n, top=60):
    return all(pow(a, n - 1, n) == 1 for a in range(2, top) if math.gcd(a, n) == 1)
psp["prime"] = psp.n.apply(is_prime)
psp["pass2"] = [pow(2, n - 1, n) == 1 for n in psp.n]
psp["pass3"] = [math.gcd(3, n) == 1 and pow(3, n - 1, n) == 1 for n in psp.n]
psp["all_bases"] = psp.n.apply(carmichael_like)
print("OEIS pseudoprimes below 10^7:", len(psp), "| any prime?", bool(psp.prime.any()),
      "| all pass base 2:", bool(psp.pass2.all()))
print("also pass base 3:", int(psp.pass3.sum()),
      "| pass every base 2..59 coprime to n:", int(psp.all_bases.sum()))
print("first ten that pass every coprime base:", psp[psp.all_bases].n.head(10).tolist())
```

<!-- output: psp -->
```text
OEIS pseudoprimes below 10^7: 750 | any prime? False | all pass base 2: True
also pass base 3: 187 | pass every base 2..59 coprime to n: 105
first ten that pass every coprime base: [561, 1105, 1729, 2465, 2821, 6601, 8911, 10585, 15841, 29341]
```

Our code confirms the table: none of the entries is prime, and all of them pass base 2. A second base removes most of them, but 105 entries pass *every* base from 2 to 59 that is coprime to them. These are the **Carmichael numbers** below $10^7$ (561, 1105, 1729, ...), for which the Fermat test is blind to every coprime base.


![Figure 4.3](figures/fig_4_3_fermat.png)

*Figure 4.3. Left: the base-2 Fermat test on real numbers: the odd 2025 earthquake timestamps (primes pass, composites fail) and the OEIS pseudoprimes (all pass base 2; the Carmichael numbers pass every coprime base); log scale. Right: modular multiplications needed to compute $3^e \bmod n$ naively versus by repeated squaring (log-log scale).*

**Reading the result.** On ordinary numbers the Fermat test almost never errs, which is why it is useful. But the errors it can make are systematic, not random: a Carmichael number passes every coprime base, so trying more bases does not help. In practice, programs use stronger randomized tests such as Miller–Rabin (Lecture 4.5), but the idea is the same: **a failure is proof, a pass is evidence**.

**Looking ahead.** Lecture 4.4 extends Fermat's theorem to composite moduli with Euler's theorem $a^{\varphi(n)} \equiv 1 \pmod n$, which is the mathematics behind RSA.

## 4.3.9 Exercises

### Quick Check

1. State Fermat's Little Theorem, including the hypothesis on $a$.
2. What is $a^{p} \bmod p$ if $p \mid a$?
3. Find $5^{100} \bmod 7$.
4. True or false: if $2^{n-1} \equiv 1 \pmod n$ then $n$ is prime.

### Basic Practice

5. Compute $2^{50} \bmod 13$ and $3^{47} \bmod 11$ by reducing exponents.
6. Find the inverse of 4 modulo 17 using $a^{p-2}$, and the inverse of 6 modulo 23.
7. Find $7^{222} \bmod 11$ and $2^{1000} \bmod 17$.
8. Show that $n^{13} \equiv n \pmod{13}$ holds for $n = 2, 3, 5$ by direct computation.

### Intermediate Practice

9. Prove Lemma 4.3.1 for $p = 7$ and $a = 3$ by listing the residues of $3, 6, 9, 12, 15, 18$.
10. Prove that $a^{p-2}$ is an inverse of $a$ modulo $p$ and use it to solve $5x \equiv 3 \pmod{13}$.
11. Prove that $n^7 \equiv n \pmod{42}$ for every integer $n$. (Hint: $42 = 2\cdot 3\cdot 7$; use Fermat for 7, 3, and 2, then combine.)
12. Use Theorem 4.3.5 to factor $2^{23} - 1$ by testing only candidates of the form $46k + 1$.

### Conceptual Understanding

13. **Valid or invalid?** "Since $15$ is not prime, $2^{14} \not\equiv 1 \pmod{15}$." Check the claim and the reasoning.
14. **Counterexample or proof?** "If $a^{n-1} \equiv 1 \pmod n$ for some $a > 1$ with $\gcd(a, n) = 1$, then $n$ is prime." Decide.
15. **Is it true?** "If $a^{n-1} \not\equiv 1 \pmod n$ for some $a$ coprime to $n$, then $n$ is composite." Decide and explain what kind of statement this is.
16. **Is it true?** "For every prime $p$, $(p-1)! \equiv -1 \pmod{p^2}$." Test $p = 3, 5, 7$ and decide.

### Python Practice

17. Implement `fermat_test(n, a)` and count how many odd composites below 1,000 pass for bases $a = 2$, $a = 3$, and for both bases at once. Which survive both?
18. For primes $p \le 50$, compute the order of 2 modulo $p$ by brute force and check that it divides $p - 1$.
19. Compute the number of modular multiplications that `modpow_count(3, e, n)` uses for $e = 2^k - 1$ and $e = 2^k$ for $k = 10, 20, 30$. Explain the difference.
20. In `oeis_A001567_pseudoprimes_base2.xlsx`, list the first six entries that pass every base $2, \dots, 59$ coprime to them and factor each one. What do the factorizations have in common? Check whether $p - 1$ divides $n - 1$ for every prime $p \mid n$.

### Visualization Practice

21. For $p = 13$, plot the points $(e, 2^e \bmod 13)$ for $e = 0, \dots, 36$. Mark the period and relate it to the order of 2 modulo 13.

### Challenge

22. Prove that for $k \ge 2$ every prime factor $q$ of $F_k$ satisfies $q \equiv 1 \pmod{2^{k+2}}$. (Hint: $2$ is a square modulo $q$ when $q \equiv \pm 1 \pmod 8$; show first that $q \equiv 1 \pmod 8$, then $2^{(q-1)/2} \equiv 1$, and apply Lemma 4.3.4.)
23. Prove that a Carmichael number must be squarefree and have at least three prime factors. (Start with squarefree: if $p^2 \mid n$, find $a$ with $a^{n-1} \not\equiv 1 \pmod{p^2}$, which requires Lecture 4.4 ideas, so attempt after that lecture.)

### Hints and Solutions

```{admonition} Solutions to Quick Check
:class: dropdown
1. If $p$ is prime and $p \nmid a$ then $a^{p-1} \equiv 1 \pmod p$.
2. $0$.
3. $5^6 \equiv 1$, $100 = 6\cdot 16 + 4$, $5^4 = 625 = 89\cdot 7 + 2$, so the answer is 2.
4. False: $n = 341$.
```

```{admonition} Solutions to Basic Practice
:class: dropdown
5. $50 = 12\cdot 4 + 2$, so $2^{50} \equiv 2^2 = 4 \pmod{13}$. For the second, $47 = 10\cdot 4 + 7$, so $3^{47} \equiv 3^7 \pmod{11}$. Since $3^5 = 243 = 22\cdot 11 + 1 \equiv 1$, $3^7 = 3^5\cdot 3^2 \equiv 9$.
6. $4^{15} \bmod 17$: $4^2 = 16 \equiv -1$, so $4^{15} = (4^2)^7\cdot 4 \equiv (-1)\cdot 4 = -4 \equiv 13$. Check $4\cdot 13 = 52 = 3\cdot 17 + 1$. ✓ Inverse of 6 mod 23: $6\cdot 4 = 24 \equiv 1$, so 4.
7. $7^{222}$: $222 = 10\cdot 22 + 2$, so $\equiv 7^2 = 49 \equiv 5 \pmod{11}$. $2^{1000}$: $1000 = 16\cdot 62 + 8$, $2^8 = 256 = 15\cdot 17 + 1 \equiv 1$, so the answer is 1.
8. For example $2^{13} = 8192 = 630\cdot 13 + 2$. ✓
```

```{admonition} Solutions to Intermediate Practice
:class: dropdown
9. The residues of $3, 6, 9, 12, 15, 18$ modulo 7 are $3, 6, 2, 5, 1, 4$, which are $1, \dots, 6$ in a different order.
10. $a\cdot a^{p-2} = a^{p-1} \equiv 1$. Then $x \equiv 5^{-1}\cdot 3 = 5^{11}\cdot 3 \equiv 8\cdot 3 = 24 \equiv 11 \pmod{13}$ (using $5^{-1} \equiv 8$ from Example 4.3.2).
11. Modulo 7: $n^7 \equiv n$ (Fermat). Modulo 3: $n^7 = n\cdot (n^3)^2 \equiv n\cdot n^2 = n^3 \equiv n$. Modulo 2: $n^7 \equiv n$ since $n$ and $n^7$ have the same parity. Since 2, 3, 7 are pairwise coprime, $42 \mid n^7 - n$.
12. $46 + 1 = 47$: $2^{23} - 1 = 8388607 = 47\cdot 178481$.
```

```{admonition} Solutions to Conceptual Understanding
:class: dropdown
13. The conclusion is true but the reasoning is invalid: $2^{14} = 16384 = 1092\cdot 15 + 4$, so $2^{14} \equiv 4 \pmod{15}$, which is not 1. The correct reason is that a failure of Fermat's congruence proves compositeness, not that compositeness implies failure (a composite can pass, e.g., 341).
14. False: $a = 2$, $n = 341$.
15. True. It is the contrapositive of Fermat's theorem: if $n$ were prime the congruence would hold. It is a *proof* of compositeness (a "witness").
16. False. $p = 3$: $2! = 2 \not\equiv 8 \pmod 9$. $p = 7$: $6! + 1 = 721 = 7\cdot 103$, not divisible by 49. It does hold for $p = 5$ ($4! + 1 = 25$) and $p = 13$ (check by computer); such primes are called Wilson primes, and Wilson's theorem only promises the congruence modulo $p$.
```

```{admonition} Hints for Python, Visualization, and Challenge problems
:class: dropdown
**17.** `pow(a, n - 1, n) == 1` for odd composites $3 \le n < 1000$. The survivors for both bases are the composites that fool both tests; compare with the list in the text.

**18.** Loop $k$ from 1 to $p - 1$ and stop at the first with `pow(2, k, p) == 1`; check `(p - 1) % k == 0`.

**19.** For $e = 2^k$ the binary expansion has one 1-bit, for $e = 2^k - 1$ it has $k$ one-bits. Square-and-multiply does one squaring per bit plus one multiplication per 1-bit.

**20.** Our run gives:

<!-- output: ex20 -->
```text
561 = 3 * 11 * 17 | p - 1 divides n - 1 for every p: True
1105 = 5 * 13 * 17 | p - 1 divides n - 1 for every p: True
1729 = 7 * 13 * 19 | p - 1 divides n - 1 for every p: True
2465 = 5 * 17 * 29 | p - 1 divides n - 1 for every p: True
2821 = 7 * 13 * 31 | p - 1 divides n - 1 for every p: True
6601 = 7 * 23 * 41 | p - 1 divides n - 1 for every p: True
```

Each is a product of three distinct odd primes, and $p - 1 \mid n - 1$ for every prime factor $p$. (This is Korselt's criterion, which characterizes Carmichael numbers: $n$ is squarefree and $p - 1 \mid n - 1$ for every prime $p \mid n$.)

**21.** The order of 2 modulo 13 is 12, so the sequence repeats every 12 steps and 2 is a "primitive root" mod 13 (Lecture 6.5).

**22.** Show $q \equiv 1 \pmod 8$ first: $2^{k+1} \mid q - 1$ with $k \ge 2$ gives $8 \mid q - 1$. Then 2 is a quadratic residue mod $q$ (Lecture 5.3), so $2^{(q-1)/2} \equiv 1 \pmod q$ and $d = 2^{k+1}$ divides $(q - 1)/2$.

**23.** Come back to this after Lecture 4.4.
```

## 4.3.10 Summary

For a prime $p$ and $p \nmid a$, $a^{p-1} \equiv 1 \pmod p$; the proof multiplies the residues $a, 2a, \dots, (p-1)a$, which are a rearrangement of $1, \dots, p - 1$. This lets us reduce exponents modulo $p - 1$ and find inverses as $a^{p-2}$. The order of $a$ divides every exponent giving 1, which shows that every prime factor of $2^p - 1$ has the form $2kp + 1$ and every prime factor of $F_k$ has the form $2^{k+1}m + 1$. Wilson's theorem, $(n-1)! \equiv -1 \pmod n$ exactly for primes, is exact but slow. The converse of Fermat's theorem is false: composites such as 341 (base 2) and the Carmichael numbers 561, 1105, 1729, … pass the test, so a pass is evidence and a failure is proof.

```{admonition} Say it out loud
:class: note
In 60 seconds, explain to a classmate why $a^{p-1} \equiv 1 \pmod p$. Use the words "permutation" (or "rearrangement") and "cancel", and say why cancelling $(p-1)!$ is allowed.
```

*Parallel reading:* Burton, *Elementary Number Theory*, Section 5.2 (Fermat's Little Theorem and Pseudoprimes) and Section 5.3 (Wilson's Theorem); Rosen, *Elementary Number Theory and Its Applications*, Section 5.1 (Wilson's Theorem and Fermat's Little Theorem) and Section 5.2 (Pseudoprimes).
