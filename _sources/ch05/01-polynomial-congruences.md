# 5.1 Polynomial Congruences

So far we have solved congruences of degree one: $ax \equiv b \pmod m$. In this lecture we meet congruences of higher degree, such as $x^2 \equiv 1 \pmod{8}$ or $x^3 + 2x + 5 \equiv 0 \pmod{35}$. The main result is a theorem of Lagrange: **modulo a prime $p$, a nonzero polynomial of degree $n$ has at most $n$ roots**. This looks just like what we know for real numbers, but it is false modulo composite numbers (we have already seen four solutions of $x^2 \equiv 1 \pmod{15}$), and the proof shows exactly where primality is used. We then use the Chinese Remainder Theorem to reduce a congruence modulo $n$ to congruences modulo prime powers. In the data application, Lagrange's theorem becomes a *collision bound* for polynomial hashing of strings.

**Contents**

- 5.1.1 Polynomial congruences and their roots
- 5.1.2 Lagrange's theorem
- 5.1.3 Two consequences: $x^{p-1} - 1$ and Wilson's theorem again
- 5.1.4 Composite moduli
- 5.1.5 Do it by hand
- 5.1.6 Counterexamples and flawed proofs
- 5.1.7 Now do it in Python
- 5.1.8 Data science connection
- 5.1.9 Exercises
- 5.1.10 Summary

```{admonition} Objectives for this lecture
**You will understand:**

- that a root of $f(x) \equiv 0 \pmod m$ is a residue class $x$ with $m \mid f(x)$, and that roots are counted *modulo $m$*;
- that modulo a prime $p$, a polynomial of degree $n$ with leading coefficient not divisible by $p$ has at most $n$ roots (Lagrange), and that the proof uses Euclid's Lemma;
- that this fails for composite moduli, and why;
- that a polynomial congruence modulo $n = m_1\cdots m_k$ (pairwise coprime) has as many roots as the product of the numbers of roots modulo the $m_i$;
- that two distinct strings collide under a random polynomial hash with probability at most (degree)/$p$.

**You will be able to:**

- evaluate a polynomial congruence at all residues and list its roots;
- write a two-column proof of Lagrange's theorem by induction;
- derive $x^{p-1} - 1 \equiv \prod_{a=1}^{p-1}(x - a) \pmod p$ and recover Wilson's theorem from it;
- count roots modulo a composite number with the CRT;
- give a counterexample showing why a statement about roots can fail modulo a composite;
- compute collision counts for a polynomial string hash in Python and compare them with the Lagrange bound.
```

## 5.1.1 Polynomial congruences and their roots

Let $f(x) = a_nx^n + \cdots + a_1x + a_0$ with integer coefficients, and $m \ge 2$.

```{admonition} Definition 5.1.1 (Root of a polynomial congruence)
An integer $r$ is a **root** (or solution) of $f(x) \equiv 0 \pmod m$ if $f(r) \equiv 0 \pmod m$. If $r$ is a root and $r' \equiv r \pmod m$, then $r'$ is also a root (because $f(r') \equiv f(r)$ by Theorem 4.1.3). So roots are counted as **residue classes**: the number of roots is the number of $r \in \{0, 1, \dots, m-1\}$ with $f(r) \equiv 0$.
```

The **degree** of $f$ modulo $p$ is the largest $k$ with $a_k \not\equiv 0 \pmod p$. This matters: $f(x) = 5x^3 + x + 1$ has degree 3 over the integers but degree 1 modulo 5 (the equation is $x + 1 \equiv 0$, with one root).

**Example 5.1.1.** For $f(x) = x^2 + 1$ modulo 5: $f(0) = 1$, $f(1) = 2$, $f(2) = 5 \equiv 0$, $f(3) = 10 \equiv 0$, $f(4) = 17 \equiv 2$. The roots are $x \equiv 2$ and $x \equiv 3$: two roots for a degree-2 polynomial. Modulo 7, $x^2 + 1$ has no roots at all ($f(0), \dots, f(6)$ are $1, 2, 5, 3, 3, 5, 2$).

## 5.1.2 Lagrange's theorem

A root can be divided out of a polynomial. For any $a$, long division by the monic polynomial $x - a$ gives $f(x) = (x - a)g(x) + f(a)$, where $g$ has integer coefficients, degree $\deg f - 1$, and the same leading coefficient as $f$ (this is the Remainder Theorem, valid over the integers and hence modulo any $m$). If $f(a) \equiv 0 \pmod m$, then $f(x) \equiv (x - a)g(x) \pmod m$.

