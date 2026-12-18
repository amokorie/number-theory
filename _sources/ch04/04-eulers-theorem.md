# 4.4 Euler's Theorem

Fermat's Little Theorem works for a prime modulus. What if the modulus is $15$, or $100$, or the product of two enormous primes? **Euler's theorem** replaces the exponent $p - 1$ by $\varphi(n)$, the number of integers up to $n$ that are coprime to $n$: for every $a$ coprime to $n$, $a^{\varphi(n)} \equiv 1 \pmod n$. The proof is the same trick as before, applied to the set of residues coprime to $n$. In this lecture we prove the theorem, use it to find last digits and inverses, study the *order* of an element (the length of its cycle under repeated multiplication), and apply it to the multiplicative random number generators of Lecture 3.4, where it finally explains why the Park–Miller generator has the longest possible period.

**Contents**

- 4.4.1 Reduced residues
- 4.4.2 Euler's theorem
- 4.4.3 Orders and the order test
- 4.4.4 Do it by hand
- 4.4.5 Counterexamples and flawed proofs
- 4.4.6 Now do it in Python
- 4.4.7 Data science connection
- 4.4.8 Exercises
- 4.4.9 Summary

```{admonition} Objectives for this lecture
**You will understand:**

- that the residues coprime to $n$ are closed under multiplication and inverses, and that there are $\varphi(n)$ of them;
- that $a^{\varphi(n)} \equiv 1 \pmod n$ whenever $\gcd(a, n) = 1$, and that the theorem fails without the coprimality condition;
- that exponents can be reduced modulo $\varphi(n)$ (only when $a$ and $n$ are coprime);
- that the order of $a$ modulo $n$ always divides $\varphi(n)$, and that $a$ has the largest possible order exactly when no proper "shortcut" $a^{\varphi(n)/q}$ equals 1;
- that in a multiplicative generator $x \mapsto ax \bmod m$ the period is the order of $a$.

**You will be able to:**

- compute $\varphi(n)$ and use it to reduce large powers modulo $n$ by hand;
- write a two-column proof of Euler's theorem and of the order test;
- decide whether a given modulus and multiplier give the longest possible period for a multiplicative generator;
- find a counterexample showing why the hypothesis $\gcd(a, n) = 1$ is required;
- compute orders in Python, check them against $\varphi(n)$, and verify that 16807 has full order modulo $2^{31} - 1$.
```

## 4.4.1 Reduced residues

```{admonition} Definition 4.4.1 (Reduced residue system)
A **reduced residue system** modulo $n$ is a set of $\varphi(n)$ integers, one from each residue class that is coprime to $n$. The standard one is $\{r : 1 \le r \le n,\ \gcd(r, n) = 1\}$. We write $U_n$ for the set of residue classes coprime to $n$.
```

For example $U_{12} = \{1, 5, 7, 11\}$ and $U_{10} = \{1, 3, 7, 9\}$.

```{admonition} Lemma 4.4.2 (Units are closed under multiplication)
If $\gcd(a, n) = 1$ and $\gcd(b, n) = 1$, then $\gcd(ab, n) = 1$. Moreover, if $r_1, \dots, r_{\varphi(n)}$ is a reduced residue system and $\gcd(a, n) = 1$, then $ar_1, \dots, ar_{\varphi(n)}$ is also a reduced residue system: they are congruent, in some order, to $r_1, \dots, r_{\varphi(n)}$.
```

*Proof.* If a prime $p$ divided both $ab$ and $n$, then $p \mid a$ or $p \mid b$, so $p$ would divide $n$ and one of $a$ or $b$, contradicting coprimality. So $\gcd(ab, n) = 1$; in particular each $ar_i$ is coprime to $n$. The numbers $ar_i$ are pairwise incongruent: if $ar_i \equiv ar_j$ then, cancelling the unit $a$ (allowed since $\gcd(a, n) = 1$), $r_i \equiv r_j$, so $i = j$. So the $ar_i$ are $\varphi(n)$ distinct residue classes, all coprime to $n$. There are exactly $\varphi(n)$ such classes, so each appears once. $\blacksquare$

## 4.4.2 Euler's theorem

```{admonition} Theorem 4.4.3 (Euler's theorem)
If $n \ge 1$ and $\gcd(a, n) = 1$, then $a^{\varphi(n)} \equiv 1 \pmod n$.
```

*Two-column proof.* Let $r_1, \dots, r_k$ be a reduced residue system modulo $n$, where $k = \varphi(n)$.

