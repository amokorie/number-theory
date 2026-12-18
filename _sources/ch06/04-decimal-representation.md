# 6.4 Decimal Representation

Long division of $1$ by $7$ gives $0.142857142857\ldots$ and the block $142857$ repeats forever. Long division of $1$ by $4$ stops: $0.25$. Why? In Lecture 6.1 we saw that irrational numbers cannot be written as fractions; in Lecture 6.3 we saw that they have infinite continued fractions. Here we study their *decimal* expansions and, more importantly, the expansions of the **rational** numbers, which are exactly the ones that eventually repeat. The length of the repeating block is a number we already know from Module 4: it is the **order of 10 modulo the denominator**. The same idea works in any base, in particular in base 2, where it explains why the bit stream of a fraction is perfectly predictable. In the data application we exploit that predictability: given the first $2\log_2 P + 1$ bits of the binary expansion of an unknown fraction $a/p$ with $p \le P$, a continued fraction computation recovers $a/p$ exactly.

**Contents**

- 6.4.1 Decimal expansions and long division
- 6.4.2 Rational numbers have eventually periodic expansions, and conversely
- 6.4.3 The length of the period
- 6.4.4 Other bases
- 6.4.5 Do it by hand
- 6.4.6 Counterexamples and flawed proofs
- 6.4.7 Now do it in Python
- 6.4.8 Data science connection
- 6.4.9 Exercises
- 6.4.10 Summary

```{admonition} Objectives for this lecture
**You will understand:**

- that long division generates the digits of $a/b$ and that the remainders determine everything that follows;
- why a real number is rational iff its decimal expansion is eventually periodic;
- why $a/b$ in lowest terms terminates iff $b = 2^\alpha5^\beta$, and why otherwise the length of the repeating block is the order of $10$ modulo the part of $b$ coprime to 10;
- why the period of $1/p$ divides $p - 1$, with equality exactly when 10 is a primitive root modulo $p$ (a full-reptend prime);
- that the same statements hold in any base $g$ with 10 replaced by $g$, in particular binary.

**You will be able to:**

- compute decimal expansions of fractions by long division and find the pre-period and the period;
- convert a repeating decimal to a fraction;
- write two-column proofs of the periodicity theorem and the period-length theorem;
- compute the period of $a/b$ in any base in Python as an order of the base modulo $b'$;
- recover an unknown fraction $a/p$ from the first $2\log_2 P + 1$ bits of its binary expansion and explain why a rational bit stream is not random.
```

## 6.4.1 Decimal expansions and long division

Let $0 \le x < 1$. The decimal digits of $x$ are produced by: $r_0 = x$ and

$$d_i = \lfloor 10\,r_{i-1} \rfloor, \qquad r_i = 10\,r_{i-1} - d_i \in [0, 1).$$

Then $x = 0.d_1d_2d_3\ldots = \sum_{i \ge 1} d_i10^{-i}$. For a fraction $x = a/b$ with $0 \le a < b$, write $r_i = \rho_i/b$ with integer remainders $\rho_i \in \{0, 1, \dots, b-1\}$. Then

$$\rho_0 = a, \qquad d_i = \left\lfloor \frac{10\rho_{i-1}}{b} \right\rfloor, \qquad \rho_i = 10\rho_{i-1} \bmod b, \qquad\text{so}\quad \rho_i \equiv 10^i a \pmod b.$$

This is exactly long division: "bring down a 0, divide, keep the remainder". The digit string from position $i + 1$ on is the expansion of $\rho_i/b$.

**Convention.** A terminating decimal such as $0.5$ also equals $0.4999\ldots$; we always use the expansion produced by the algorithm, which never ends in all 9s. (The identity $0.\overline{9} = 1$ follows from $9\sum_{i\ge 1} 10^{-i} = 1$.)

**Example 6.4.1.** $1/7$: $\rho_0 = 1$; $10 \to d = 1, \rho = 3$; $30 \to 4, 2$; $20 \to 2, 6$; $60 \to 8, 4$; $40 \to 5, 5$; $50 \to 7, 1$; and $\rho_6 = 1 = \rho_0$, so the digits repeat: $1/7 = 0.\overline{142857}$.

## 6.4.2 Rational numbers have eventually periodic expansions, and conversely

```{admonition} Theorem 6.4.1 (Rational $\Leftrightarrow$ eventually periodic decimal)
A real number is rational if and only if its decimal expansion is eventually periodic (terminating expansions count, with repeating block $\overline{0}$).
```