```{admonition} Theorem 5.1.2 (Lagrange's theorem)
Let $p$ be prime and $f(x) = a_nx^n + \cdots + a_0$ with $n \ge 1$ and $p \nmid a_n$. Then $f(x) \equiv 0 \pmod p$ has at most $n$ roots modulo $p$.
```

*Two-column proof (induction on $n$).*

| Step | Statement | Reason |
|---|---|---|
| 1 | **Base case $n = 1$.** $a_1x + a_0 \equiv 0$ is the congruence $a_1x \equiv -a_0 \pmod p$ | Rewrite |
| 2 | Since $p \nmid a_1$, $\gcd(a_1, p) = 1$ and there is exactly one solution modulo $p$ | Theorem 4.1.4 |
| 3 | So the claim holds for $n = 1$ | Step 2 |
| 4 | **Inductive step.** Assume the claim for all degrees $n - 1$ (with $n \ge 2$), and let $f$ have degree $n$ | Induction hypothesis |
| 5 | Suppose, for contradiction, that $f$ has $n + 1$ distinct roots $r_0, r_1, \dots, r_n$ modulo $p$ | Assumption for contradiction |
| 6 | $f(x) \equiv (x - r_0)\,g(x) \pmod p$, with $g$ of degree $n - 1$ and leading coefficient $a_n$ | Remainder Theorem and $f(r_0) \equiv 0$ |
| 7 | For $i \ge 1$: $0 \equiv f(r_i) \equiv (r_i - r_0)\,g(r_i) \pmod p$ | Step 6 evaluated at $r_i$ |
| 8 | $p \nmid (r_i - r_0)$ for $i \ge 1$ | The roots are distinct modulo $p$ |
| 9 | Hence $p \mid g(r_i)$, i.e., $g(r_i) \equiv 0 \pmod p$ for $i = 1, \dots, n$ | Euclid's Lemma ($p$ prime), Steps 7 and 8 |
| 10 | So $g$, of degree $n - 1$ and with $p \nmid a_n$, has $n$ distinct roots modulo $p$ | Step 9 |
| 11 | This contradicts the induction hypothesis (at most $n - 1$ roots) | Step 10 |
| 12 | Therefore $f$ has at most $n$ roots modulo $p$ | Steps 5 to 11 |

**Where primality was used.** Step 9 uses Euclid's Lemma: a product that is $\equiv 0$ forces a factor to be $\equiv 0$. Modulo a composite number a product of two nonzero residues can be zero ($3\cdot 5 \equiv 0 \pmod{15}$), and the whole argument collapses.

```{admonition} Corollary 5.1.3 (Two polynomials that agree too often)
If $p$ is prime and a polynomial $h(x)$ of degree $\le n$ has **more than $n$** roots modulo $p$, then every coefficient of $h$ is divisible by $p$.
```

*Proof.* If some coefficient were not divisible by $p$, then $h$ would have a degree $k \le n$ modulo $p$, and Theorem 5.1.2 would give at most $k \le n$ roots (if $k = 0$, $h$ is a nonzero constant and has no roots). $\blacksquare$

## 5.1.3 Two consequences: $x^{p-1} - 1$ and Wilson's theorem again

By Fermat's Little Theorem, each of $1, 2, \dots, p - 1$ is a root of $x^{p-1} - 1 \pmod p$. That is $p - 1$ roots for a polynomial of degree $p - 1$: the maximum allowed.

```{admonition} Theorem 5.1.4 (Factorization of $x^{p-1} - 1$)
For a prime $p$, $\ x^{p-1} - 1 \equiv (x - 1)(x - 2)\cdots(x - (p-1)) \pmod p$ as polynomials, meaning that all coefficients of the difference are divisible by $p$.
```

*Two-column proof.*

| Step | Statement | Reason |
|---|---|---|
| 1 | Let $h(x) = (x^{p-1} - 1) - (x - 1)(x - 2)\cdots(x - (p-1))$ | Definition |
| 2 | Both $x^{p-1} - 1$ and the product are monic of degree $p - 1$ | Definition |
| 3 | The $x^{p-1}$ terms cancel, so $\deg h \le p - 2$ | Step 2 |
| 4 | For $a = 1, \dots, p - 1$: $a^{p-1} - 1 \equiv 0$ and the product vanishes at $x = a$, so $h(a) \equiv 0 \pmod p$ | Fermat's Little Theorem |
| 5 | $h$ has $p - 1$ roots modulo $p$, more than its degree bound $p - 2$ | Steps 3 and 4 |
| 6 | Every coefficient of $h$ is divisible by $p$ | Corollary 5.1.3 |

