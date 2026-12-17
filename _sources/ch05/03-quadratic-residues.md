# 5.3 Quadratic Residues

Which numbers are perfect squares modulo a prime $p$? For $p = 7$ the squares of $1, \dots, 6$ are $1, 4, 2, 2, 4, 1$, so only $1, 2, 4$ occur and $3, 5, 6$ never do. The numbers that occur are called **quadratic residues**. Half of the nonzero residues are squares, and **Euler's criterion** decides which half with a single modular exponentiation. This solves every quadratic congruence modulo an odd prime, tells us exactly when $-1$ is a square (when $p \equiv 1 \pmod 4$), and gives a closed formula for square roots when $p \equiv 3 \pmod 4$. In the data application, the fact that squares occupy only about half of the residues explains why **quadratic probing** in a hash table of prime size can reach only half of the slots, and why a load factor below $1/2$ guarantees an insertion.

**Contents**

- 5.3.1 Quadratic residues and the Legendre symbol
- 5.3.2 Half of the residues are squares
- 5.3.3 Euler's criterion
- 5.3.4 Consequences: multiplicativity, $-1$, and square roots
- 5.3.5 Solving $ax^2 + bx + c \equiv 0 \pmod p$
- 5.3.6 Do it by hand
- 5.3.7 Counterexamples and flawed proofs
- 5.3.8 Now do it in Python
- 5.3.9 Data science connection
- 5.3.10 Exercises
- 5.3.11 Summary

```{admonition} Objectives for this lecture
**You will understand:**

- the definitions of quadratic residue, non-residue, and the Legendre symbol;
- why exactly $(p-1)/2$ of the nonzero residues modulo an odd prime $p$ are squares;
- why Euler's criterion $a^{(p-1)/2} \equiv \left(\tfrac{a}{p}\right) \pmod p$ holds, and how Lagrange's theorem is used in its proof;
- why the product of two non-residues is a residue;
- when $-1$ is a quadratic residue.

**You will be able to:**

- decide whether $a$ is a quadratic residue modulo $p$ by hand for small $p$ and by fast exponentiation for large $p$;
- write two-column proofs of the half-and-half theorem, Euler's criterion, and the $-1$ criterion;
- compute square roots modulo $p \equiv 3 \pmod 4$ with the formula $a^{(p+1)/4}$;
- solve any quadratic congruence modulo an odd prime using the discriminant;
- explain, with a proof, why quadratic probing in a prime-size hash table visits $(p+1)/2$ distinct slots.
```

## 5.3.1 Quadratic residues and the Legendre symbol

```{admonition} Definition 5.3.1 (Quadratic residue)
Let $p$ be an odd prime and $a$ an integer with $p \nmid a$. Then $a$ is a **quadratic residue** modulo $p$ if $x^2 \equiv a \pmod p$ has a solution, and a **quadratic non-residue** if it has none.
```

```{admonition} Definition 5.3.2 (Legendre symbol)
For an odd prime $p$ and any integer $a$,

$$\left(\frac{a}{p}\right) = \begin{cases} \ \ 1 & \text{if } a \text{ is a quadratic residue mod } p,\\ -1 & \text{if } a \text{ is a quadratic non-residue mod } p,\\ \ \ 0 & \text{if } p \mid a.\end{cases}$$

```

The symbol is a notation, not a fraction. It depends only on $a \bmod p$.

**Example 5.3.1.** Modulo 11: $1^2, \dots, 10^2 \equiv 1, 4, 9, 5, 3, 3, 5, 9, 4, 1$. The quadratic residues are $\{1, 3, 4, 5, 9\}$ and the non-residues are $\{2, 6, 7, 8, 10\}$. So $\left(\tfrac{3}{11}\right) = 1$ and $\left(\tfrac{7}{11}\right) = -1$.

## 5.3.2 Half of the residues are squares

```{admonition} Theorem 5.3.3 (Half and half)
Let $p$ be an odd prime. Among $1, 2, \dots, p-1$ exactly $(p-1)/2$ are quadratic residues and exactly $(p-1)/2$ are non-residues. The residues are the numbers $1^2, 2^2, \dots, \left(\tfrac{p-1}{2}\right)^2 \pmod p$, and these are pairwise distinct.
```

*Two-column proof.*

