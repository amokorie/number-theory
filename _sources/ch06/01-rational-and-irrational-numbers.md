# 6.1 Rational and Irrational Numbers

Modules 1 to 5 worked with integers. Module 6 moves to the real line. The first question is the oldest one in number theory: which real numbers are **fractions** of integers, and which are not? The Greeks proved that the diagonal of a unit square, $\sqrt 2$, is not a fraction, and the proof is a model of how a number theorist argues: assume the opposite, reduce to lowest terms, and find a contradiction in the arithmetic of divisibility. We then prove a general test (the Rational Root Theorem) that decides when a polynomial equation has a fraction as a solution. The data application is immediate and practical: **computers store numbers as fractions with a power of 2 in the denominator**, so a price such as $0.10$ is *not* stored exactly, and the arithmetic of rational numbers explains exactly which decimal numbers are safe.

**Contents**

- 6.1.1 Rational and irrational numbers
- 6.1.2 Irrationality of $\sqrt 2$ and of $\sqrt n$
- 6.1.3 The Rational Root Theorem
- 6.1.4 More irrationality proofs
- 6.1.5 Do it by hand
- 6.1.6 Counterexamples and flawed proofs
- 6.1.7 Now do it in Python
- 6.1.8 Data science connection
- 6.1.9 Exercises
- 6.1.10 Summary

```{admonition} Objectives for this lecture
**You will understand:**

- the definitions of rational and irrational numbers and why every rational number has a unique representation $a/b$ in lowest terms with $b > 0$;
- why a proof by contradiction that uses lowest terms shows $\sqrt 2$ is irrational;
- why $\sqrt n$ is irrational unless $n$ is a perfect square;
- the Rational Root Theorem and why it restricts the possible rational solutions of a polynomial equation with integer coefficients;
- that a fraction $a/b$ in lowest terms has a finite binary expansion exactly when $b$ is a power of 2.

**You will be able to:**

- write a two-column proof of the irrationality of $\sqrt 2$ and of the Rational Root Theorem;
- list the candidate rational roots of a polynomial and test them;
- prove that sums and products of rational numbers are rational, and that a rational plus an irrational is irrational;
- show that $\log_2 3$ and $\sqrt 2 + \sqrt 3$ are irrational;
- explain why `0.1 + 0.2 != 0.3` in Python and compute floating-point errors in a data set exactly with the `fractions` module.
```

## 6.1.1 Rational and irrational numbers

```{admonition} Definition 6.1.1 (Rational and irrational numbers)
A real number $x$ is **rational** if $x = a/b$ for integers $a$ and $b \ne 0$. A real number that is not rational is **irrational**.
```