Setting $x = 0$ in Theorem 5.1.4 gives $-1 \equiv (-1)^{p-1}(p-1)! \pmod p$. For odd $p$, $(-1)^{p-1} = 1$, so $(p-1)! \equiv -1 \pmod p$. **This is Wilson's theorem**, now proved without pairing inverses.

## 5.1.4 Composite moduli

If $m = m_1m_2\cdots m_k$ with pairwise coprime $m_i$, then by the CRT (Theorem 4.2.1, Consequence 1 of Section 4.2.4) $f(r) \equiv 0 \pmod m$ if and only if $f(r) \equiv 0 \pmod{m_i}$ for every $i$, and the number of roots modulo $m$ is the product of the numbers of roots modulo the $m_i$. So to solve $f(x) \equiv 0 \pmod m$:

1. Factor $m$ into prime powers $p_i^{e_i}$.
2. Solve modulo each prime power (Lecture 5.2 handles prime powers).
3. Combine with the CRT.

**Example 5.1.2.** Solve $x^2 + 1 \equiv 0 \pmod{65}$. Since $65 = 5\cdot 13$: modulo 5 the roots are $\{2, 3\}$; modulo 13, $5^2 + 1 = 26 \equiv 0$ and $8^2 + 1 = 65 \equiv 0$, so $\{5, 8\}$. Four combinations; CRT gives the roots $8, 18, 47, 57 \pmod{65}$. (Check $18^2 + 1 = 325 = 5\cdot 65$.) For a prime $13$ the number of roots is at most 2, but for $65$ there are four.

```{admonition} Common Mistakes
:class: warning
**Applying Lagrange's theorem to a composite modulus.** $x^2 \equiv 1 \pmod 8$ has four roots ($1, 3, 5, 7$) and $x^2 \equiv 0 \pmod{p^2}$ has $p$ roots (every multiple of $p$).

**Ignoring the leading coefficient.** If $p \mid a_n$ the true degree is lower, so check $a_n \not\equiv 0$ before counting.

**Confusing polynomials with functions.** $x^p - x$ is zero as a *function* modulo $p$ (every residue is a root) but is **not** the zero polynomial: its coefficients are $1$ and $-1$. Lagrange's theorem is about polynomials of degree less than $p$, or polynomials after reducing their degree.

**Counting roots as integers.** $x \equiv 2 \pmod 5$ is *one* root, not infinitely many.
```

**Quick Check 1.** How many roots can $3x^4 + x + 2 \equiv 0 \pmod 7$ have at most?

**Quick Check 2.** How many roots does $x^2 \equiv 1 \pmod{21}$ have?

```{admonition} Answers to Quick Checks
:class: dropdown
**1.** At most 4 (the leading coefficient 3 is not divisible by 7).

**2.** Modulo 3: two roots ($\pm 1$); modulo 7: two roots. By the CRT, $2\cdot 2 = 4$ roots modulo 21: $1, 8, 13, 20$.
```

## 5.1.5 Do it by hand

**Example 5.1.3.** Find all roots of $x^3 + x + 1 \equiv 0 \pmod 5$. Evaluate: $f(0) = 1$, $f(1) = 3$, $f(2) = 11 \equiv 1$, $f(3) = 31 \equiv 1$, $f(4) = 69 \equiv 4$. No roots. A polynomial of degree 3 may have 0, 1, 2, or 3 roots; it is irreducible modulo 5 here.

**Example 5.1.4.** Find all roots of $x^3 - x \equiv 0 \pmod 7$. By Fermat $x^7 \equiv x$, but here the degree is 3: factor $x^3 - x = x(x - 1)(x + 1)$. By Euclid's Lemma, a root satisfies $x \equiv 0$, $1$, or $-1 \equiv 6$. Exactly 3 roots, matching the degree bound.

**Example 5.1.5.** Count the roots of $x^2 + x + 2 \equiv 0 \pmod{15}$. Modulo 3: $f(0) = 2$, $f(1) = 4 \equiv 1$, $f(2) = 8 \equiv 2$: none. So there are **no** roots modulo 15, whatever happens modulo 5.

**Example 5.1.6 (the key idea behind hashing).** Let $p = 1009$ and define $D(x) = x^2 + 1$. Since $1009 \equiv 1 \pmod 4$, $-1$ is a square modulo $1009$ (we will prove why in Lecture 5.3); the two roots are $x \equiv 469$ and $540$ (check: $469^2 + 1 = 219962 = 218\cdot 1009$). Lagrange's theorem says these are the only two.

## 5.1.6 Counterexamples and flawed proofs

