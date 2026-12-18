# 4.5 Primality Testing

Lecture 2.2 tested primality by trial division, which needs about $\sqrt n$ steps: hopeless for a 300-digit number. Lecture 4.3 gave a faster idea, the Fermat test, but showed that it can be fooled, completely so by Carmichael numbers. This lecture builds a stronger test, the **Miller–Rabin test**, from one extra observation: modulo a prime, the only square roots of 1 are $1$ and $-1$. A composite number has more square roots of 1 (we saw four modulo 15), and the test exploits them. We prove that primes always pass, discuss how often a composite can pass, and use the test to generate large primes, the first step of the RSA cryptosystem in Lecture 4.6.

**Contents**

- 4.5.1 From Fermat to strong tests
- 4.5.2 The Miller–Rabin test
- 4.5.3 How reliable is it?
- 4.5.4 Do it by hand
- 4.5.5 Counterexamples and flawed proofs
- 4.5.6 Now do it in Python
- 4.5.7 Data science connection
- 4.5.8 Exercises
- 4.5.9 Summary

```{admonition} Objectives for this lecture
**You will understand:**

- that a *proof of compositeness* (a witness) and *evidence of primality* are different kinds of outputs, and that a primality test can give the first with certainty and the second only with a probability;
- that modulo a prime $p$ the equation $x^2 \equiv 1$ has only the solutions $\pm 1$, and why this is the key to the Miller–Rabin test;
- that a composite number is a "strong liar" for at most a quarter of the bases, so $k$ random bases leave an error probability of at most $4^{-k}$;
- that there is no analogue of Carmichael numbers for the strong test;
- why primes of hundreds of digits can be found quickly although they cannot be proved prime by trial division.

**You will be able to:**

- write the strong test $a^d \equiv 1$ or $a^{2^r d} \equiv -1$ for $n - 1 = 2^s d$ and apply it by hand to small $n$;
- write a two-column proof that every odd prime passes the test;
- find a base that exposes a given composite number, and a counterexample when a claim about pseudoprimes is false;
- implement Miller–Rabin in Python and use it to generate random primes of a given bit length;
- compare the number of candidates tested with the heuristic estimate from the density of primes.
```

## 4.5.1 From Fermat to strong tests

The Fermat test with base $a$ says: if $a^{n-1} \not\equiv 1 \pmod n$, then $n$ is composite. A composite $n$ with $a^{n-1} \equiv 1$ is a **Fermat pseudoprime to base $a$** (341 to base 2). The weakness is that for Carmichael numbers every coprime base fails to expose them.

The idea of the strong test is to look at the *square roots along the way*. If $n$ is an odd prime and $a^{n-1} \equiv 1$, then $y = a^{(n-1)/2}$ satisfies $y^2 \equiv 1$, so $y \equiv \pm 1$. If $y \equiv 1$ we may look again at $a^{(n-1)/4}$, and so on, until the exponent becomes odd.

```{admonition} Lemma 4.5.1 (Square roots of 1 modulo a prime)
If $p$ is prime and $x^2 \equiv 1 \pmod p$, then $x \equiv 1$ or $x \equiv -1 \pmod p$.
```

*Two-column proof.*

| Step | Statement | Reason |
|---|---|---|
| 1 | $x^2 \equiv 1 \pmod p$ | Hypothesis |
| 2 | $p \mid x^2 - 1$ | Definition of congruence |
| 3 | $p \mid (x - 1)(x + 1)$ | Factor $x^2 - 1$ |
| 4 | $p \mid (x - 1)$ or $p \mid (x + 1)$ | Euclid's Lemma ($p$ prime) |
| 5 | $x \equiv 1$ or $x \equiv -1 \pmod p$ | Definition of congruence |

For a composite modulus the proof breaks at Step 4: $15 \mid (x - 1)(x + 1)$ does not force $15$ to divide one factor ($x = 4$: $3\cdot 5$).

## 4.5.2 The Miller–Rabin test

Let $n$ be odd and write $n - 1 = 2^s d$ with $d$ odd and $s \ge 1$. For a base $a$ with $1 < a < n - 1$ consider the chain

$$a^d,\quad a^{2d},\quad a^{4d},\quad \dots,\quad a^{2^{s-1}d},\quad a^{2^s d} = a^{n-1} \pmod n.$$

