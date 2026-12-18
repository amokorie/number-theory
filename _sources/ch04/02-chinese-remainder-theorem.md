# 4.2 The Chinese Remainder Theorem

A batch job runs every 12 days and a report runs every 18 days. If the job last ran 5 days ago and the report 11 days ago, will they ever land on the same day, and if so, when? This is a question about solving two congruences at once, and the **Chinese Remainder Theorem (CRT)** answers it completely. The theorem says that a system of congruences with pairwise coprime moduli always has a solution, and that the solution is unique modulo the product of the moduli. Its idea, that a number modulo $mn$ is the same as a pair of numbers (one modulo $m$, one modulo $n$), is one of the most useful tricks in computation: it lets us split a hard problem into small ones and reassemble the answers.

**Contents**

- 4.2.1 Two congruences
- 4.2.2 The Chinese Remainder Theorem
- 4.2.3 Moduli that are not coprime
- 4.2.4 Consequences: splitting a modulus
- 4.2.5 Do it by hand
- 4.2.6 Counterexamples and flawed proofs
- 4.2.7 Now do it in Python
- 4.2.8 Data science connection
- 4.2.9 Exercises
- 4.2.10 Summary

```{admonition} Objectives for this lecture
**You will understand:**

- that a system $x \equiv a_i \pmod{m_i}$ with pairwise coprime moduli has exactly one solution modulo $M = m_1\cdots m_k$;
- that the proof builds the solution from the numbers $M_i = M/m_i$ and their inverses modulo $m_i$;
- that when the moduli share factors, the system is solvable only if the congruences agree on the shared part, and the solution is then unique modulo the least common multiple;
- that "mod $mn$" and "(mod $m$, mod $n$)" carry the same information when $\gcd(m, n) = 1$;
- that this splitting explains why some equations modulo a composite number have more solutions than modulo a prime.

**You will be able to:**

- solve a system of congruences with pairwise coprime moduli by hand, in two ways (the formula and successive substitution);
- decide whether a system with non-coprime moduli is solvable and find its solution;
- write a two-column proof of the existence and uniqueness parts of the CRT;
- find a counterexample to a false claim about systems of congruences;
- implement a CRT solver in Python and use it to find when two periodic events (jobs, or cicada broods) coincide.
```

## 4.2.1 Two congruences

Start with the smallest case. We want all integers $x$ with

$$x \equiv a \pmod m \quad\text{and}\quad x \equiv b \pmod n.$$

**Example 4.2.1.** Solve $x \equiv 3 \pmod 7$ and $x \equiv 1 \pmod{10}$. The first congruence says $x = 3 + 7k$ for some integer $k$. Substitute in the second: $3 + 7k \equiv 1 \pmod{10}$, so $7k \equiv -2 \equiv 8 \pmod{10}$. Since $\gcd(7, 10) = 1$, the inverse of 7 mod 10 exists: $7\cdot 3 = 21 \equiv 1$. So $k \equiv 8\cdot 3 = 24 \equiv 4 \pmod{10}$, giving $x = 3 + 7\cdot 4 = 31$. Every solution has the form $x \equiv 31 \pmod{70}$. Check: $31 = 4\cdot 7 + 3$ and $31 = 3\cdot 10 + 1$. ✓

Notice the pattern: one solution appeared, and all others differ from it by multiples of $7\cdot 10 = 70$. That is the heart of the theorem.

## 4.2.2 The Chinese Remainder Theorem

```{admonition} Theorem 4.2.1 (Chinese Remainder Theorem)
Let $m_1, \dots, m_k$ be positive integers that are pairwise coprime ($\gcd(m_i, m_j) = 1$ for $i \ne j$), let $M = m_1 m_2\cdots m_k$, and let $a_1, \dots, a_k$ be any integers. Then the system

$$x \equiv a_1 \pmod{m_1},\ \ x \equiv a_2 \pmod{m_2},\ \ \dots,\ \ x \equiv a_k \pmod{m_k}$$

has a solution, and any two solutions are congruent modulo $M$. In other words, there is exactly one solution modulo $M$.
```

*Idea.* For each $i$ let $M_i = M/m_i$, the product of all the *other* moduli. Then $M_i$ is divisible by every $m_j$ with $j \ne i$ (so it "vanishes" in the other congruences) and $\gcd(M_i, m_i) = 1$ (so it has an inverse modulo $m_i$). Take $y_i$ with $M_i y_i \equiv 1 \pmod{m_i}$, and set $x = \sum a_i M_i y_i$. Modulo $m_j$, every term except the $j$-th contains the factor $m_j$ and disappears, and the $j$-th term is $a_j\cdot 1$.

