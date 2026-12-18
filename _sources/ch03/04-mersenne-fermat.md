# 3.4 Mersenne and Fermat Numbers

Two families of numbers keep turning up when we look for primes: the **Mersenne numbers** $2^n - 1$, which gave us the even perfect numbers, and the **Fermat numbers** $2^{2^k} + 1$. Both are easy to write down, both produce primes surprisingly often at first, and both then break the pattern. In this lecture we prove what *must* be true about the exponents, see the first counterexamples to tempting conjectures, state a fast primality test for Mersenne numbers, and then look at where $2^{31} - 1$ is used in practice: as the modulus of a classic random number generator.

**Contents**

- 3.4.1 Mersenne numbers
- 3.4.2 A test for Mersenne primes
- 3.4.3 Fermat numbers
- 3.4.4 Do it by hand
- 3.4.5 Counterexamples and flawed proofs
- 3.4.6 Now do it in Python
- 3.4.7 Data science connection
- 3.4.8 Exercises
- 3.4.9 Summary

```{admonition} Objectives for this lecture
**You will understand:**

- that if $2^n - 1$ is prime then $n$ must be prime, because a factorization of $n$ gives a factorization of $2^n - 1$, but that the converse is false;
- that if $2^m + 1$ is prime then $m$ must be a power of 2, by the same kind of factoring argument;
- that Fermat numbers are pairwise relatively prime, which gives another proof that there are infinitely many primes;
- that a pattern that holds for the first several cases (Fermat's numbers $F_0, \dots, F_4$ are prime; Mersenne numbers $M_2, M_3, M_5, M_7$ are prime) can fail at the next one, and that Euler found $F_5 = 641 \cdot 6700417$;
- that testing whether $2^p - 1$ is prime can be done with a short loop of $p - 2$ squarings (the Lucas–Lehmer test), without trying any divisors, and that the numbers involved are enormous but Python handles them exactly.

**You will be able to:**

- state the definitions of Mersenne and Fermat numbers;
- prove that $2^n - 1$ prime implies $n$ prime, and that $2^m + 1$ prime implies $m$ is a power of 2;
- prove that $F_k - 2 = F_0F_1\cdots F_{k-1}$ and that the Fermat numbers are pairwise relatively prime;
- carry out the Lucas–Lehmer test by hand for small exponents;
- give counterexamples to the conjectures "$2^p - 1$ is prime for every prime $p$" and "every Fermat number is prime";
- use Python's exact integer arithmetic to test and factor these numbers, and implement a random number generator with a Mersenne prime modulus.
```

## 3.4.1 Mersenne numbers

```{admonition} Definition 3.4.1 (Mersenne number)
For $n \ge 1$, the $n$th **Mersenne number** is $M_n = 2^n - 1$. A **Mersenne prime** is a Mersenne number that is prime.
```

The first Mersenne numbers are $M_1 = 1, M_2 = 3, M_3 = 7, M_4 = 15, M_5 = 31, M_6 = 63, M_7 = 127$. By Lecture 3.3, each Mersenne prime $M_p$ gives the even perfect number $2^{p-1}M_p$.

```{admonition} Theorem 3.4.2
If $n > 1$ and $2^n - 1$ is prime, then $n$ is prime. Equivalently, if $n$ is composite, then $2^n - 1$ is composite.
```

*Proof.* Suppose $n = ab$ with $1 < a, b < n$. Put $x = 2^a$. Then $2^n - 1 = x^b - 1$, and the algebraic identity

$$x^b - 1 = (x - 1)(x^{b-1} + x^{b-2} + \cdots + x + 1)$$

shows that $2^a - 1 = x - 1$ divides $2^n - 1$. Since $a \ge 2$, $2^a - 1 \ge 3 > 1$, and since $a < n$, $2^a - 1 < 2^n - 1$. So $2^n - 1$ has a divisor strictly between 1 and itself, and is composite. $\blacksquare$

So for $2^n - 1$ to be prime, $n$ must be prime. The condition is necessary but **not sufficient**:

| $n$ | $2^n - 1$ | Prime? |
|---|---|---|
| 2 | 3 | yes |
| 3 | 7 | yes |
| 5 | 31 | yes |
| 7 | 127 | yes |
| 11 | 2047 | no: $2047 = 23\cdot 89$ |
| 13 | 8191 | yes |