Each term is the square of the previous one.

```{admonition} Definition 4.5.2 (Strong probable prime)
$n$ is a **strong probable prime to base $a$** if

$$a^d \equiv 1 \pmod n \quad\text{or}\quad a^{2^r d} \equiv -1 \pmod n \ \text{ for some } r \text{ with } 0 \le r \le s - 1.$$

A *composite* number that satisfies this is a **strong pseudoprime to base $a$** (also called a *strong liar*). A base $a$ for which $n$ fails the condition is a **witness** to the compositeness of $n$.
```

```{admonition} Theorem 4.5.3 (Primes always pass)
If $n$ is an odd prime and $\gcd(a, n) = 1$, then $n$ is a strong probable prime to base $a$.
```

*Two-column proof.*

| Step | Statement | Reason |
|---|---|---|
| 1 | $n - 1 = 2^sd$ with $d$ odd, and $a^{n-1} \equiv 1 \pmod n$ | Fermat's Little Theorem |
| 2 | Consider the chain $a^d, a^{2d}, \dots, a^{2^sd}$; each term is the square of the previous term, and the last is $\equiv 1$ | Definition of the chain and Step 1 |
| 3 | Let $a^{2^jd}$ be the *first* term in the chain that is $\equiv 1$ | The chain contains such a term (the last one) |
| 4 | If $j = 0$, then $a^d \equiv 1$ and the condition holds | Definition 4.5.2 |
| 5 | If $j \ge 1$, put $y = a^{2^{j-1}d}$. Then $y^2 \equiv 1$ | Step 3, $y^2 = a^{2^jd}$ |
| 6 | $y \equiv 1$ or $y \equiv -1 \pmod n$ | Lemma 4.5.1 |
| 7 | $y \not\equiv 1$, because $j$ was the first index with value 1 | Step 3 |
| 8 | So $a^{2^{j-1}d} \equiv -1$ with $0 \le j - 1 \le s - 1$ | Steps 6, 7 and $j \le s$ |
| 9 | The condition of Definition 4.5.2 holds | Step 8 |

**The test.** To test an odd $n$ with base $a$: compute $x = a^d \bmod n$. If $x \equiv \pm 1$, **pass**. Otherwise square up to $s - 1$ times; if $-1$ appears, **pass**; if the chain ends without $-1$, **$n$ is composite** (certain).

## 4.5.3 How reliable is it?

The theorem proves that a prime never fails: the test makes no false accusations. How often does a composite pass?

```{admonition} Theorem 4.5.4 (Monier and Rabin, 1980; stated without proof)
If $n$ is an odd composite number, then at most one quarter of the bases $a$ with $1 \le a \le n - 1$ make $n$ a strong pseudoprime.
```

We do not prove this theorem here. It was proved independently by Rabin (*Journal of Number Theory* 12 (1980), 128–138) and Monier (*Theoretical Computer Science* 12 (1980), 97–108). Its consequence is that if you test $k$ **independently chosen random bases** and $n$ passes all of them, then

$$\Pr(n \text{ is composite}) \ \text{(for a composite } n\text{, passing all } k \text{ tests)}\ \le\ 4^{-k}.$$

Precisely: the probability that a *fixed composite* number survives $k$ random bases is at most $4^{-k}$. For $k = 20$ this is below $10^{-12}$.

**There is no Miller–Rabin analogue of Carmichael numbers.** Because of Theorem 4.5.4, no composite is a strong pseudoprime to every base. The strong test therefore fixes exactly the failure that Lecture 4.3 found in the Fermat test.

**Deterministic primality testing.** Agrawal, Kayal, and Saxena proved in 2002 (published in the *Annals of Mathematics* 160 (2004), 781–793) that primality can be decided in deterministic polynomial time. In practice, probabilistic tests such as Miller–Rabin remain faster and are what software libraries use for generating random primes.