*Two-column proof ($\Rightarrow$).* Let $x = a/b$, $0 \le a < b$.

| Step | Statement | Reason |
|---|---|---|
| 1 | The remainders $\rho_0, \rho_1, \dots$ all lie in $\{0, 1, \dots, b - 1\}$ | Remainders of division by $b$ |
| 2 | Among $\rho_0, \dots, \rho_b$ ($b + 1$ numbers) two are equal: $\rho_i = \rho_j$ with $i < j$ | Pigeonhole principle |
| 3 | The next remainder and digit depend only on the current remainder | $\rho_{k+1} = 10\rho_k \bmod b$, $d_{k+1} = \lfloor 10\rho_k/b\rfloor$ |
| 4 | So $\rho_{i+t} = \rho_{j+t}$ and $d_{i+t+1} = d_{j+t+1}$ for all $t \ge 0$ | Induction on $t$ using Step 3 |
| 5 | The digits repeat from position $i + 1$ on, with a period of at most $j - i \le b$ | Step 4 |

*Two-column proof ($\Leftarrow$).*

| Step | Statement | Reason |
|---|---|---|
| 1 | Suppose $x = 0.c_1\ldots c_k\overline{d_1\ldots d_m}$ | Eventually periodic |
| 2 | Let $y = 10^kx - C$ where $C = \overline{c_1\ldots c_k}$ is the integer with those digits; then $y = 0.\overline{d_1\ldots d_m}$ | Shift the decimal point $k$ places |
| 3 | $10^my - y = D$ where $D$ is the integer $\overline{d_1\ldots d_m}$ | Shifting by $m$ places lines up the repeating blocks |
| 4 | $y = D/(10^m - 1)$ | Solve |
| 5 | $x = (C + y)/10^k = \dfrac{C(10^m - 1) + D}{10^k(10^m - 1)}$ is a quotient of integers | Steps 2 to 4 |

**Consequence.** To prove a number irrational it suffices to show its decimal expansion is **not** eventually periodic (for example Liouville's number, Exercise 6.1.23, or $0.101001000100001\ldots$ with ever longer blocks of zeros).

## 6.4.3 The length of the period

```{admonition} Theorem 6.4.2 (Purely periodic expansions)
Let $0 < a < b$ with $\gcd(a, b) = 1$ and $\gcd(b, 10) = 1$. Then the decimal expansion of $a/b$ is purely periodic, and the length of its shortest repeating block is $\operatorname{ord}_b(10)$, the least $m \ge 1$ with $10^m \equiv 1 \pmod b$.
```

*Two-column proof.*

| Step | Statement | Reason |
|---|---|---|
| 1 | $\rho_i \equiv 10^ia \pmod b$ with $0 \le \rho_i < b$ | Section 6.4.1 |
| 2 | $\rho_i = \rho_0$ iff $10^ia \equiv a \pmod b$ | Step 1 |
| 3 | iff $10^i \equiv 1 \pmod b$ | $\gcd(a, b) = 1$, so $a$ can be cancelled |
| 4 | So the remainder sequence returns to $\rho_0 = a$ for the first time at $i = m = \operatorname{ord}_b(10)$ (this order exists because $\gcd(10, b) = 1$, Lecture 4.4) | Steps 2 and 3 |
| 5 | The tail of the expansion after position $i$ is the expansion of $\rho_i/b$ | Section 6.4.1 |
| 6 | Two tails are equal iff the fractions $\rho_i/b$ and $\rho_j/b$ are equal (the algorithm never produces an expansion ending in all 9s, so equal digit strings mean equal numbers) | Uniqueness of the algorithmic expansion |
| 7 | So the digit sequence has period $m$ from the first digit on, and no smaller period $m' < m$ (it would give $\rho_{m'} = \rho_0$, contradicting Step 4) | Steps 4 to 6 |

