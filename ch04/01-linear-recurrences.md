# 4.1 Congruences and Solving Linear Recurrences

A clock reads 3 now. What does it read 100 hours from now? You do not count around the dial 100 times; you keep only the remainder after division by 12. That habit, keeping remainders and ignoring multiples, is the subject of Module 4. This lecture introduces congruences and residue classes, solves the linear congruence $ax \equiv b \pmod m$, and then studies *linear recurrences modulo $m$*, such as $x_{k+1} = (a x_k + c) \bmod m$. These recurrences are the engine inside many pseudo-random number generators, and the question "when does the sequence visit every value before repeating?" has a clean answer. This lecture also finally proves the claim from Lecture 3.5 that a probing stride coprime to the table size visits every slot.

**Contents**

- 4.1.1 Congruences and residue classes
- 4.1.2 Solving $ax \equiv b \pmod m$
- 4.1.3 Linear recurrences modulo $m$
- 4.1.4 When does a recurrence visit every residue?
- 4.1.5 Do it by hand
- 4.1.6 Counterexamples and flawed proofs
- 4.1.7 Now do it in Python
- 4.1.8 Data science connection
- 4.1.9 Exercises
- 4.1.10 Summary

```{admonition} Objectives for this lecture
**You will understand:**

- that $a \equiv b \pmod m$ means $m \mid (a - b)$, and that congruence modulo $m$ sorts the integers into exactly $m$ residue classes;
- that congruences can be added, subtracted, and multiplied like equations, but that *cancelling* a common factor requires care;
- that $ax \equiv b \pmod m$ has a solution exactly when $\gcd(a, m)$ divides $b$, and then has exactly $\gcd(a, m)$ solutions modulo $m$;
- that a sequence defined by a rule on residues must eventually repeat, because there are only $m$ residues;
- that a stride $s$ visits every residue modulo $m$ if and only if $\gcd(s, m) = 1$;
- that a generator with the longest possible period can still be a poor source of randomness.

**You will be able to:**

- decide whether a congruence statement is true and reduce it to a divisibility statement;
- solve a linear congruence by hand, or show that it has no solution;
- find a modular inverse with the Euclidean algorithm;
- write the closed form of $x_{k+1} \equiv a x_k + c \pmod m$ and prove it by induction;
- write a two-column proof of a short congruence argument;
- state the Hull–Dobell conditions and test them against a brute-force period count in Python.
```

## 4.1.1 Congruences and residue classes

```{admonition} Definition 4.1.1 (Congruence)
Let $m$ be a positive integer. We say $a$ is **congruent to $b$ modulo $m$**, written $a \equiv b \pmod m$, if $m \mid (a - b)$.
```

So $17 \equiv 5 \pmod{12}$ because $12 \mid 12$, and $-3 \equiv 9 \pmod{12}$ because $12 \mid -12$. Equivalently, $a$ and $b$ leave the same remainder when divided by $m$.

```{admonition} Theorem 4.1.2 (Congruence is an equivalence relation)
For every integer $m \ge 1$ and all integers $a, b, c$: (i) $a \equiv a$; (ii) if $a \equiv b$ then $b \equiv a$; (iii) if $a \equiv b$ and $b \equiv c$ then $a \equiv c$ (all modulo $m$).
```

*Proof.* (i) $a - a = 0 = m\cdot 0$. (ii) If $a - b = mk$ then $b - a = m(-k)$. (iii) If $a - b = mk$ and $b - c = m\ell$, then $a - c = m(k + \ell)$. $\blacksquare$

Because of this theorem the integers split into **residue classes**: the class of $a$ is $\{a + mk : k \in \mathbb{Z}\}$. There are exactly $m$ classes, with representatives $0, 1, \dots, m - 1$ (the possible remainders on division by $m$). We write $\mathbb{Z}_m$ for this set of classes.

```{admonition} Theorem 4.1.3 (Arithmetic of congruences)
If $a \equiv b \pmod m$ and $c \equiv d \pmod m$, then $a + c \equiv b + d$, $a - c \equiv b - d$, and $ac \equiv bd \pmod m$. Consequently $a^k \equiv b^k \pmod m$ for every $k \ge 0$.
```

*Two-column proof (product).* Assume $a \equiv b$ and $c \equiv d \pmod m$. Prove $ac \equiv bd \pmod m$.

| Step | Statement | Reason |
|---|---|---|
| 1 | $a \equiv b \pmod m$ | Given |
| 2 | $c \equiv d \pmod m$ | Given |
| 3 | $a - b = mk$ for some integer $k$ | Step 1 and Definition 4.1.1 |
| 4 | $c - d = m\ell$ for some integer $\ell$ | Step 2 and Definition 4.1.1 |
| 5 | $a = b + mk$ and $c = d + m\ell$ | Rearrange Steps 3 and 4 |
| 6 | $ac = (b + mk)(d + m\ell)$ | Multiply the two equations in Step 5 |
| 7 | $ac = bd + m(b\ell + dk + mk\ell)$ | Expand Step 6 and factor out $m$ |
| 8 | $ac - bd = m(b\ell + dk + mk\ell)$ | Subtract $bd$ from both sides of Step 7 |
| 9 | $b\ell + dk + mk\ell$ is an integer | Sums and products of integers are integers |
| 10 | $m \mid (ac - bd)$ | Step 8, Step 9, definition of divides |
| 11 | $ac \equiv bd \pmod m$ | Step 10 and Definition 4.1.1 |