| Step | Statement | Reason |
|---|---|---|
| 1 | $\gcd(a, n) = 1$ | Hypothesis |
| 2 | $ar_1, \dots, ar_k$ are congruent to $r_1, \dots, r_k$ in some order | Lemma 4.4.2 |
| 3 | $(ar_1)(ar_2)\cdots(ar_k) \equiv r_1r_2\cdots r_k \pmod n$ | Step 2; multiply the congruences |
| 4 | $a^k\,(r_1\cdots r_k) \equiv r_1\cdots r_k \pmod n$ | Collect the $k$ factors of $a$ |
| 5 | $\gcd(r_1\cdots r_k,\ n) = 1$ | Each $r_i$ is coprime to $n$ (Lemma 4.4.2, first part) |
| 6 | $a^k \equiv 1 \pmod n$ | Cancel $r_1\cdots r_k$ in Step 4 (allowed by Step 5) |
| 7 | $a^{\varphi(n)} \equiv 1 \pmod n$ | $k = \varphi(n)$ |

When $n = p$ is prime, $\varphi(p) = p - 1$ and we recover Fermat's Little Theorem.

**Consequences.** For $\gcd(a, n) = 1$:

- **Reducing exponents:** $a^e \equiv a^{e \bmod \varphi(n)} \pmod n$.
- **Inverses:** $a^{-1} \equiv a^{\varphi(n) - 1} \pmod n$.

## 4.4.3 Orders and the order test

Recall (Definition 4.3.3) that $\operatorname{ord}_n(a)$ is the smallest $k \ge 1$ with $a^k \equiv 1 \pmod n$. Euler's theorem shows it exists, and Lemma 4.3.4 shows that **$\operatorname{ord}_n(a)$ divides $\varphi(n)$**.

**Why orders matter for generators.** For the multiplicative generator $x_{k+1} = a x_k \bmod m$ with $\gcd(a, m) = 1$ and $\gcd(x_0, m) = 1$, the closed form (Theorem 4.1.5 with $c = 0$) is $x_k \equiv a^k x_0$, so $x_k = x_0$ exactly when $a^k \equiv 1$. The period is $\operatorname{ord}_m(a)$, and it can never exceed $\varphi(m)$. When $m = p$ is prime, the longest possible period is $p - 1$.

```{admonition} Theorem 4.4.4 (Order test for a prime modulus)
Let $p$ be prime, $p \nmid a$, and let $q_1, \dots, q_s$ be the distinct primes dividing $p - 1$. Then $\operatorname{ord}_p(a) = p - 1$ if and only if $a^{(p-1)/q_i} \not\equiv 1 \pmod p$ for every $i$.
```

*Two-column proof.* Let $k = \operatorname{ord}_p(a)$, so $k \mid p - 1$.

| Step | Statement | Reason |
|---|---|---|
| 1 | $(\Rightarrow)$ Suppose $k = p - 1$ and $a^{(p-1)/q_i} \equiv 1$ for some $i$ | Assumption for contradiction |
| 2 | Then $k \mid (p-1)/q_i$ | Lemma 4.3.4 |
| 3 | A positive divisor of a positive number is at most that number, so $k \le (p-1)/q_i$; but $(p-1)/q_i < p - 1 = k$ | Step 2 and $q_i \ge 2$ |
| 4 | Contradiction; so $a^{(p-1)/q_i} \not\equiv 1$ for all $i$ | Steps 1 to 3 |
| 5 | $(\Leftarrow)$ Suppose $a^{(p-1)/q_i} \not\equiv 1$ for all $i$ and $k < p - 1$ | Assumption for contradiction |
| 6 | $k \mid p - 1$ and $k < p - 1$, so $(p - 1)/k > 1$ | Lemma 4.3.4 and Step 5 |
| 7 | Some prime $q_i$ divides $(p-1)/k$, say $(p-1)/k = q_i t$ | Every integer $> 1$ has a prime factor |
| 8 | Then $k \mid (p-1)/q_i$, because $(p-1)/q_i = kt$ | Rearrange Step 7 |
| 9 | $a^{(p-1)/q_i} = (a^k)^t \equiv 1$ | Definition of $k$ |
| 10 | This contradicts the hypothesis, so $k = p - 1$ | Steps 5 and 9 |

An integer $a$ with $\operatorname{ord}_p(a) = p - 1$ is called a **primitive root** modulo $p$. Lecture 6.5 studies them in depth; here we only use the test.

```{admonition} Common Mistakes
:class: warning
**Using Euler's theorem when $\gcd(a, n) > 1$.** $2^{\varphi(8)} = 2^4 = 16 \equiv 0 \pmod 8$, not 1.

**Reducing the exponent mod $n$ instead of mod $\varphi(n)$.** To compute $7^{2026} \bmod 100$ reduce $2026$ modulo $\varphi(100) = 40$, not modulo 100.

**Forgetting to compute $\varphi(n)$ correctly.** $\varphi(100) = 100\cdot\tfrac12\cdot\tfrac45 = 40$, not 99.

**Thinking the order always equals $\varphi(n)$.** It only *divides* $\varphi(n)$: $\operatorname{ord}_{15}(2) = 4$ while $\varphi(15) = 8$.
```

