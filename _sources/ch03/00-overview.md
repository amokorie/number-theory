# Module 3: Numerical Functions

In Module 2 every integer became a list of prime exponents. Module 3 studies functions that read those exponents: the number of divisors $\tau$, the sum of divisors $\sigma$, Euler's $\varphi$, and the Möbius function $\mu$. We show that they all share one structural property (multiplicativity), use it to compute them from factorizations, answer an ancient question about perfect numbers, meet two famous families of numbers ($2^n - 1$ and $2^{2^k} + 1$), and learn how to *invert* a sum over divisors.

## Lectures in this module

| Lecture | Topic | Data science thread |
|---|---|---|
| 3.1 | The Sum of Divisors | Classifying job batch sizes; a "flexibility score" $\sigma(n)/n$ |
| 3.2 | Multiplicative Functions | Computing $\tau$ and $\sigma$ for every key at once; random testing of a mathematical property |
| 3.3 | Perfect Numbers | The map $n \mapsto \sigma(n) - n$ as a functional graph: fixed points, cycles, orbits |
| 3.4 | Mersenne and Fermat Numbers | Exact big-integer arithmetic; a random number generator with modulus $2^{31} - 1$ |
| 3.5 | Euler's Phi Function | Which probing strides visit every slot of a hash table |
| 3.6 | Möbius Inversion | Counting coprime integers and pairs without scanning; evidence versus proof |

## How each lecture is organized

Every lecture follows the same cycle:

**Understand → Do by Hand → Prove (with a two-column proof) → Implement in Python → Apply to Data → Practice → Say It Out Loud**

## What you will understand and be able to do by the end of Module 3

**You will understand:**

- that a numerical function is a rule on the positive integers, and that the most useful ones are *multiplicative*: they can be computed on coprime pieces and multiplied;
- that the divisors of $mn$ with $\gcd(m, n) = 1$ are exactly the products of a divisor of $m$ and a divisor of $n$, and that this one fact explains the product formulas for $\tau$, $\sigma$, and $\varphi$;
- that even perfect numbers correspond exactly to Mersenne primes (Euclid's theorem and Euler's theorem), and that the odd case is open;
- that a pattern seen in the first few cases (Fermat primes, Mersenne primes, the Mertens conjecture) can fail later, so examples never prove a general statement;
- that Möbius inversion undoes a sum over divisors, because $\sum_{d \mid n}\mu(d)$ is zero except when $n = 1$;
- that the probability that two random integers are coprime is about $6/\pi^2 \approx 0.608$, and that this constant also describes the mean of $\varphi(n)/n$ and the share of squarefree integers.

**You will be able to:**

*By hand*

- Compute $\tau(n)$, $\sigma(n)$, $\varphi(n)$, and $\mu(n)$ from the prime factorization of $n$.
- Classify an integer as deficient, perfect, or abundant, and produce even perfect numbers from Mersenne primes.
- Prove that a function is multiplicative or that a sum over divisors of a multiplicative function is multiplicative, and prove Euclid's, Euler's, and Gauss's theorems and the Möbius inversion formula.
- Carry out the Lucas–Lehmer test for small exponents, and factor $2^n - 1$ and $2^m + 1$ when the exponent has the right form.
- Count the integers up to $N$ coprime to $m$ using $\sum_{d \mid m}\mu(d)\lfloor N/d \rfloor$.
- Find counterexamples to false claims, and tell evidence from proof.

*With data, in Python*

- Build divisor sieves that compute $\tau$ and $\sigma$ for every $n \le N$, and compute $\varphi$ and $\mu$ from factorizations.
- Test whether a function is multiplicative on random coprime pairs, and explain what a passing test does and does not show.
- Follow orbits of $n \mapsto \sigma(n) - n$ and detect fixed points and cycles.
- Use Python's exact integers for Lucas–Lehmer and Fermat-number computations and for a Mersenne-modulus random number generator.
- Use gcd and $\varphi$ to choose probing strides, and Möbius sums to answer counting queries without scanning the data.

## Getting set up

The same imports as before are enough:

```python
import math
from collections import Counter
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
```

This module reuses **real** datasets from Modules 1 and 2 (Excel files, read from those modules' `data` folders):

| File | Source and licence | Used in |
|---|---|---|
| `ch02/data/openlibrary_math_page_counts.xlsx` | Open Library catalog, page counts of mathematics books (public domain) | 3.1 |
| `ch02/data/census_county_population_2024.xlsx` | U.S. Census Bureau, 2024 county population estimates (public domain) | 3.3 |
| `ch01/data/usgs_earthquakes_2025.xlsx` | U.S. Geological Survey earthquake catalog, 2025 (public domain) | 3.5 |
| `ch01/data/aic_artwork_images.xlsx` | Art Institute of Chicago API, image sizes (CC0) | 3.6 |

The other lectures generate their numbers in the code.

```{admonition} A note on proof and evidence
:class: tip
This unit contains three famous warnings: the pattern "$2^p - 1$ is prime for prime $p$" fails at $p = 11$; "$2^{2^k} + 1$ is prime" fails at $k = 5$; and the Mertens conjecture holds for every $x$ we can compute but is false. Whenever Python agrees with a claim, ask: is this a proof, or evidence?
```