| Step | Statement | Reason |
|---|---|---|
| 1 | Every quadratic residue is $x^2$ for some $x \in \{1, \dots, p-1\}$ | Definition |
| 2 | $x^2 \equiv (p - x)^2 \pmod p$ | $(p-x)^2 = p^2 - 2px + x^2$ |
| 3 | So every residue equals $x^2$ for some $x \in \{1, \dots, (p-1)/2\}$ | Steps 1 and 2 (replace $x > (p-1)/2$ by $p - x$) |
| 4 | Suppose $x^2 \equiv y^2$ with $1 \le x < y \le (p-1)/2$ | Assumption for contradiction |
| 5 | $p \mid (y - x)(y + x)$ | Step 4 |
| 6 | $p \mid (y - x)$ or $p \mid (y + x)$ | Euclid's Lemma |
| 7 | But $0 < y - x < p$ and $0 < y + x \le p - 1$ | Range of $x, y$ |
| 8 | So neither factor is divisible by $p$: contradiction | Steps 6 and 7 |
| 9 | The squares of $1, \dots, (p-1)/2$ are distinct, giving exactly $(p-1)/2$ residues | Steps 3 and 8 |
| 10 | The remaining $(p-1) - (p-1)/2 = (p-1)/2$ numbers are non-residues | Counting |

## 5.3.3 Euler's criterion

```{admonition} Theorem 5.3.4 (Euler's criterion)
Let $p$ be an odd prime and $p \nmid a$. Then

$$a^{(p-1)/2} \equiv \left(\frac{a}{p}\right) \pmod p.$$

```

*Two-column proof.*

| Step | Statement | Reason |
|---|---|---|
| 1 | $\left(a^{(p-1)/2}\right)^2 = a^{p-1} \equiv 1 \pmod p$ | Fermat's Little Theorem |
| 2 | So $y = a^{(p-1)/2}$ is a root of $y^2 - 1 \equiv 0$ | Step 1 |
| 3 | $y^2 - 1$ has at most 2 roots modulo $p$, namely $1$ and $-1$, so $a^{(p-1)/2} \equiv \pm 1$ | Lagrange's theorem (Theorem 5.1.2) |
| 4 | **Case 1: $a$ is a residue.** Write $a \equiv b^2$ with $p \nmid b$ | Definition |
| 5 | $a^{(p-1)/2} \equiv b^{p-1} \equiv 1 \pmod p$ | Fermat's Little Theorem |
| 6 | **Case 2: $a$ is a non-residue.** Consider $g(x) = x^{(p-1)/2} - 1$, of degree $(p-1)/2$ | Definition |
| 7 | Each of the $(p-1)/2$ residues is a root of $g$ (Case 1) | Steps 4 and 5 |
| 8 | By Lagrange, $g$ has no other roots | Theorem 5.1.2: at most $(p-1)/2$ roots |
| 9 | A non-residue $a$ is therefore not a root: $a^{(p-1)/2} \not\equiv 1$ | Steps 7 and 8 |
| 10 | By Step 3, $a^{(p-1)/2} \equiv -1$ | Steps 3 and 9 |

## 5.3.4 Consequences: multiplicativity, $-1$, and square roots

```{admonition} Corollary 5.3.5 (Multiplicativity)
For an odd prime $p$ and any integers $a, b$: $\ \left(\tfrac{ab}{p}\right) = \left(\tfrac{a}{p}\right)\left(\tfrac{b}{p}\right)$.
```

*Proof.* If $p$ divides $a$ or $b$, both sides are 0. Otherwise, by Euler's criterion, $\left(\tfrac{ab}{p}\right) \equiv (ab)^{(p-1)/2} = a^{(p-1)/2}b^{(p-1)/2} \equiv \left(\tfrac{a}{p}\right)\left(\tfrac{b}{p}\right) \pmod p$. Both sides lie in $\{-1, 1\}$ and $1 \not\equiv -1 \pmod p$ for odd $p$, so they are equal. $\blacksquare$

So: residue $\times$ residue = residue, residue $\times$ non-residue = non-residue, and **non-residue $\times$ non-residue = residue**.

```{admonition} Corollary 5.3.6 (When is $-1$ a square?)
For an odd prime $p$: $\ \left(\tfrac{-1}{p}\right) = (-1)^{(p-1)/2}$. Hence $-1$ is a quadratic residue if and only if $p \equiv 1 \pmod 4$.
```

*Two-column proof.*

| Step | Statement | Reason |
|---|---|---|
| 1 | $\left(\tfrac{-1}{p}\right) \equiv (-1)^{(p-1)/2} \pmod p$ | Euler's criterion with $a = -1$ |
| 2 | Both sides are $\pm 1$, so they are equal | $1 \not\equiv -1 \pmod p$ |
| 3 | If $p = 4k + 1$ then $(p-1)/2 = 2k$ is even: $-1$ is a residue | Step 2 |
| 4 | If $p = 4k + 3$ then $(p-1)/2 = 2k + 1$ is odd: $-1$ is a non-residue | Step 2 |