**Quick Check 1.** Compute $\varphi(21)$ and say what $a^{\varphi(21)} \bmod 21$ equals for $a = 2$.

**Quick Check 2.** Why is $\operatorname{ord}_{11}(3) \ne 10$? (Compute $3^5 \bmod 11$.)

```{admonition} Answers to Quick Checks
:class: dropdown
**1.** $\varphi(21) = 2\cdot 6 = 12$, and $2^{12} \equiv 1 \pmod{21}$ since $\gcd(2, 21) = 1$. (Check: $2^6 = 64 = 3\cdot 21 + 1$, so even $2^6 \equiv 1$.)

**2.** $3^5 = 243 = 22\cdot 11 + 1 \equiv 1 \pmod{11}$, so the order is 5 (it divides 10), not 10.
```

## 4.4.4 Do it by hand

**Example 4.4.1 (Last two digits).** Find the last two digits of $7^{2026}$, i.e., $7^{2026} \bmod 100$. $\gcd(7, 100) = 1$ and $\varphi(100) = 40$. $2026 = 40\cdot 50 + 26$, so $7^{2026} \equiv 7^{26}$. Now $7^2 = 49$, $7^4 = 2401 \equiv 1 \pmod{100}$, so $7^{26} = (7^4)^6\cdot 7^2 \equiv 49$. The last two digits are 49. (Here the true order of 7 is 4, a divisor of 40.)

**Example 4.4.2.** Find $3^{1000} \bmod 1000$. $\varphi(1000) = 400$ and $\gcd(3, 1000) = 1$. $1000 = 2\cdot 400 + 200$, so $3^{1000} \equiv 3^{200}$. Compute by repeated squaring modulo 1000: $3^2 = 9$, $3^4 = 81$, $3^8 = 6561 \equiv 561$, $3^{16} \equiv 561^2 = 314721 \equiv 721$, $3^{32} \equiv 721^2 = 519841 \equiv 841$, $3^{64} \equiv 841^2 = 707281 \equiv 281$, $3^{128} \equiv 281^2 = 78961 \equiv 961$. Since $200 = 128 + 64 + 8$: $3^{200} \equiv 961\cdot 281\cdot 561$. $961\cdot 281 = 270041 \equiv 41$, and $41\cdot 561 = 23001 \equiv 1$. So $3^{1000} \equiv 1 \pmod{1000}$ (in fact the order of 3 modulo 1000 is 100, a divisor of 400).

**Example 4.4.3 (Inverse modulo a composite).** Find the inverse of 7 modulo 30. $\varphi(30) = 8$, so $7^{-1} \equiv 7^7 \pmod{30}$. $7^2 = 49 \equiv 19$, $7^4 \equiv 361 \equiv 1$, so $7^7 = 7^4\cdot 7^2\cdot 7 \equiv 19\cdot 7 = 133 \equiv 13$. Check: $7\cdot 13 = 91 = 3\cdot 30 + 1$. ✓

**Example 4.4.4 (Order test).** Is 2 a primitive root modulo 13? $13 - 1 = 12 = 2^2\cdot 3$, so test $2^{12/2} = 2^6 = 64 \equiv 12 \not\equiv 1$ and $2^{12/3} = 2^4 = 16 \equiv 3 \not\equiv 1$. Both tests pass, so $\operatorname{ord}_{13}(2) = 12$. For 3 modulo 13: $3^3 = 27 \equiv 1$, so $3^{12/3} \equiv 1$ and the order is smaller (it is 3).

## 4.4.5 Counterexamples and flawed proofs

```{admonition} Where is the error?
A student computes: *"$2^{100} \bmod 15$: $\varphi(15) = 8$ and $100 = 8\cdot 12 + 4$, so $2^{100} \equiv 2^4 = 16 \equiv 1$; but also $2^{100} \bmod 12$: $\varphi(12) = 4$ and $100 \equiv 0 \pmod 4$, so $2^{100} \equiv 1 \pmod{12}$."*

**What is wrong?** The first computation is fine ($\gcd(2, 15) = 1$). The second is not: $\gcd(2, 12) = 2$, so Euler's theorem does not apply. In fact $2^{100}$ is divisible by 4, so $2^{100} \bmod 12 \in \{0, 4, 8\}$, and a direct computation gives $2^{100} \equiv 4 \pmod{12}$.
```

**Is it true?** "$\operatorname{ord}_n(a) = \varphi(n)$ for every $a$ coprime to $n$." False: $\operatorname{ord}_{15}(2) = 4 \ne 8$; the order only divides $\varphi(n)$.