The statement about powers follows by repeating the product rule (induction on $k$). The sum and difference rules have the same shape of proof; Exercise 9 asks for one as a two-column proof.

```{admonition} Common Mistakes
:class: warning
**Cancelling a factor that is not coprime to the modulus.** $2\cdot 6 \equiv 2\cdot 0 \pmod{12}$ is true, but cancelling the 2 would give $6 \equiv 0 \pmod{12}$, which is false. A common factor $c$ can be cancelled only after dividing the modulus by $\gcd(c, m)$ (Theorem 4.1.4): here $6 \equiv 0 \pmod{12/2}$, which is true.

**Dividing both sides.** There is no "$\div$" in modular arithmetic, only multiplication by an *inverse*, and an inverse exists only when the number is coprime to the modulus.

**Reducing exponents mod $m$.** $2^{5} \bmod 3$ is not $2^{5 \bmod 3}$. Reduce the *base*, not the exponent. (Lecture 4.3 shows how exponents can be reduced.)
```

**Quick Check 1.** Is $38 \equiv 14 \pmod 8$?

**Quick Check 2.** Find the remainder of $7^{100}$ on division by 6.

```{admonition} Answers to Quick Checks
:class: dropdown
**1.** $38 - 14 = 24 = 8\cdot 3$, so yes.

**2.** $7 \equiv 1 \pmod 6$, so $7^{100} \equiv 1^{100} = 1 \pmod 6$. The remainder is 1.
```

## 4.1.2 Solving $ax \equiv b \pmod m$

```{admonition} Theorem 4.1.4 (Linear congruences)
Let $g = \gcd(a, m)$. The congruence $ax \equiv b \pmod m$ has a solution if and only if $g \mid b$. When $g \mid b$ and $x_0$ is one solution, the solutions are exactly $x \equiv x_0 \pmod{m/g}$, so there are exactly $g$ different solutions modulo $m$.
```

*Two-column proof (existence part).* Prove: $ax \equiv b \pmod m$ is solvable if and only if $g \mid b$.