```{admonition} Corollary 5.3.7 (Square roots when $p \equiv 3 \pmod 4$)
If $p \equiv 3 \pmod 4$ and $a$ is a quadratic residue modulo $p$, then $x \equiv a^{(p+1)/4}$ satisfies $x^2 \equiv a$. The two roots are $\pm a^{(p+1)/4}$.
```

*Proof.* $\left(a^{(p+1)/4}\right)^2 = a^{(p+1)/2} = a\cdot a^{(p-1)/2} \equiv a \cdot 1 = a$ by Euler's criterion. The exponent $(p+1)/4$ is an integer because $p \equiv 3 \pmod 4$. $\blacksquare$

For $p \equiv 1 \pmod 4$ no such closed formula is as simple; the Tonelli–Shanks algorithm (not proved here) finds square roots in that case.

## 5.3.5 Solving $ax^2 + bx + c \equiv 0 \pmod p$

Let $p$ be an odd prime with $p \nmid a$. Multiply by $4a$ and complete the square:

$$4a(ax^2 + bx + c) = (2ax + b)^2 - D, \qquad D = b^2 - 4ac.$$

Because $4a$ is invertible modulo $p$, $ax^2 + bx + c \equiv 0$ if and only if $(2ax + b)^2 \equiv D \pmod p$. Therefore the number of roots is $1 + \left(\tfrac{D}{p}\right)$: two roots if $D$ is a residue, one if $p \mid D$, none if $D$ is a non-residue. The roots are $x \equiv (2a)^{-1}(-b \pm s)$ where $s^2 \equiv D$.

## 5.3.6 Do it by hand

**Example 5.3.2.** Is $5$ a quadratic residue modulo $29$? By Euler's criterion compute $5^{14} \pmod{29}$: $5^2 = 25 \equiv -4$, $5^4 \equiv 16$, $5^8 \equiv 256 = 8\cdot 29 + 24 \equiv 24 \equiv -5$, and $5^{14} = 5^8\cdot 5^4 \cdot 5^2 \equiv (-5)(16)(-4) = 320 = 11\cdot 29 + 1 \equiv 1$. So $\left(\tfrac{5}{29}\right) = 1$. Indeed $11^2 = 121 = 4\cdot 29 + 5$.

**Example 5.3.3.** Square roots of $2$ modulo $23$ ($23 \equiv 3 \pmod 4$): $x = 2^{6} = 64 \equiv 18$. Check: $18^2 = 324 = 14\cdot 23 + 2$. ✓ The roots are $\pm 18 \equiv 18, 5$.

**Example 5.3.4.** Solve $x^2 + 3x + 1 \equiv 0 \pmod{11}$. $D = 9 - 4 = 5$, a residue modulo 11 since $4^2 = 16 \equiv 5$. So $s = \pm 4$ and $x \equiv 2^{-1}(-3 \pm 4) = 6(1)$ or $6(-7)$: $x \equiv 6$ or $x \equiv -42 \equiv 2$. Check: $6^2 + 18 + 1 = 55 \equiv 0$ ✓, $4 + 6 + 1 = 11 \equiv 0$ ✓.

**Example 5.3.5.** Which primes $p < 30$ make $-1$ a square? $p \equiv 1 \pmod 4$: $5, 13, 17, 29$. For instance $2^2 + 1 = 5$, $5^2 + 1 = 26 = 2\cdot 13$, $4^2 + 1 = 17$, $12^2 + 1 = 145 = 5\cdot 29$.

```{admonition} Common Mistakes
:class: warning
**Reading $\left(\tfrac{a}{p}\right)$ as a fraction.** It is a symbol with values $0, \pm 1$.

**Using the symbol with a composite bottom.** The Legendre symbol is defined only for odd primes $p$. For a composite modulus such as 15, solvability of $x^2 \equiv a$ requires solvability modulo both 3 and 5 (CRT), and the symbol $\left(\tfrac{a}{15}\right)$ is not what decides it.

**Saying "$\left(\tfrac{a}{p}\right) = 1$ means $a$ is a square" without the modulus.** Every integer is a square modulo 2; being a residue is a statement about a prime $p$.

**Forgetting $p \mid a$.** Then the symbol is 0, not $\pm 1$, and the equation $x^2 \equiv 0$ has exactly one root.

**Adding instead of multiplying.** The symbol turns products into products; it does not turn sums into sums: $\left(\tfrac{1 + 1}{p}\right) \ne \left(\tfrac{1}{p}\right) + \left(\tfrac{1}{p}\right)$ in general.
```