**Is it true?** "If $a^{n-1} \equiv 1 \pmod n$ then $a^{\varphi(n)} \equiv 1 \pmod n$." True for $\gcd(a, n) = 1$: by Lemma 4.3.4, $\operatorname{ord}_n(a)$ divides both $n - 1$ and $\varphi(n)$, hence divides $\gcd(n - 1, \varphi(n))$, and so $a^{\gcd(n-1, \varphi(n))} \equiv 1$. This is a useful extra test for compositeness: if $a^{\gcd(n-1, \varphi(n))} \not\equiv 1 \pmod n$ for some $a$ coprime to $n$, then $n$ is composite.

## 4.4.6 Now do it in Python

```python
import math
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def phi(n):
    return sum(1 for k in range(1, n + 1) if math.gcd(k, n) == 1)

def order(a, n):
    """Smallest k >= 1 with a^k = 1 (mod n); requires gcd(a, n) = 1."""
    k, x = 1, a % n
    while x != 1 % n:
        x = x * a % n
        k += 1
    return k

print("7^2026 mod 100 =", pow(7, 2026, 100), "| 3^1000 mod 1000 =", pow(3, 1000, 1000), "| 7^-1 mod 30 =", pow(7, -1, 30))
print("2^4 mod 8 =", pow(2, 4, 8), "(Euler fails when gcd > 1) | 2^100 mod 12 =", pow(2, 100, 12))
print("ord_13(2) =", order(2, 13), "| ord_13(3) =", order(3, 13), "| ord_15(2) =", order(2, 15), "| phi(15) =", phi(15))

# Euler's theorem for all n <= 300 and all a coprime to n; and ord | phi
ok_euler = ok_div = total = 0
for n in range(2, 301):
    f = phi(n)
    for a in range(1, n):
        if math.gcd(a, n) == 1:
            total += 1
            ok_euler += pow(a, f, n) == 1
            ok_div += f % order(a, n) == 0
print("pairs (a, n), n <= 300, a coprime to n:", total, "| Euler holds:", ok_euler, "| ord divides phi:", ok_div)
```

Euler's theorem holds in all of the 27,397 coprime pairs $(a, n)$ with $2 \le n \le 300$, and $\operatorname{ord}_n(a)$ divides $\varphi(n)$ in every one of them. The hand answers check out: $7^{2026} \equiv 49 \pmod{100}$, $3^{1000} \equiv 1 \pmod{1000}$, $7^{-1} \equiv 13 \pmod{30}$.

**Park–Miller has the longest possible period.**

```python
m, a = 2**31 - 1, 16807
factors = [2, 3, 7, 11, 31, 151, 331]                       # distinct primes of m - 1
print("m - 1 = 2 * 3^2 * 7 * 11 * 31 * 151 * 331:", m - 1 == 2 * 3**2 * 7 * 11 * 31 * 151 * 331)
print("m is prime:", all(m % q for q in range(2, int(m**0.5) + 1) if q == 2 or q % 2))
print("a^((m-1)/q) != 1 for every q:", [pow(a, (m - 1) // q, m) != 1 for q in factors])
print("so ord_m(a) = m - 1 =", m - 1)
```

Every one of the seven tests passes, so by Theorem 4.4.4 the multiplier 16807 has order $2^{31} - 2 = 2147483646$ modulo the prime $2^{31} - 1$: starting from any seed from 1 to $2^{31} - 2$, the generator of Lecture 3.4 visits every nonzero residue before repeating. (The primality of $2^{31} - 1$ was established in Lecture 3.4.)

## 4.4.7 Data science connection

A multiplicative generator $x \mapsto ax \bmod m$ is the simplest source of reproducible pseudo-random streams, and its period from a seed coprime to $m$ is exactly the order of $a$ modulo $m$. By Euler's theorem that order divides $\varphi(m)$, so $\varphi(m)$ is the best a multiplier can do. How close do real multipliers come?

The data is **real**: the multipliers of the published generators from Lecture 4.1 (file `lcg_parameters_in_use.xlsx`). The moduli reach $2^{64}$, far too large for the brute-force `order` function, so we use the order test of Theorem 4.4.4 in reverse: start from $k = \varphi(m)$ and divide out each prime $q$ of $k$ as long as $a^{k/q} \equiv 1 \pmod m$. First we check the fast method against brute force:

```python
def factorize(n):
    f, d = {}, 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1; n //= d
        d += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f

def phi_f(n):
    out = 1
    for p, e in factorize(n).items():
        out *= p ** (e - 1) * (p - 1)
    return out

def fast_order(a, m):
    """Order of a mod m: start from phi(m) and remove prime factors while a^(k/q) = 1."""
    k = phi_f(m)
    for q in factorize(k):
        while k % q == 0 and pow(a, k // q, m) == 1:
            k //= q
    return k

small = [(a_, m_) for m_ in range(2, 200) for a_ in range(1, m_) if math.gcd(a_, m_) == 1]
print("fast_order equals brute-force order on all", len(small), "pairs with m < 200:",
      all(fast_order(a_, m_) == order(a_, m_) for a_, m_ in small))
```

<!-- output: gen_check -->
```text
fast_order equals brute-force order on all 12151 pairs with m < 200: True
```

Now the published multipliers (one row per distinct pair $(m, a)$):

```python
gens = pd.read_excel("../data/lcg_parameters_in_use.xlsx", sheet_name="generators", dtype=str)
for col in ["modulus", "multiplier", "increment"]:
    gens[col] = gens[col].apply(int)
gen = gens.drop_duplicates(["modulus", "multiplier"]).copy()
gen["coprime"] = [math.gcd(a_, m_) == 1 for a_, m_ in zip(gen.multiplier, gen.modulus)]
gen["phi"] = gen.modulus.apply(phi_f)
gen["order"] = [fast_order(a_, m_) for a_, m_ in zip(gen.multiplier, gen.modulus)]
gen["order_over_phi"] = gen.order / gen.phi
print("distinct (modulus, multiplier) settings:", len(gen), "| all coprime:", bool(gen.coprime.all()),
      "| order divides phi in all:", bool((gen.phi % gen.order == 0).all()))
show = gen[["source", "modulus_formula", "multiplier", "order_over_phi"]].copy()
show["source"] = show.source.str.slice(0, 32)
print(show.sort_values("order_over_phi", ascending=False).to_string(index=False))
```

<!-- output: gen_orders -->
```text
distinct (modulus, multiplier) settings: 17 | all coprime: True | order divides phi in all: True
                          source modulus_formula          multiplier  order_over_phi
               ZX81, ZX Spectrum        2^16 + 1                  75        1.000000
Apple CarbonLib, C++11 minstd_ra        2^31 - 1               16807        1.000000
               C++11 minstd_rand        2^31 - 1               48271        1.000000
             glibc (used by GCC)            2^31          1103515245        0.500000
        Numerical Recipes ranqd1            2^32             1664525        0.500000
  Borland Delphi, Virtual Pascal            2^32           134775813        0.500000
    Microsoft Visual/Quick C/C++            2^31              214013        0.500000
Microsoft Visual Basic (6 and ea            2^24          1140671485        0.500000
                   Borland C/C++            2^31            22695477        0.500000
Java java.util.Random, POSIX [ln            2^48         25214903917        0.500000
    rsixfour.c (MMIX Supplement)            2^64 6364136223846793005        0.500000
                          Newlib            2^63 6364136223846793005        0.500000
       VMS MTH$RANDOM, old glibc            2^32               69069        0.500000
         RANDU (formerly common)            2^31               65539        0.500000
 RtlUniform (Windows Native API)        2^31 - 1          2147483629        0.333333
                         random0       2^3 * 7^5                8121        0.041667
            cc65 rand (original)            2^32            16843009        0.007812
```

**Reading the result.** The order divides $\varphi(m)$ in every case, as Euler's theorem requires. Only the three generators with a *prime* modulus ($2^{16} + 1 = 65537$ and $2^{31} - 1$) reach the full $\varphi(m)$, and those are exactly the multiplicative ($c = 0$) designs: the ZX81 and the two MINSTD generators. Every power-of-2 modulus stops at exactly half. That is not bad design; it is a theorem, which the data suggests and a quick computation supports:

```python
p2 = gen[[m_ & (m_ - 1) == 0 for m_ in gen.modulus]]
print("power-of-2 moduli:", len(p2), "| largest order/phi among them:", float(p2.order_over_phi.max()))
for k in range(3, 13):
    m_ = 2 ** k
    print(f"m = 2^{k:<2}: largest order of any odd a = {max(order(a_, m_) for a_ in range(1, m_, 2)):5d} | phi = {m_ // 2}")
```

<!-- output: pow2_rule -->
```text
power-of-2 moduli: 12 | largest order/phi among them: 0.5
m = 2^3 : largest order of any odd a =     2 | phi = 4
m = 2^4 : largest order of any odd a =     4 | phi = 8
m = 2^5 : largest order of any odd a =     8 | phi = 16
m = 2^6 : largest order of any odd a =    16 | phi = 32
m = 2^7 : largest order of any odd a =    32 | phi = 64
m = 2^8 : largest order of any odd a =    64 | phi = 128
m = 2^9 : largest order of any odd a =   128 | phi = 256
m = 2^10: largest order of any odd a =   256 | phi = 512
m = 2^11: largest order of any odd a =   512 | phi = 1024
m = 2^12: largest order of any odd a =  1024 | phi = 2048
```