```{admonition} Common Mistakes
:class: warning
**Stopping at "$a^{n-1} \equiv 1$".** The strong test examines the whole chain $a^d, a^{2d}, \dots$, not only the last term.

**Choosing the base $a = 1$ or $a = n - 1$.** These are $\pm 1$ and always pass; use bases from $2$ to $n - 2$.

**Reading "passes" as "is prime".** A pass is probabilistic evidence; a failure is a proof. A composite can pass for a particular base (2047 passes base 2).

**Using the same base repeatedly.** The bound $4^{-k}$ needs $k$ *different*, randomly chosen bases.
```

**Quick Check 1.** Write $n - 1 = 2^s d$ with $d$ odd for $n = 97$ and for $n = 561$.

**Quick Check 2.** What does a chain that never shows $-1$ and starts with $a^d \not\equiv 1$ tell you?

```{admonition} Answers to Quick Checks
:class: dropdown
**1.** $96 = 2^5\cdot 3$ so $s = 5$, $d = 3$; $560 = 2^4\cdot 35$ so $s = 4$, $d = 35$.

**2.** That $a$ is a witness: $n$ is composite, with certainty.
```

## 4.5.4 Do it by hand

**Example 4.5.1 (561 is exposed).** $561 = 3\cdot 11\cdot 17$ is a Carmichael number, so Fermat's test with base 2 passes. Strong test: $560 = 2^4\cdot 35$, $s = 4$, $d = 35$. Compute $2^{35} \bmod 561$: $2^{35} \equiv 263$. Then squaring: $263^2 \equiv 166$, $166^2 \equiv 67$, $67^2 \equiv 1 \pmod{561}$. So the chain is $263, 166, 67, 1$: it reaches 1 without passing through $-1 = 560$, and the step before 1 is $67$, a square root of 1 that is neither $1$ nor $-1$ (indeed $67^2 = 4489 = 8\cdot 561 + 1$). So 561 is **composite**, proved by a witness. (This is the same phenomenon as the four square roots of 1 modulo 15.)

**Example 4.5.2 (2047 fools base 2).** $2047 = 23\cdot 89$ and $2046 = 2\cdot 1023$, so $s = 1$, $d = 1023$. $2^{1023} \equiv 1 \pmod{2047}$ (because $2^{11} = 2048 \equiv 1$ and $1023 = 11\cdot 93$). So 2047 passes base 2: it is a strong pseudoprime to base 2. Base 3 exposes it: $3^{1023} \bmod 2047 \ne \pm 1$, so 2047 is composite.

**Example 4.5.3 (a prime).** $n = 13$, $n - 1 = 12 = 2^2\cdot 3$, $d = 3$, $s = 2$. Base 2: $2^3 = 8$, not $\pm 1$; square: $8^2 = 64 \equiv 12 \equiv -1$. Pass, as Theorem 4.5.3 predicts.

## 4.5.5 Counterexamples and flawed proofs

```{admonition} Where is the error?
A student argues: *"2047 passes the Miller–Rabin test with base 2, and Miller–Rabin has error probability at most $1/4$, so 2047 is prime with probability at least $3/4$."*

**What is wrong?** The bound $1/4$ is about the *fraction of bases* for a *fixed composite*: it says most bases are witnesses for a composite number. It is not a statement about the probability that $n$ is prime given a pass. And 2047 is composite ($23\cdot 89$); base 2 happens to be one of its liars, and base 3 is a witness.
```

**Is it true?** "If $n$ is a strong pseudoprime to base 2, then it is a Fermat pseudoprime to base 2." True: if $a^d \equiv 1$ or $a^{2^rd} \equiv -1$, squaring up to the exponent $n - 1 = 2^sd$ gives $a^{n-1} \equiv 1$. So every strong pseudoprime is a Fermat pseudoprime to the same base; the converse is false (341 is a Fermat pseudoprime to base 2, but not a strong one).

**Is it true?** "There are infinitely many composite numbers that pass the Miller–Rabin test for *every* base." False, by Theorem 4.5.4 (stated, not proved here): for any odd composite $n$, at least three quarters of the bases are witnesses.

## 4.5.6 Now do it in Python