**Consequences.** (a) The period divides $\varphi(b)$ (Euler's theorem, Lecture 4.4), and for a prime $p \ne 2, 5$ the period of $1/p$ divides $p - 1$ (Fermat). (b) The period is exactly $p - 1$ if and only if 10 is a **primitive root** modulo $p$; such primes are called **full-reptend primes**: $7, 17, 19, 23, 29, 47, 59, 61, 97, \dots$ The block of $1/7$, $142857$, is a "cyclic number": multiplying it by $1, 2, \dots, 6$ permutes its digits cyclically (since the remainders $\rho_i$ run through all of $1, \dots, 6$).

```{admonition} Theorem 6.4.3 (General denominators)
Let $a/b$ be in lowest terms, $b = 2^\alpha5^\beta b'$ with $\gcd(b', 10) = 1$. Then the expansion of $a/b$ is eventually periodic with **pre-period** $t = \max(\alpha, \beta)$ (the number of digits before the repetition starts) and **period** $\operatorname{ord}_{b'}(10)$. In particular $a/b$ terminates iff $b' = 1$, i.e., iff $b = 2^\alpha5^\beta$.
```

*Proof.* Put $t = \max(\alpha, \beta)$. Then $10^t\cdot\dfrac ab = \dfrac{a\cdot 2^{t-\alpha}5^{t-\beta}}{b'}$ is an integer $N$ plus a fraction $a'/b'$ with $\gcd(a', b') = 1$ (or $a' = 0$ if $b' = 1$). The digits of $a/b$ after position $t$ are the digits of $a'/b'$, which are purely periodic with period $\operatorname{ord}_{b'}(10)$ by Theorem 6.4.2 (or terminate if $b' = 1$). That the pre-period cannot be shorter than $t$ is Exercise 12. $\blacksquare$

## 6.4.4 Other bases

Everything above works with 10 replaced by any integer base $g \ge 2$. The expansion of $a/b$ in base $g$ is eventually periodic, it **terminates iff every prime factor of $b$ divides $g$**, and for $\gcd(b, g) = 1$ the period is $\operatorname{ord}_b(g)$. In base 2, a fraction terminates iff its reduced denominator is a power of 2 (this is the representability criterion of Lecture 6.1), and for odd $b$ the period of the bit stream of $a/b$ is $\operatorname{ord}_b(2)$.

## 6.4.5 Do it by hand

**Example 6.4.2.** $\tfrac{3}{11}$: $\rho_0 = 3$; $30 = 2\cdot 11 + 8$, $d_1 = 2$, $\rho_1 = 8$; $80 = 7\cdot 11 + 3$, $d_2 = 7$, $\rho_2 = 3 = \rho_0$. So $3/11 = 0.\overline{27}$, period $2 = \operatorname{ord}_{11}(10)$ ($10^2 = 100 = 9\cdot 11 + 1$).

**Example 6.4.3 (pre-period).** $\tfrac{1}{12}$: $12 = 2^2\cdot 3$, $b' = 3$, $t = 2$, period $\operatorname{ord}_3(10) = 1$. Indeed $1/12 = 0.08\overline{3}$.

**Example 6.4.4 (back to a fraction).** $x = 0.1\overline{6}$: $10x = 1.\overline{6}$ and $100x = 16.\overline{6}$, so $90x = 15$, $x = 1/6$. And $0.\overline{142857} = 142857/999999 = 1/7$.

**Example 6.4.5 (period length without dividing).** Period of $1/13$: $10^1 = 10$, $10^2 \equiv 9$, $10^3 \equiv 12 \equiv -1$, so $10^6 \equiv 1$ and the order is $6$ (not 12; the order divides 12 and $10^3 \equiv -1$ rules out 1, 2, 3, 4). So $1/13 = 0.\overline{076923}$ and $13$ is not full-reptend.

**Example 6.4.6.** Terminates? $\tfrac{7}{40}$: $40 = 2^35$, yes, $7/40 = 0.175$. $\tfrac{7}{30}$: $30 = 2\cdot 3\cdot 5$, $b' = 3$, no: $7/30 = 0.2\overline{3}$.

```{admonition} Common Mistakes
:class: warning
**Reading the period off the denominator.** The period of $1/n$ is $\operatorname{ord}_n(10)$, not $n - 1$ in general ($1/13$ has period 6).

**Forgetting to reduce first.** $3/12 = 1/4$ terminates; $3/12$ has the "denominator" $12 = 4\cdot 3$ only before cancelling.

**Counting the pre-period wrongly.** The pre-period of $a/b$ is $\max(\alpha, \beta)$, not $\alpha + \beta$.

**Believing $0.\overline{9} < 1$.** $0.\overline{9} = 1$; the two decimal forms $0.5$ and $0.4\overline{9}$ name the same number.

**Believing that a long stretch without repetition proves irrationality.** The period of $1/p$ can be as long as $p - 1$: a fraction with denominator $10^6 + 3$ can show a million digits before repeating.
```

**Quick Check 1.** Does $\tfrac{9}{40}$ terminate? Does $\tfrac{9}{41}$?

**Quick Check 2.** Convert $0.\overline{18}$ to a fraction.

**Quick Check 3.** What is the period of $1/3$ and of $1/9$?

```{admonition} Answers to Quick Checks
:class: dropdown
**1.** $40 = 2^35$: yes ($0.225$). $41$ is prime and not 2 or 5: no (period $\operatorname{ord}_{41}(10) = 5$).

**2.** $18/99 = 2/11$.

**3.** Both have period 1: $0.\overline{3}$ and $0.\overline{1}$.
```

## 6.4.6 Counterexamples and flawed proofs

```{admonition} Where is the error?
A student claims: *"$\tfrac17 = 0.142857\ldots$ has period 6 because 7 has 6 digits after... so the period of $1/n$ is always $n - 1$."*

**What is wrong?** The period of $1/n$ is $\operatorname{ord}_n(10)$, which divides $\varphi(n)$ but is often much smaller. For $n = 3$: period 1, not 2. For $n = 11$: period 2, not 10. For $n = 13$: period 6, not 12. The period equals $n - 1$ only for the full-reptend primes (10 a primitive root).
```

**Is it true?** "If $a/b$ in lowest terms has $\gcd(b, 10) = 1$ then its decimal expansion is purely periodic." True (Theorem 6.4.2); no pre-period appears.

**Is it true?** "The decimal $0.123456789101112131415\ldots$ (concatenating the natural numbers) is rational." False: it is not eventually periodic, because the blocks of digits keep growing and no block repeats forever; by Theorem 6.4.1 it is irrational (Champernowne's constant). We do not give a full proof here.

## 6.4.7 Now do it in Python

```python
import math
import random
from fractions import Fraction
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def is_prime(n):
    return n > 1 and all(n % q for q in range(2, int(n**0.5) + 1))

def mult_order(g, m):
    """Least k >= 1 with g^k = 1 mod m (needs gcd(g, m) = 1)."""
    k, x = 1, g % m
    while x != 1:
        x = x * g % m; k += 1
    return k

def expansion(a, b, base=10):
    """Return (pre-period digits, repeating digits) of a/b in the given base by tracking remainders."""
    seen = {}; digits = []; r = a % b
    while r not in seen and r != 0:
        seen[r] = len(digits)
        r *= base; digits.append(r // b); r %= b
    if r == 0: return digits, []
    s = seen[r]; return digits[:s], digits[s:]

def split_b(b, base=10):
    """b = (primes dividing base)^stuff * b' with gcd(b', base) = 1; return (pre-period length, b')."""
    t = 0; bp = b
    for p in [q for q in range(2, base + 1) if is_prime(q) and base % q == 0]:
        e = 0
        while bp % p == 0: bp //= p; e += 1
        t = max(t, e)
    return t, bp

print("1/7 :", expansion(1, 7), "| 3/11:", expansion(3, 11), "| 1/12:", expansion(1, 12), "| 1/6:", expansion(1, 6), "| 7/40:", expansion(7, 40))
print("1/13:", expansion(1, 13), "| 1/41:", expansion(1, 41), "| 1/101:", expansion(1, 101))
print("repeating blocks to fractions: 0.(142857) =", Fraction(142857, 10**6 - 1), "| 0.1(6) =", Fraction(16 - 1, 90), "| 0.(18) =", Fraction(18, 99))

# Theorem 6.4.3 checked for every reduced a/b with b <= 400 (and a < b), in base 10 and base 2
bad = {10: 0, 2: 0}; checked = 0
for base, bmax in ((10, 400), (2, 120)):
    for b in range(2, bmax + 1):
        for a in range(1, b):
            if math.gcd(a, b) != 1: continue
            pre, rep = expansion(a, b, base); t, bp = split_b(b, base)
            exp_period = 0 if bp == 1 else mult_order(base, bp)
            bad[base] += (len(rep) != exp_period) or (len(pre) > t)
            checked += 1
print("reduced fractions checked:", checked, "| mismatches with Theorem 6.4.3 (period, and pre-period <= t) in base 10, base 2:", bad[10], bad[2])
# exact pre-period: it equals t = max(alpha, beta) for a/b in lowest terms with b' > 1... check separately for base 10
exact_pre = all(len(expansion(a, b)[0]) == split_b(b)[0] for b in range(2, 301) for a in range(1, b) if math.gcd(a, b) == 1 and split_b(b)[1] > 1)
print("pre-period equals max(alpha, beta) whenever the expansion does not terminate (b <= 300):", exact_pre)

full = [p for p in range(3, 200) if is_prime(p) and p not in (5,) and mult_order(10, p) == p - 1]
print("full-reptend primes < 200:", full)
print("period of 1/p divides p-1 for all primes 3 < p < 2000:", all((p - 1) % mult_order(10, p) == 0 for p in range(3, 2000) if is_prime(p) and p != 5))
print("cyclic number 142857 times 1..6:", [142857 * k for k in range(1, 7)])
```

The outputs reproduce the hand work: $1/7 = 0.\overline{142857}$, $3/11 = 0.\overline{27}$, $1/12 = 0.08\overline3$, $1/6 = 0.1\overline6$, $7/40 = 0.175$, and periods $6$, $5$, $4$ for $1/13$, $1/41$, $1/101$. The program checks the period and pre-period rules (Theorem 6.4.3) for every reduced fraction with denominator up to 400 in base 10 and up to 120 in base 2, finds the full-reptend primes below 200, and confirms that the period of $1/p$ divides $p - 1$.

## 6.4.8 Data science connection

**A rational bit stream is predictable.** A *bit generator* based on a fraction produces the binary digits of $a/p$: $x_0 = a$, $x_{i+1} = 2x_i \bmod p$, output bit $b_{i+1} = \lfloor 2x_i/p\rfloor$. For a prime $p$ for which 2 is a primitive root, the period is the maximal $p - 1$ and the output looks irregular. It is a close relative of the multiplicative generators in Lecture 4.4. But it is **not random in a cryptographic sense**, and the continued fraction explains why. Suppose an attacker sees the first $L$ bits, i.e., the number $N = \lfloor 2^La/p \rfloor$, and knows only that $p \le P$ (for example $P = 2^{20}$). The truncated value $X = N/2^L$ satisfies $0 \le a/p - X < 2^{-L}$.

**Uniqueness (as in Lecture 6.2).** Two different fractions with denominators at most $P$ differ by at least $1/P^2$. So if $2^{-L} \le 1/(2P^2)$, i.e., $L \ge 2\log_2 P + 1$, at most one fraction with denominator $\le P$ has a binary expansion beginning with these $L$ bits, and by **Legendre's theorem** (cited, Lecture 6.3: $|X - a/p| < 1/(2p^2)$ implies $a/p$ is a convergent of $X$) it is found among the convergents of $X$. For $P = 2^{20}$ this means $L = 41$ bits. The attack: compute the continued fraction of $X$, take the convergents with denominator $\le P$, and keep the last one whose binary expansion begins with the observed bits.

We test this on 200 random primes $p$ between $2^{15}$ and $2^{20}$ with a random $a$ (simulated), for several numbers of observed bits $L$, and also measure the balance of the bit stream (the share of 1s over one period) for all primes below 400 for which 2 is a primitive root.

```python
def cf_terms(x):
    a, b = x.numerator, x.denominator; t = []
    while b:
        q, r = divmod(a, b); t.append(q); a, b = b, r
    return t
def convergents(t):
    p_prev, q_prev, p, q = 1, 0, t[0], 1; out = [(p, q)]
    for a in t[1:]:
        p_prev, q_prev, p, q = p, q, a * p + p_prev, a * q + q_prev; out.append((p, q))
    return out

def recover(N, L, Pmax):
    X = Fraction(N, 1 << L)
    cands = [(p, q) for p, q in convergents(cf_terms(X)) if q <= Pmax and (p << L) // q == N]
    return Fraction(*cands[-1]) if cands else None

rg = random.Random(6404)
Pmax = 2**20
primes = []
while len(primes) < 200:
    p = rg.randrange(2**15, 2**20) | 1
    if is_prime(p): primes.append(p)
Ls = [20, 30, 36, 40, 41, 42, 46, 50, 60]
succ = []
for L in Ls:
    ok = 0
    for p in primes:
        a = rg.randrange(1, p); N = (a << L) // p
        ok += recover(N, L, Pmax) == Fraction(a, p)
    succ.append(ok / len(primes))
print("observed bits L ->  share of 200 primes recovered exactly:", dict(zip(Ls, succ)))
print("theory: guaranteed for L >= 2 log2(P) + 1 =", 2 * 20 + 1)

bal = []
for p in [q for q in range(3, 400) if is_prime(q) and mult_order(2, q) == q - 1]:
    x, ones = 5 % p or 1, 0
    for _ in range(p - 1):
        x *= 2
        if x >= p: x -= p; ones += 1
    bal.append((p, ones, (p - 1) // 2))
print("primes < 400 with 2 a primitive root:", len(bal), "| one period has exactly (p-1)/2 ones for", sum(o == h for _, o, h in bal), "of them")

fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
ns = [n for n in range(3, 301) if math.gcd(n, 10) == 1]
per = [mult_order(10, n) for n in ns]
col = ["#C44E52" if (is_prime(n) and mult_order(10, n) == n - 1) else "#999999" for n in ns]
ax[0].scatter(ns, per, s=9, c=col)
ax[0].plot([3, 300], [2, 299], "k--", lw=0.8, label="n - 1")
ax[0].set_xlabel("denominator n (coprime to 10)"); ax[0].set_ylabel("period of 1/n"); ax[0].legend()
ax[0].set_title("Red: full-reptend primes (period n - 1)")
ax[1].plot(Ls, succ, "o-", color="#4C72B0")
ax[1].axvline(41, color="k", ls="--", lw=1, label="2 log2(P) + 1 = 41")
ax[1].set_xlabel("observed bits L"); ax[1].set_ylabel("share of fractions recovered"); ax[1].legend()
ax[1].set_title("A rational bit stream is predictable")
plt.tight_layout(); plt.savefig("../figures/fig_6_4_period.png", dpi=130)
```

![Figure 6.4](figures/fig_6_4_period.png)

*Figure 6.4. Left: the decimal period of $1/n$ for denominators below 300 coprime to 10; the full-reptend primes lie on the line $n - 1$, almost every other denominator is far below it (the exception near the line is $289 = 17^2$). Right: the share of 200 simulated fractions $a/p$ ($p < 2^{20}$) recovered from their first $L$ binary digits.*

**Reading the result.** (Simulated data.) The right panel shows the prediction of the theory exactly: recovery is **guaranteed** from $L = 41 = 2\log_2 P + 1$ bits and happened for all 200 fractions at $L = 41$ and above, while for smaller $L$ it succeeded for fewer (95.5% at 40 bits, 33% at 36 bits, 1.5% at 30 bits, none at 20 bits). So a generator that outputs the binary digits of a fraction with a 20-bit denominator is completely broken after about 41 output bits. For the 32 primes below 400 for which 2 is a primitive root, one period of the stream has exactly $(p-1)/2$ ones in every case (an *observation* from these cases, not a theorem proved here). The lesson (a conclusion from the experiment and the theory): a good statistical balance of the output does not make a generator unpredictable, and a bit stream defined by a rational number is eventually periodic and algebraically reconstructible.

**Looking ahead.** The order of $10$ (or $2$) modulo $p$ determined everything in this lecture, and it equals $p - 1$ exactly when the base is a primitive root. Lecture 6.5 proves that primitive roots exist for every prime, counts them, and studies the cyclic structure of the multiplicative group.

## 6.4.9 Exercises

### Quick Check

1. Write $\tfrac{5}{16}$ as a decimal. Does it terminate?
2. What is the period of $1/11$ and of $1/101$?
3. Convert $0.\overline{45}$ to a fraction.
4. Does $1/3$ terminate in base 3? In base 2?

### Basic Practice

5. Find the decimal expansions of $\tfrac{2}{7}$, $\tfrac{5}{13}$, and $\tfrac{1}{15}$ with their pre-periods and periods.
6. Convert $0.2\overline{45}$ and $0.\overline{027}$ to fractions in lowest terms.
7. Find $\operatorname{ord}_{21}(10)$ and use it to give the period of $1/21$; check by long division.
8. Find the binary expansion of $\tfrac15$ and its period; compare with $\operatorname{ord}_5(2)$.

### Intermediate Practice

9. Prove, as a two-column proof, that $0.\overline{9} = 1$ using the formula of Theorem 6.4.1.
10. Prove that if $p \ne 2, 5$ is prime and the period of $1/p$ is even, say $2m$, then the two halves of the repeating block add up to $\overline{99\ldots9}$ ($m$ nines). (Hint: $10^m \equiv -1 \pmod p$.)
11. Prove that $1/p$ has period $p - 1$ iff 10 is a primitive root modulo $p$.
12. Prove that the pre-period of $a/b$ in lowest terms is exactly $\max(\alpha, \beta)$ when the expansion does not terminate. (Hint: if the pre-period were shorter, $10^s(a/b) - \lfloor 10^s a/b \rfloor$ would be purely periodic with denominator divisible by 2 or 5.)

### Conceptual Understanding

13. **Valid or invalid?** "The decimal expansion of $\sqrt 2$ has no pattern, so it is irrational." Explain what a valid argument looks like using Theorem 6.4.1.
14. **Is it true?** "$1/n$ has period $n - 1$ for every prime $n$." Find the counterexample.
15. **Counterexample or proof?** "If $a/b$ and $c/d$ have periods $m$ and $m'$ then $a/b + c/d$ has period $m + m'$." Test with $\tfrac13 + \tfrac23$.
16. **Where is the error?** A student says "$1/6 = 0.1666\ldots$ is purely periodic with period 1, so Theorem 6.4.2 applies." Find what is wrong.

### Python Practice

17. Compute the period of $1/p$ in base 10 for all primes $p < 1000$ and list the full-reptend primes. What share of primes below 1000 are full-reptend? Compare with Artin's conjecture value $0.3739\ldots$ (cited, not proved).
18. For all $b \le 200$ coprime to 10, find the $b$ whose period is largest relative to $b$ and the $b$ whose period is smallest.
19. Run the recovery attack of the lecture for 100 random primes below $2^{24}$ (so $P = 2^{24}$) and find the smallest $L$ at which every prime is recovered. Compare with $2\log_2 P + 1 = 49$.
20. Implement a function that, given the first $L$ decimal digits of an unknown fraction $a/b$ with $b \le 10^4$, recovers $a/b$ when $L \ge 9$ and explain why 9 digits suffice (use $1/(2P^2) \ge 10^{-L}$).

### Visualization Practice

21. Plot the remainder sequence $\rho_i$ of $1/17$ and of $1/13$ against $i$ and mark the cycles.

### Challenge

22. Prove that for a prime $p \ne 2, 5$, the period of $1/p$ divides $(p-1)/2$ if and only if 10 is a quadratic residue modulo $p$. Conclude that a full-reptend prime has 10 as a quadratic non-residue.
23. Prove that for a full-reptend prime $p$ the remainders $\rho_0, \dots, \rho_{p-2}$ of the long division of $1/p$ are exactly the numbers $1, 2, \dots, p - 1$, each once. (Hint: $\rho_i = 10^i \bmod p$ and 10 is a primitive root.)

### Hints and Solutions

```{admonition} Solutions to Quick Check
:class: dropdown
1. $5/16 = 0.3125$; it terminates ($16 = 2^4$).
2. $\operatorname{ord}_{11}(10) = 2$; $\operatorname{ord}_{101}(10) = 4$ ($10^2 = 100 \equiv -1$, so $10^4 \equiv 1$).
3. $45/99 = 5/11$.
4. In base 3: $1/3 = 0.1$, terminates. In base 2: $3$ is odd, so no; the period is $\operatorname{ord}_3(2) = 2$: $0.\overline{01}$.
```

```{admonition} Solutions to Basic Practice
:class: dropdown
5. $\tfrac27 = 0.\overline{285714}$ (period 6, no pre-period). $\tfrac{5}{13} = 0.\overline{384615}$ (period 6). $\tfrac1{15} = 0.0\overline{6}$ (pre-period 1, period 1).
6. $0.2\overline{45}$: $x = 0.2\overline{45}$, $10x = 2.\overline{45}$, $1000x = 245.\overline{45}$, so $990x = 243$ and $x = 243/990 = 27/110$. $0.\overline{027} = 27/999 = 1/37$.
7. $10^1 = 10$, $10^2 = 100 \equiv 16$, $10^3 \equiv 160 \equiv 13$, $10^6 \equiv 169 \equiv 1 \pmod{21}$; and $10^2, 10^3 \not\equiv 1$, so the order is 6: $1/21 = 0.\overline{047619}$.
8. $1/5 = 0.\overline{0011}$ in binary; period $4 = \operatorname{ord}_5(2)$.
```

```{admonition} Solutions to Intermediate Practice
:class: dropdown
9. $0.\overline{9}$: $C = 0$ (no pre-period), $D = 9$, $m = 1$, so $y = D/(10^m - 1) = 9/9 = 1$.
10. If $10^m \equiv -1 \pmod p$ then, writing the block as $A\,B$ with halves $A$ and $B$ of $m$ digits, $a/p$ and its shifted remainder satisfy $\rho_{i+m} \equiv -\rho_i$, so $\rho_{i+m} = p - \rho_i$ and the digits of $\rho_i/p$ and $(p - \rho_i)/p = 1 - \rho_i/p$ are complementary (digits sum to 9).
11. By Theorem 6.4.2 the period is $\operatorname{ord}_p(10)$, which equals $p - 1$ iff 10 is a primitive root, by definition.
12. A pre-period shorter than $t$ would make $10^s a/b - \lfloor 10^sa/b\rfloor$ a purely periodic expansion, hence a fraction with denominator coprime to 10 (Theorem 6.4.2 in reverse: purely periodic $= D/(10^m - 1)$); but this fraction has denominator $b/\gcd(b, 10^s a)$ still divisible by 2 or 5 when $s < t$. Contradiction.
```

```{admonition} Solutions to Conceptual Understanding
:class: dropdown
13. Absence of an obvious pattern in finitely many digits proves nothing. A valid argument is Theorem 6.1.2 ($\sqrt 2$ is irrational), after which Theorem 6.4.1 tells us that its expansion cannot be eventually periodic; the converse direction (showing non-periodicity first) is how Liouville's number is shown irrational.
14. False: $1/3$ has period $1$, $1/11$ period 2, $1/13$ period 6.
15. False: $\tfrac13 + \tfrac23 = 1 = 1.\overline{0}$ has period 1, not $1 + 1$. In general the period of a sum divides $\operatorname{lcm}(m, m')$.
16. A fraction is purely periodic only when $\gcd(b, 10) = 1$ (Theorem 6.4.2). Here $\gcd(6, 10) = 2$, the factor 2 in the denominator creates a pre-period of $\max(1, 0) = 1$: $1/6 = 0.1\overline{6}$.
```

```{admonition} Hints for Python, Visualization, and Challenge problems
:class: dropdown
**17.** Use `mult_order(10, p)`; Artin's conjecture predicts about 37.4% of primes have 10 as a primitive root.

**18.** Compare `mult_order(10, b) / b`.

**19.** Reuse `recover` with `Pmax = 2**24`.

**20.** $L$ digits give a truncation error below $10^{-L}$; uniqueness needs $10^{-L} \le 1/(2P^2) = 1/(2\cdot 10^8)$, which holds for $L \ge 9$.

**21.** Use `x = a; for i in range(40): x = 10 * x % b`.

**22.** The period divides $(p-1)/2$ iff $10^{(p-1)/2} \equiv 1$ iff $\left(\tfrac{10}{p}\right) = 1$.

**23.** $\rho_i = 10^i \bmod p$ for $i = 0, \dots, p - 2$ are $p - 1$ distinct residues (if $10^i \equiv 10^j$ with $0 \le i < j \le p - 2$ then $10^{j-i} \equiv 1$ with $j - i < p - 1$, contradicting that the order is $p - 1$), none equal to 0, hence all of $1, \dots, p - 1$.
```

## 6.4.10 Summary

Long division of $a$ by $b$ produces remainders $\rho_i \equiv 10^ia \pmod b$ and the digits; because there are only $b$ possible remainders, the expansion is eventually periodic, and conversely every eventually periodic expansion is a fraction (geometric series). For $a/b$ in lowest terms with $b = 2^\alpha5^\beta b'$, the pre-period is $\max(\alpha, \beta)$ and the period is $\operatorname{ord}_{b'}(10)$, which divides $\varphi(b')$; the expansion terminates iff $b' = 1$. For a prime $p \ne 2, 5$ the period of $1/p$ is at most $p - 1$, with equality iff 10 is a primitive root. The same holds in any base. In data work, the bit stream of a fraction is eventually periodic and reconstructible from about $2\log_2 P + 1$ bits using continued fractions.

```{admonition} Say it out loud
:class: note
In 60 seconds, explain to a classmate why long division can never produce a new digit forever without repeating when the divisor is $b$, and how the order of 10 modulo $b$ tells you the length of the repeating block.
```

*Parallel reading:* Burton, *Elementary Number Theory*, Section 8.1 (the order of an integer modulo $n$) and Chapter 15 (continued fractions); Rosen, *Elementary Number Theory and Its Applications*, Section 10.1 (Decimal Fractions) and Section 8.1 (Order and Primitive Roots). I cannot confirm that either book treats the base-$g$ period statement in exactly the form given here.