For $m = 2^k$ with $k \ge 3$, no odd number has order $\varphi(2^k) = 2^{k-1}$; the best possible is $2^{k-2}$, and the designers of glibc, Java and RANDU all reached it. Lecture 6.5 proves exactly which moduli have an element of order $\varphi(m)$. (For the generators with $c \neq 0$, Lecture 4.1 showed that the increment lifts the period to the full $m$; the order of $a$ alone is not their period.) Two settings stand out at the bottom: `RtlUniform`'s multiplier has order $\varphi(m)/3$, which is the period asked about in Exercise 20 of Lecture 4.1, and two others reach only a small fraction of $\varphi(m)$ (Exercise 19).

![Figure 4.4](figures/fig_4_4_orders.png)

*Figure 4.4. Left: the order of each published multiplier as a fraction of $\varphi(m)$ (it is always $1/k$ for some integer $k$, since the order divides $\varphi(m)$). Right: for $m = 2^k$, the largest order of any odd number is $2^{k-2}$, half of $\varphi(2^k)$.*

**Looking ahead.** Lecture 4.5 turns Fermat and Euler into primality tests, and Lecture 4.6 uses Euler's theorem to build RSA.

## 4.4.8 Exercises

### Quick Check

1. Compute $\varphi(n)$ for $n = 9, 14, 20$.
2. State Euler's theorem, including its hypothesis.
3. What is $\operatorname{ord}_7(2)$?
4. True or false: $\operatorname{ord}_n(a)$ always divides $\varphi(n)$ when $\gcd(a, n) = 1$.

### Basic Practice

5. Find the last two digits of $3^{400}$ and of $9^{101}$.
6. Compute $5^{-1} \bmod 24$ using Euler's theorem, then solve $5x \equiv 7 \pmod{24}$.
7. Find the orders of 2, 3, 4, 5, 6 modulo 7. Which are primitive roots?
8. Compute $\operatorname{ord}_{20}(3)$ and $\operatorname{ord}_{20}(7)$ and compare with $\varphi(20)$.

### Intermediate Practice

9. Prove Lemma 4.4.2 for $n = 10$ and $a = 3$ by listing $3\cdot 1, 3\cdot 3, 3\cdot 7, 3\cdot 9$ modulo 10.
10. Prove that if $\gcd(a, n) = 1$ then the congruence $ax \equiv b \pmod n$ has the solution $x \equiv a^{\varphi(n) - 1}b$.
11. Prove that if $\gcd(m, n) = 1$ then $m^{\varphi(n)} + n^{\varphi(m)} \equiv 1 \pmod{mn}$.
12. Prove that $\operatorname{ord}_n(a^k) = \operatorname{ord}_n(a)/\gcd(k, \operatorname{ord}_n(a))$ in the special case $k = 2$ and $\operatorname{ord}_n(a)$ odd.

### Conceptual Understanding

13. **Valid or invalid?** "Since $\varphi(12) = 4$, $5^{4} \equiv 1 \pmod{12}$ and $2^{4} \equiv 1 \pmod{12}$." Find the error.
14. **Counterexample or proof?** "If $a^{k} \equiv 1 \pmod n$ then $k$ is a multiple of $\varphi(n)$." Decide.
15. **Is it true?** "If $\gcd(a, n) = 1$ and $a^k \equiv 1 \pmod n$, then $\operatorname{ord}_n(a) \mid k$." Prove it or find a counterexample.
16. **Is it true?** "$\operatorname{ord}_p(a) = p - 1$ for exactly $\varphi(p-1)$ values of $a$ modulo a prime $p$." Test $p = 7$ and $p = 13$.

### Python Practice

17. Write `last_two_digits(a, e)` and verify it against `pow(a, e, 100)` for 50 random pairs with $\gcd(a, 10) = 1$ by also computing via $e \bmod 40$.
18. For every prime $p < 100$ find the smallest primitive root, using the order test of Theorem 4.4.4, and compare with brute-force `order(a, p) == p - 1`.
19. Using `lcg_parameters_in_use.xlsx`, list the five published multipliers with the smallest ratio $\operatorname{ord}/\varphi$ and explain the two smallest. (Hint: write the cc65 multiplier in hexadecimal, and factor the random0 modulus $134456$.)
20. For each odd $n \le 2000$ compute $\gcd(n - 1, \varphi(n))$ and count how many composites $n$ pass $2^{\gcd(n-1,\varphi(n))} \equiv 1 \pmod n$ (and are odd).

### Visualization Practice

21. For $m = 17$, plot $(k, 3^k \bmod 17)$ and $(k, 4^k \bmod 17)$ for $k = 0, \dots, 40$. Compare the periods with the orders.