The exponent 11 is prime, yet $M_{11}$ is composite. Not every prime exponent works.

## 3.4.2 A test for Mersenne primes

Trial division is hopeless for $2^{1279} - 1$, which has 386 digits. There is a much faster method designed for exactly this family of numbers.

```{admonition} Theorem 3.4.3 (Lucas–Lehmer test; stated, not proved here)
Let $p$ be an odd prime and $M = 2^p - 1$. Define $s_0 = 4$ and $s_{i+1} = s_i^2 - 2 \pmod{M}$. Then $M$ is prime if and only if $s_{p-2} \equiv 0 \pmod M$.
```

The proof uses ideas beyond this course (it is covered in advanced number theory texts), so we state it and use it. The test needs only $p - 2$ squarings modulo $M$.

**Example 3.4.1 ($p = 5$, $M = 31$).** $s_0 = 4$; $s_1 = 4^2 - 2 = 14$; $s_2 = 14^2 - 2 = 194 = 6\cdot 31 + 8$, so $s_2 \equiv 8$; $s_3 = 8^2 - 2 = 62 = 2\cdot 31$, so $s_3 \equiv 0$. Since $p - 2 = 3$ and $s_3 \equiv 0$, $31$ is prime.

**Example 3.4.2 ($p = 7$, $M = 127$).** $s_1 = 14$, $s_2 = 194 \equiv 67$, $s_3 = 67^2 - 2 = 4487 \equiv 42$, $s_4 = 42^2 - 2 = 1762 \equiv 111$, $s_5 = 111^2 - 2 = 12319 = 97\cdot 127 \equiv 0$. Since $p - 2 = 5$ and $s_5 \equiv 0$, 127 is prime.

## 3.4.3 Fermat numbers

```{admonition} Definition 3.4.4 (Fermat number)
For $k \ge 0$, the $k$th **Fermat number** is $F_k = 2^{2^k} + 1$.
```

$F_0 = 3$, $F_1 = 5$, $F_2 = 17$, $F_3 = 257$, $F_4 = 65537$, and all five are prime. Fermat conjectured that every $F_k$ is prime. He was wrong, but Euler found the first counterexample about ninety years later.

```{admonition} Theorem 3.4.5
If $m \ge 1$ and $2^m + 1$ is prime, then $m$ is a power of 2.
```

*Proof.* Suppose $m = ab$ with $b > 1$ odd. Put $x = 2^a$. For odd $b$ the identity $x^b + 1 = (x + 1)(x^{b-1} - x^{b-2} + \cdots - x + 1)$ holds, so $2^a + 1$ divides $2^m + 1$, with $1 < 2^a + 1 < 2^m + 1$. So $2^m + 1$ is composite. Hence a prime $2^m + 1$ requires $m$ to have no odd factor larger than 1, that is, $m = 2^k$. $\blacksquare$

```{admonition} Theorem 3.4.6 (Euler, 1732)
$F_5 = 2^{32} + 1 = 4294967297 = 641 \cdot 6700417$ is composite.
```

*Proof.* We use congruence notation from Lecture 1.5. We have $641 = 5\cdot 2^7 + 1 = 2^4 + 5^4$. From the first form, $5\cdot 2^7 \equiv -1 \pmod{641}$, so raising to the fourth power gives $5^4 \cdot 2^{28} \equiv 1$. From the second form, $2^4 \equiv -5^4$. Then

$$2^{32} = 2^{28}\cdot 2^4 \equiv -5^4\cdot 2^{28} \equiv -1 \pmod{641},$$

so $641 \mid 2^{32} + 1$. $\blacksquare$

No Fermat number beyond $F_4$ is known to be prime, and a number of them are known to be composite. Whether there are any further Fermat primes is an open question.

```{admonition} Theorem 3.4.7 (Fermat numbers are pairwise relatively prime)
For $k \ge 1$, $F_k - 2 = F_0F_1\cdots F_{k-1}$. Consequently $\gcd(F_j, F_k) = 1$ for $j \ne k$.
```

*Proof.* We use induction on $k$. For $k = 1$: $F_1 - 2 = 3 = F_0$. Suppose $F_{k-1} - 2 = F_0\cdots F_{k-2}$. Using $a^2 - 1 = (a - 1)(a + 1)$ with $a = 2^{2^{k-1}}$,