```{admonition} Where is the error?
A student argues: *"By Lagrange's theorem the congruence $x^2 \equiv 1 \pmod{8}$ has at most 2 roots. I found $x = 1$ and $x = 7$, so those are the only ones."*

**What is wrong?** Lagrange's theorem needs a *prime* modulus. Modulo 8 there are four roots, $1, 3, 5, 7$ ($3^2 = 9 \equiv 1$ and $5^2 = 25 \equiv 1$). The proof breaks in Step 9: $8 \mid (x - 1)(x + 1)$ does not force $8$ to divide a factor ($x = 3$: $2\cdot 4$).
```

**Is it true?** "If $f(x) \equiv 0 \pmod p$ has $n$ roots and $\deg f = n$, then $f$ splits completely into linear factors." True when $p \nmid a_n$: dividing out the roots one at a time (as in Step 6) leaves a constant $a_n$, so $f(x) \equiv a_n(x - r_1)\cdots(x - r_n)$.

**Is it true?** "A polynomial that is $\equiv 0 \pmod p$ for every integer $x$ must have all coefficients divisible by $p$." False: $x^p - x$ (for $p = 2$: $x^2 - x = x(x - 1)$, a product of two consecutive integers, always even). It is true for polynomials of degree less than $p$ (Corollary 5.1.3).

## 5.1.7 Now do it in Python

```python
import math
import random
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def roots_mod(coeffs, m):
    """Roots in 0..m-1 of c0 + c1 x + c2 x^2 + ... modulo m."""
    return [r for r in range(m)
            if sum(c * pow(r, i, m) for i, c in enumerate(coeffs)) % m == 0]

print("x^2+1 mod 5:", roots_mod([1, 0, 1], 5), "| mod 7:", roots_mod([1, 0, 1], 7), "| mod 65:", roots_mod([1, 0, 1], 65))
print("x^3+x+1 mod 5:", roots_mod([1, 1, 0, 1], 5), "| x^3-x mod 7:", roots_mod([0, -1, 0, 1], 7))
print("x^2+x+2 mod 15:", roots_mod([2, 1, 1], 15), "| x^2-1 mod 8:", roots_mod([-1, 0, 1], 8), "| x^2-1 mod 21:", roots_mod([-1, 0, 1], 21))
print("x^2+1 mod 1009:", roots_mod([1, 0, 1], 1009))

# Lagrange's theorem on 20,000 random polynomials with p not dividing the leading coefficient
rng = random.Random(5101)
viol = 0; tested = 0; maxratio = 0
for _ in range(20000):
    p = rng.choice([5, 7, 11, 13, 101])
    n = rng.randint(1, 6)
    coeffs = [rng.randrange(p) for _ in range(n)] + [rng.randrange(1, p)]
    r = len(roots_mod(coeffs, p))
    tested += 1; viol += r > n
print("random polynomials tested:", tested, "| with more roots than degree:", viol)

# Composite moduli: the number of roots of a random polynomial can exceed the degree
over = 0
for _ in range(2000):
    m = rng.choice([8, 15, 21, 35, 60, 105])
    n = rng.randint(1, 3)
    coeffs = [rng.randrange(m) for _ in range(n)] + [1]
    over += len(roots_mod(coeffs, m)) > n
print("monic random polynomials mod composite m with more roots than degree (2000 tried):", over)

# Wilson's theorem from x^(p-1) - 1 = prod (x - a): compare coefficients mod p for p = 7, 11
def poly_mul(a, b, p):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] = (out[i + j] + x * y) % p
    return out
for p in [7, 11]:
    prod = [1]
    for a in range(1, p):
        prod = poly_mul(prod, [-a % p, 1], p)
    print(f"p={p}: prod (x-a) coefficients mod p:", prod, "| equals x^(p-1) - 1:", prod == [p - 1] + [0] * (p - 2) + [1])
```

The first lines reproduce the hand work: $x^2 + 1$ has roots $\{2, 3\}$ mod 5, none mod 7, and $\{8, 18, 47, 57\}$ mod 65; $x^3 + x + 1$ has no roots mod 5; $x^3 - x$ has roots $\{0, 1, 6\}$ mod 7; $x^2 + x + 2$ has none mod 15; $x^2 - 1$ has four roots mod 8 and mod 21; $x^2 + 1$ has roots 469 and 540 mod 1009. In 20,000 random polynomials modulo a prime, none had more roots than its degree, as Lagrange's theorem says. For composite moduli the picture changes: 149 of 2,000 random monic polynomials modulo a composite $m$ had more roots than their degree. The last two lines confirm Theorem 5.1.4 for $p = 7$ and $p = 11$: the expanded product $\prod (x - a)$ equals $x^{p-1} - 1$ with all coefficients reduced modulo $p$.

## 5.1.8 Data science connection