### Challenge

22. Prove that $\varphi(n)$ is divisible by $\operatorname{ord}_n(a)$ for every $a$ coprime to $n$, and that $\operatorname{ord}_n(a)$ divides $\operatorname{lcm}$ of $\varphi(p_i^{e_i})$ over the prime powers dividing $n$.
23. Prove that a Carmichael number is squarefree. (Hint: if $p^2 \mid n$, use a number $a$ with $\operatorname{ord}_{p^2}(a) = p(p-1)$ from Lecture 6.5, or argue directly that $(1 + p)^{n-1} \equiv 1 + (n-1)p \pmod{p^2}$.)

### Hints and Solutions

```{admonition} Solutions to Quick Check
:class: dropdown
1. $\varphi(9) = 6$, $\varphi(14) = 6$, $\varphi(20) = 8$.
2. If $\gcd(a, n) = 1$ then $a^{\varphi(n)} \equiv 1 \pmod n$.
3. $2^3 = 8 \equiv 1 \pmod 7$, so the order is 3.
4. True.
```

```{admonition} Solutions to Basic Practice
:class: dropdown
5. $\varphi(100) = 40$, so $3^{400} = (3^{40})^{10} \equiv 1$: last two digits 01. $9^{101}$: $101 = 2\cdot 40 + 21$, so $9^{101} \equiv 9^{21}$; $9^{2} = 81$, $9^{4} = 6561 \equiv 61$, $9^{5} \equiv 61\cdot 9 = 549 \equiv 49$, $9^{10} \equiv 49^2 = 2401 \equiv 1$, so $9^{21} = 9^{20}\cdot 9 \equiv 9$. Last two digits: 09.
6. $\varphi(24) = 8$, $5^{-1} \equiv 5^7$. $5^2 = 25 \equiv 1 \pmod{24}$, so $5^7 = (5^2)^3\cdot 5 \equiv 5$. Check $5\cdot 5 = 25 \equiv 1$. So $x \equiv 5\cdot 7 = 35 \equiv 11 \pmod{24}$.
7. $\operatorname{ord}_7$: $2 \to 3$, $3 \to 6$, $4 \to 3$, $5 \to 6$, $6 \to 2$. Primitive roots: 3 and 5.
8. $\varphi(20) = 8$. $3^1 = 3, 3^2 = 9, 3^3 = 27 \equiv 7, 3^4 \equiv 21 \equiv 1$: order 4. $7^2 = 49 \equiv 9$, $7^3 \equiv 63 \equiv 3$, $7^4 \equiv 21 \equiv 1$: order 4. Both are half of $\varphi(20)$.
```

```{admonition} Solutions to Intermediate Practice
:class: dropdown
9. $3, 9, 21 \equiv 1, 27 \equiv 7$: the set $\{3, 9, 1, 7\}$ is $\{1, 3, 7, 9\}$ in another order.
10. Multiply $ax \equiv b$ by $a^{\varphi(n) - 1}$: $a^{\varphi(n)}x \equiv x \equiv a^{\varphi(n)-1}b$.
11. Modulo $m$: $m^{\varphi(n)} \equiv 0$ and $n^{\varphi(m)} \equiv 1$ (Euler, $\gcd(n, m) = 1$), so the sum is $\equiv 1$. Modulo $n$: the same with roles swapped. By the CRT the sum is $\equiv 1 \pmod{mn}$.
12. If $k_0 = \operatorname{ord}_n(a)$ is odd, then $(a^2)^j \equiv 1$ iff $k_0 \mid 2j$ iff $k_0 \mid j$ (as $\gcd(k_0, 2) = 1$), so the order of $a^2$ is $k_0$.
```

```{admonition} Solutions to Conceptual Understanding
:class: dropdown
13. $\gcd(2, 12) = 2$, so Euler's theorem does not apply to $2$. Indeed $2^4 = 16 \equiv 4 \pmod{12}$. For 5, $5^4 = 625 = 52\cdot 12 + 1$, fine.
14. False in general: the order divides $\varphi(n)$, and $a^k \equiv 1$ means $\operatorname{ord} \mid k$. Counterexample: $a = 4$, $n = 7$, $k = 3$: $4^3 = 64 \equiv 1$ but $3$ is not a multiple of $\varphi(7) = 6$. The correct statement is that $\operatorname{ord}_n(a) \mid k$.
15. True; this is Lemma 4.3.4.
16. For $p = 7$: primitive roots are 3 and 5, which is $\varphi(6) = 2$. For $p = 13$: the primitive roots are 2, 6, 7, 11, which is $\varphi(12) = 4$. So it holds in these cases (it holds for every prime, as Lecture 6.5 proves).
```