```python
import math
import random
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def is_prime_trial(n):
    if n < 2: return False
    i = 2
    while i * i <= n:
        if n % i == 0: return False
        i += 1
    return True

def strong_probable_prime(n, a):
    """True if odd n passes the strong test to base a (1 < a < n - 1)."""
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2; s += 1
    x = pow(a, d, n)
    if x in (1, n - 1):
        return True
    for _ in range(s - 1):
        x = x * x % n
        if x == n - 1:
            return True
    return False

def chain(n, a):
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2; s += 1
    return [pow(a, d * 2**r, n) for r in range(s + 1)]

print("561, base 2: chain a^d, ..., a^(n-1):", chain(561, 2), "-> strong test passes:", strong_probable_prime(561, 2))
print("2047: base 2 passes:", strong_probable_prime(2047, 2), "| base 3 passes:", strong_probable_prime(2047, 3))
print("13, base 2 chain:", chain(13, 2))

# Primes always pass (Theorem 4.5.3): every odd prime below 3000 and every base 2 <= a <= p - 2
ok = all(strong_probable_prime(p, a) for p in range(5, 3000, 2) if is_prime_trial(p) for a in range(2, p - 1))
print("all odd primes 5 <= p < 3000 pass for every base:", ok)

# Strong pseudoprimes to base 2 versus Fermat pseudoprimes to base 2
for N in [10**3, 10**4, 10**5]:
    comp = [n for n in range(3, N, 2) if not is_prime_trial(n)]
    fermat = [n for n in comp if pow(2, n - 1, n) == 1]
    strong = [n for n in comp if strong_probable_prime(n, 2)]
    print(f"below {N}: Fermat pseudoprimes base 2 = {len(fermat)}, strong pseudoprimes base 2 = {len(strong)}")
print("strong pseudoprimes to base 2 below 10^4:", [n for n in range(3, 10**4, 2) if not is_prime_trial(n) and strong_probable_prime(n, 2)])
print("bases (1 <= a <= 560) for which 561 passes the strong test:", sum(strong_probable_prime(561, a) for a in range(2, 560)) + 2,
      "of 560 (the quarter bound allows up to", 560 // 4, ")")
```

The chain for 561 with base 2 is $[263, 166, 67, 1, 1]$: it hits 1 without $-1$, so 561 is exposed. 2047 passes base 2 but not base 3. All odd primes below 3000 pass every base. Below $10^3$, $10^4$, $10^5$ there are 0, 5 and 16 strong pseudoprimes to base 2, compared with 3, 22 and 78 Fermat pseudoprimes to base 2 (the strong ones are a small subset); the five below $10^4$ are 2047, 3277, 4033, 4681, and 8321. For $n = 561$, only 10 of the 560 bases (including the trivial $a = 1$ and $a = 560$) are strong liars, far below the bound of 140.

**Do two bases suffice for small numbers?**

```python
both = [n for n in range(3, 2_000_000, 2)
        if strong_probable_prime(n, 2) and strong_probable_prime(n, 3) and not is_prime_trial(n)]
print("composites below 2,000,000 passing both base 2 and base 3:", both)
```

The smallest composite passing both bases 2 and 3 is 1,373,653, and below two million there are exactly three: 1,373,653, 1,530,787 and 1,987,021. So testing bases 2 and 3 is *deterministic* for $n < 1{,}373{,}653$ (a statement we verified by computer for that range, not proved by theory).

## 4.5.7 Data science connection

**Screening real numbers.** We rerun the two real sets from Lecture 4.3 through both tests: the odd 2025 earthquake timestamps (ordinary integers near $1.75\times 10^9$) and the OEIS table of base-2 Fermat pseudoprimes below $10^7$ (the hard cases).

```python
eq = pd.read_excel("../../ch01/data/usgs_earthquakes_2025.xlsx", sheet_name="events")
ts = pd.DataFrame({"n": sorted(set(int(t) for t in eq.unix_seconds if t % 2 == 1))})
psp = pd.read_excel("../data/oeis_A001567_pseudoprimes_base2.xlsx", sheet_name="pseudoprimes")
def screen(df):
    df = df.copy()
    df["prime"] = df.n.apply(is_prime_trial)
    df["fermat2"] = [pow(2, n - 1, n) == 1 for n in df.n]
    df["strong2"] = [strong_probable_prime(n, 2) for n in df.n]
    df["strong3"] = [strong_probable_prime(n, 3) for n in df.n]
    return df
for name, df in [("odd 2025 timestamps", ts), ("OEIS base-2 pseudoprimes < 10^7", psp)]:
    d = screen(df); comp = d[~d.prime]
    print(f"{name}: {len(d)} numbers, {len(comp)} composite")
    print("   composites passing  Fermat base 2:", int(comp.fermat2.sum()), "| strong base 2:", int(comp.strong2.sum()),
          "| strong base 3:", int(comp.strong3.sum()), "| strong 2 and 3:", int((comp.strong2 & comp.strong3).sum()))
    print("   primes rejected by the strong test (base 2):", int((d.prime & ~d.strong2).sum()))
d = screen(psp)
print("pass strong bases 2 and 3:", d[d.strong2 & d.strong3].n.tolist())
```

