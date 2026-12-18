# Module 2: Prime Numbers

In Module 1 we studied how integers divide one another. Module 2 asks which integers cannot be divided at all, the primes, and shows that they are the building blocks of every other integer. We prove that every integer is a product of primes in exactly one way, use that fact to compute gcds, lcms, and divisor counts, and then prove that the supply of primes never runs out. Along the way we meet the idea that evidence from a computer, however large, is different from a proof.

## Lectures in this module

| Lecture | Topic | Data science thread |
|---|---|---|
| 2.1 | The Fundamental Theorem of Arithmetic | Factoring order quantities; trial division and the cost of factoring |
| 2.2 | Unique Factorization | Splitting datasets into equal folds; counting divisors; when uniqueness fails |
| 2.3 | The Infinitude of Primes | Counting primes, prime gaps, and prime-sized hash tables |

## How each lecture is organized

Every lecture follows the same cycle:

**Understand → Do by Hand → Prove (with a two-column proof) → Implement in Python → Apply to Data → Practice → Say It Out Loud**

## What you will understand and be able to do by the end of Module 2

**You will understand:**

- that primes are defined by what divides them, and that every integer greater than 1 is built from primes;
- that the *existence* of a prime factorization and its *uniqueness* are different facts with different proofs, and that uniqueness depends on Euclid's Lemma for primes;
- that unique factorization turns every integer into a list of exponents, so gcd, lcm, and the number of divisors can be read from the exponents;
- that Euclid's proof of the infinitude of primes builds a number whose prime factors lie outside any finite list, without claiming that the number itself is prime;
- that numerical evidence (a million primes found, Goldbach checked to $10^5$) is not a proof, and that open problems like the twin prime conjecture are open for exactly that reason.

**You will be able to:**

*By hand*

- Decide whether a moderate-size integer is prime by testing divisors up to its square root, and factor it into primes.
- Write complete proofs of the existence and uniqueness of prime factorization, using the Well-Ordering Principle, induction, and Euclid's Lemma.
- Compute gcd, lcm, and the number of divisors of an integer from its prime factorization.
- Prove that there are infinitely many primes, and infinitely many primes of the form $4k+3$.
- Identify the error in an invalid argument about primes, and find counterexamples to false statements about them.

*With data, in Python*

- Factor numbers and whole columns of a DataFrame, using trial division and a smallest-prime-factor sieve.
- Compute $\gcd$, $\operatorname{lcm}$, and $\tau(n)$ from exponent dictionaries and check them against built-in functions.
- Use the Sieve of Eratosthenes to count primes, compare $\pi(x)$ with $x/\ln x$, and test a conjecture such as Goldbach's on a range of integers, stating clearly what that does and does not show.
- Choose a prime table size for hashing and explain the choice using gcds.

## Getting set up

The same imports as Module 1 are enough, plus `collections.Counter`:

```python
import math
from collections import Counter
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
```

The datasets for this module are **real**, delivered as Excel files in the `data` folder:

| File | Source and licence | Used in |
|---|---|---|
| `census_county_population_2024.xlsx` | U.S. Census Bureau, Vintage 2024 population estimates for all 3,144 counties (public domain) | 2.1 |
| `openlibrary_math_page_counts.xlsx` | Open Library catalog, page counts of 2,772 mathematics books (public domain) | 2.2 |
| `ch01/data/usgs_earthquakes_2025.xlsx` | U.S. Geological Survey earthquake catalog, 2025 (public domain), from Module 1 | 2.3 |

```{admonition} A note on proof and evidence
:class: tip
The Fundamental Theorem of Arithmetic can be *tested* for any particular number, but it can only be *proved* for all numbers by an argument. Whenever Python confirms something in this module, ask yourself: is this a proof, or is it evidence?
```