| Step | Statement | Reason |
|---|---|---|
| 1 | $ax \equiv b \pmod m$ means $ax - b = my$ for some integer $y$ | Definition 4.1.1 |
| 2 | So $ax - my = b$ | Rearrange Step 1 |
| 3 | $(\Rightarrow)$ If a solution $x$ exists, then $g \mid a$ and $g \mid m$ | $g = \gcd(a, m)$ |
| 4 | Hence $g \mid ax - my$, that is, $g \mid b$ | Step 2, Step 3, divisibility of linear combinations |
| 5 | $(\Leftarrow)$ Suppose $g \mid b$, say $b = g b'$ | Assumption |
| 6 | There are integers $s, t$ with $as + mt = g$ | Bézout's identity (Lecture 1) |
| 7 | Multiply by $b'$: $a(sb') + m(tb') = gb' = b$ | Step 6 and Step 5 |
| 8 | So $x = sb'$ satisfies $ax \equiv b \pmod m$ | Step 7 and Definition 4.1.1 |

*Proof of the count.* Let $x_0$ be a solution. If $x$ is another, then $a(x - x_0) \equiv 0 \pmod m$, so $m \mid a(x - x_0)$. Divide by $g$: $\tfrac{m}{g} \mid \tfrac{a}{g}(x - x_0)$, and $\gcd(m/g, a/g) = 1$, so Euclid's Lemma gives $\tfrac{m}{g} \mid (x - x_0)$. Conversely every $x \equiv x_0 \pmod{m/g}$ works. The integers in $0, \dots, m - 1$ that are congruent to $x_0$ modulo $m/g$ number $g$. $\blacksquare$

**Special case: inverses.** If $\gcd(a, m) = 1$ then $ax \equiv 1 \pmod m$ has exactly one solution modulo $m$. We call it the **inverse** of $a$ and write $a^{-1}$. Then $ax \equiv b$ has the unique solution $x \equiv a^{-1}b$.

**Example 4.1.1.** Solve $7x \equiv 3 \pmod{20}$. Since $\gcd(7, 20) = 1$, there is one solution. The Euclidean algorithm gives $20 = 2\cdot 7 + 6$, $7 = 1\cdot 6 + 1$, so $1 = 7 - 6 = 7 - (20 - 2\cdot 7) = 3\cdot 7 - 20$. So $7^{-1} \equiv 3$, and $x \equiv 3\cdot 3 = 9 \pmod{20}$. Check: $7\cdot 9 = 63 = 3 + 60$. ✓

**Example 4.1.2.** Solve $6x \equiv 9 \pmod{15}$. Here $g = 3 \mid 9$, so there are 3 solutions mod 15. Divide everything by 3: $2x \equiv 3 \pmod 5$, so $x \equiv 3\cdot 3 = 9 \equiv 4 \pmod 5$. The solutions mod 15 are $x = 4, 9, 14$.

**Example 4.1.3.** Solve $4x \equiv 6 \pmod{10}$ and $4x \equiv 5 \pmod{10}$. For the first, $g = 2 \mid 6$, so $2x \equiv 3 \pmod 5$, giving $x \equiv 4 \pmod 5$, that is $x = 4, 9$. For the second, $g = 2 \nmid 5$: no solution (the left side is always even and 5 is odd).

## 4.1.3 Linear recurrences modulo $m$

A **linear recurrence modulo $m$** builds a sequence by repeating one rule on residues:

$$x_{k+1} \equiv a\,x_k + c \pmod m,\qquad x_0 \text{ given}.$$

Here $a$ is the multiplier and $c$ the increment. If $c = 0$ the recurrence is *multiplicative*; if $a = 1$ it is a *stride* (add $c$ each time).

```{admonition} Theorem 4.1.5 (Closed form)
If $x_{k+1} \equiv a x_k + c \pmod m$, then for all $k \ge 0$,

$$x_k \equiv a^k x_0 + c\,(1 + a + a^2 + \cdots + a^{k-1}) \pmod m.$$

```

*Two-column proof (induction on $k$).*

| Step | Statement | Reason |
|---|---|---|
| 1 | For $k = 0$ the right side is $a^0x_0 + c\cdot 0 = x_0$ (an empty sum is 0) | Computation |
| 2 | So the formula holds for $k = 0$ | Step 1 |
| 3 | Assume $x_k \equiv a^k x_0 + c(1 + a + \cdots + a^{k-1})$ | Induction hypothesis |
| 4 | $x_{k+1} \equiv a x_k + c$ | The recurrence |
| 5 | $x_{k+1} \equiv a\big(a^k x_0 + c(1 + \cdots + a^{k-1})\big) + c$ | Step 3 substituted into Step 4, valid by Theorem 4.1.3 |
| 6 | $x_{k+1} \equiv a^{k+1}x_0 + c(a + a^2 + \cdots + a^{k}) + c$ | Distribute $a$ |
| 7 | $x_{k+1} \equiv a^{k+1}x_0 + c(1 + a + \cdots + a^{k})$ | Combine the lone $c$ with the sum |
| 8 | The formula holds for all $k \ge 0$ | Steps 2 and 7, principle of induction |

**Periodicity.** The rule depends only on the current residue, and there are only $m$ residues. So among $x_0, x_1, \dots, x_m$ two must be equal (the pigeonhole principle), and from the first repeated value onward the sequence repeats forever. The **period** is the length of the repeating block. We say the recurrence has **full period** if the period is $m$, that is, every residue appears exactly once per cycle.

```{admonition} Theorem 4.1.6 (A full-period map is a single cycle)
If $\gcd(a, m) = 1$, the map $x \mapsto ax + c \pmod m$ is a bijection on $\{0, 1, \dots, m - 1\}$, and therefore every starting value lies on a cycle (the sequence is purely periodic, with no lead-in).
```

*Proof.* Given $y$, the congruence $ax + c \equiv y$ is $ax \equiv y - c$, which by Theorem 4.1.4 has exactly one solution since $\gcd(a, m) = 1$. So every value has exactly one preimage, and the map is a bijection. In a bijection on a finite set, following the map from $x_0$ must return to $x_0$ (otherwise two different values would map to the first repeated value). $\blacksquare$

## 4.1.4 When does a recurrence visit every residue?

```{admonition} Theorem 4.1.7 (Strides)
Let $s$ and $m \ge 1$ be integers. The sequence $0, s, 2s, 3s, \dots \pmod m$ visits every residue modulo $m$ if and only if $\gcd(s, m) = 1$. In general it visits exactly $m/\gcd(s, m)$ residues.
```

*Two-column proof.* Prove: the sequence $x_k = ks \bmod m$ visits every residue $\iff \gcd(s, m) = 1$.

| Step | Statement | Reason |
|---|---|---|
| 1 | The sequence visits the residue $r$ if and only if $ks \equiv r \pmod m$ for some $k$ | Definition of the sequence |
| 2 | That is a linear congruence in the unknown $k$ | Form $sk \equiv r \pmod m$ |
| 3 | Let $g = \gcd(s, m)$. It is solvable iff $g \mid r$ | Theorem 4.1.4 |
| 4 | $(\Leftarrow)$ If $g = 1$ then $g \mid r$ for every $r$ | $1$ divides every integer |
| 5 | So every residue is visited | Steps 3 and 4 |
| 6 | $(\Rightarrow)$ If every residue is visited, then in particular $r = 1$ is visited | Hypothesis |
| 7 | By Step 3, $g \mid 1$ | Step 3 with $r = 1$ |
| 8 | So $g = 1$ | $g$ is a positive integer dividing 1 |
| 9 | In general the visited residues are the multiples of $g$ in $0, \dots, m - 1$ | Step 3 |
| 10 | There are $m/g$ multiples of $g$ in that range | Count: $0, g, 2g, \dots, m - g$ |

This is exactly the claim used in Lecture 3.5: a probing stride visits every slot of a hash table of size $m$ if and only if it is coprime to $m$.

```{admonition} Theorem 4.1.8 (Hull–Dobell, stated without proof)
The recurrence $x_{k+1} \equiv a x_k + c \pmod m$ has full period $m$ (for every starting value) if and only if all three conditions hold:

1. $\gcd(c, m) = 1$;
2. $a - 1$ is divisible by every prime that divides $m$;
3. if $4 \mid m$, then $4 \mid (a - 1)$.
```

We will not prove this theorem here (the proof is a careful induction on prime powers, and you can find it in treatments of pseudo-random number generation). Instead, Section 4.1.7 tests it against a brute-force count on every $(m, a, c)$ with $m \le 64$. Remember what that test is: *evidence for $m \le 64$*, not a proof for all $m$.

## 4.1.5 Do it by hand

**Example 4.1.4.** Find the sequence $x_{k+1} \equiv 5x_k + 3 \pmod{16}$ with $x_0 = 0$. Compute: $0, 3, 18 \bmod 16 = 2, 13, 68 \bmod 16 = 4, 23 \bmod 16 = 7, 38 \bmod 16 = 6, 33 \bmod 16 = 1, 8, 43 \bmod 16 = 11, 58 \bmod 16 = 10, 53 \bmod 16 = 5, 28 \bmod 16 = 12, 63 \bmod 16 = 15, 78 \bmod 16 = 14, 73 \bmod 16 = 9, 48 \bmod 16 = 0$. That is 16 distinct values before returning to 0: full period. Hull–Dobell agrees: $\gcd(3, 16) = 1$; the only prime dividing 16 is 2 and $2 \mid 4$; and $4 \mid 16$ requires $4 \mid 4$ ✓.

**Example 4.1.5.** For $x_{k+1} \equiv 3x_k + 1 \pmod{10}$, $x_0 = 0$: $0, 1, 4, 3, 0$, period 4. Hull–Dobell fails: the prime 5 divides 10 but $5 \nmid (3 - 1) = 2$. So the period cannot be 10 (it is 4).

**Example 4.1.6 (Stride).** $x_k = 6k \bmod 15$: $0, 6, 12, 3, 9, 0$. Since $\gcd(6, 15) = 3$, only $15/3 = 5$ residues are visited: the multiples of 3.

## 4.1.6 Counterexamples and flawed proofs

```{admonition} Where is the error?
A student argues: *"$12 \equiv 4 \pmod 8$, and $12 = 3\cdot 4$ and $4 = 1\cdot 4$, so cancelling the 4 gives $3 \equiv 1 \pmod 8$."*

**What is wrong?** The factor $4$ is not coprime to 8 ($\gcd(4, 8) = 4$). The correct cancellation is $3 \equiv 1 \pmod{8/4}$, that is, $3 \equiv 1 \pmod 2$, which is true. Modulo 8 itself, $3 \not\equiv 1$ since $8 \nmid 2$.
```

**Is it true?** "If $m$ is large, then $x_{k+1} = (ax_k + c) \bmod m$ has a long period." False: with $m = 2^{31}$, the choice $a = 2$, $c = 0$, $x_0 = 1$ gives $1, 2, 4, \dots, 2^{30}, 0, 0, \dots$, which hits 0 and stays there.

**Is it true?** "A generator with full period produces good random numbers." False. $x_{k+1} = (x_k + 1) \bmod m$ has full period $m$ (take $a = 1$, $c = 1$), but it counts $0, 1, 2, \dots$. The period is a *necessary* feature of a good generator, never a sufficient one.

## 4.1.7 Now do it in Python

```python
import math
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def period(m, a, c, x0=0):
    """Length of the cycle that the sequence x -> (a*x + c) % m falls into."""
    seen, x, i = {}, x0, 0
    while x not in seen:
        seen[x] = i
        x = (a * x + c) % m
        i += 1
    return i - seen[x]

def prime_factors(n):
    s, p = set(), 2
    while p * p <= n:
        while n % p == 0:
            s.add(p); n //= p
        p += 1
    if n > 1: s.add(n)
    return s

def hull_dobell(m, a, c):
    return (math.gcd(c, m) == 1
            and all((a - 1) % p == 0 for p in prime_factors(m))
            and (m % 4 != 0 or (a - 1) % 4 == 0))

# 1. Example 4.1.4 and the inverse from Example 4.1.1
print("x_0..x_16 for 5x+3 mod 16:", [(5**k * 0 + 3 * sum(5**j for j in range(k))) % 16 for k in range(17)])
print("period:", period(16, 5, 3), "| inverse of 7 mod 20:", pow(7, -1, 20))
print("solutions of 6x = 9 (mod 15):", [x for x in range(15) if (6 * x - 9) % 15 == 0])
print("stride 6 mod 15 visits:", sorted({(6 * k) % 15 for k in range(15)}))

# 2. Hull-Dobell against brute force for every (m, a, c) with m <= 64
checked = full = mismatches = 0
for m in range(2, 65):
    for a in range(m):
        for c in range(m):
            f = period(m, a, c) == m
            checked += 1; full += f; mismatches += (f != hull_dobell(m, a, c))
print("triples checked:", checked, "| full period:", full, "| disagreements with Hull-Dobell:", mismatches)
```

The first line confirms Example 4.1.4: the 16 values before the sequence returns to 0 are all different, and the period is 16. The brute-force check covers all 89,439 triples $(m, a, c)$ with $2 \le m \le 64$ and $0 \le a, c < m$; 2,843 of them have full period, and Hull–Dobell agrees with the brute-force answer on every one (0 disagreements).

**Stride theorem, checked.**

```python
bad = 0
for m in range(1, 61):
    for s in range(1, m + 1):
        visited = len({(k * s) % m for k in range(m)})
        bad += (visited != m // math.gcd(s, m))
print("pairs (m, s) with m <= 60 where #visited != m/gcd:", bad)
```

No exceptions for $m \le 60$, matching Theorem 4.1.7.

**A famous bad generator.** The generator RANDU used $x_{k+1} = 65539\,x_k \bmod 2^{31}$. Since $65539 = 2^{16} + 3$, we get $65539^2 = 2^{32} + 6\cdot 2^{16} + 9 \equiv 6\cdot 65539 - 9 \pmod{2^{31}}$ (because $6\cdot 65539 = 6\cdot 2^{16} + 18$). Hence every value is a fixed function of the previous two: $x_{k+2} \equiv 6x_{k+1} - 9x_k \pmod{2^{31}}$.

```python
a, m = 65539, 2**31
xs = [1]
for _ in range(1001):
    xs.append(a * xs[-1] % m)
print("x_{k+2} = 6 x_{k+1} - 9 x_k (mod 2^31) for k < 1000:",
      all((xs[k + 2] - 6 * xs[k + 1] + 9 * xs[k]) % m == 0 for k in range(1000)))
```

The relation holds on all 1,000 tests, and we just proved it for all $k$. Three consecutive "random" values therefore satisfy a fixed linear relation, which is the reason RANDU's triples of consecutive values fall on a small number of planes.

## 4.1.8 Data science connection

Simulations, bootstrap resampling, and train/test splits all depend on pseudo-random streams. Reproducibility means that anyone who knows the seed $x_0$ and the three numbers $(m, a, c)$ can regenerate the same stream, which is why the recurrence is valuable and why the choice of $(m, a, c)$ matters.

The data for this section is **real**: the parameters $(m, a, c)$ of 22 generators that have shipped in real software (C libraries, Java, Pascal and Visual Basic runtimes, Windows, game consoles) or been published in textbooks. The file `lcg_parameters_in_use.xlsx` (sheet `generators`) is transcribed from the table of parameters in common use in the Wikipedia article on linear congruential generators; the sheet `source` gives the revision, the licence and the access date. Some of these numbers have 19 or 20 digits, more than Excel can store exactly, so the file keeps them as text and Python converts them to exact integers.

Your task as the data analyst: which of these generators have *full period*? The moduli are as large as $2^{64}$, so a brute-force period count is out of the question, but the Hull–Dobell theorem needs only the prime factors of $m$. We keep the generators with $c \ne 0$ (those with $c = 0$ can never have full period, since 0 maps to 0; Lecture 4.4 studies them).

```python
gens = pd.read_excel("../data/lcg_parameters_in_use.xlsx", sheet_name="generators", dtype=str)
for col in ["modulus", "multiplier", "increment"]:
    gens[col] = gens[col].apply(int)              # exact Python integers (some exceed 2^63)
mixed = gens[gens.increment != 0].copy()          # c = 0 generators are studied in Lecture 4.4

def hd_report(m, a, c):
    """Which Hull-Dobell conditions fail (empty string if none)."""
    why = []
    if math.gcd(c, m) != 1: why.append(f"gcd(c, m) = {math.gcd(c, m)}")
    bad = [p for p in sorted(prime_factors(m)) if (a - 1) % p != 0]
    if bad: why.append(f"a - 1 not divisible by {bad}")
    if m % 4 == 0 and (a - 1) % 4 != 0: why.append("4 | m but 4 does not divide a - 1")
    return "; ".join(why)

mixed["full_period"] = [hull_dobell(r.modulus, r.multiplier, r.increment) for r in mixed.itertuples()]
mixed["fails"] = [hd_report(r.modulus, r.multiplier, r.increment) for r in mixed.itertuples()]
print(len(gens), "published generators;", len(mixed), "have c != 0")
print("full period by Hull-Dobell:", int(mixed.full_period.sum()), "of", len(mixed))
print(mixed.loc[~mixed.full_period, ["source", "modulus_formula", "fails"]].to_string(index=False))
```

<!-- output: gens_hd -->
```text
22 published generators; 18 have c != 0
full period by Hull-Dobell: 17 of 18
                         source modulus_formula                               fails
RtlUniform (Windows Native API)        2^31 - 1 a - 1 not divisible by [2147483647]
```

Seventeen of the eighteen pass: their designers chose $a$ and $c$ to satisfy Hull–Dobell. The exception is Windows' `RtlUniform`, whose modulus $2^{31} - 1$ is prime; Hull–Dobell would require $a \equiv 1 \pmod{2^{31} - 1}$, which would make the generator a plain stride. So `RtlUniform` cannot visit all $2^{31} - 1$ residues from a single seed. (That does not make it useless; its period is still very long. Exercise 20 asks how long.)

**Checking the theorem by brute force, at a smaller size.** Sixteen of the generators have a power of 2 as modulus. For $m = 2^k$ the Hull–Dobell conditions only ask that $c$ be odd and $a \equiv 1 \pmod 4$, and both depend only on $a$ and $c$ modulo 4. So the same multipliers and increments reduced modulo $2^{16}$ must also give full period $2^{16} = 65536$, which is small enough to count:

```python
pow2 = mixed[[m & (m - 1) == 0 for m in mixed.modulus]]
ok = [period(2**16, r.multiplier % 2**16, r.increment % 2**16) == 2**16 for r in pow2.itertuples()]
print("power-of-2 generators:", len(pow2), "| reduced to m = 2^16, brute-force full period in", sum(ok), "cases")
```

<!-- output: gens_small -->
```text
power-of-2 generators: 16 | reduced to m = 2^16, brute-force full period in 16 cases
```

Theory and brute force agree on all sixteen.

```python
def serial_pairs(m, a, c, n=None, x0=1):
    n = n or m
    x, out = x0, []
    for _ in range(n):
        out.append(x); x = (a * x + c) % m
    return np.array(out)

fig, ax = plt.subplots(1, 3, figsize=(12, 3.6))
share = by_mod["sum"] / by_mod["count"]
ax[0].bar(range(len(share)), share.values, color="#4C72B0")
ax[0].set_xticks(range(len(share))); ax[0].set_xticklabels(share.index, rotation=60)
ax[0].set_xlabel("modulus"); ax[0].set_ylabel("share with full period"); ax[0].set_title("Full period by modulus")
for k, (a_, c_, title) in enumerate([(1, 3, "a = 1, c = 3 (stride)"), (137, 187, "a = 137, c = 187")]):
    s = serial_pairs(256, a_, c_)
    ax[k + 1].scatter(s[:-1], s[1:], s=6, color="#C44E52")
    ax[k + 1].set_title(f"m = 256, {title}"); ax[k + 1].set_xlabel("$x_k$"); ax[k + 1].set_ylabel("$x_{k+1}$")
plt.tight_layout(); plt.savefig("../figures/fig_4_1_lcg.png", dpi=130)
print("both settings full period:", period(256, 1, 3) == 256, period(256, 137, 187) == 256)
```

![Figure 4.1](figures/fig_4_1_lcg.png)

*Figure 4.1. Left: pairs $(x_k, x_{k+1})$ from the RANDU multiplier 65539 reduced modulo $2^{16}$ (with $c = 0$). Middle and right: plots of $(x_k, x_{k+1})$ for two full-period settings with $m = 256$. The stride $a = 1$ puts every point on one diagonal line (the step is always $+3$). The setting $a = 137$ spreads the points out, but they still form a visibly regular lattice, so even this setting is only a toy.*

**Reading the result.** Both generators in the right two panels have the full period 256, and Hull–Dobell tells us that. Yet the middle one is useless as a random source: consecutive values differ by exactly 3. The right one looks better, but its regular lattice shows that pair plots reveal structure that full period alone does not rule out. Full period is a necessary check for a generator, and pair plots are a first, informal test of quality.

**Looking ahead.** Lecture 4.2 solves systems of congruences (the Chinese Remainder Theorem), which also explains how two generators with coprime moduli can be combined into one with a much longer period.

## 4.1.9 Exercises

### Quick Check

1. Is $-7 \equiv 18 \pmod 5$?
2. List the residue classes modulo 6 by their representatives.
3. What is $\gcd(a, m)$ when $a$ has an inverse modulo $m$?
4. True or false: if $ax \equiv ay \pmod m$ then $x \equiv y \pmod m$.

### Basic Practice

5. Reduce $2^{10}$ modulo 7 by squaring and reducing.
6. Find the inverse of 9 modulo 26 and the inverse of 5 modulo 12.
7. Solve $15x \equiv 25 \pmod{35}$. Give all solutions mod 35.
8. Determine whether $12x \equiv 10 \pmod{18}$ has a solution.

### Intermediate Practice

9. Prove, as a two-column proof, that if $a \equiv b$ and $c \equiv d \pmod m$ then $a + c \equiv b + d \pmod m$.
10. Prove that if $ca \equiv cb \pmod m$ and $\gcd(c, m) = 1$ then $a \equiv b \pmod m$.
11. Prove that $n^2 \equiv 0$ or $1 \pmod 4$ for every integer $n$ (consider $n$ even and odd). Use this to show that no integer of the form $4k + 3$ is a sum of two squares.
12. Prove that the number of solutions of $ax \equiv b \pmod m$ among $0, \dots, m - 1$ is either 0 or $\gcd(a, m)$.

### Conceptual Understanding

13. **Valid or invalid?** "From $6x \equiv 6y \pmod{9}$ we may conclude $x \equiv y \pmod 9$." Find the error and state the correct conclusion.
14. **Counterexample or proof?** "If $a^2 \equiv b^2 \pmod m$, then $a \equiv \pm b \pmod m$." Decide.
15. **Is it true?** "Every linear recurrence $x_{k+1} = (ax_k + c) \bmod m$ with $\gcd(a, m) = 1$ is purely periodic." Prove it or find a counterexample.
16. **Is it true?** "The recurrence $x_{k+1} = 2x_k \bmod 9$ with $x_0 = 1$ has full period 9." Test it, then explain.

### Python Practice

17. Write a function `solve_linear(a, b, m)` that returns all solutions of $ax \equiv b \pmod m$ in $0, \dots, m - 1$ and test it on Examples 4.1.1 to 4.1.3.
18. For $m = 12$, find every pair $(a, c)$ giving full period. How many are there? Check that each satisfies Hull–Dobell.
19. Compute the Fibonacci sequence modulo $m$ (each term $F_{k+1} = F_k + F_{k-1} \bmod m$) and find its period for $m = 2, 3, 4, 5, 7, 10, 100$. (The periods are called *Pisano periods*.)
20. The `RtlUniform` generator in `lcg_parameters_in_use.xlsx` fails Hull–Dobell. Write its recurrence as $x_{k+1} - x^* \equiv a(x_k - x^*) \pmod m$ for a suitable fixed point $x^*$, and explain why its period from a seed $x_0 \ne x^*$ equals the order of $a$ modulo the prime $m$. (You will be able to compute that order in Lecture 4.4.)

### Visualization Practice

21. For $m = 64$ draw $(x_k, x_{k+1})$ for $a = 21$, $c = 1$ and for $a = 5$, $c = 0$ (start from $x_0 = 1$). Describe the patterns and compare the periods.

### Challenge

22. Prove that if $x_{k+1} \equiv a x_k + c \pmod m$ with $a \equiv 1 \pmod m$, then $x_k \equiv x_0 + kc \pmod m$ and the period is $m/\gcd(c, m)$.
23. Prove the RANDU relation $x_{k+2} \equiv 6x_{k+1} - 9x_k \pmod{2^{31}}$ from $x_{k+1} \equiv 65539\,x_k$.

### Hints and Solutions

```{admonition} Solutions to Quick Check
:class: dropdown
1. $-7 - 18 = -25 = 5\cdot(-5)$, so yes.
2. $0, 1, 2, 3, 4, 5$.
3. $\gcd(a, m) = 1$.
4. False. $2\cdot 1 \equiv 2\cdot 4 \pmod 6$ but $1 \not\equiv 4 \pmod 6$.
```

```{admonition} Solutions to Basic Practice
:class: dropdown
5. $2^3 = 8 \equiv 1 \pmod 7$, so $2^{10} = (2^3)^3\cdot 2 \equiv 2 \pmod 7$.
6. $9\cdot 3 = 27 \equiv 1 \pmod{26}$, so $9^{-1} = 3$. $5\cdot 5 = 25 \equiv 1 \pmod{12}$, so $5^{-1} = 5$.
7. $g = 5 \mid 25$: divide by 5 to get $3x \equiv 5 \pmod 7$; $3^{-1} = 5$, so $x \equiv 25 \equiv 4 \pmod 7$. Solutions mod 35: $4, 11, 18, 25, 32$.
8. $g = \gcd(12, 18) = 6$ and $6 \nmid 10$, so there is no solution.
```

```{admonition} Solutions to Intermediate Practice
:class: dropdown
9. Follow the format of the product proof: $a - b = mk$, $c - d = m\ell$, so $(a + c) - (b + d) = m(k + \ell)$.
10. By Theorem 4.1.4 or Bézout: there is $c'$ with $cc' \equiv 1$; multiply $ca \equiv cb$ by $c'$.
11. If $n = 2j$, $n^2 = 4j^2 \equiv 0$. If $n = 2j + 1$, $n^2 = 4j(j + 1) + 1 \equiv 1$. So a sum of two squares is $\equiv 0, 1, 2 \pmod 4$, never 3.
12. If $x_0$ is a solution, the solutions are $x_0 + (m/g)t$ for $t = 0, \dots, g - 1$ (Theorem 4.1.4); if no solution exists the count is 0.
```

```{admonition} Solutions to Conceptual Understanding
:class: dropdown
13. $\gcd(6, 9) = 3$, so we may cancel only after dividing the modulus: $x \equiv y \pmod 3$. Example: $x = 1$, $y = 4$.
14. False for composite $m$: $1^2 \equiv 3^2 \pmod 8$ but $3 \not\equiv \pm 1 \pmod 8$. (It is true for prime $m$, as you will see in Lecture 4.3.)
15. True: Theorem 4.1.6.
16. $x_0 = 1$: $1, 2, 4, 8, 7, 5, 1$. The period is 6, not 9. Hull–Dobell fails because $c = 0$ and $\gcd(0, 9) = 9 \ne 1$. Also $0$ and the multiples of 3 are never reached from 1.
```

```{admonition} Hints for Python, Visualization, and Challenge problems
:class: dropdown
**17.** Compute `g = math.gcd(a, m)`; return `[]` if `b % g`, otherwise `[x for x in range(m) if (a * x - b) % m == 0]` and compare the count with `g`.

**18.** Loop over `a, c in range(12)` and use `period(12, a, c) == 12`. Hull–Dobell predicts that $c$ must be in $\{1, 5, 7, 11\}$ and that $a - 1$ must be divisible by 2, by 3, and by 4, so $a = 1$. Count the pairs and compare with this prediction.

**19.** Track the pair $(F_k, F_{k+1})$ and stop when it returns to $(0, 1)$. The periods for $m = 2, 3, 4, 5, 7, 10, 100$ are $3, 8, 6, 20, 16, 60, 300$.

**20.** Since $\gcd(a - 1, m) = 1$ for the prime $m$, the congruence $(a - 1)x^* \equiv -c$ has a solution $x^*$. Subtracting $x^* = ax^* + c$ from $x_{k+1} = ax_k + c$ gives $x_{k+1} - x^* \equiv a(x_k - x^*)$, so $x_k - x^* \equiv a^k(x_0 - x^*)$, and the sequence returns to $x_0$ exactly when $a^k \equiv 1$ (cancellation is allowed since $x_0 - x^*$ is coprime to the prime $m$). The period is the order of $a$.

**21.** The map with $a = 5$, $c = 0$ never reaches even values from $x_0 = 1$, and its period divides 16, since 5 is odd and $64$ is a power of 2.

**22.** Use the closed form of Theorem 4.1.5 with $a \equiv 1$: the geometric sum becomes $k$. The period is the least $k > 0$ with $kc \equiv 0 \pmod m$, which is $m/\gcd(c, m)$.

**23.** $x_{k+2} \equiv 65539\,x_{k+1}$ and $65539^2 \equiv 6\cdot 65539 - 9 \pmod{2^{31}}$. Multiply the relation $x_{k+1} \equiv 65539\,x_k$ by $65539$ and substitute.
```

## 4.1.10 Summary

$a \equiv b \pmod m$ means $m \mid (a - b)$; congruence splits the integers into $m$ residue classes and can be added and multiplied, but not cancelled freely. The congruence $ax \equiv b \pmod m$ is solvable exactly when $\gcd(a, m) \mid b$, and then has $\gcd(a, m)$ solutions modulo $m$. A recurrence $x_{k+1} \equiv ax_k + c$ has a closed form (proved by induction), must repeat because there are only $m$ residues, and is purely periodic when $\gcd(a, m) = 1$. A stride visits every residue exactly when it is coprime to the modulus, and Hull–Dobell gives the exact conditions for full period (verified here by brute force for $m \le 64$). Among 18 real published generators with $c \ne 0$, Hull–Dobell certified 17 as full period (the exception, Windows' `RtlUniform`, has a prime modulus), and a full-period generator can still be a poor source of randomness.

```{admonition} Say it out loud
:class: note
In 60 seconds, explain to a classmate why a stride $s$ visits every slot of a hash table of size $m$ exactly when $\gcd(s, m) = 1$. Use the words "linear congruence" and "solvable".
```

*Parallel reading:* Burton, *Elementary Number Theory*, Chapter 4 (The Theory of Congruences); Rosen, *Elementary Number Theory and Its Applications*, Section 3.1 (Introduction to Congruences) and Section 3.2 (Linear Congruences); for pseudo-random numbers, Rosen Section 8.7.