```{admonition} Hints for Python, Visualization, and Challenge problems
:class: dropdown
**17.** `pow(a, e % 40, 100) == pow(a, e, 100)` holds when $\gcd(a, 100) = 1$; sample $a$ with `math.gcd(a, 100) == 1`.

**18.** For each prime $p$, loop $a = 2, 3, \dots$ and apply the test `all(pow(a, (p-1)//q, p) != 1 for q in prime_factors(p-1))`. Compare with `order(a, p) == p - 1`.

**19.** Sort by `order_over_phi`. Our run gives:

<!-- output: ex19 -->
```text
cc65 rand (original)           m = 2^32      a mod 8 = 1 | order/phi = 0.0078
random0                        m = 2^3 * 7^5 a mod 8 = 1 | order/phi = 0.0417
RtlUniform (Windows Native API m = 2^31 - 1  a mod 8 = 5 | order/phi = 0.3333
Numerical Recipes ranqd1       m = 2^32      a mod 8 = 5 | order/phi = 0.5000
Microsoft Visual/Quick C/C++   m = 2^31      a mod 8 = 5 | order/phi = 0.5000
```

The cc65 multiplier is $16843009 = \texttt{0x01010101} = 1 + 2^8 + 2^{16} + 2^{24}$, so $a \equiv 1 \pmod{2^8}$, and powers of a number that is $1$ modulo $2^8$ reach 1 modulo $2^{32}$ very quickly: the order is only $2^{24}$, which is $1/128$ of $\varphi(2^{32}) = 2^{31}$. For random0, $m = 2^3\cdot 7^5$ is not a prime power, and the order modulo $m$ is the lcm of the orders modulo $2^3$ and $7^5$ (by the CRT), which is far below $\varphi(m)$.

**20.** Use `pow(2, math.gcd(n - 1, phi(n)), n) == 1` for odd composite $n$. This test is at least as strong as the base-2 Fermat test. For odd composites up to 2000, the same seven pass both tests (341, 561, 645, 1105, 1387, 1729, 1905), and none below 100 passes either. So for base 2 the gcd version gives no extra power in this range.

**21.** The period of $3^k \bmod 17$ is 16 (3 is a primitive root); for $4^k \bmod 17$ the period is 4 because $4^2 = 16 \equiv -1$, so $4^4 \equiv 1$.

**22.** The first part is Lemma 4.3.4 with Euler's theorem. For the second, the CRT gives $a^k \equiv 1 \pmod n$ iff $a^k \equiv 1$ modulo every prime power $p_i^{e_i}$ dividing $n$; each such condition holds when $\operatorname{ord}_{p_i^{e_i}}(a) \mid k$, and the order modulo $p_i^{e_i}$ divides $\varphi(p_i^{e_i})$.

**23.** Write $n = p^e r$ with $e \ge 2$ and $p \nmid r$. By the CRT choose $a$ with $a \equiv 1 + p \pmod{p^e}$ and $a \equiv 1 \pmod r$; then $\gcd(a, n) = 1$. The binomial theorem gives $(1 + p)^{n-1} \equiv 1 + (n-1)p \equiv 1 - p \pmod{p^2}$, because $p \mid n$. So $a^{n-1} \not\equiv 1 \pmod{p^2}$, hence not modulo $n$, and $n$ is not a Carmichael number.
```

## 4.4.9 Summary

The residues coprime to $n$ are closed under multiplication, and multiplying them all by a unit $a$ only rearranges them. Cancelling their product gives **Euler's theorem**, $a^{\varphi(n)} \equiv 1 \pmod n$ for $\gcd(a, n) = 1$, which lets us reduce exponents modulo $\varphi(n)$ and find inverses as $a^{\varphi(n)-1}$. The order of $a$ divides $\varphi(n)$; for a prime modulus $p$ it equals $p - 1$ exactly when $a^{(p-1)/q} \not\equiv 1$ for every prime $q \mid p - 1$ (the order test). This explains why the Park–Miller multiplier 16807 cycles through all $2^{31} - 2$ nonzero residues, while among 17 real published multipliers only the three with a prime modulus reach $\varphi(m)$, and every power-of-2 modulus stops at exactly $\varphi(m)/2$, the best possible there.

```{admonition} Say it out loud
:class: note
In 60 seconds, explain to a classmate how to find the last two digits of $7^{2026}$ and why the exponent can be reduced modulo 40. Use the words "coprime" and "totient".
```

*Parallel reading:* Burton, *Elementary Number Theory*, Section 7.3 (Euler's Theorem) and Section 8.1 (The Order of an Integer Modulo $n$); Rosen, *Elementary Number Theory and Its Applications*, Section 5.3 (Euler's Theorem) and Section 8.1 (The Order of an Integer and Primitive Roots).