$$F_k - 2 = 2^{2^k} - 1 = \big(2^{2^{k-1}} - 1\big)\big(2^{2^{k-1}} + 1\big) = (F_{k-1} - 2)\,F_{k-1} = F_0\cdots F_{k-2}\,F_{k-1}.$$

Now let $j < k$ and let $d$ be a common divisor of $F_j$ and $F_k$. Then $d \mid F_0\cdots F_{k-1}$ (it contains the factor $F_j$) and $d \mid F_k$, so $d$ divides $F_k - F_0\cdots F_{k-1} = 2$. All Fermat numbers are odd, so $d = 1$. $\blacksquare$

Since the $F_k$ are pairwise coprime, each has a prime factor that divides none of the others, so there are infinitely many primes. This is a second proof of Euclid's theorem.

## 3.4.4 Do it by hand

**Example 3.4.3.** Factor $2^9 - 1 = 511$. Since $9 = 3\cdot 3$, Theorem 3.4.2's identity with $a = 3$ gives $2^3 - 1 = 7 \mid 511$. Indeed $511 = 7\cdot 73$.

**Example 3.4.4.** Check that $F_2 - 2 = F_0 F_1$: $17 - 2 = 15 = 3\cdot 5$. And $F_3 - 2 = 255 = 3\cdot 5\cdot 17$.

**Example 3.4.5.** Show that 257 is prime. $\sqrt{257} < 17$, so test the primes 2, 3, 5, 7, 11, 13: none divides 257 (257 = $13\cdot 19 + 10$, $11 \cdot 23 + 4$, $7\cdot 36 + 5$, $5 \cdot 51 + 2$, $3\cdot 85 + 2$, odd). So 257 is prime.

```{admonition} Common Mistakes
:class: warning
**Reversing the implication.** "If $2^n - 1$ is prime then $n$ is prime" does not give "if $n$ is prime then $2^n - 1$ is prime." The first is a theorem; the second is false for $n = 11$.

**Using $2^n + 1$ with an odd exponent.** For odd $n > 1$, $2^n + 1$ is divisible by 3 (since $2^n \equiv -1 \pmod 3$), so it is composite.

**Mixing up $M_n$ and $F_k$.** $M_n = 2^n - 1$; $F_k = 2^{2^k} + 1$ (the exponent is itself a power of 2).

**Running Lucas–Lehmer for the wrong number of steps.** There are exactly $p - 2$ squaring steps, starting from $s_0 = 4$.
```

**Quick Check 1.** Compute $M_5$ and $M_7$ and say whether each is prime.

**Quick Check 2.** Is $2^{12} - 1$ prime? Why or why not?

```{admonition} Answers to Quick Checks
:class: dropdown
**1.** $M_5 = 31$ and $M_7 = 127$, both prime.

**2.** No. The exponent 12 is composite, so $2^{12} - 1$ is composite by Theorem 3.4.2 (for example, $2^3 - 1 = 7$ divides it; $4095 = 7\cdot 585$).
```

## 3.4.5 Counterexamples and flawed proofs

```{admonition} Where is the error?
A student writes: *"$F_0, F_1, F_2, F_3, F_4$ are all prime, so by the pattern $F_k$ is prime for every $k$."*

**What is wrong?** Five cases are not a proof for all $k$, and the claim is false: $F_5 = 641\cdot 6700417$ (Theorem 3.4.6). This is exactly the mistake Fermat made, and the first counterexample was found by Euler. A correct statement from the same facts is: "$F_0, \dots, F_4$ are prime, and $F_5$ is composite."
```

**Is it true?** "If $p$ is prime then $2^p - 1$ is prime." False: $p = 11$.

**Is it true?** "If $2^n - 1$ is composite then $n$ is composite." False for the same reason: $2^{11} - 1$ is composite but $11$ is prime. The *true* statement is the contrapositive of Theorem 3.4.2.

## 3.4.6 Now do it in Python

**A table of Mersenne numbers.**