**Polynomial rolling hash.** Document fingerprinting and string matching (the Rabin–Karp method) hash a string $s = s_0s_1\cdots s_{L-1}$ by

$$H_b(s) = s_0 + s_1b + s_2b^2 + \cdots + s_{L-1}b^{L-1} \pmod p,$$

where $p$ is a prime and $b$ is a *base* chosen at random from $0, \dots, p-1$. Two *different* strings $s \ne t$ of length $L$ collide when $H_b(s) = H_b(t)$, that is, when $b$ is a root of

$$D(x) = \sum_{i}(s_i - t_i)x^i \pmod p.$$

If the alphabet is small enough that the coefficients $s_i - t_i$ are not divisible by $p$ whenever $s_i \ne t_i$, then $D$ is a **nonzero** polynomial of degree at most $L - 1$ modulo $p$, and by Lagrange's theorem it has at most $L - 1$ roots. So for a random base,

$$\Pr[\text{collision}] \ \le\ \frac{\deg D}{p} \ \le\ \frac{L - 1}{p}.$$

**Real typing errors.** Wikipedia's editors keep a machine-readable list of common English misspellings, each paired with its correction. The file `wikipedia_misspellings_equal_length.xlsx` (sheet `pairs`, columns `misspelling`, `correct`) keeps the 1,487 pairs where both words have the same length, such as `teh`/`the` and `recieve`/`receive`; the sheet `source` gives the page revision, the licence (CC BY-SA 4.0) and the access date. A spell-checker or a deduplication job that hashes words must not let a misspelling and its correction collide too often. With $p = 1009$ we can check the bound exactly by trying all 1,009 bases. Evaluating $D(b)$ for every base at once (Horner's rule on a NumPy array) is the same as comparing $H_b$ of the two words.

```python
pairs = pd.read_excel("../data/wikipedia_misspellings_equal_length.xlsx", sheet_name="pairs")
P = 1009
bases = np.arange(P)

def poly_hash(s, b, p=P):
    return sum((ord(c) - 96) * pow(b, i, p) for i, c in enumerate(s)) % p

def colliding_bases(s, t, p=P):
    """All bases b in 0..p-1 with H_b(s) = H_b(t), found as the roots of D(x) = sum (s_i - t_i) x^i mod p."""
    d = [ord(x) - ord(y) for x, y in zip(s, t)]
    v = np.zeros(p, dtype=np.int64)
    for c in reversed(d):
        v = (v * bases + c) % p
    return np.flatnonzero(v == 0), max(i for i, c in enumerate(d) if c != 0)

records = []
for r in pairs.itertuples():
    bad, deg = colliding_bases(r.misspelling, r.correct)
    records.append((r.misspelling, r.correct, len(r.correct), deg, len(bad), 0 in bad, 1 in bad,
                    sorted(r.misspelling) == sorted(r.correct)))
res = pd.DataFrame(records, columns=["misspelling", "correct", "length", "degree", "colliding_bases",
                                     "b0_bad", "b1_bad", "same_letters"])
res["share"] = res.colliding_bases / P
res["bound"] = res.degree / P
print("pairs:", len(res), "| every pair has colliding bases <= degree of D:", bool((res.colliding_bases <= res.degree).all()))
print("'teh' vs 'the': degree", res.degree[res.misspelling == "teh"].item(), "| colliding bases",
      [b for b in range(P) if poly_hash("teh", b) == poly_hash("the", b)])
print("mean colliding bases:", round(float(res.colliding_bases.mean()), 3), "| max:", int(res.colliding_bases.max()),
      "| pairs with no colliding base:", int((res.colliding_bases == 0).sum()))
print("mean collision share:", round(100 * float(res.share.mean()), 3), "% | mean Lagrange bound:", round(100 * float(res.bound.mean()), 3), "%")
print("pairs where the bound is attained:", int((res.colliding_bases == res.degree).sum()))
print("base 0 collides:", int(res.b0_bad.sum()), "pairs | base 1 collides:", int(res.b1_bad.sum()),
      "pairs | pairs using the same letters (swaps):", int(res.same_letters.sum()))
print("worst pairs:")
print(res.sort_values("colliding_bases", ascending=False).head(3)[["misspelling", "correct", "degree", "colliding_bases"]].to_string(index=False))

fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
jit = np.random.default_rng(0).uniform(-0.15, 0.15, len(res))
ax[0].scatter(res.degree + jit, res.colliding_bases + jit[::-1], s=8, alpha=0.4, color="#4C72B0")
ax[0].plot([0, res.degree.max()], [0, res.degree.max()], "k--", lw=1, label="Lagrange bound")
ax[0].set_xlabel("degree of the difference polynomial D"); ax[0].set_ylabel("bases b with a collision (out of 1009)")
ax[0].set_title("No pair exceeds the bound"); ax[0].legend()
ax[1].bar(*np.unique(res.colliding_bases, return_counts=True), color="#C44E52")
ax[1].set_xlabel("number of colliding bases"); ax[1].set_ylabel("number of word pairs"); ax[1].set_title("Most pairs collide for one or two bases")
plt.tight_layout(); plt.savefig("../figures/fig_5_1_hash.png", dpi=130)
```