*Two-column proof (existence).* Prove that $x_0 = \sum_{i=1}^k a_i M_i y_i$ solves the system.

| Step | Statement | Reason |
|---|---|---|
| 1 | Let $M_i = M/m_i$ for each $i$ | Definition |
| 2 | $\gcd(M_i, m_i) = 1$ | $M_i$ is a product of the moduli $m_j$ ($j \ne i$), each coprime to $m_i$ |
| 3 | There is $y_i$ with $M_i y_i \equiv 1 \pmod{m_i}$ | Step 2 and Theorem 4.1.4 (inverse exists) |
| 4 | Define $x_0 = a_1M_1y_1 + \cdots + a_kM_ky_k$ | Definition |
| 5 | Fix $j$. For $i \ne j$, $m_j \mid M_i$ | $M_i$ contains $m_j$ as a factor |
| 6 | So $a_iM_iy_i \equiv 0 \pmod{m_j}$ for $i \ne j$ | Step 5 |
| 7 | $x_0 \equiv a_jM_jy_j \pmod{m_j}$ | Steps 4 and 6, congruences can be added (Theorem 4.1.3) |
| 8 | $a_jM_jy_j \equiv a_j\cdot 1 = a_j \pmod{m_j}$ | Step 3 and multiplication of congruences |
| 9 | $x_0 \equiv a_j \pmod{m_j}$ | Steps 7 and 8 |
| 10 | Since $j$ was arbitrary, $x_0$ solves every congruence | Step 9 for each $j = 1, \dots, k$ |

*Two-column proof (uniqueness).* Prove that two solutions $x, x'$ satisfy $x \equiv x' \pmod M$.