```python
import math, time
import numpy as np
import pandas as pd

def is_prime(m):
    if m < 2: return False
    if m % 2 == 0: return m == 2
    d = 3
    while d * d <= m:
        if m % d == 0: return False
        d += 2
    return True

def spf(m):
    if m % 2 == 0: return 2
    d = 3
    while d * d <= m:
        if m % d == 0: return d
        d += 2
    return m

print("n, 2^n - 1, prime?, smallest factor:")
for n in range(2, 15):
    M = 2**n - 1
    print(f"  {n:2d} {M:6d} {is_prime(M)!s:5} {spf(M)}")
```

Among $n = 2, \dots, 14$ the Mersenne numbers are prime exactly for $n = 2, 3, 5, 7, 13$. Every composite exponent gives a composite number, as Theorem 3.4.2 predicts; and the prime exponent $n = 11$ gives $2047 = 23\cdot 89$.

**The Lucas–Lehmer test.** Python integers have no size limit, so we can square 400-digit numbers exactly:

```python
def lucas_lehmer(p):
    if p == 2: return True
    M = 2**p - 1
    s = 4
    for _ in range(p - 2):
        s = (s * s - 2) % M
    return s == 0

t0 = time.perf_counter()
ps = [p for p in range(2, 1300) if is_prime(p) and lucas_lehmer(p)]
print("exponents p < 1300 with 2^p - 1 prime:", ps)
print("seconds:", round(time.perf_counter() - t0, 2))
print("agrees with trial division for p <= 31:",
      all(lucas_lehmer(p) == is_prime(2**p - 1) for p in range(2, 32) if is_prime(p)))
print("digits of 2^1279 - 1:", len(str(2**1279 - 1)))
```

The test finds exactly the 15 exponents $2, 3, 5, 7, 13, 17, 19, 31, 61, 89, 107, 127, 521, 607, 1279$, and it agrees with trial division where trial division is feasible ($p \le 31$). The last prime, $2^{1279} - 1$, has 386 digits. (The running time depends on your computer; here it was a fraction of a second.) Since the Lucas–Lehmer test is a theorem we did not prove, treat this agreement with trial division as a *check on our code*, not as a proof of the theorem.

**Fermat numbers.**

```python
F = [2**(2**k) + 1 for k in range(7)]
print("F0..F4:", F[:5], "| all prime:", all(is_prime(x) for x in F[:5]))
print("F5 =", F[5], "= 641 *", F[5] // 641, "| remainder:", F[5] % 641)
print("641 = 5*2^7+1 =", 5 * 2**7 + 1, "= 2^4+5^4 =", 2**4 + 5**4, "| 2^32 mod 641 =", pow(2, 32, 641))
print("F6 divisible by 274177:", F[6] % 274177 == 0)
print("F_k - 2 = F_0...F_(k-1) for k = 1..6:", all(F[k] - 2 == math.prod(F[:k]) for k in range(1, 7)))
print("pairwise gcd of F0..F6 all 1:", all(math.gcd(F[i], F[j]) == 1 for i in range(7) for j in range(i)))
```

The first five Fermat numbers 3, 5, 17, 257, 65537 are prime. Euler's factorization $F_5 = 4294967297 = 641\cdot 6700417$ checks out, and $2^{32} \bmod 641 = 640 = -1$, exactly as in Theorem 3.4.6. We also see that $F_6$ is divisible by 274177, that $F_k - 2 = F_0\cdots F_{k-1}$ for $k \le 6$, and that all 21 pairs among $F_0, \dots, F_6$ have gcd 1. As evidence for the identity and the coprimality this is only a check up to $k = 6$; Theorem 3.4.7 is the proof.

## 3.4.7 Data science connection

**A random number generator with a Mersenne prime modulus.** A *linear congruential generator* produces a stream of pseudo-random integers by repeating $x \mapsto a x \bmod m$. The classic "minimal standard" generator of Park and Miller (1988) uses the Mersenne prime $m = 2^{31} - 1$ and multiplier $a = 16807$. Since $2^{31} - 1$ is prime (the Lucas–Lehmer test above confirms it), the generator can cycle through every nonzero value; we study when and why in Lectures 4.1 and 6.5. Here we just run it:

```python
M31 = 2**31 - 1
print("2^31 - 1 prime (Lucas-Lehmer):", lucas_lehmer(31))
x, out = 1, []
for i in range(1, 10001):
    x = (16807 * x) % M31
    if i <= 5 or i == 10000:
        out.append((i, x))
print("Park-Miller (a = 16807, m = 2^31 - 1, seed 1):", out)
```