<!-- output: hash -->
```text
pairs: 1487 | every pair has colliding bases <= degree of D: True
'teh' vs 'the': degree 2 | colliding bases [0, 1]
mean colliding bases: 1.518 | max: 7 | pairs with no colliding base: 18
mean collision share: 0.15 % | mean Lagrange bound: 0.43 %
pairs where the bound is attained: 236
base 0 collides: 1441 pairs | base 1 collides: 569 pairs | pairs using the same letters (swaps): 567
worst pairs:
   misspelling        correct  degree  colliding_bases
corrispondants correspondents      10                7
 corrispondant  correspondent      10                7
  beaurocratic   bureaucratic       5                5
```

![Figure 5.1](figures/fig_5_1_hash.png)

*Figure 5.1. Left: for each of the 1,487 misspelling/correction pairs, the number of bases (out of 1,009) that cause a collision, against the degree of the difference polynomial (points are jittered slightly so overlapping pairs show). Every point lies on or below the dashed line $y = x$, as Lagrange's theorem requires. Right: how many bases cause collisions.*

**Reading the result.** The theorem guarantees that for any two *distinct* words, a randomly chosen base collides with probability at most $(L-1)/p$, however the words were chosen, and the real data agree: every one of the 1,487 pairs respects the bound. The average pair collides for about 1.5 of the 1,009 bases (about 0.15%), well below the bound averaged over the pairs (about 0.43%). The data also show *which* bases are dangerous. Most real misspellings keep the first letter, so $s_0 - t_0 = 0$, $D(0) = 0$, and the base $b = 0$ (which hashes only the first letter) collides for 1,441 pairs. Swapped letters (`teh`, `recieve`) leave the same letters in a different order, so the coefficients of $D$ sum to zero, $D(1) = 0$, and the base $b = 1$ (which just adds the letter codes) collides for every such pair. That is why practical hash functions draw $b$ at random from $2, \dots, p - 1$. The guarantee relies on choosing $b$ at random *after* the words are fixed; a fixed, publicly known base can be attacked by building colliding strings.