<!-- output: screen -->
```text
odd 2025 timestamps: 14715 numbers, 13373 composite
   composites passing  Fermat base 2: 0 | strong base 2: 0 | strong base 3: 0 | strong 2 and 3: 0
   primes rejected by the strong test (base 2): 0
OEIS base-2 pseudoprimes < 10^7: 750 numbers, 750 composite
   composites passing  Fermat base 2: 750 | strong base 2: 162 | strong base 3: 30 | strong 2 and 3: 7
   primes rejected by the strong test (base 2): 0
pass strong bases 2 and 3: [1373653, 1530787, 1987021, 2284453, 3116107, 5173601, 6787327]
```

On the ordinary numbers both tests are perfect. On the 750 numbers that fool the Fermat test, the strong test with base 2 rejects all but 162, base 3 rejects all but 30, and only seven composites below $10^7$ pass both strong tests. The first three are the numbers we found above by direct search, so the OEIS table and our code agree. No prime is ever rejected (Theorem 4.5.3). A few bases of the strong test already make errors extremely rare, which is why Miller–Rabin with random bases is the standard screening method.

**Generating a random prime.** To make an RSA key we need random primes with hundreds of digits. The method: pick a random odd number with the top bit set, test it with Miller–Rabin using $k = 20$ random bases, and repeat until one passes. By the prime number theorem the density of primes near $x$ is about $1/\ln x$, so among odd numbers we expect to test about $\tfrac12\ln x$ candidates, where $\ln x \approx b\ln 2$ for a $b$-bit number. We check this heuristic by simulation.

```python
def probably_prime(n, k=20, rng=random):
    if n < 4: return n in (2, 3)
    if n % 2 == 0: return False
    return all(strong_probable_prime(n, rng.randrange(2, n - 1)) for _ in range(k))

def random_prime(bits, rng):
    tries = 0
    while True:
        tries += 1
        n = rng.getrandbits(bits) | (1 << (bits - 1)) | 1       # top bit set, odd
        if probably_prime(n, 20, rng):
            return n, tries

rng = random.Random(4501)
rows = []
for bits in [16, 32, 64, 128, 256, 512]:
    tries = [random_prime(bits, rng)[1] for _ in range(100)]
    rows.append((bits, float(np.mean(tries)), 0.5 * bits * math.log(2)))
tab = pd.DataFrame(rows, columns=["bits", "mean_tries", "heuristic"])
print(tab.round(1).to_string(index=False))
p512, t512 = random_prime(512, rng)
print("a 512-bit probable prime has", len(str(p512)), "decimal digits; found after", t512, "candidates")
print("check against 100 more bases:", all(strong_probable_prime(p512, rng.randrange(2, p512 - 1)) for _ in range(100)))

fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
Ns = [10**3, 10**4, 10**5]
fer = [sum(1 for n in range(3, N, 2) if not is_prime_trial(n) and pow(2, n - 1, n) == 1) for N in Ns]
stg = [sum(1 for n in range(3, N, 2) if not is_prime_trial(n) and strong_probable_prime(n, 2)) for N in Ns]
w = 0.35; xs = np.arange(len(Ns))
ax[0].bar(xs - w / 2, fer, w, label="Fermat pseudoprimes (base 2)", color="#C44E52")
ax[0].bar(xs + w / 2, stg, w, label="strong pseudoprimes (base 2)", color="#4C72B0")
ax[0].set_xticks(xs); ax[0].set_xticklabels([f"< {N:,}" for N in Ns]); ax[0].set_ylabel("odd composites that pass"); ax[0].legend()
ax[0].set_title("The strong test lets fewer composites through")
ax[1].plot(tab.bits, tab.mean_tries, "o-", color="#4C72B0", label="simulation (mean of 100)")
ax[1].plot(tab.bits, tab.heuristic, "--", color="gray", label=r"heuristic $\frac{1}{2}\, b \ln 2$")
ax[1].set_xlabel("bit length b"); ax[1].set_ylabel("candidates tested per prime"); ax[1].legend(); ax[1].set_title("Cost of finding a random prime")
plt.tight_layout(); plt.savefig("../figures/fig_4_5_primality.png", dpi=130)
```