**Quick Check 1.** List the quadratic residues modulo 13.

**Quick Check 2.** Is $-1$ a square modulo $19$?

**Quick Check 3.** Is the product of two quadratic non-residues modulo $p$ a residue or a non-residue?

```{admonition} Answers to Quick Checks
:class: dropdown
**1.** $\{1, 3, 4, 9, 10, 12\}$ (squares of $1, \dots, 6$: $1, 4, 9, 3, 12, 10$).

**2.** No: $19 \equiv 3 \pmod 4$.

**3.** A residue ($(-1)(-1) = 1$ by Corollary 5.3.5).
```

## 5.3.7 Counterexamples and flawed proofs

```{admonition} Where is the error?
A student argues: *"Modulo 7 the non-residues are $3, 5, 6$. Their product $3\cdot 5 = 15 \equiv 1$ is a residue, but $3 \cdot 6 = 18 \equiv 4$ is a residue and $5\cdot 6 = 30 \equiv 2$ is a residue. So the product of non-residues is a residue, and this proves it in general."*

**What is wrong?** The three examples agree with Corollary 5.3.5, but checking examples proves nothing in general. The proof is the multiplicativity of the Legendre symbol, which comes from Euler's criterion.
```

**Is it true?** "If $a$ and $b$ are both quadratic residues modulo $p$, then $a + b$ is a quadratic residue." False: modulo 7 the residues are $1, 2, 4$, and $1 + 2 = 3$ is a non-residue.