The first five values are 16807, 282475249, 1622650073, 984943658, and 1144108930, and the 10,000th is 1043618065, the value that Park and Miller published as a test for implementations (we recomputed it here, which is the check).

**Why a Mersenne modulus is convenient.** Reducing a number modulo $2^{31} - 1$ does not need a division: since $2^{31} \equiv 1 \pmod{2^{31} - 1}$, we can split a number into its low 31 bits and the rest and add them:

```python
rng = np.random.default_rng(5)
big = rng.integers(0, 2**62, 100000, dtype=np.int64)
fast = (big & M31) + (big >> 31)               # low 31 bits + the rest
fast = np.where(fast >= M31, fast - M31, fast)
fast = np.where(fast >= M31, fast - M31, fast)
print("shift-and-add equals % (2^31-1) on 100000 random 62-bit numbers:", bool((fast == big % M31).all()))
```

The shortcut agrees with `%` on all 100,000 random 62-bit numbers. (Exercise 12 asks you to prove why it works.)

**How does the test scale?** The Lucas–Lehmer test does $p - 2$ squarings of numbers about $p$ bits long, so its time grows quickly with $p$. We time it:

```python
ps_t = [521, 607, 1279, 2203, 2281]
ts = []
for p in ps_t:
    t0 = time.perf_counter(); lucas_lehmer(p); ts.append(time.perf_counter() - t0)
print("seconds:", dict(zip(ps_t, [round(t, 3) for t in ts])))
print("log-log slope of time against p:", round(float(np.polyfit(np.log(ps_t), np.log(ts), 1)[0]), 2))
```

In our run the times were between a millisecond and a few hundredths of a second, with a log-log slope between about 2.5 and 2.8 in repeated runs: roughly, doubling $p$ multiplies the time by 6 to 7. The exact times and slope depend on your computer and on timing noise at these small durations, so treat the slope as a rough indication that the cost grows faster than quadratically.

![Figure 3.4](figures/fig_3_4_mersenne_fermat.png)

*Figure 3.4. Left: the number of digits of the first 15 Mersenne primes on a log scale; the digit count is roughly $0.301\,p$ (the horizontal axis counts the Mersenne primes, starting from index 0 for $2^2 - 1$). Right: the digits of the Fermat numbers $F_0, \dots, F_5$ grow roughly like $0.3\cdot 2^k$, because the exponent doubles at each step.*

**Reading the result.** Exact big-integer arithmetic lets us verify claims about numbers with hundreds of digits in a fraction of a second, but the *theory* (Theorem 3.4.2, Theorem 3.4.7) is what tells us which numbers are worth testing. For instance, we only test prime exponents, which removes most candidates before any computation.

**Looking ahead.** Module 4 develops congruences systematically. Fermat's Little Theorem (Lecture 4.3) will show that every prime factor of $2^p - 1$ has the form $2kp + 1$, and a similar argument shows that every prime factor of $F_5$ has the form $64k + 1$; this is how Euler narrowed the search to 641 $= 64\cdot 10 + 1$.

## 3.4.8 Exercises

### Quick Check

1. Compute $2^n - 1$ for $n = 2, 3, 4, 5, 6, 7$ and mark the primes.
2. Is $2^{12} - 1$ prime? What does Theorem 3.4.2 say?
3. List $F_0, F_1, F_2$.
4. True or false: if $p$ is prime then $2^p - 1$ is prime.

### Basic Practice

5. Factor $2^6 - 1 = 63$ and $2^9 - 1 = 511$ and explain, using Theorem 3.4.2, why they have the factors you found.
6. Carry out the Lucas–Lehmer test by hand for $p = 3$ ($M = 7$) and for $p = 5$ ($M = 31$).
7. Show that $F_3 = 257$ is prime, by testing primes up to its square root.
8. Verify $F_3 - 2 = F_0F_1F_2$.

### Intermediate Practice

9. Prove that $3 \mid 2^n + 1$ for every odd $n$.
10. Prove that for every $k \ge 2$, the last digit of $F_k$ is 7. (Hint: the last digit of $2^{4j}$ is 6.)
11. Show that $23 \mid 2^{11} - 1$ by computing $2^{11} \bmod 23$.
12. Prove that for every positive integer $x$, $x \equiv (x \bmod 2^{31}) + \lfloor x / 2^{31} \rfloor \pmod{2^{31} - 1}$. This is why shift-and-add works for the Mersenne modulus.