![Figure 4.5](figures/fig_4_5_primality.png)

*Figure 4.5. Left: how many odd composites pass the Fermat test and the strong test with base 2. Right: the number of random odd candidates tested before a probable prime is found, compared with the heuristic $\tfrac12 b\ln 2$ from the density of primes.*

**Reading the result.** The mean number of candidates tested follows the heuristic (with sampling noise from only 100 primes per size; for example 8.3 against 11.1 at 32 bits, and within a few percent at 64 bits and above), and grows only linearly with the bit length: doubling the size of the prime roughly doubles the number of candidates, even though trial division would need exponentially more work. The prime generated at 512 bits is only a *probable* prime: it passed 20 random bases (error probability for a fixed composite at most $4^{-20}$ by Theorem 4.5.4) and 100 more checking bases. The simulated numbers will change with the random seed, and the heuristic is an approximation, not a theorem.

**Looking ahead.** Lecture 4.6 uses two such primes $p, q$ to build an RSA key: the modulus $n = pq$ is public, but recovering $p$ and $q$ from $n$ is believed to be hard.

## 4.5.8 Exercises

### Quick Check

1. Write $n - 1 = 2^s d$ for $n = 41$ and $n = 91$.
2. What are the only square roots of 1 modulo a prime $p$?
3. What does it mean if a chain $a^d, \dots, a^{n-1}$ ends in 1 but never shows $-1$ and does not start with 1?
4. True or false: if a number passes the strong test to base 2, it is prime.

### Basic Practice

5. Apply the strong test with base 2 to $n = 25$, $n = 29$, and $n = 91$.
6. Apply the strong test with base 2 to $n = 341$. Is it a strong pseudoprime? (Compare the discussion of 341 in Lecture 4.3.)
7. Find a witness for $n = 85$ among the bases $2, 3, 4$.
8. Show by hand that 17 passes the strong test for base 3.

### Intermediate Practice

9. Prove, with a two-column proof, that if $n$ is a strong pseudoprime to base $a$ then $a^{n-1} \equiv 1 \pmod n$.
10. Prove that a composite $n$ with at least two different odd prime factors has at least four square roots of 1 modulo $n$ (use the CRT, Consequence 1 of Lecture 4.2).
11. Prove that if the chain for $(n, a)$ contains a square root of 1 that is not $\pm 1$, then $n$ is composite.
12. Prove that if $n = 2047 = 2^{11} - 1$, then $2^{1023} \equiv 1 \pmod n$, and explain why this makes 2047 a strong pseudoprime to base 2.

### Conceptual Understanding

13. **Valid or invalid?** "A number that passes 100 random Miller–Rabin tests is certainly prime." Evaluate the claim.
14. **Counterexample or proof?** "If $n$ is a Fermat pseudoprime to base 2, then $n$ is a strong pseudoprime to base 2." Decide.
15. **Is it true?** "If $n$ passes the strong test for base $a$ then it passes for base $a^2$." Test it on $n = 2047$, then decide.
16. **Is it true?** "The strong test with the single base 2 is deterministic for all $n < 2000$." Test.

### Python Practice

17. Implement `miller_rabin(n, k)` that handles even $n$, small primes, and $n < 4$, and verify it against trial division for all $n < 5000$ with $k = 10$ and a fixed seed.
18. For $n = 341$, $561$, $1105$, $1729$, $2047$, count the strong liars among the bases $1 \le a \le n - 1$ and compare with the $n/4$ bound.
19. Find the smallest composite number that passes the strong test for the bases 2, 3, and 5 simultaneously (search up to $3\times 10^7$ if your machine allows, otherwise up to $10^7$).
20. Generate 20 random 64-bit probable primes with seed 2026, and report the number of candidates each needed. Compare the mean to $\tfrac12\cdot 64\ln 2$.