**Looking ahead.** Lecture 5.2 solves $f(x) \equiv 0 \pmod{p^k}$ by lifting a root modulo $p$ to roots modulo $p^2, p^3, \dots$ (Hensel's lemma), completing the recipe for composite moduli.

## 5.1.9 Exercises

### Quick Check

1. How many roots can $x^5 + 2x + 3 \equiv 0 \pmod{11}$ have at most?
2. Find the roots of $x^2 - 1 \pmod{11}$.
3. True or false: Lagrange's theorem holds for $f(x) \equiv 0 \pmod{12}$.
4. What is the degree of $7x^3 + 2x + 1$ modulo 7?

### Basic Practice

5. Find all roots of $x^2 + x + 1 \equiv 0 \pmod 7$ and of $x^2 + x + 1 \equiv 0 \pmod 5$.
6. Find all roots of $x^3 - 2 \equiv 0 \pmod 7$ and $x^3 - 2 \equiv 0 \pmod{11}$.
7. Find all roots of $x^2 \equiv 1 \pmod{35}$ using the CRT, and of $x^2 + 1 \equiv 0 \pmod{85}$.
8. Factor $x^4 - 1$ into linear factors modulo 5 and verify with $x = 2$.

### Intermediate Practice

9. Prove, as a two-column proof, the Remainder Theorem step used in Section 5.1.2: if $f$ has integer coefficients, then $f(x) = (x - a)g(x) + f(a)$ with $g$ having integer coefficients. (Hint: $x^k - a^k = (x - a)(x^{k-1} + x^{k-2}a + \cdots + a^{k-1})$.)
10. Prove that if $p$ is prime and $d \mid p - 1$, then $x^d \equiv 1 \pmod p$ has exactly $d$ roots. (Hint: $x^{p-1} - 1 = (x^d - 1)(x^{p-1-d} + x^{p-1-2d} + \cdots + 1)$; count roots of both factors.)
11. Prove that if $p \mid a_n$ fails and $f$ has exactly $n$ roots $r_1, \dots, r_n$ modulo $p$, then $f(x) \equiv a_n(x - r_1)\cdots(x - r_n) \pmod p$.
12. Prove that $(p - 1)! \equiv -1 \pmod p$ follows from Theorem 5.1.4 for $p = 2$ as well.

### Conceptual Understanding

13. **Valid or invalid?** "Since $x^2 - 1 = (x - 1)(x + 1)$, the roots of $x^2 \equiv 1 \pmod n$ are always $\pm 1$." Find the error.
14. **Counterexample or proof?** "A polynomial of degree $n$ has at most $n$ roots modulo every prime power $p^e$." Decide, using $x^2 \equiv 0 \pmod{p^2}$.
15. **Is it true?** "If two polynomials of degree less than $p$ agree at all residues modulo $p$, then they are the same polynomial modulo $p$." Prove or disprove.
16. **Is it true?** "If $f(x) \equiv 0 \pmod{mn}$ has $r$ roots then $f(x) \equiv 0 \pmod m$ has at most $r$ roots." Test it on $f(x) = x^2 - 1$ with $m = 3$, $n = 5$, and decide.

### Python Practice

17. Write `count_roots(coeffs, m)` and verify the multiplicativity of the root count for $m = m_1m_2$ ($\gcd(m_1, m_2) = 1$) on 500 random polynomials.
18. For each prime $p < 50$, find the number of roots of $x^2 + 1$ and $x^2 - 2$. Record those primes with 2 roots and with 0 roots. What pattern do you see for $x^2 + 1$?
19. For 100 random monic cubic polynomials over $\mathbb{Z}_{13}$, record the distribution of the number of roots (0, 1, 2, 3). Which values occur?
20. In `wikipedia_misspellings_equal_length.xlsx`, find the pair with the largest number of colliding bases, report its words, the degree of $D$ and the colliding bases, and compute the probability bound for a prime $p = 100003$ instead of $1009$. How many pairs still collide when $b$ is restricted to $2, \dots, p - 1$?

### Visualization Practice

21. For $f(x) = x^3 + x + 1$, plot $f(x) \bmod p$ against $x$ for $p = 31$ and mark the roots. Compare with the number of roots predicted for a degree-3 polynomial.

### Challenge

22. Prove that for a prime $p$ and $a \not\equiv 0$, the congruence $x^d \equiv a \pmod p$ has either 0 or $\gcd(d, p-1)$ solutions. (Hint: assume one solution $x_0$ exists and compare with the solutions of $y^d \equiv 1$; use Exercise 10 and a primitive root, Lecture 6.5, or a direct argument.)
23. Prove that if $f$ has integer coefficients and $f(x) \equiv 0 \pmod p$ for $p$ consecutive integers $x$, then $p \mid f(x)$ for all $x$, and every coefficient of $f$, reduced to degree $< p$ by $x^p \to x$, is divisible by $p$.

### Hints and Solutions

```{admonition} Solutions to Quick Check
:class: dropdown
1. At most 5.
2. $x \equiv 1$ and $x \equiv 10$.
3. False. $x^2 \equiv 1 \pmod{12}$ has four roots: $1, 5, 7, 11$.
4. Degree 1: the leading coefficient 7 is divisible by 7, so modulo 7 the polynomial is $2x + 1$.
```

```{admonition} Solutions to Basic Practice
:class: dropdown
5. Modulo 7: $f(0) = 1, f(1) = 3, f(2) = 7 \equiv 0, f(3) = 13 \equiv 6, f(4) = 21 \equiv 0, f(5) = 31 \equiv 3, f(6) = 43 \equiv 1$: roots $2$ and $4$. Modulo 5: $f(0), \dots, f(4) = 1, 3, 7, 13, 21 \equiv 1, 3, 2, 3, 1$: no roots.
6. Modulo 7: cubes are $0, 1, 1, 6, 1, 6, 6$ for $x = 0..6$; none equal 2: no roots. Modulo 11: since $\gcd(3, 10) = 1$, cubing is a bijection and there is exactly one root, $x \equiv 7$ ($7^3 = 343 = 31\cdot 11 + 2$).
7. $x^2 \equiv 1 \pmod{35}$: roots modulo 5 are $\pm 1$, modulo 7 are $\pm 1$: four roots, $1, 6, 29, 34$. $x^2 + 1 \equiv 0 \pmod{85}$: modulo 5, $x \equiv 2, 3$; modulo 17, $4^2 + 1 = 17$ so $x \equiv 4, 13$; four roots: $13, 38, 47, 72$.
8. $x^4 - 1 \equiv (x - 1)(x - 2)(x - 3)(x - 4) \pmod 5$ (Theorem 5.1.4). At $x = 2$: both sides are $0$.
```

```{admonition} Solutions to Intermediate Practice
:class: dropdown
9. Write $f(x) - f(a) = \sum c_k(x^k - a^k)$ and factor each term using the identity in the hint.
10. $x^{p-1} - 1 = (x^d - 1)h(x)$ with $\deg h = p - 1 - d$. $x^{p-1} - 1$ has $p - 1$ roots, $h$ has at most $p - 1 - d$ roots, so $x^d - 1$ has at least $d$ roots, and at most $d$ by Lagrange.
11. Divide out the roots one at a time, as in Step 6 of the proof; after $n$ divisions a constant, namely $a_n$, remains.
12. For $p = 2$ the theorem reads $x - 1 \equiv x - 1$, and $(p-1)! = 1 \equiv -1 \pmod 2$.
```

```{admonition} Solutions to Conceptual Understanding
:class: dropdown
13. Euclid's Lemma needs a prime modulus. For $n = 15$, $x = 4$ is a root of $x^2 \equiv 1$ with $x \not\equiv \pm 1$.
14. False. $x^2 \equiv 0 \pmod{p^2}$ has $p$ roots: every multiple of $p$, which exceeds 2 when $p \ge 3$.
15. True. Their difference has degree less than $p$ and $p$ roots, so by Corollary 5.1.3 all its coefficients are divisible by $p$.
16. False. For $f(x) = x^2 - 1$ with $m = 3$, $n = 5$ there are 4 roots modulo 15 and 2 modulo 3, so the statement holds here, but it fails in general: take $f(x) = x^2 + 1$, $m = 5$, $n = 3$. Modulo 5 there are 2 roots, while modulo 15 there are none (there is no root modulo 3). A root modulo $m$ need not lift to a root modulo $mn$.
```

```{admonition} Hints for Python, Visualization, and Challenge problems
:class: dropdown
**17.** Use `len(roots_mod(coeffs, m))` and compare with the product of the counts modulo $m_1$ and $m_2$.

**18.** Compare the primes with 2 roots for $x^2 + 1$ with $p \bmod 4$ (note $p = 2$ has one root). Lecture 5.3 proves the pattern.

**19.** If a monic cubic has two distinct roots, the third root is also in $\mathbb{Z}_{13}$ (divide out the two linear factors), so a count of 2 occurs only with a repeated root. Check this in your data.

**20.** The bound for $p = 100003$ is $\deg D/100003$.

**21.** Use `[(x, (x**3 + x + 1) % 31) for x in range(31)]`.

**22.** If $x_0^d \equiv a$ then every solution is $x_0y$ with $y^d \equiv 1$; by Exercise 10 the second equation has exactly $\gcd(d, p-1)$ solutions (apply Exercise 10 with $\gcd(d, p-1)$ in place of $d$, using $y^{p-1} \equiv 1$).

**23.** Corollary 5.1.3 applies to the polynomial after replacing every $x^k$ with $k \ge p$ by $x^{k - p + 1}$ (valid for each integer $x$ by Fermat's theorem).
```

## 5.1.10 Summary

A root of $f(x) \equiv 0 \pmod m$ is a residue class with $m \mid f(r)$. **Lagrange's theorem**: modulo a prime $p$, a polynomial of degree $n$ (with $p \nmid a_n$) has at most $n$ roots, proved by induction from the factorization $f(x) \equiv (x - r_0)g(x)$ and Euclid's Lemma. Corollary: $x^{p-1} - 1 \equiv \prod_{a=1}^{p-1}(x - a)$ and therefore Wilson's theorem. Modulo a composite the bound fails, but the CRT reduces a congruence modulo $m_1\cdots m_k$ to congruences modulo the $m_i$, multiplying the root counts. In polynomial string hashing, Lagrange's theorem bounds the probability that two distinct strings collide under a random base by $(L-1)/p$; for 1,487 real misspelling/correction pairs from Wikipedia every pair obeyed the bound, and the data showed why the bases 0 and 1 must be avoided.

```{admonition} Say it out loud
:class: note
In 60 seconds, explain to a classmate why a polynomial of degree 2 can have 4 roots modulo 8 but never more than 2 roots modulo a prime. Use the words "Euclid's Lemma" and "zero divisors".
```

*Parallel reading:* Burton, *Elementary Number Theory*, Chapter 4 (congruences) and Section 5.3 (Wilson's Theorem); Rosen, *Elementary Number Theory and Its Applications*, Section 3.1 (Introduction to Congruences) and Section 5.1 (Wilson's Theorem and Fermat's Little Theorem). Higher-degree congruences are developed in Rosen's chapters on primitive roots and quadratic residues (Sections 8.1 and 9.1).