### Conceptual Understanding

13. **Valid or invalid?** "Theorem 3.4.2 says that if $n$ is prime, then $2^n - 1$ is prime." Is this what the theorem says? Find the correct statement and a counterexample to the wrong one.
14. **Counterexample or proof?** Decide: "$F_k$ is prime for every $k \ge 0$." Prove it or find a counterexample.
15. **Is it true?** "If $m$ is a power of 2, then $2^m + 1$ is prime." This is the converse of Theorem 3.4.5. Test it for $m = 1, 2, 4, 8, 16, 32$ and decide.
16. **Is it true?** "Any two distinct Fermat numbers are relatively prime." Test it for $F_0, \dots, F_6$ and then prove it.

### Python Practice

17. Use `lucas_lehmer` to list all Mersenne prime exponents up to 500. How many are there?
18. Verify the Park–Miller check value, the 10,000th term, from seed 1. Then try seed 2 and compare it with the seed-1 sequence; what do you notice?
19. Time `lucas_lehmer` for $p = 521, 607, 1279, 2203, 2281, 3217$ and fit a line to $\log(\text{time})$ against $\log p$. Compare your slope with the 2.5 to 2.8 range we saw.

### Visualization Practice

20. Plot the number of digits of $2^p - 1$ against $p$ for the 15 Mersenne primes known here, and add the line $y = p \log_{10} 2$. Describe what you see.

### Challenge