### Visualization Practice

21. Plot the proportion of bases $a$ in $[2, n-2]$ that are strong liars for every composite odd $n < 2000$. Mark the line $1/4$. Describe the picture and name the numbers near the top.

### Challenge

22. Let $p$ be an odd prime and $n = p^2$. Show that every strong liar $a$ satisfies $a^{p-1} \equiv 1 \pmod{p^2}$, so there are at most $p - 1$ liars (you may use that the congruence $x^{p-1} \equiv 1 \pmod{p^2}$ has exactly $p - 1$ solutions, a fact proved in Lecture 6.5). Deduce that the liars are fewer than $n/4$.
23. Prove that no composite $n$ is a strong pseudoprime to *every* base coprime to $n$, using only Lemma 4.5.1 and the CRT for $n = pq$ ($p, q$ distinct odd primes).

### Hints and Solutions

```{admonition} Solutions to Quick Check
:class: dropdown
1. $40 = 2^3\cdot 5$ ($s = 3$, $d = 5$); $90 = 2\cdot 45$ ($s = 1$, $d = 45$).
2. $1$ and $-1$.
3. $n$ is composite (the last non-1 term is a non-trivial square root of 1).
4. False: 2047.
```

```{admonition} Solutions to Basic Practice
:class: dropdown
5. $n = 25$: $24 = 2^3\cdot 3$, $2^3 = 8$, $8^2 = 64 \equiv 14$, $14^2 = 196 \equiv 21$: no $\pm 1$, so composite. $n = 29$: $28 = 2^2\cdot 7$, $2^7 = 128 \equiv 12$, $12^2 = 144 \equiv 28 \equiv -1$: pass. $n = 91$: $90 = 2\cdot 45$, $2^{45} \bmod 91$: $2^6 = 64$, $2^{12} \equiv 64^2 = 4096 \equiv 4096 - 45\cdot 91 = 1$, so $2^{45} = 2^{36}\cdot 2^9 \equiv 2^9 = 512 \equiv 512 - 5\cdot 91 = 57$, not $\pm 1$, and $s - 1 = 0$ squarings remain: composite.
6. $340 = 2^2\cdot 85$. $2^{85} \bmod 341$: $2^{10} = 1024 \equiv 1 \pmod{341}$, so $2^{85} = 2^{80}\cdot 2^5 \equiv 32$, not $\pm 1$; $32^2 = 1024 \equiv 1$, not $-1$. The chain is $32, 1$: composite. So 341 is not a strong pseudoprime to base 2, although it is a Fermat pseudoprime.
7. $n = 85 = 5\cdot 17$, $84 = 2^2\cdot 21$. Base 2: $2^{21} \bmod 85$: $2^4 = 16$, $2^8 = 256 \equiv 1$, so $2^{21} = 2^{16}\cdot 2^5 \equiv 32$; $32^2 = 1024 \equiv 4$: neither $\pm 1$: base 2 is a witness.
8. $16 = 2^4$, $d = 1$, $s = 4$. $3^1 = 3$, $3^2 = 9$, $3^4 = 81 \equiv 13$, $3^8 = 169 \equiv 16 \equiv -1$. Pass.
```

```{admonition} Solutions to Intermediate Practice
:class: dropdown
9. If $a^d \equiv 1$ then $a^{n-1} = (a^d)^{2^s} \equiv 1$. If $a^{2^rd} \equiv -1$ with $r \le s - 1$ then $a^{2^{r+1}d} \equiv 1$, and since $r + 1 \le s$, squaring $s - r - 1$ more times keeps the value 1.
10. Write $n = n_1n_2$ with coprime factors $n_1, n_2 > 1$ (both odd); $x^2 \equiv 1$ has at least two solutions modulo each, so at least four modulo $n$.
11. If $y^2 \equiv 1$ with $y \not\equiv \pm 1$ then $n \mid (y - 1)(y + 1)$ but $n \nmid y - 1$ and $n \nmid y + 1$; for a prime this would contradict Lemma 4.5.1.
12. $2^{11} = 2048 \equiv 1 \pmod{2047}$, so $2^{1023} = (2^{11})^{93} \equiv 1$. Since $d = 1023$ and $2^d \equiv 1$, the first condition of Definition 4.5.2 holds.
```

