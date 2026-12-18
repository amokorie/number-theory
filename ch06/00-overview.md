# Module 6: Theory over the Reals

Modules 1 to 5 stayed inside the integers. Module 6 steps onto the real line and asks which real numbers are fractions, how well fractions can approximate the numbers that are not, and what the decimal (or binary) expansion of a fraction looks like. The answers come back to the integers every time: the Euclidean algorithm becomes the continued fraction, the period of a decimal expansion is a multiplicative order from Module 4, and the existence of primitive roots (Lagrange's theorem applied to $x^d \equiv 1$) closes the module and prepares the ground for cryptographic key exchange.

## Lectures in this module

| Lecture | Topic | Data science thread |
|---|---|---|
| 6.1 | Rational and Irrational Numbers | Floating-point money: which prices are exactly representable, and how large the summation error is |
| 6.2 | Finite Continued Fractions | Recovering counts $(k, n)$ from rounded percentages with convergents |
| 6.3 | Infinite Continued Fractions | Evenly spread Weyl sequences and Fibonacci hashing: the golden ratio as the "most irrational" number |
| 6.4 | Decimal Representation | A rational bit stream is predictable: recovering the generator from its first bits |
| 6.5 | Lagrange's Theorem and Primitive Roots | Diffie–Hellman: generators, the share of primitive roots, and the cost of the discrete logarithm |

## How each lecture is organized

**Understand → Do by Hand → Prove (with a two-column proof) → Implement in Python → Apply to Data → Practice → Say It Out Loud**

As in Modules 4 and 5, the main theorems are written as **two-column proofs** (Step | Statement | Reason). Watch for the reuse of one idea: *two different fractions with denominators at most $N$ differ by at least $1/N^2$* is the engine behind the uniqueness arguments in 6.2 and 6.4, and the order of 10 modulo $b$ from Module 4 reappears in 6.4 and 6.5.

## What you will understand and be able to do by the end of Module 6

**You will understand:**

- why $\sqrt 2$ and, more generally, any root of an integer polynomial that is not an integer is irrational (the Rational Root Theorem), and what "exactly representable in floating point" means in terms of denominators;
- that every rational number has a finite continued fraction (the Euclidean algorithm in disguise) and every irrational number has a unique infinite one;
- why the convergents of a continued fraction are such good approximations, and what is and is not claimed (best approximation versus semiconvergents);
- that a fraction $a/b$ has a terminating expansion in base $g$ exactly when every prime factor of the reduced denominator divides $g$, and otherwise has a period equal to the order of $g$ modulo the part of $b$ coprime to $g$;
- why there are exactly $\varphi(d)$ elements of order $d$ modulo a prime, why primitive roots exist exactly for $n = 1, 2, 4, p^k, 2p^k$, and why a safe prime and a primitive root matter for key exchange.

**You will be able to:**

*By hand*

- Prove irrationality by contradiction and apply the Rational Root Theorem.
- Expand a fraction as a continued fraction, compute convergents with the recurrences, and recover a fraction from an approximation.
- Find the pre-period and period of a decimal expansion and decide when it terminates.
- Find primitive roots modulo $p$, lift them to $p^k$ and $2p^k$, and decide which moduli have none.
- Write two-column proofs of the main theorems and find counterexamples to false claims ("every infinite decimal is irrational", "every modulus has a primitive root").

*With data, in Python*

- Measure floating-point error on a price table and identify exactly representable values.
- Recover counts from rounded rates and measure how often the recovery succeeds.
- Compute convergents of irrational numbers and measure the evenness of Weyl sequences.
- Compute periods, test the period theorem on tens of thousands of fractions, and attack a rational bit generator.
- Run a toy Diffie–Hellman exchange and compare brute-force and baby-step giant-step discrete logarithms.

## Getting set up

```python
import math
import random
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
```

The data for 6.1 and 6.2 is **real** (each Excel file has a `source` sheet with the licence and access date):

| File | Source and licence | Used in |
|---|---|---|
| `open_prices_us_store_prices.xlsx` | 1,491 product prices from stores in the United States, from the Open Prices project of Open Food Facts (ODbL) | 6.1 |
| `ch01/data/usgs_earthquakes_2025.xlsx` | U.S. Geological Survey earthquake catalog, 2025 (public domain); monthly share of intermediate-depth earthquakes by region | 6.2 |

Lectures 6.3, 6.4 and 6.5 check algorithms on computed or **simulated** inputs (sequential keys, random primes) generated inside the code with fixed seeds; these are labelled where they appear. Each lecture's code file is `code/lecture_6_N.py`, run from the `code` folder.

```{admonition} A note on what is proved and what is cited
:class: tip
Facts used without proof are marked where they appear: Legendre's criterion (if $|\alpha - p/q| < 1/(2q^2)$ then $p/q$ is a convergent) and Hurwitz's theorem (6.3); Lagrange's theorem that a continued fraction is eventually periodic exactly for quadratic irrationals (6.3; one direction is proved); the transcendence of $\pi$ (6.1); the Three-Gap Theorem, cited from memory (6.3); Artin's conjecture value for full-reptend primes, cited (6.4); and the baby-step giant-step method, whose correctness is an exercise (6.5). Every numerical claim in the text was checked by running the code in the lecture.
```