21. Prove that $\gcd(2^a - 1, 2^b - 1) = 2^{\gcd(a, b)} - 1$. (Hint: imitate Euclid's Algorithm on the exponents: $2^a - 1 = 2^{a-b}(2^b - 1) + (2^{a-b} - 1)$.)
22. Show that the number of digits of $2^p - 1$ is $\lfloor p \log_{10} 2\rfloor + 1$ and use it to confirm that $2^{1279} - 1$ has 386 digits.

### Hints and Solutions

```{admonition} Solutions to Quick Check
:class: dropdown
1. 3, 7, 15, 31, 63, 127; the primes are 3, 7, 31, 127.
2. No: 12 is composite, so $2^{12} - 1$ is composite (for example $7 \mid 4095$).
3. $F_0 = 3$, $F_1 = 5$, $F_2 = 17$.
4. False: $p = 11$ gives $2047 = 23\cdot 89$.
```

```{admonition} Solutions to Basic Practice
:class: dropdown
5. $63 = 3^2\cdot 7$ (the factors $2^2 - 1 = 3$ and $2^3 - 1 = 7$ appear because $2 \mid 6$ and $3 \mid 6$); $511 = 7\cdot 73$ (the factor $2^3 - 1 = 7$ appears because $3 \mid 9$).
6. $p = 3$: $s_0 = 4$, $s_1 = 14 \equiv 0 \pmod 7$, so 7 is prime. $p = 5$: see Example 3.4.1.
7. $257 = 2\cdot 128 + 1$ is odd; digit sum 14 (not divisible by 3); does not end in 0 or 5; $257 = 7\cdot 36 + 5$, $257 = 11\cdot 23 + 4$, $257 = 13\cdot 19 + 10$. None divides, and $17^2 = 289 > 257$, so 257 is prime.
8. $F_3 - 2 = 255 = 3\cdot 5\cdot 17$.
```

```{admonition} Solutions to Intermediate Practice
:class: dropdown
9. For odd $n$, $2^n \equiv (-1)^n = -1 \pmod 3$ because $2 \equiv -1$. So $2^n + 1 \equiv 0 \pmod 3$.
10. For $k \ge 2$, $2^k$ is a multiple of 4, so $2^{2^k} = 16^{2^{k-2}}$; every power of 16 ends in 6, so $F_k$ ends in 7.
11. $2^{11} = 2048 = 89\cdot 23 + 1$, so $2^{11} \equiv 1 \pmod{23}$ and $23 \mid 2^{11} - 1$.
12. Write $x = q\cdot 2^{31} + r$ with $0 \le r < 2^{31}$ (so $q = \lfloor x/2^{31}\rfloor$ and $r = x \bmod 2^{31}$). Since $2^{31} \equiv 1 \pmod{2^{31} - 1}$, $x \equiv q + r$.
```

```{admonition} Solutions to Conceptual Understanding
:class: dropdown
13. No. The theorem says that $2^n - 1$ prime *implies* $n$ prime. The reverse is false: $n = 11$ is prime but $2^{11} - 1 = 2047 = 23\cdot 89$.
14. False: $F_5 = 641\cdot 6700417$.
15. False: $m = 32$ gives $F_5$, composite. The converse of Theorem 3.4.5 fails.
16. True (Theorem 3.4.7). The gcds are all 1 for $F_0, \dots, F_6$, and the proof shows a common divisor divides 2.
```

```{admonition} Hints for Python, Visualization, and Challenge problems
:class: dropdown
**17.** The exponents up to 500 are 2, 3, 5, 7, 13, 17, 19, 31, 61, 89, 107, 127: twelve of them.

**18.** The 10,000th term from seed 1 is 1043618065. From seed 2 the sequence is exactly twice the seed-1 sequence modulo $2^{31} - 1$ (because $x \mapsto 16807x$ is linear), so the streams are not independent.

**19.** Use `np.polyfit(np.log(p), np.log(t), 1)[0]`. The slope for these sizes is between 2 and 3 in our run; timing noise matters at millisecond scales.

**20.** Use `np.log10(2) * p` for the line; the points lie just above it, because the digits are $\lfloor p \log_{10} 2\rfloor + 1$.

**21.** Let $d = \gcd(2^a - 1, 2^b - 1)$ with $a > b$. From $2^a - 1 = 2^{a-b}(2^b - 1) + (2^{a-b} - 1)$ we get $\gcd(2^a - 1, 2^b - 1) = \gcd(2^b - 1, 2^{a-b} - 1)$ (since $\gcd(u, v) = \gcd(u - kv, v)$). This mirrors the subtraction step $\gcd(a, b) = \gcd(b, a - b)$, so repeated steps end at $2^{\gcd(a,b)} - 1$.

**22.** A positive integer $N$ has $\lfloor \log_{10} N\rfloor + 1$ digits. The numbers $2^p - 1$ and $2^p$ have the same number of digits, because $2^p$ is never a power of 10 for $p \ge 1$. So the digit count is $\lfloor p\log_{10} 2\rfloor + 1$. For $p = 1279$: $1279\cdot 0.30103 \approx 385.03$, so there are $385 + 1 = 386$ digits.
```

## 3.4.9 Summary

**Mersenne numbers** $M_n = 2^n - 1$ can be prime only when $n$ is prime (Theorem 3.4.2), but not every prime exponent works ($M_{11} = 23\cdot 89$); the exponents below 1300 that do work are 2, 3, 5, 7, 13, 17, 19, 31, 61, 89, 107, 127, 521, 607, and 1279, and the Lucas–Lehmer test (stated, not proved) checks them with $p - 2$ squarings. **Fermat numbers** $F_k = 2^{2^k} + 1$ can be prime only when the exponent is a power of 2 (Theorem 3.4.5); $F_0, \dots, F_4$ are prime but $F_5 = 641\cdot 6700417$, and $F_k - 2 = F_0\cdots F_{k-1}$ makes the Fermat numbers pairwise relatively prime. In both families a pattern that held for the first few cases failed at the next one, a reminder that examples are not proof. In Python, exact big-integer arithmetic ran the Lucas–Lehmer test for exponents up to 1279 in a fraction of a second, and the Mersenne prime $2^{31} - 1$ served as the modulus of the Park–Miller random number generator.

```{admonition} Say it out loud
:class: note
In 60 seconds, explain to a classmate *why $2^{11} - 1$ is a counterexample to the idea that $2^p - 1$ is prime for every prime $p$*, and say what Theorem 3.4.2 does guarantee. Use the words "necessary" and "sufficient".
```

*Parallel reading:* Burton, *Elementary Number Theory*, Section 11.3 (Mersenne Primes and Amicable Numbers) and Section 11.4 (Fermat Numbers); Rosen, *Elementary Number Theory and Its Applications*, Section 2.4 (Factorization Methods and the Fermat Numbers) and Section 6.3 (Perfect Numbers and Mersenne Primes).