```{admonition} Solutions to Conceptual Understanding
:class: dropdown
13. Invalid as a claim of certainty. For a fixed composite the chance of passing 100 random bases is at most $4^{-100}$, which is tiny, but the test does not prove primality; it gives overwhelming evidence.
14. False: $n = 341$ (Exercise 6).
15. True. If $a^d \equiv 1$ then $(a^2)^d \equiv 1$. If $a^{d} \equiv -1$ then $(a^2)^d \equiv 1$. If $a^{2^rd} \equiv -1$ with $r \ge 1$ then $(a^2)^{2^{r-1}d} \equiv -1$. In each case $a^2$ satisfies the strong condition. For 2047, base 2 passes and so does base 4.
16. True. The strong pseudoprimes to base 2 below $10^4$ begin with 2047 (list in the text), so no odd composite below 2047 passes base 2; primes always pass (Theorem 4.5.3). For $n < 2000$ the single base 2 is therefore deterministic (a statement checked by computer for this range).
```

```{admonition} Hints for Python, Visualization, and Challenge problems
:class: dropdown
**17.** Use `random.Random(7)` for the bases; compare with `is_prime_trial` for all $n < 5000$.

**18.** Count `strong_probable_prime(n, a)` over `a in range(2, n - 1)` and add 2 for $a = 1$ and $a = n - 1$.

**19.** Run the search and report the number you find. (I have not verified the answer in this session, so I do not quote it.)

**20.** Use `random.Random(2026)`; the mean number of tries should be near 22.

**21.** Use `[a for a in range(2, n - 1) if strong_probable_prime(n, a)]`; the top of the picture is occupied by numbers with a prime square factor or products of two primes sharing a large factor in $p - 1$ and $q - 1$.

**22.** A liar satisfies $a^{n-1} \equiv 1 \pmod{p^2}$ (Exercise 9), i.e. $a^{p^2-1} \equiv 1$. By Euler's theorem $a^{p(p-1)} \equiv 1$. So the order of $a$ divides $\gcd(p^2 - 1, p(p-1)) = p - 1$, and $a^{p-1} \equiv 1$. Then $p - 1 < p^2/4$ because $(p-2)^2 > 0$.

**23.** Take $n = pq$ and choose $a \equiv 1 \pmod p$, $a \equiv -1 \pmod q$ (CRT). Then $a^d \equiv (1, -1)$, which is neither $1$ nor $-1$ modulo $n$, and every later term $a^{2^rd}$ with $r \ge 1$ is $\equiv (1, 1) = 1$. So $-1$ never appears, and $a$ is a witness.
```

## 4.5.9 Summary

A primality test can prove compositeness but, for large numbers, can only give probabilistic evidence of primality. The Fermat test is fooled by pseudoprimes and Carmichael numbers; the **strong (Miller–Rabin) test** examines the chain $a^d, a^{2d}, \dots, a^{n-1}$ and uses the fact that a prime has only $\pm 1$ as square roots of 1. Every odd prime passes; a composite passes for at most a quarter of the bases (Monier and Rabin, stated without proof), so $k$ random bases give an error bound of $4^{-k}$. On real data, the Fermat test let all 750 base-2 pseudoprimes below $10^7$ from the OEIS table through, the strong test with base 2 let 162 through, and only seven passed the strong test with both bases 2 and 3. Random primes of hundreds of digits can be found after a few hundred candidates, which is what makes RSA key generation practical.

```{admonition} Say it out loud
:class: note
In 60 seconds, explain to a classmate why 561 passes the Fermat test but fails the Miller–Rabin test. Use the phrase "square root of 1" and the word "witness".
```

*Parallel reading:* Burton, *Elementary Number Theory*, Section 5.2 (Fermat's Little Theorem and Pseudoprimes) and Section 16.2 (Primality Testing and Factorization); Rosen, *Elementary Number Theory and Its Applications*, Section 5.2 (Pseudoprimes, which includes Miller's test and strong pseudoprimes) and Section 8.5 (Primality Tests Using Primitive Roots).