| Step | Statement | Reason |
|---|---|---|
| 1 | $x \equiv a_i \equiv x' \pmod{m_i}$ for every $i$ | Both are solutions |
| 2 | $m_i \mid (x - x')$ for every $i$ | Step 1 and Definition 4.1.1 |
| 3 | $m_1 \mid (x - x')$ and $m_2 \mid (x - x')$ with $\gcd(m_1, m_2) = 1$ implies $m_1m_2 \mid (x - x')$ | Lecture 1: if coprime numbers each divide $n$, their product divides $n$ |
| 4 | Repeating Step 3 with $m_3, \dots, m_k$ gives $M \mid (x - x')$ | Induction on the number of moduli; each new modulus is coprime to the product so far |
| 5 | $x \equiv x' \pmod M$ | Step 4 and Definition 4.1.1 |

This completes the proof of Theorem 4.2.1. $\blacksquare$

## 4.2.3 Moduli that are not coprime

When the moduli share factors, the theorem as stated does not apply, and a system may be unsolvable. For example $x \equiv 1 \pmod 4$ and $x \equiv 2 \pmod 6$ cannot both hold: the first makes $x$ odd and the second makes $x$ even.

```{admonition} Theorem 4.2.2 (Two congruences, general moduli)
Let $g = \gcd(m, n)$. The system $x \equiv a \pmod m$, $x \equiv b \pmod n$ has a solution if and only if $a \equiv b \pmod g$. When it does, the solution is unique modulo $\operatorname{lcm}(m, n) = mn/g$.
```

*Proof.* Every solution of the first congruence is $x = a + mk$. Substituting in the second gives $mk \equiv b - a \pmod n$. By Theorem 4.1.4 this has a solution $k$ if and only if $\gcd(m, n) = g$ divides $b - a$, that is, $a \equiv b \pmod g$. When solvable, $k$ is unique modulo $n/g$, so $x = a + mk$ is unique modulo $m\cdot(n/g) = \operatorname{lcm}(m, n)$. $\blacksquare$

The theorem tells you what an "inconsistency" looks like: the two congruences disagree about the residue modulo some common divisor. In Example $x \equiv 1 \pmod 4$, $x \equiv 2 \pmod 6$: $g = 2$ and $1 \not\equiv 2 \pmod 2$.

## 4.2.4 Consequences: splitting a modulus

```{admonition} Theorem 4.2.3 (Residues modulo $mn$)
If $\gcd(m, n) = 1$, the map $x \bmod mn \ \longmapsto\ (x \bmod m,\ x \bmod n)$ is a one-to-one correspondence between the $mn$ residues modulo $mn$ and the $mn$ pairs $(r, s)$ with $0 \le r < m$, $0 \le s < n$.
```

*Proof.* Every pair $(r, s)$ is the image of some $x$ (existence in the CRT with $k = 2$), and two numbers with the same image are congruent modulo $mn$ (uniqueness). So the map is onto and one-to-one. $\blacksquare$

**Consequence 1: counting solutions.** Suppose $f(x) \equiv 0 \pmod n$ is a congruence and $n = n_1 n_2$ with $\gcd(n_1, n_2) = 1$. Then $x$ is a solution mod $n$ if and only if it is a solution modulo $n_1$ and modulo $n_2$, and by Theorem 4.2.3 each pair (solution mod $n_1$, solution mod $n_2$) gives exactly one solution mod $n$. So the number of solutions mod $n$ is the **product** of the numbers of solutions mod $n_1$ and mod $n_2$.

**Example 4.2.2.** Count solutions of $x^2 \equiv 1 \pmod{15}$. Modulo 3, $x^2 \equiv 1$ has solutions $x \equiv \pm 1$ (two). Modulo 5, $x^2 \equiv 1$ has solutions $x \equiv \pm 1$ (two). So modulo 15 there are $2\cdot 2 = 4$ solutions, which we can find by CRT: $x \equiv 1, 4, 11, 14 \pmod{15}$. (Check: $4^2 = 16 \equiv 1$ and $11^2 = 121 = 8\cdot 15 + 1$.) A prime modulus would give only two.

**Consequence 2: a second proof that $\varphi$ is multiplicative.** A residue $x$ is coprime to $mn$ exactly when it is coprime to $m$ and to $n$, so under the correspondence of Theorem 4.2.3 the residues coprime to $mn$ correspond to pairs $(r, s)$ with $r$ coprime to $m$ and $s$ coprime to $n$. There are $\varphi(m)\varphi(n)$ such pairs, so $\varphi(mn) = \varphi(m)\varphi(n)$ when $\gcd(m, n) = 1$.

```{admonition} Common Mistakes
:class: warning
**Using the CRT when the moduli are not coprime.** The pairwise coprime hypothesis is essential. For $x \equiv 1 \pmod 4$, $x \equiv 2 \pmod 6$ the moduli share the factor 2, and the system has no solution ($1 \not\equiv 2 \pmod 2$).

**Forgetting uniqueness is only modulo $M$.** A solution $x_0$ gives the whole family $x_0 + Mt$. "The answer is 23" is incomplete; "$x \equiv 23 \pmod{105}$" is complete.

**Mixing up $M_i$.** $M_i$ is $M$ divided by $m_i$, not $m_i$ itself, and $y_i$ is the inverse of $M_i$ modulo $m_i$ (not modulo $M$).
```

**Quick Check 1.** Is there an $x$ with $x \equiv 2 \pmod 6$ and $x \equiv 5 \pmod{9}$?

**Quick Check 2.** If $x \equiv 2 \pmod 3$ and $x \equiv 4 \pmod 5$, what is $x \bmod 15$?

```{admonition} Answers to Quick Checks
:class: dropdown
**1.** $g = \gcd(6, 9) = 3$. $2 \bmod 3 = 2$ and $5 \bmod 3 = 2$, so they agree and a solution exists: $x \equiv 14 \pmod{18}$ (check: $14 = 2\cdot 6 + 2$ and $14 = 9 + 5$).

**2.** $x = 4 + 5t$; $4 + 5t \equiv 2 \pmod 3$ gives $1 + 2t \equiv 2$, so $2t \equiv 1$, $t \equiv 2$, $x = 14$. So $x \equiv 14 \pmod{15}$.
```

## 4.2.5 Do it by hand

**Example 4.2.3 (Sun Tzu's puzzle).** Find $x$ with $x \equiv 2 \pmod 3$, $x \equiv 3 \pmod 5$, $x \equiv 2 \pmod 7$. Here $M = 105$.

| $i$ | $m_i$ | $a_i$ | $M_i = 105/m_i$ | $y_i$ with $M_iy_i \equiv 1 \pmod{m_i}$ |
|---|---|---|---|---|
| 1 | 3 | 2 | 35 | $35 \equiv 2 \pmod 3$, so $y_1 = 2$ |
| 2 | 5 | 3 | 21 | $21 \equiv 1 \pmod 5$, so $y_2 = 1$ |
| 3 | 7 | 2 | 15 | $15 \equiv 1 \pmod 7$, so $y_3 = 1$ |

Then $x_0 = 2\cdot 35\cdot 2 + 3\cdot 21\cdot 1 + 2\cdot 15\cdot 1 = 140 + 63 + 30 = 233 \equiv 233 - 210 = 23 \pmod{105}$. Check: $23 = 7\cdot 3 + 2$, $23 = 4\cdot 5 + 3$, $23 = 3\cdot 7 + 2$. ✓

**Example 4.2.4 (Successive substitution).** Solve $x \equiv 1 \pmod 4$, $x \equiv 2 \pmod 5$, $x \equiv 3 \pmod 7$. From the first, $x = 1 + 4s$. Into the second: $1 + 4s \equiv 2 \pmod 5$, so $4s \equiv 1$, $s \equiv 4$ (since $4\cdot 4 = 16 \equiv 1$), so $x = 17 + 20t$. Into the third: $17 + 20t \equiv 3 \pmod 7$, so $3 + 6t \equiv 3$, hence $6t \equiv 0$, $t \equiv 0 \pmod 7$, so $x \equiv 17 \pmod{140}$. Check: $17 = 4\cdot 4 + 1$, $17 = 3\cdot 5 + 2$, $17 = 2\cdot 7 + 3$. ✓

**Example 4.2.5 (When will the job and the report coincide?).** The job runs on days $t \equiv 5 \pmod{12}$ and the report on days $t \equiv 11 \pmod{18}$. Here $g = 6$ and $5 \equiv 11 \pmod 6$ (both are 5), so a solution exists, unique modulo $\operatorname{lcm}(12, 18) = 36$. Write $t = 5 + 12k$: $5 + 12k \equiv 11 \pmod{18}$ gives $12k \equiv 6 \pmod{18}$, so $2k \equiv 1 \pmod 3$ and $k \equiv 2 \pmod 3$. The first coincidence is at $t = 5 + 24 = 29$, and then every 36 days: 29, 65, 101, … Check: $29 = 2\cdot 12 + 5$ and $29 = 18 + 11$. ✓

## 4.2.6 Counterexamples and flawed proofs

```{admonition} Where is the error?
A student argues: *"The system $x \equiv 1 \pmod 4$, $x \equiv 3 \pmod 6$ has a unique solution modulo $4\cdot 6 = 24$, by the CRT."*

**What is wrong?** The CRT needs $\gcd(4, 6) = 1$, but $\gcd(4, 6) = 2$. Here Theorem 4.2.2 applies instead: $1 \equiv 3 \pmod 2$, so a solution exists ($x = 9$), but it is unique only modulo $\operatorname{lcm}(4, 6) = 12$. Both $x = 9$ and $x = 21$ solve the system and are different modulo 24.
```

**Is it true?** "If $x \equiv a \pmod m$ and $x \equiv a \pmod n$, then $x \equiv a \pmod{mn}$." False in general: take $m = n = 2$ and $a = 0$; $x = 2$ satisfies both congruences but $x \not\equiv 0 \pmod 4$. It is true when $\gcd(m, n) = 1$, and in general we get $x \equiv a \pmod{\operatorname{lcm}(m, n)}$.

**Is it true?** "The equation $x^2 \equiv 1 \pmod n$ has exactly two solutions for every $n > 2$." False: modulo 15 it has four ($1, 4, 11, 14$), and modulo 8 it has four ($1, 3, 5, 7$).

## 4.2.7 Now do it in Python

```python
import math
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def crt2(a, m, b, n):
    """Solve x = a (mod m), x = b (mod n). Return (x, lcm) or None if inconsistent."""
    g = math.gcd(m, n)
    if (b - a) % g:
        return None
    l = m // g * n
    k = (((b - a) // g) * pow(m // g, -1, n // g)) % (n // g)
    return (a + m * k) % l, l

def crt(residues, moduli):
    """Solve x = a_i (mod m_i) for all i by combining two at a time."""
    x, m = residues[0] % moduli[0], moduli[0]
    for a, n in zip(residues[1:], moduli[1:]):
        r = crt2(x, m, a, n)
        if r is None:
            return None
        x, m = r
    return x, m

print("Example 4.2.1:", crt2(3, 7, 1, 10))
print("Sun Tzu (Example 4.2.3):", crt([2, 3, 2], [3, 5, 7]))
print("Example 4.2.4:", crt([1, 2, 3], [4, 5, 7]))
print("Example 4.2.5 (job and report):", crt2(5, 12, 11, 18))
print("x=1 (4), x=2 (6):", crt2(1, 4, 2, 6), "| x=1 (4), x=3 (6):", crt2(1, 4, 3, 6))

# Consequence 1: count the solutions of x^2 = 1 (mod n) for several n
for n in [15, 21, 105, 8, 16, 60]:
    print(f"x^2 = 1 (mod {n}):", sum(1 for x in range(n) if x * x % n == 1), "solutions")
```

The solver reproduces the hand answers: $(31, 70)$, $(23, 105)$, $(17, 140)$ and $(29, 36)$. For $x \equiv 1 \pmod 4$, $x \equiv 2 \pmod 6$ it returns `None` (inconsistent), and for $x \equiv 3 \pmod 6$ it returns $(9, 12)$. Counting solutions of $x^2 \equiv 1$: 4 solutions modulo 15 and modulo 21, 8 modulo 105 ($= 3\cdot 5\cdot 7$, so $2\cdot 2\cdot 2$), 4 modulo 8 and modulo 16, and 8 modulo 60 ($= 4\cdot 3\cdot 5$, so $2\cdot 2\cdot 2$).

**Testing the correspondence of Theorem 4.2.3.**

```python
def bijection(m, n):
    pairs = {(x % m, x % n) for x in range(m * n)}
    return len(pairs) == m * n

coprime = [(m, n) for m in range(1, 31) for n in range(1, 31) if math.gcd(m, n) == 1]
other = [(m, n) for m in range(2, 31) for n in range(2, 31) if math.gcd(m, n) > 1]
print("coprime pairs with m, n <= 30:", len(coprime), "| all bijections:", all(bijection(m, n) for m, n in coprime))
print("non-coprime pairs:", len(other), "| any bijection:", any(bijection(m, n) for m, n in other))
```

All the coprime pairs give a one-to-one correspondence, and none of the non-coprime pairs do, as the theorem and its necessity predict. This is a check for $m, n \le 30$, not a proof.

## 4.2.8 Data science connection

Many real processes repeat with fixed periods: scheduled jobs, maintenance cycles, and some living things. **Periodical cicadas** in the eastern United States spend 13 or 17 years underground and then emerge all at once, in groups called *broods*. Two broods emerge in the same year exactly when two congruences hold at once:
$$y \equiv y_A \pmod{p_A}, \qquad y \equiv y_B \pmod{p_B},$$
where $p$ is a brood's cycle and $y$ a year it emerged. That is a CRT question, and by the theory above it has a solution exactly when $y_A \equiv y_B \pmod{\gcd(p_A, p_B)}$.

The data is **real**: the brood table (cycle length and last emergence year for 17 broods, two of them extinct) transcribed from the Wikipedia article on periodical cicadas, file `periodical_cicada_broods.xlsx` (sheet `broods`; the sheet `source` gives the revision, the licence and the access date).

```python
br = pd.read_excel("../data/periodical_cicada_broods.xlsx", sheet_name="broods")
br = br[br.status == "extant"].reset_index(drop=True)
print(len(br), "extant broods:", br.cycle_years.value_counts().to_dict())
print(br[["brood", "cycle_years", "last_emergence"]].head(3).to_string(index=False))
```

<!-- output: broods -->
```text
15 extant broods: {17: 12, 13: 3}
brood  cycle_years  last_emergence
    I           17            2012
   II           17            2013
  III           17            2014
```

For every pair of extant broods we apply `crt2` and record whether the pair can ever emerge together, and when:

```python
from itertools import combinations
pairs = []
for i, j in combinations(range(len(br)), 2):
    A, B = br.loc[i], br.loc[j]
    r = crt2(int(A.last_emergence), int(A.cycle_years), int(B.last_emergence), int(B.cycle_years))
    pairs.append(dict(a=A.brood, b=B.brood, pa=int(A.cycle_years), pb=int(B.cycle_years),
                      ya=int(A.last_emergence), yb=int(B.last_emergence),
                      g=math.gcd(int(A.cycle_years), int(B.cycle_years)), together=r is not None,
                      x=None if r is None else r[0], period=math.lcm(int(A.cycle_years), int(B.cycle_years))))
pairs = pd.DataFrame(pairs)

def next_year(x, l, after=2026):
    """Smallest year > after with year = x (mod l)."""
    return after + 1 + (x - after - 1) % l

pairs["next_joint"] = [next_year(r.x, r.period) if r.together else np.nan for r in pairs.itertuples()]
print("pairs of broods:", len(pairs))
print(pairs.groupby(["pa", "pb"]).together.agg(["count", "sum"]).rename(columns={"sum": "ever_together"}).to_string())
```

<!-- output: brood_pairs -->
```text
pairs of broods: 105
       count  ever_together
pa pb                      
13 13      3              0
17 13     36             36
   17     66              0
```

Two 17-year broods never emerge together: their periods have gcd 17, and different broods have different last-emergence years modulo 17. The same holds for two 13-year broods. But every 13-year brood meets every 17-year brood, because $\gcd(13, 17) = 1$, and the meeting repeats every $\operatorname{lcm}(13, 17) = 221$ years. We check the theory against a year-by-year search, and look at a famous pair:

```python
def brute(r, start=1700, stop=2300):         # search actual years
    return any((y - r.ya) % r.pa == 0 and (y - r.yb) % r.pb == 0 for y in range(start, stop))
print("CRT agrees with a year-by-year search 1700-2299 on all pairs:",
      all(brute(r) == r.together for r in pairs.itertuples()))
xiii_xix = pairs[(pairs.a == "XIII") & (pairs.b == "XIX")].iloc[0]
x, l = int(xiii_xix.x), int(xiii_xix.period)
print(f"XIII and XIX: years = {x} (mod {l}); in 1700-2300:", [y for y in range(1700, 2301) if y % l == x])
```

<!-- output: brood_check -->
```text
CRT agrees with a year-by-year search 1700-2299 on all pairs: True
XIII and XIX: years = 35 (mod 221); in 1700-2300: [1803, 2024, 2245]
```

In 2024 Brood XIII (17-year, northern Illinois) and Brood XIX (13-year, the most widespread brood) emerged together, for the first time since 1803, and the CRT says the next time is 2245. The next joint emergences of any pair after 2026 are:

```python
soon = pairs[pairs.together].sort_values("next_joint").head(5)
print(soon[["a", "b", "next_joint"]].astype({"next_joint": int}).to_string(index=False))
```

<!-- output: brood_next -->
```text
   a     b  next_joint
  IX   XIX        2037
XIII XXIII        2041
   V   XIX        2050
VIII  XXII        2053
  IX XXIII        2054
```

![Figure 4.2](figures/fig_4_2_crt.png)

*Figure 4.2. Left: the share of brood pairs that ever emerge together, by the pair of cycle lengths. Only mixed pairs (13 and 17, coprime) ever meet. Right: the next joint emergence year for each of the 36 mixed pairs; they are spread over one 221-year cycle.*

**Reading the result.** The same reasoning applies to scheduled jobs that write to one resource: a job every 13 days and a job every 17 days must collide at some point, while two jobs every 17 days with different offsets never will. If you want two periodic jobs never to collide, give them periods with a common factor and offsets that differ modulo that factor. (Biologists have proposed that prime cycle lengths help cicadas avoid predators with shorter cycles; that hypothesis is debated, and our data cannot test it.)

**Looking ahead.** Lecture 4.3 studies powers modulo a prime. The CRT then lets us extend those results to composite moduli, which is how the RSA cryptosystem of Lecture 4.6 gets its speed.

## 4.2.9 Exercises

### Quick Check

1. State the hypothesis of the CRT that the moduli must satisfy.
2. If $x \equiv 3 \pmod 4$ and $x \equiv 2 \pmod 9$, in which residue class mod 36 does $x$ lie? (Find one solution by trying values of the form $3 + 4k$.)
3. How many solutions modulo 35 does the system $x \equiv 2 \pmod 5$, $x \equiv 3 \pmod 7$ have?
4. True or false: $x \equiv 1 \pmod 6$ and $x \equiv 2 \pmod 9$ is solvable.

### Basic Practice

5. Solve $x \equiv 1 \pmod 3$, $x \equiv 4 \pmod 5$, $x \equiv 6 \pmod 7$ by the formula of Theorem 4.2.1.
6. Solve $x \equiv 2 \pmod 5$, $x \equiv 3 \pmod 8$ by successive substitution.
7. Find the smallest positive integer that leaves remainder 1 when divided by 2, 3, 4, 5, 6 and remainder 0 when divided by 7.
8. Decide whether $x \equiv 7 \pmod{12}$, $x \equiv 13 \pmod{18}$ is solvable, and solve it if so.

### Intermediate Practice

9. Write the existence part of the CRT for $k = 2$ as a two-column proof using $x_0 = a\,n\,n' + b\,m\,m'$, where $nn' \equiv 1 \pmod m$ and $mm' \equiv 1 \pmod n$.
10. Prove that if $m_1, \dots, m_k$ are pairwise coprime and $m_i \mid n$ for every $i$, then $m_1\cdots m_k \mid n$.
11. Prove that for odd $n$ with exactly $k$ distinct prime factors, $x^2 \equiv 1 \pmod n$ has exactly $2^k$ solutions (use Consequence 1 and the fact that modulo an odd prime $p$ the only solutions are $\pm 1$, which you may assume until Lecture 4.3).
12. Prove that if $x \equiv a \pmod m$ and $x \equiv a \pmod n$ then $x \equiv a \pmod{\operatorname{lcm}(m, n)}$.

### Conceptual Understanding

13. **Valid or invalid?** "Since $x \equiv 2 \pmod 4$ and $x \equiv 3 \pmod 6$ each have solutions, so does the system." Find the error.
14. **Counterexample or proof?** "If a system of two congruences has a solution, it has exactly one solution modulo $mn$." Decide.
15. **Is it true?** "If every pair of congruences in a system is consistent modulo the gcd of its two moduli, then the whole system has a solution." Test it on $x \equiv 5 \pmod 6$, $x \equiv 1 \pmod{10}$, $x \equiv 11 \pmod{15}$, then decide.
16. **Is it true?** "The map $x \bmod 12 \mapsto (x \bmod 3, x \bmod 4)$ is a bijection, but $x \bmod 12 \mapsto (x \bmod 2, x \bmod 6)$ is also a bijection." Check both.

### Python Practice

17. Use `crt` to solve the system $x \equiv 2 \pmod 3$, $x \equiv 3 \pmod 5$, $x \equiv 2 \pmod 7$, $x \equiv 10 \pmod{11}$ and confirm by direct reduction.
18. For all pairs $(a, b)$ with $0 \le a < 12$ and $0 \le b < 18$, count the pairs for which $x \equiv a \pmod{12}$, $x \equiv b \pmod{18}$ is solvable. Compare with the formula (the number of pairs with $a \equiv b \pmod 6$).
19. Using `periodical_cicada_broods.xlsx`, find the pair of extant broods whose next joint emergence after 2026 is the latest. Report the broods, their cycles and last emergence years, and the year. Verify it by a year-by-year search.
20. Among pairs whose periods are not coprime and that do not collide, how many would collide if job B's offset were increased by 1? (Use `crt2`.)

### Visualization Practice

21. Draw a $12 \times 18$ grid whose cell $(a, b)$ is shaded if $x \equiv a \pmod{12}$, $x \equiv b \pmod{18}$ is solvable. Describe the pattern, and relate it to $\gcd(12, 18) = 6$.

### Challenge

22. Prove that the system $x \equiv a_i \pmod{m_i}$ ($i = 1, \dots, k$) is solvable if and only if $a_i \equiv a_j \pmod{\gcd(m_i, m_j)}$ for all $i, j$. (Hint: the "only if" direction is easy; for "if" use induction, combining two congruences at a time, and check that the combined congruence is still pairwise consistent.)
23. Prove that for pairwise coprime $m_1, \dots, m_k$, the number of solutions of $f(x) \equiv 0 \pmod{m_1\cdots m_k}$ is the product of the numbers of solutions modulo each $m_i$.

### Hints and Solutions

```{admonition} Solutions to Quick Check
:class: dropdown
1. The moduli are pairwise coprime.
2. $x = 11 + 36t$: check $11 = 2\cdot 4 + 3$ and $11 = 9 + 2$. So $x \equiv 11 \pmod{36}$.
3. Exactly one (35 = 5·7, coprime moduli): $x \equiv 17 \pmod{35}$.
4. $g = \gcd(6, 9) = 3$, $1 \not\equiv 2 \pmod 3$. False: not solvable.
```

```{admonition} Solutions to Basic Practice
:class: dropdown
5. $M = 105$; $M_1 = 35, y_1 = 2$; $M_2 = 21, y_2 = 1$; $M_3 = 15, y_3 = 1$. $x_0 = 1\cdot 35\cdot 2 + 4\cdot 21\cdot 1 + 6\cdot 15\cdot 1 = 70 + 84 + 90 = 244 \equiv 34 \pmod{105}$. Check: $34 = 33 + 1$, $34 = 30 + 4$, $34 = 28 + 6$. ✓
6. $x = 2 + 5k$, $2 + 5k \equiv 3 \pmod 8$, $5k \equiv 1$, $k \equiv 5$ (since $5\cdot 5 = 25 \equiv 1$), $x = 27 \pmod{40}$.
7. $x \equiv 1 \pmod{60}$ (the lcm of 2, 3, 4, 5, 6 is 60) and $x \equiv 0 \pmod 7$. $x = 1 + 60k \equiv 1 + 4k \pmod 7$, so $4k \equiv 6$, $k \equiv 6\cdot 2 = 12 \equiv 5$ (since $4^{-1} = 2$), $x = 301$.
8. $g = 6$, $7 \equiv 1$ and $13 \equiv 1 \pmod 6$: solvable. $x = 7 + 12k$, $12k \equiv 6 \pmod{18}$, $2k \equiv 1 \pmod 3$, $k \equiv 2$, $x = 31 \pmod{36}$.
```

```{admonition} Solutions to Intermediate Practice
:class: dropdown
9. Use the same eight-step pattern as the existence proof: modulo $m$, the term $b m m'$ is a multiple of $m$, and $a n n' \equiv a$; modulo $n$ the roles swap.
10. Induct on $k$: if $m_1\cdots m_{k-1} \mid n$ and $m_k \mid n$ and $\gcd(m_1\cdots m_{k-1}, m_k) = 1$, the product divides $n$ (Lecture 1).
11. By Consequence 1 the number of solutions is the product over the prime powers of the numbers of solutions; each odd prime power gives 2 (the solutions $\pm 1$), so $2^k$ in total.
12. $m \mid (x - a)$ and $n \mid (x - a)$ imply that $\operatorname{lcm}(m, n) \mid (x - a)$, since the lcm divides every common multiple.
```

```{admonition} Solutions to Conceptual Understanding
:class: dropdown
13. Solvability of each congruence alone says nothing about consistency. The pair has $g = 2$ and $2 \not\equiv 3 \pmod 2$, so there is no solution.
14. False. For $m = 4$, $n = 6$ the system $x \equiv 1 \pmod 4$, $x \equiv 1 \pmod 6$ has solutions $x = 1$ and $x = 13$, which are different modulo $mn = 24$; the solution is unique only modulo $\operatorname{lcm}(4, 6) = 12$.
15. True (this is Exercise 22). In the example, the three pairs are consistent (modulo 2, 3, and 5 the residues agree), and the solution is $x \equiv 11 \pmod{30}$; check $11 = 6 + 5 = 10 + 1 = 11$.
16. Mod 12 with $(x \bmod 3, x \bmod 4)$: yes (3 and 4 are coprime). With $(x \bmod 2, x \bmod 6)$: no, because $x \bmod 6$ already determines $x \bmod 2$, so there are only 6 distinct pairs.
```

```{admonition} Hints for Python, Visualization, and Challenge problems
:class: dropdown
**17.** Combine the first three to get $x \equiv 23 \pmod{105}$, then solve $23 + 105k \equiv 10 \pmod{11}$. The answer is $x \equiv 758 \pmod{1155}$; verify with `all(758 % m == a for a, m in zip([2, 3, 2, 10], [3, 5, 7, 11]))`.

**18.** For each $(a, b)$ call `crt2(a, 12, b, 18)` and count the non-`None` results; the formula count is $12\cdot 18/6 = 36$.

**19.** Sort the pairs by `next_joint` and take the last. Our run gives:

<!-- output: ex19 -->
```text
   a   b  pa  pb   ya   yb  next_joint
XIII XIX  17  13 2024 2024        2245
```

The pair that has just met (in 2024) has to wait a full 221 years.

**20.** Filter `g > 1` and `~collide`, call `crt2(r.offset_a, r.period_a, (r.offset_b + 1) % r.period_b, r.period_b)`, and count the non-`None` results.

**21.** Cell $(a, b)$ is shaded exactly when $a \equiv b \pmod 6$: a periodic stripe pattern with 36 shaded cells out of 216.

**22.** Combine the first two congruences by Theorem 4.2.2 into one modulo $\operatorname{lcm}(m_1, m_2)$; check that the result is still consistent with each remaining congruence modulo gcds (a prime-by-prime argument works) and continue.

**23.** Combine the correspondence of Theorem 4.2.3 with induction on $k$.
```

## 4.2.10 Summary

The CRT says that congruences to pairwise coprime moduli can be solved simultaneously, with a solution unique modulo the product $M$; the solution is built from $M_i = M/m_i$ and the inverses $y_i$ of $M_i$ modulo $m_i$. For non-coprime moduli, the system is solvable exactly when the congruences agree modulo the gcd, and the solution is unique modulo the lcm. The correspondence $x \bmod mn \leftrightarrow (x \bmod m, x \bmod n)$ lets us count solutions of congruences modulo composite numbers by multiplying the counts for the pieces, and it re-proves that $\varphi$ is multiplicative. On real data, every 13-year cicada brood meets every 17-year brood once in 221 years (Broods XIII and XIX met in 1803 and 2024 and will meet again in 2245), while broods with the same cycle never meet.

```{admonition} Say it out loud
:class: note
In 60 seconds, explain to a classmate why two jobs with periods 12 and 18 cannot collide if one runs on days $\equiv 0 \pmod{12}$ and the other on days $\equiv 1 \pmod{18}$, but can if the second runs on days $\equiv 6 \pmod{18}$. Use the word "gcd".
```

*Parallel reading:* Burton, *Elementary Number Theory*, Chapter 4 (the section on linear congruences and the Chinese Remainder Theorem); Rosen, *Elementary Number Theory and Its Applications*, Section 3.3 (The Chinese Remainder Theorem) and Section 3.4 (Systems of Linear Congruences).