**Lowest terms.** Every rational number has a representation $a/b$ with $b > 0$ and $\gcd(a, b) = 1$, and this representation is unique. (Existence: divide numerator and denominator by $\gcd(a, b)$. Uniqueness: if $a/b = c/d$ in lowest terms, then $ad = bc$, so $b \mid ad$ and $\gcd(b, a) = 1$ gives $b \mid d$ by Euclid's Lemma for gcd (Module 2); symmetrically $d \mid b$, hence $b = d$ and $a = c$.)

**Example 6.1.1.** $0.75 = 3/4$, $-2 = -2/1$, $0.\overline{3} = 1/3$ are rational. $\sqrt 2$, $\pi$, $e$ are irrational (we prove the first now; the others need analysis and are quoted).

## 6.1.2 Irrationality of $\sqrt 2$ and of $\sqrt n$

```{admonition} Theorem 6.1.2 ($\sqrt 2$ is irrational)
There is no rational number $x$ with $x^2 = 2$.
```

*Two-column proof (by contradiction).*

| Step | Statement | Reason |
|---|---|---|
| 1 | Suppose $\sqrt 2 = a/b$ with $a, b$ integers, $b > 0$, $\gcd(a, b) = 1$ | Assumption for contradiction; lowest terms exist |
| 2 | $a^2 = 2b^2$ | Square and clear the denominator |
| 3 | $a^2$ is even, so $a$ is even | The square of an odd number is odd |
| 4 | Write $a = 2c$ | Definition of even |
| 5 | $4c^2 = 2b^2$, so $b^2 = 2c^2$ | Steps 2 and 4 |
| 6 | $b^2$ is even, so $b$ is even | Same argument as Step 3 |
| 7 | $2 \mid a$ and $2 \mid b$, so $\gcd(a, b) \ge 2$ | Steps 3 and 6 |
| 8 | This contradicts $\gcd(a, b) = 1$ | Steps 1 and 7 |
| 9 | Hence $\sqrt 2$ is irrational | Steps 1 to 8 |

```{admonition} Theorem 6.1.3 ($\sqrt n$ is irrational unless $n$ is a perfect square)
Let $n$ be a positive integer. If $\sqrt n$ is rational, then $n$ is a perfect square.
```

*Two-column proof.*

| Step | Statement | Reason |
|---|---|---|
| 1 | Suppose $\sqrt n = a/b$ in lowest terms, $b > 0$ | Assumption |
| 2 | $a^2 = nb^2$ | Square and clear the denominator |
| 3 | Let $p$ be a prime dividing $b$. Then $p \mid a^2$, so $p \mid a$ | Step 2 and Euclid's Lemma |
| 4 | Then $p \mid \gcd(a, b) = 1$, a contradiction | Steps 1 and 3 |
| 5 | So $b$ has no prime divisor, i.e., $b = 1$ | Every integer greater than 1 has a prime divisor |
| 6 | Then $n = a^2$ is a perfect square | Steps 2 and 5 |

(For $n = 2$ the proof shows again that no integer $a$ satisfies $a^2 = 2$.)

## 6.1.3 The Rational Root Theorem

```{admonition} Theorem 6.1.4 (Rational Root Theorem)
Let $f(x) = c_nx^n + \cdots + c_1x + c_0$ have integer coefficients with $c_n \ne 0$ and $c_0 \ne 0$. If $r = a/b$ in lowest terms satisfies $f(r) = 0$, then $a \mid c_0$ and $b \mid c_n$.
```

*Two-column proof.*

| Step | Statement | Reason |
|---|---|---|
| 1 | $c_n(a/b)^n + c_{n-1}(a/b)^{n-1} + \cdots + c_0 = 0$ | $f(a/b) = 0$ |
| 2 | Multiply by $b^n$: $c_na^n + c_{n-1}a^{n-1}b + \cdots + c_0b^n = 0$ | Algebra |
| 3 | $c_na^n = -b\,(c_{n-1}a^{n-1} + \cdots + c_0b^{n-1})$, so $b \mid c_na^n$ | Step 2 |
| 4 | $\gcd(b, a^n) = 1$, so $b \mid c_n$ | $\gcd(a, b) = 1$ and Euclid's Lemma |
| 5 | $c_0b^n = -a\,(c_na^{n-1} + \cdots + c_1b^{n-1})$, so $a \mid c_0b^n$ | Step 2 |
| 6 | $\gcd(a, b^n) = 1$, so $a \mid c_0$ | Same argument |

**Consequence.** If $f$ is **monic** ($c_n = 1$), every rational root is an integer dividing $c_0$. Theorem 6.1.3 is the special case $f(x) = x^2 - n$: a rational root is an integer dividing $n$ whose square is $n$.

## 6.1.4 More irrationality proofs

```{admonition} Theorem 6.1.5 (Arithmetic with rationals and irrationals)
(a) Sums, differences, products, and quotients (nonzero denominator) of rationals are rational.
(b) If $x$ is rational and $y$ is irrational, then $x + y$ is irrational, and $xy$ is irrational if $x \ne 0$.
```

*Proof.* (a) $\tfrac ab \pm \tfrac cd = \tfrac{ad \pm bc}{bd}$, $\tfrac ab\cdot\tfrac cd = \tfrac{ac}{bd}$, $\tfrac ab \big/ \tfrac cd = \tfrac{ad}{bc}$. (b) If $x + y = r$ were rational, then $y = r - x$ would be rational by (a), a contradiction. Likewise $y = r/x$. $\blacksquare$

```{admonition} Theorem 6.1.6 ($\log_2 3$ is irrational)
The number $\log_2 3$ is irrational.
```

*Two-column proof.*

| Step | Statement | Reason |
|---|---|---|
| 1 | Suppose $\log_2 3 = a/b$ with integers $a, b > 0$ | Assumption; $\log_2 3 > 0$ |
| 2 | $2^{a/b} = 3$, so $2^a = 3^b$ | Definition of the logarithm, raise to the $b$ |
| 3 | $2^a$ is even (as $a \ge 1$) | Definition |
| 4 | $3^b$ is odd | A product of odd numbers is odd |
| 5 | An integer cannot be both even and odd: contradiction | Steps 2 to 4 |

(The same idea, using the Fundamental Theorem of Arithmetic, shows that $\log_{10} 2$ is irrational; see Exercise 12.)

**Example 6.1.2.** $\sqrt 2 + \sqrt 3$ is irrational. Suppose $\sqrt 2 + \sqrt 3 = r$ is rational. Squaring gives $5 + 2\sqrt 6 = r^2$, so $\sqrt 6 = (r^2 - 5)/2$ is rational, contradicting Theorem 6.1.3 since 6 is not a perfect square.

## 6.1.5 Do it by hand

**Example 6.1.3 (rational roots).** Find all rational roots of $2x^3 - x^2 - 2x + 1 = 0$. Candidates $a/b$ with $a \mid 1$ and $b \mid 2$: $\pm 1, \pm \tfrac12$. Test: $f(1) = 0$, $f(-1) = -2 - 1 + 2 + 1 = 0$, $f(\tfrac12) = \tfrac14 - \tfrac14 - 1 + 1 = 0$, $f(-\tfrac12) = -\tfrac14 - \tfrac14 + 1 + 1 = \tfrac32 \ne 0$. The three roots are $1, -1, \tfrac12$ (indeed $f(x) = (x^2 - 1)(2x - 1)$).

**Example 6.1.4 (no rational roots).** $x^3 - 3x - 1 = 0$: monic, so rational roots are integers dividing $-1$: $f(1) = -3$, $f(-1) = 1$, neither is 0. Hence every real root of $x^3 - 3x - 1$ is irrational (this cubic has the root $2\cos 40^\circ$).

**Example 6.1.5.** Show $\sqrt[3]{2}$ is irrational: it is a root of the monic polynomial $x^3 - 2$, whose only candidates are $\pm 1, \pm 2$: $1, -1, 8, -8$ are not equal to 2. So no rational root.

**Example 6.1.6.** Is $\sqrt{12}$ rational? 12 is not a perfect square, so no. (But $\sqrt{12} = 2\sqrt 3$ and Theorem 6.1.5(b) agree.)

```{admonition} Common Mistakes
:class: warning
**"Both numbers are irrational, so their sum is irrational."** False: $\sqrt 2 + (-\sqrt 2) = 0$. Likewise $\sqrt 2\cdot\sqrt 2 = 2$.

**Forgetting lowest terms.** The step "$a$ and $b$ are both even" is a contradiction *only* because the fraction was in lowest terms.

**Testing too few candidates.** The Rational Root Theorem lists *candidates*; each must be checked in the polynomial.

**Believing a decimal that looks periodic proves rationality.** A finite stretch of digits proves nothing; periodicity of the *whole* expansion does (Lecture 6.4).

**Believing that a floating-point number is the decimal it was typed as.** `0.1` is stored as the fraction $3602879701896397/36028797018963968$, not $1/10$.
```

**Quick Check 1.** Is $\sqrt{49}$ rational? Is $\sqrt{50}$?

**Quick Check 2.** List the candidate rational roots of $3x^2 + 5x - 2$.

**Quick Check 3.** Is $\pi + 1$ irrational, given that $\pi$ is?

```{admonition} Answers to Quick Checks
:class: dropdown
**1.** $\sqrt{49} = 7$ is rational; $\sqrt{50}$ is irrational (50 is not a perfect square).

**2.** $a \mid 2$ and $b \mid 3$: $\pm 1, \pm 2, \pm \tfrac13, \pm \tfrac23$. (The actual roots are $\tfrac13$ and $-2$.)

**3.** Yes, by Theorem 6.1.5(b).
```

## 6.1.6 Counterexamples and flawed proofs

```{admonition} Where is the error?
A student "proves" that $\sqrt 4$ is irrational by copying the proof for $\sqrt 2$: *"Suppose $\sqrt 4 = a/b$ in lowest terms. Then $a^2 = 4b^2$, so $a^2$ is even, so $a$ is even, $a = 2c$, and $4c^2 = 4b^2$, so $b = c$..."* and then stops, claiming a contradiction.

**What is wrong?** No contradiction arises: $\sqrt 4 = 2 = 2/1$. In the $\sqrt 2$ proof, Step 5 gives $b^2 = 2c^2$ which forces $b$ to be even; here Step 5 gives $b^2 = c^2$, which says nothing about parity. The proof of Theorem 6.1.3 shows exactly what is needed: $n$ must have a prime factor that appears to an odd power for the contradiction to appear.
```

**Is it true?** "The sum of two irrational numbers is irrational." False: $\sqrt 2 + (2 - \sqrt 2) = 2$.

**Is it true?** "If $x^2$ is rational then $x$ is rational." False: $x = \sqrt 2$.

**Is it true?** "Between any two distinct real numbers there is a rational number." True: choose an integer $q > 1/(y - x)$; then some multiple $p/q$ lies in $(x, y)$ since the grid $\tfrac1q\mathbb{Z}$ has spacing less than $y - x$.

## 6.1.7 Now do it in Python

```python
import math
import random
from fractions import Fraction
from decimal import Decimal
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

print("Fraction(0.1) =", Fraction(0.1))
print("0.1 + 0.2 == 0.3:", 0.1 + 0.2 == 0.3, "| 0.1 + 0.2 =", repr(0.1 + 0.2), "| exact Decimal(0.1) =", Decimal(0.1))
print("denominator of Fraction(0.1) is a power of two:", Fraction(0.1).denominator == 2**55)

# Which k/100 are exactly representable as binary floats? (Theorem: iff reduced denominator is a power of 2)
def power_of_two(n): return n > 0 and n & (n - 1) == 0
exact = [c for c in range(100) if Fraction(c / 100) == Fraction(c, 100)]
pred = [c for c in range(100) if power_of_two(Fraction(c, 100).denominator)]
print("k/100 exactly representable for k =", exact, "| theorem predicts the same set:", exact == pred)

# Rational Root Theorem: all rational roots of random integer polynomials lie among the candidates
def divisors(n):
    n = abs(n); return [d for d in range(1, n + 1) if n % d == 0]
def candidates(coeffs):                      # coeffs = [c0, c1, ..., cn]
    c0, cn = coeffs[0], coeffs[-1]
    return {Fraction(s * a, b) for a in divisors(c0) for b in divisors(cn) for s in (1, -1)}
def f_at(coeffs, x): return sum(c * x**i for i, c in enumerate(coeffs))
rng = random.Random(6101)
tested = missed = withroots = 0
for _ in range(3000):
    deg = rng.randint(2, 4)
    coeffs = [rng.randint(-8, 8) for _ in range(deg)] + [rng.choice([1, 2, 3, 4, -1, -2])]
    if coeffs[0] == 0: continue
    found = {Fraction(p, q) for p in range(-30, 31) for q in range(1, 31) if f_at(coeffs, Fraction(p, q)) == 0}
    tested += 1; withroots += bool(found)
    missed += not found <= candidates(coeffs)
print("polynomials tested:", tested, "| with a rational root:", withroots, "| roots outside the candidate list:", missed)

# sqrt(n) rational only for squares: search fractions p/q with q <= 400 for n <= 60
hits = [n for n in range(1, 61) if any(p * p == n * q * q for q in range(1, 401) for p in range(q * math.isqrt(n), q * math.isqrt(n) + q + 1))]
print("n <= 60 with a rational square root found:", hits, "| perfect squares:", [k * k for k in range(1, 8)])
```

The output confirms: `0.1` is stored with denominator $2^{55}$; `0.1 + 0.2 != 0.3`; of the fractions $k/100$ only $k = 0, 25, 50, 75$ are exactly representable (reduced denominators $1, 4, 2, 4$), matching the theorem that a fraction has a finite binary expansion iff its reduced denominator is a power of 2; no rational root of any tested polynomial lies outside the candidate list of the Rational Root Theorem; and the only $n \le 60$ with a rational $\sqrt n$ are the perfect squares.

## 6.1.8 Data science connection

**Money in floating point.** The file `open_prices_us_store_prices.xlsx` (sheet `prices`) holds 1,491 **real** shelf and receipt prices from stores in the United States, contributed to the Open Prices project of Open Food Facts (licence ODbL; the sheet `source` gives the query and access date). We store each price as integer cents (column `price_cents`). An analyst who converts to dollars with `cents / 100` and sums the floats is adding **fractions with denominator $2^k$** that only approximate the true prices. Rational arithmetic tells us exactly which prices are safe (those with cents in $\{0, 25, 50, 75\}$) and lets us measure the damage for the rest, using the exact total from integer cents.

```python
prices = pd.read_excel("../data/open_prices_us_store_prices.xlsx", sheet_name="prices")
cents = prices.price_cents.to_numpy()
exact_total = Fraction(int(cents.sum()), 100)
float_total = sum(c / 100 for c in cents)             # naive left-to-right float sum
fsum_total = math.fsum(c / 100 for c in cents)        # correctly rounded sum of the stored floats
print("prices:", len(cents), "| exact total (cents/100):", float(exact_total))
print("naive float sum error:", float(Fraction(float_total) - exact_total))
print("math.fsum error:      ", float(Fraction(fsum_total) - exact_total))
safe = (cents % 25 == 0)
print("prices exactly representable (cents multiple of 25):", int(safe.sum()), f"({100 * safe.mean():.1f}%)")
print("max |stored price - true price|:", max(abs(float(Fraction(c / 100) - Fraction(int(c), 100))) for c in cents))

# running error of the naive sum against the exact running total
run = 0.0; errs = []
for i, c in enumerate(cents, 1):
    run += c / 100
    errs.append(float(Fraction(run) - Fraction(int(cents[:i].sum()), 100)))
errs = np.array(errs)

# equality test: does c1/100 + c2/100 == (c1 + c2)/100 hold for random pairs?
idx = np.random.default_rng(1).integers(0, len(cents), (20000, 2))
eq = np.mean([(cents[i] / 100 + cents[j] / 100) == ((int(cents[i]) + int(cents[j])) / 100) for i, j in idx])
print("share of random price pairs where float(a)+float(b) == float(a+b):", round(float(eq), 4))

fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
ax[0].plot(np.arange(1, len(errs) + 1), errs, color="#C44E52", lw=0.8)
ax[0].axhline(0, color="k", lw=0.8)
ax[0].set_xlabel("number of prices summed"); ax[0].set_ylabel("naive float sum minus exact total (dollars)")
ax[0].set_title("Error of a running float sum")
endings = pd.Series(cents % 100).value_counts().sort_index()
colors = ["#4C72B0" if e in (0, 25, 50, 75) else "#999999" for e in endings.index]
ax[1].bar(endings.index, endings.values, color=colors, width=0.9); ax[1].set_xticks(range(0, 100, 10))
ax[1].set_xlabel("cents part of the price"); ax[1].set_ylabel("number of prices")
ax[1].set_title("Blue: stored exactly; grey: stored approximately")
plt.tight_layout(); plt.savefig("../figures/fig_6_1_float.png", dpi=130)
```

<!-- output: money -->
```text
prices: 1491 | exact total (cents/100): 8845.24
naive float sum error: -1.5301338862627746e-10
math.fsum error:       -2.1827872842550277e-13
prices exactly representable (cents multiple of 25): 112 (7.5%)
max |stored price - true price|: 1.9895196601282807e-15
share of random price pairs where float(a)+float(b) == float(a+b): 0.8084
```

![Figure 6.1](figures/fig_6_1_float.png)

*Figure 6.1. Left: the error of the running float sum compared with the exact total in cents. Right: the cents endings of the real store prices; only the blue ones are exactly representable in binary.*

**Reading the result.** Real store prices cluster on a few endings: 533 of the 1,491 prices (35.7%) end in 99 cents and 361 end in 49 cents, and only 112 (7.5%) have cents in $\{0, 25, 50, 75\}$, so 92.5% of the prices are stored only approximately as floats. Even so, the naive float sum of the 1,491 prices differs from the exact total of \$8,845.24 by only about $1.5\times 10^{-10}$ dollars, far below one cent, and `math.fsum` reduces the error to about $2.2\times 10^{-13}$. So for reporting totals the float sum is harmless here. The important point is different: for about 19% of random price pairs (the share of pairs where `float(a) + float(b) == float(a + b)` is 0.8084) the equality test fails, and a program that groups or compares dollar amounts by float equality can silently split or merge records. The safe practice (a recommendation, not a theorem): store money as integers (cents) or `Decimal`, and compare integers.

**Looking ahead.** Lecture 6.2 shows how the Euclidean algorithm, applied to a fraction, produces its *continued fraction*, and how to go in the other direction: from a decimal value to the simplest fraction nearby.

## 6.1.9 Exercises

### Quick Check

1. Write $0.375$ in lowest terms.
2. Is $\sqrt{18}$ rational?
3. True or false: the product of two irrational numbers is irrational.
4. Which of $1/8$, $1/10$, $3/16$ have a finite binary expansion?

### Basic Practice

5. List all candidate rational roots of $6x^3 - 5x^2 - 3x + 2$ and find the actual rational roots.
6. Show that $\sqrt 3$ is irrational by imitating the proof for $\sqrt 2$ (use divisibility by 3).
7. Show that $x^2 - 7x + 3$ has no rational roots by using the discriminant, and then by the Rational Root Theorem.
8. Express $0.\overline{27}$ as a fraction in lowest terms.

### Intermediate Practice

9. Prove, as a two-column proof, that $\sqrt 6$ is irrational (use Theorem 6.1.3 or imitate Theorem 6.1.2 with the primes 2 and 3).
10. Prove that $\sqrt 2 + \sqrt 5$ is irrational.
11. Prove that if $x$ is a root of a monic polynomial with integer coefficients and $x$ is rational, then $x$ is an integer.
12. Prove that $\log_{10} 2$ is irrational.

### Conceptual Understanding

13. **Valid or invalid?** "$\sqrt 2$ is irrational because its decimal expansion $1.41421356\ldots$ never seems to repeat." Explain what a valid proof needs.
14. **Is it true?** "If $x$ and $y$ are irrational and $x + y$ is rational then $x - y$ is irrational." Prove or disprove.
15. **Counterexample or proof?** "Every irrational number is a root of an integer polynomial." Use $\sqrt 2$ and $\pi$ to decide what you can and cannot claim from this lecture.
16. **Where is the error?** "$\sqrt 9 = a/b$ in lowest terms, so $a^2 = 9b^2$, so $3 \mid a$, $a = 3c$, $c^2 = b^2$, so $3 \mid b$." Find the error.

### Python Practice

17. Add $0.1$ ten times in a `for` loop and show the result is not $1.0$ in floats, but that ten copies of `Fraction(1, 10)` add to exactly 1. Compute the error of the stored value $0.1$ exactly with `Fraction(0.1) - Fraction(1, 10)`. (Python 3.12 and later use compensated summation in the built-in `sum`, so use a loop.)
18. For $n = 1, \dots, 100$, test with `math.isqrt` which $\sqrt n$ are rational, and confirm that this agrees with Theorem 6.1.3.
19. For the store prices in `open_prices_us_store_prices.xlsx`, find the share of prices whose float value differs from the exact value, and verify that it equals one minus the share with cents in $\{0, 25, 50, 75\}$ (the lecture found 7.5% exact).
20. Write a function `is_exact(x_str)` that decides whether a decimal string such as `"0.375"` is exactly representable in binary (use `Fraction` and the power-of-2 criterion).

### Visualization Practice

21. Plot the exact error $|\mathrm{float}(k/100) - k/100|$ for $k = 0, \dots, 99$ as a bar chart and mark the exact cases.

### Challenge

22. Prove that the set of rational numbers in $(0, 1)$ can be listed as a sequence, by listing the reduced fractions $a/b$ in order of increasing $b$, and then for each $b$ increasing $a$. How many are listed with denominator at most $n$? (Hint: Euler's $\varphi$.)
23. Prove that $\sum_{n \ge 0} 10^{-n!}$ (Liouville's number $0.110001000000000000000001\ldots$) is irrational: if it were $a/b$, then for large $N$ the partial sum $s_N$ has denominator $10^{N!}$ and $0 < |a/b - s_N| < 2\cdot 10^{-(N+1)!}$; derive a contradiction.

### Hints and Solutions

```{admonition} Solutions to Quick Check
:class: dropdown
1. $0.375 = 375/1000 = 3/8$.
2. $\sqrt{18} = 3\sqrt 2$ is irrational (18 is not a perfect square).
3. False: $\sqrt 2\cdot\sqrt 2 = 2$.
4. $1/8$ and $3/16$ (denominators 8, 16 are powers of 2). Not $1/10$.
```

```{admonition} Solutions to Basic Practice
:class: dropdown
5. Candidates $a/b$ with $a \mid 2$, $b \mid 6$: $\pm 1, \pm 2, \pm\tfrac12, \pm\tfrac13, \pm\tfrac23, \pm\tfrac16$. Testing: $f(1) = 0$, $f(\tfrac12) = \tfrac34 - \tfrac54 - \tfrac32 + 2 = 0$, $f(-\tfrac23) = -\tfrac{16}{9} - \tfrac{20}{9} + 2 + 2 = 0$. So the roots are $1, \tfrac12, -\tfrac23$ (indeed $f(x) = (x - 1)(2x - 1)(3x + 2)$).
6. Suppose $\sqrt 3 = a/b$ in lowest terms; $a^2 = 3b^2$, so $3 \mid a^2$, so $3 \mid a$ (Euclid's Lemma); $a = 3c$ gives $b^2 = 3c^2$, so $3 \mid b$: contradiction with lowest terms.
7. $D = 49 - 12 = 37$ is not a perfect square, so the roots $(7 \pm \sqrt{37})/2$ are irrational. Rational Root Theorem: candidates $\pm 1, \pm 3$; $f(1) = -3$, $f(-1) = 11$, $f(3) = -9$, $f(-3) = 33$.
8. $x = 0.\overline{27}$: $100x - x = 27$, so $x = 27/99 = 3/11$.
```

```{admonition} Solutions to Intermediate Practice
:class: dropdown
9. By Theorem 6.1.3, $\sqrt 6$ is rational only if 6 is a perfect square; it is not.
10. If $\sqrt 2 + \sqrt 5 = r$, squaring gives $7 + 2\sqrt{10} = r^2$, so $\sqrt{10}$ is rational: contradiction with Theorem 6.1.3.
11. By Theorem 6.1.4 with $c_n = 1$, $b \mid 1$, so $b = 1$.
12. If $\log_{10} 2 = a/b$ then $10^a = 2^b$, so $2^a5^a = 2^b$; for $a \ge 1$ the left side has the prime factor 5, the right does not. Contradiction by unique factorization.
```

```{admonition} Solutions to Conceptual Understanding
:class: dropdown
13. A pattern in finitely many digits proves nothing. A valid proof is Theorem 6.1.2 (or, via Lecture 6.4, showing the expansion is not eventually periodic, which requires first knowing that rational numbers have eventually periodic expansions).
14. True: $x - y = (x + y) - 2y$; if it were rational then $2y = (x + y) - (x - y)$ would be rational, so $y$ would be rational, contradiction.
15. False for $\pi$ (it is *transcendental*, a deep theorem of Lindemann, not proved here). True for $\sqrt 2$ (root of $x^2 - 2$). So the statement is false, but proving it false requires a theorem beyond this lecture.
16. $\sqrt 9 = 3 = 3/1$ is rational. The argument stops being a contradiction at "$3 \mid b$": $c^2 = b^2$ gives no new fact. The proof only works for $n$ not a perfect square.
```

```{admonition} Hints for Python, Visualization, and Challenge problems
:class: dropdown
**17.** The loop `t += 0.1` ten times gives $0.9999999999999999$. The quantity `Fraction(0.1) * 10 - 1` equals $1/2^{54}$, the exact error of ten stored copies of 0.1.

**18.** `math.isqrt(n) ** 2 == n`.

**19.** Compare `np.mean([Fraction(c / 100) != Fraction(int(c), 100) for c in cents])` with `1 - safe.mean()` (63.6%).

**20.** `Fraction(x_str).denominator` is a power of two iff exactly representable.

**21.** Use `abs(Fraction(k / 100) - Fraction(k, 100))` converted to float.

**22.** The number of reduced fractions in $(0, 1)$ with denominator at most $n$ is $\sum_{b=2}^n \varphi(b)$.

**23.** The denominator of $s_N$ is $10^{N!}$. If $a/b \ne s_N$ then $|a/b - s_N| \ge 1/(b\cdot 10^{N!})$, which is greater than $2\cdot 10^{-(N+1)!}$ for large $N$.
```

## 6.1.10 Summary

A real number is **rational** if it equals $a/b$ with integers $a, b$, $b \ne 0$; every rational has a unique representation in lowest terms. The irrationality of $\sqrt 2$ is proved by contradiction from lowest terms and parity; the same proof, using Euclid's Lemma, shows $\sqrt n$ is irrational unless $n$ is a perfect square. The **Rational Root Theorem** says that a rational root $a/b$ of $c_nx^n + \cdots + c_0$ has $a \mid c_0$ and $b \mid c_n$, so monic polynomials have only integer rational roots. $\log_2 3$ is irrational by parity. In computing, a number is stored exactly in binary floating point exactly when its reduced denominator is a power of 2, so decimal prices such as $0.10$ are only approximated; exact money arithmetic uses integers or rationals.

```{admonition} Say it out loud
:class: note
In 60 seconds, explain to a classmate why "$a$ and $b$ are both even" is a contradiction in the proof that $\sqrt 2$ is irrational, and why the same argument does not work for $\sqrt 4$.
```

*Parallel reading:* Burton, *Elementary Number Theory*, Chapter 2 (divisibility and the Division Algorithm) and Section 3.1 (the Fundamental Theorem of Arithmetic) for the tools used here; Rosen, *Elementary Number Theory and Its Applications*, Section 2.3 (the Fundamental Theorem of Arithmetic) and Chapter 10 (decimal fractions and continued fractions). I cannot confirm that either text proves the Rational Root Theorem in the form stated; check the index under "irrational numbers".