**Is it true?** "$x^2 \equiv a \pmod p$ has at most two solutions." True for primes $p$ (Lagrange's theorem). False for composite moduli: $x^2 \equiv 1 \pmod{15}$ has 4.

## 5.3.8 Now do it in Python

```python
import math
import random
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def is_prime(n):
    return n > 1 and all(n % q for q in range(2, int(n**0.5) + 1))

def legendre(a, p):
    a %= p
    if a == 0: return 0
    t = pow(a, (p - 1) // 2, p)
    return 1 if t == 1 else -1

print("residues mod 11:", sorted({x * x % 11 for x in range(1, 11)}), "| mod 13:", sorted({x * x % 13 for x in range(1, 13)}))
print("(5/29) =", legendre(5, 29), "| sqrt of 2 mod 23:", pow(2, 6, 23), "| roots of x^2+3x+1 mod 11:", [x for x in range(11) if (x * x + 3 * x + 1) % 11 == 0])

# Euler's criterion against brute force for all odd primes < 300
bad = 0; checked = 0
for p in [q for q in range(3, 300) if is_prime(q)]:
    squares = {x * x % p for x in range(1, p)}
    for a in range(1, p):
        checked += 1
        bad += (legendre(a, p) == 1) != (a in squares)
    assert len(squares) == (p - 1) // 2
print("Euler's criterion checked on", checked, "pairs (a, p) | disagreements with brute force:", bad)

# multiplicativity, and the -1 criterion
mult_bad = sum(legendre(a * b, p) != legendre(a, p) * legendre(b, p)
               for p in [11, 13, 101, 1009] for a in range(1, 60) for b in range(1, 60))
print("multiplicativity violations:", mult_bad)
primes = [q for q in range(3, 400) if is_prime(q)]
print("-1 is a residue exactly when p = 1 mod 4 (primes < 400):", all((legendre(-1, p) == 1) == (p % 4 == 1) for p in primes))

# square roots for p = 3 mod 4
rt_ok = 0; rt_n = 0
for p in [q for q in primes if q % 4 == 3]:
    for a in range(1, p):
        if legendre(a, p) == 1:
            rt_n += 1; rt_ok += pow(pow(a, (p + 1) // 4, p), 2, p) == a
print("square-root formula a^((p+1)/4) correct for", rt_ok, "of", rt_n, "residues")

# number of roots of a x^2 + b x + c equals 1 + (D/p)
mism = 0; tot = 0
rng = random.Random(5303)
for _ in range(3000):
    p = rng.choice([5, 7, 11, 13, 101, 103])
    a, b, c = rng.randrange(1, p), rng.randrange(p), rng.randrange(p)
    roots = sum((a * x * x + b * x + c) % p == 0 for x in range(p))
    D = (b * b - 4 * a * c) % p
    tot += 1; mism += roots != 1 + legendre(D, p)
print("quadratics tested:", tot, "| root count differs from 1 + (D/p):", mism)
```

Euler's criterion matches brute force on every pair tested, multiplicativity has no violations, and the criterion for $-1$ holds for every prime below 400. The square-root formula gives a correct root every time. For the 3,000 random quadratics, the number of roots equals $1 + \left(\tfrac{D}{p}\right)$ in every case, confirming Section 5.3.5.

## 5.3.9 Data science connection

**Quadratic probing.** An open-addressing hash table with $m$ slots stores a key with hash value $h$ in slot $h$; if the slot is taken, **quadratic probing** tries $h + 1^2, h + 2^2, h + 3^2, \dots \pmod m$. It avoids the clustering of linear probing. But which slots does the probe sequence visit? The offsets are the squares $i^2 \bmod m$, which is exactly the set of quadratic residues (together with 0)! For prime $m$, Theorem 5.3.3 says there are only $(m+1)/2$ distinct offsets.

```{admonition} Theorem 5.3.8 (Quadratic probing in a prime-size table)
Let $m$ be an odd prime. The offsets $i^2 \bmod m$ for $i = 0, 1, \dots, (m-1)/2$ are pairwise distinct. Consequently, if fewer than $(m+1)/2$ slots are occupied, an insertion by quadratic probing always finds an empty slot among the first $(m+1)/2$ probes.
```

*Two-column proof.*

| Step | Statement | Reason |
|---|---|---|
| 1 | The offset $0^2 = 0$ differs from $i^2$ for $1 \le i \le (m-1)/2$ | $m \nmid i$, so $i^2 \not\equiv 0$ (Euclid's Lemma) |
| 2 | The offsets $1^2, \dots, ((m-1)/2)^2$ are pairwise distinct modulo $m$ | Steps 4 to 8 of the proof of Theorem 5.3.3 |
| 3 | So the $(m+1)/2$ probe positions $h + i^2$, $0 \le i \le (m-1)/2$, are distinct slots | Steps 1 and 2 |
| 4 | If fewer than $(m+1)/2$ slots are occupied, at least one of these $(m+1)/2$ distinct slots is empty | Pigeonhole principle |
| 5 | Hence the insertion succeeds within $(m+1)/2$ probes | Step 4 |

If $m$ is not prime the offsets $i^2 \bmod m$ can repeat much more, and the probe sequence may be trapped in a small set of slots even when the table is nearly empty. We examine this in two ways. First, an **adversarial** case: if all slots reachable from hash value $h = 0$ are occupied, an insertion with $h = 0$ fails. How full must the table be for that to happen? Second, a **random** simulation: insert $\lfloor \alpha m \rfloor$ keys with uniformly random initial slots into an empty table, probing with $i^2$ offsets, over 100 random tables per setting, and record failed insertions and the mean number of probes.

```python
def distinct_offsets(m):
    return len({i * i % m for i in range(m)})

for m in [1009, 1013, 1021, 1000, 1001, 1024]:
    d = distinct_offsets(m)
    print(f"m={m:5d} prime={is_prime(m)!s:5} distinct offsets: {d:4d}  -> blocking set fills {d/m:.3f} of the table")

def simulate(m, load, trials, seed):
    rg = np.random.default_rng(seed)
    n = int(round(load * m))
    sq = (np.arange(m, dtype=np.int64) ** 2) % m
    failed_tables = 0; failed_keys = 0; probes = 0; placed = 0
    for _ in range(trials):
        table = np.zeros(m, dtype=bool); f = 0
        for h in rg.integers(0, m, n):
            idx = (h + sq) % m
            free = np.flatnonzero(~table[idx])
            if free.size:
                table[idx[free[0]]] = True; probes += free[0] + 1; placed += 1
            else:
                f += 1
        failed_tables += f > 0; failed_keys += f
    return failed_tables / trials, failed_keys / (trials * n), probes / placed

loads = [0.5, 0.7, 0.9, 0.95, 0.98, 1.0]
rows = []
for m in [1009, 1024]:
    for a in loads:
        ft, fk, mp = simulate(m, a, 100, seed=m + int(100 * a))
        rows.append((m, a, ft, fk, mp))
res = pd.DataFrame(rows, columns=["m", "load", "tables_with_failure", "keys_failed", "mean_probes"])
print(res.pivot(index="load", columns="m", values="tables_with_failure").round(2))
print(res.pivot(index="load", columns="m", values="mean_probes").round(2))

fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
ms = np.arange(3, 400)
d = np.array([distinct_offsets(int(m)) / m for m in ms])
pr = np.array([is_prime(int(m)) for m in ms])
ax[0].scatter(ms[~pr], d[~pr], s=7, color="#999999", label="composite m")
ax[0].scatter(ms[pr], d[pr], s=9, color="#C44E52", label="prime m: (m+1)/(2m)")
ax[0].set_xlabel("table size m"); ax[0].set_ylabel("share of slots reachable by i^2 mod m"); ax[0].legend(fontsize=8)
ax[0].set_title("Squares reach about half the slots at best")
for m, c in [(1009, "#C44E52"), (1024, "#4C72B0")]:
    sub = res[res.m == m]
    ax[1].plot(sub.load, sub.tables_with_failure, "o-", color=c, label=f"m = {m}")
ax[1].set_xlabel("load factor"); ax[1].set_ylabel("share of random tables with a failed insertion"); ax[1].legend()
ax[1].set_title("Random fill: failures only near a full table")
plt.tight_layout(); plt.savefig("../figures/fig_5_3_probing.png", dpi=130)
```

![Figure 5.3](figures/fig_5_3_probing.png)

*Figure 5.3. Left: the share of table slots reachable by quadratic probing offsets for every table size below 400; primes sit at one half. Right: in simulated random fills, the share of tables with at least one failed insertion for a prime size (1009) and a power of two (1024).*

**Reading the result.** (Numbers come from simulated tables.) The left panel and the printed table agree with the theorem: for prime $m$ exactly $(m+1)/2$ slots are reachable (505 of 1009), while composite sizes such as $1000$, $1001$, $1024$ reach only about 16% to 17%. So an adversary (or an unlucky cluster of hash values) needs to fill only 172 of 1,024 slots, about 17% of the table, to block every insertion with the same hash value in a size-1024 table, but needs 505 of 1,009 slots (50%) in the prime table. For *random* keys, however, the simulation shows no failures at all up to a load of 0.95 for either size, and the average number of probes is almost the same for both sizes at every load up to 0.98 (for example 2.73 and 2.77 at load 0.90), so in everyday random-key use the difference is invisible until the table is almost full. In this experiment failures began at load 0.98 for size 1024 (42 of 100 tables) and only at load 1.0 for size 1009 (73 of 100 tables). The theorem is therefore a **worst-case guarantee**, not a prediction of typical behavior. Practical guidance (a design recommendation, not a theorem): use a prime table size and keep the load factor below $1/2$ if you need a guarantee for any hash values.

**Looking ahead.** Lecture 5.4 computes $\left(\tfrac{a}{p}\right)$ for large $a$ and $p$ without exponentiating, using the law of quadratic reciprocity.

## 5.3.10 Exercises

### Quick Check

1. List the quadratic residues modulo 7 and modulo 17.
2. Compute $\left(\tfrac{10}{13}\right)$.
3. Is $-1$ a quadratic residue modulo 37? Modulo 43?
4. How many solutions does $x^2 \equiv 0 \pmod{11}$ have?

### Basic Practice

5. Use Euler's criterion to decide whether $3$ is a quadratic residue modulo $17$ and modulo $13$.
6. Find the square roots of $5$ modulo $19$ (hint: $19 \equiv 3 \pmod 4$).
7. Solve $x^2 + x + 1 \equiv 0 \pmod{13}$ and $x^2 + x + 1 \equiv 0 \pmod{11}$.
8. Solve $x^2 - 5x + 6 \equiv 0 \pmod{23}$ both by factoring and by the discriminant.

### Intermediate Practice

9. Prove, as a two-column proof, that if $p \equiv 1 \pmod 4$, then $x^2 \equiv -1 \pmod p$ has the solution $x = \left(\tfrac{p-1}{2}\right)!$. (Hint: pair $j$ with $p - j$ in Wilson's theorem.)
10. Prove that the product of all quadratic residues modulo $p$ is $\equiv (-1)^{(p+1)/2}$ modulo $p$. (Hint: $g(x) = x^{(p-1)/2} - 1 \equiv \prod (x - r)$ over the residues $r$; set $x = 0$.)
11. Prove that if $p \equiv 3 \pmod 4$ and $a$ is a residue, then exactly one of $a^{(p+1)/4}$ and $-a^{(p+1)/4}$ is itself a residue. (Hint: $-1$ is a non-residue.)
12. Prove that for an odd prime $p$, the sum $\sum_{a=1}^{p-1}\left(\tfrac{a}{p}\right) = 0$.

### Conceptual Understanding

13. **Valid or invalid?** "$a$ is a quadratic residue modulo $15$ iff it is a quadratic residue modulo $3$ and modulo $5$." Decide, using the CRT.
14. **Is it true?** "The sum of two quadratic non-residues is a non-residue." Test with $p = 7$, $p = 11$.
15. **Counterexample or proof?** "For every odd prime $p$, $2$ is a quadratic residue." Decide with $p = 3, 5, 7$.
16. **Where is the error?** "Since $\left(\tfrac{a}{p}\right) = a^{(p-1)/2}$, we have $\left(\tfrac{2}{7}\right) = 2^3 = 8 = 1$ and $\left(\tfrac{3}{7}\right) = 3^3 = 27 = -1$." Find any error and say what it should read.

### Python Practice

17. For every prime $p < 100$ and every $a$, compare `legendre(a, p)` with a brute-force test.
18. List the primes $p < 200$ for which $2$ is a quadratic residue, and for which $3$ is a quadratic residue. Look at the residues of $p$ modulo 8 and modulo 12.
19. Implement Tonelli–Shanks (look it up) or a brute-force root finder and test on $p = 1009$ (note $1009 \equiv 1 \pmod 4$).
20. Simulate quadratic probing with table size 1013 at load factors from 0.9 to 1.0 and compare failure rates with those for size 1009 and 1024.

### Visualization Practice

21. For $p = 101$, plot the points $(x, x^2 \bmod 101)$ for $x = 0, \dots, 100$ and mark the symmetry $x \leftrightarrow p - x$.

### Challenge

22. Prove that for an odd prime $p$ and $p \nmid a$, the congruence $x^2 \equiv a \pmod p$ has the same number of solutions as $x^{2} \equiv a b^2$ for any $b \not\equiv 0$, and use this to show that $\left(\tfrac{ab^2}{p}\right) = \left(\tfrac{a}{p}\right)$.
23. Prove that every residue class modulo an odd prime $p$ is a sum of two squares (hint: count solutions of $x^2 + y^2 = a$, using the pigeonhole principle on $x^2$ and $a - y^2$, each taking $(p+1)/2$ values).

### Hints and Solutions

```{admonition} Solutions to Quick Check
:class: dropdown
1. Modulo 7: $\{1, 2, 4\}$. Modulo 17: $\{1, 2, 4, 8, 9, 13, 15, 16\}$.
2. $10 \equiv 6^2 = 36 \equiv 10$, so $\left(\tfrac{10}{13}\right) = 1$.
3. $37 \equiv 1 \pmod 4$: yes. $43 \equiv 3 \pmod 4$: no.
4. Exactly one ($x \equiv 0$).
```

```{admonition} Solutions to Basic Practice
:class: dropdown
5. Modulo 17: $3^8 = (3^4)^2 = 81^2 \equiv (-4)^2 = 16 \equiv -1$: non-residue. Modulo 13: $3^6 = 729 = 56\cdot 13 + 1 \equiv 1$: residue ($4^2 = 16 \equiv 3$).
6. $x = 5^5 = 3125 = 164\cdot 19 + 9 \equiv 9$; check $81 = 4\cdot 19 + 5$. Roots: $9$ and $10$.
7. Modulo 13: $D = 1 - 4 = -3 \equiv 10$, residue ($6^2 = 36 \equiv 10$): $x = 2^{-1}(-1 \pm 6) = 7(5)$ or $7(-7)$: $x \equiv 35 \equiv 9$ and $x \equiv -49 \equiv 3$. Modulo 11: $D \equiv -3 \equiv 8$, a non-residue (residues $\{1, 3, 4, 5, 9\}$): no roots.
8. Factoring: $(x - 2)(x - 3)$, roots $2, 3$. $D = 25 - 24 = 1$, $s = \pm 1$, $x = 2^{-1}(5 \pm 1) = 12\cdot 6 = 72 \equiv 3$ and $12\cdot 4 = 48 \equiv 2$.
```

```{admonition} Solutions to Intermediate Practice
:class: dropdown
9. By Wilson, $(p-1)! \equiv -1$. Write $(p-1)! = \prod_{j=1}^{(p-1)/2} j(p - j) \equiv \prod (-j^2) = (-1)^{(p-1)/2}\left(\left(\tfrac{p-1}{2}\right)!\right)^2$. For $p \equiv 1 \pmod 4$, $(-1)^{(p-1)/2} = 1$, so $\left(\left(\tfrac{p-1}{2}\right)!\right)^2 \equiv -1$.
10. From $x^{(p-1)/2} - 1 \equiv \prod_r (x - r)$ (all $(p-1)/2$ residues are roots, so by Exercise 11 of Lecture 5.1), setting $x = 0$ gives $-1 \equiv (-1)^{(p-1)/2}\prod r$, so $\prod r \equiv (-1)^{(p+1)/2}$.
11. Since $\left(\tfrac{-1}{p}\right) = -1$, exactly one of $x$ and $-x$ is a residue (multiplicativity). For $x = a^{(p+1)/4}$, Euler's criterion gives $\left(\tfrac{x}{p}\right) \equiv x^{(p-1)/2} = a^{(p+1)(p-1)/8} = \left(a^{(p-1)/2}\right)^{(p+1)/4} \equiv 1$, so $x$ is the residue root.
12. Exactly $(p-1)/2$ terms equal $+1$ and $(p-1)/2$ equal $-1$ (Theorem 5.3.3).
```

```{admonition} Solutions to Conceptual Understanding
:class: dropdown
13. Valid for odd coprime parts: $a$ is a square mod 15 iff $x^2 \equiv a$ is solvable mod 3 and mod 5 (CRT). For $a$ coprime to 15 it means being a residue modulo both.
14. False: modulo 7, non-residues $3, 5, 6$: $3 + 5 = 8 \equiv 1$ is a residue.
15. False: $2$ is a non-residue modulo 3 and modulo 5 ($5$: residues $\{1, 4\}$); modulo 7, $3^2 = 9 \equiv 2$ is a residue.
16. The only flaw is notation: $8 = 1$ and $27 = -1$ are false as equalities. They should read $2^3 = 8 \equiv 1$ and $3^3 = 27 \equiv -1 \pmod 7$; the conclusions $\left(\tfrac{2}{7}\right) = 1$ and $\left(\tfrac{3}{7}\right) = -1$ are correct (check: $3^2 = 9 \equiv 2$ and the residues modulo 7 are $\{1, 2, 4\}$).
```

```{admonition} Hints for Python, Visualization, and Challenge problems
:class: dropdown
**17.** Reuse the Euler's criterion loop of the lecture with $p < 100$.

**18.** Expect $2$ to be a residue when $p \equiv \pm 1 \pmod 8$ and $3$ when $p \equiv \pm 1 \pmod{12}$; this is proved in Lecture 5.4.

**19.** For $p \equiv 1 \pmod 4$ search $x$ with $x^2 \equiv a$ directly or implement Tonelli–Shanks.

**20.** Use the simulation `insert_failures` with $m = 1013$.

**21.** Draw vertical lines to show that $x$ and $p - x$ give the same height.

**22.** If $x_0^2 \equiv a$ then $(bx_0)^2 \equiv ab^2$, and conversely multiply by $b^{-1}$; or use multiplicativity with $\left(\tfrac{b^2}{p}\right) = 1$.

**23.** The sets $\{x^2\}$ and $\{a - y^2\}$ each have $(p+1)/2$ elements, so they intersect.
```

## 5.3.11 Summary

For an odd prime $p$ exactly half of the nonzero residues are quadratic residues, namely the squares of $1, \dots, (p-1)/2$. **Euler's criterion** $a^{(p-1)/2} \equiv \left(\tfrac{a}{p}\right)$ decides membership and is proved with Fermat's theorem and Lagrange's theorem. The Legendre symbol is multiplicative, $-1$ is a residue iff $p \equiv 1 \pmod 4$, and for $p \equiv 3 \pmod 4$ the square roots of a residue $a$ are $\pm a^{(p+1)/4}$. A quadratic congruence modulo $p$ has $1 + \left(\tfrac{D}{p}\right)$ roots, with $D = b^2 - 4ac$. In hash tables, quadratic probing in a table of prime size $m$ reaches only $(m+1)/2$ distinct slots, which guarantees success when fewer than $(m+1)/2$ slots are used.

```{admonition} Say it out loud
:class: note
In 60 seconds, explain to a classmate why exactly half of the nonzero residues modulo a prime are squares, and how that leads to a load factor limit of 1/2 for quadratic probing.
```

*Parallel reading:* Burton, *Elementary Number Theory*, Chapter 9 (Section 9.1 Euler's Criterion and Section 9.2 The Legendre Symbol and Its Properties); Rosen, *Elementary Number Theory and Its Applications*, Section 9.1 (Quadratic Residues).
