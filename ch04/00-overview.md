# Module 4: Congruence Classes

Module 3 studied what the prime factorization of $n$ tells us about $n$. Module 4 studies what remainders tell us. Working modulo $n$ means keeping only the remainder after division by $n$, and this simple habit turns out to solve equations, reveal cycles, and, remarkably, protect secrets. We learn the arithmetic of congruences, solve linear congruences and systems of them, prove Fermat's and Euler's theorems, build primality tests from them, and finish with the RSA public-key cryptosystem.

## Lectures in this module

| Lecture | Topic | Data science thread |
|---|---|---|
| 4.1 | Congruences and Solving Linear Recurrences | Pseudo-random generators; full period, Hull–Dobell, and why full period is not enough |
| 4.2 | The Chinese Remainder Theorem | When do two periodic jobs collide? |
| 4.3 | Fermat's Little Theorem | Fast modular exponentiation; the Fermat test and Carmichael numbers |
| 4.4 | Euler's Theorem | Orders of multiplicative generators; why Park–Miller has the longest period |
| 4.5 | Primality Testing | Miller–Rabin; generating random primes |
| 4.6 | Public Key Cryptosystems | RSA; a dictionary attack on deterministic pseudonymization |

## How each lecture is organized

**Understand → Do by Hand → Prove (with a two-column proof) → Implement in Python → Apply to Data → Practice → Say It Out Loud**

In Module 4 the central theorems are also written as **two-column proofs** (a numbered list of statements, each with its reason), so you can practise writing proofs in exactly the form you will use on assessments.

## What you will understand and be able to do by the end of Module 4

**You will understand:**

- that congruence modulo $m$ is an equivalence relation that respects addition and multiplication but not cancellation, and that $ax \equiv b \pmod m$ is solvable exactly when $\gcd(a, m) \mid b$;
- that a system of congruences with pairwise coprime moduli has a unique solution modulo the product (the Chinese Remainder Theorem), and that this lets us split a modulus into pieces;
- that $a^{p-1} \equiv 1 \pmod p$ and, more generally, $a^{\varphi(n)} \equiv 1 \pmod n$, and that the order of $a$ divides $\varphi(n)$;
- that failing a Fermat or Miller–Rabin test *proves* a number composite while passing is only evidence, and that Carmichael numbers show the difference;
- that RSA decryption is correct for every message because of Fermat's theorem and the CRT, and that RSA is no harder to break than factoring $n$;
- that a correct mathematical result does not by itself make a secure system (the dictionary attack on deterministic tokens).

**You will be able to:**

*By hand*

- Solve linear congruences and systems of congruences; find inverses by the Euclidean algorithm or $a^{\varphi(n)-1}$.
- Reduce large powers modulo $n$ by reducing the exponent modulo $\varphi(n)$ when $\gcd(a, n) = 1$.
- Compute the order of an element and apply the order test.
- Apply Miller–Rabin to small numbers; carry out RSA key generation, encryption, decryption, and signing for small primes.
- Write two-column proofs of the main theorems and find counterexamples to false claims.

*With data, in Python*

- Count periods of recurrences and compare with the Hull–Dobell conditions.
- Solve systems of congruences with a CRT function and detect periodic collisions.
- Use fast exponentiation (`pow(a, e, n)`), the Fermat test, and the strong test.
- Generate random probable primes, build a toy RSA, and demonstrate its weaknesses.

## Getting set up

```python
import math
import random
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
```

Datasets for this module (all **simulated**): `lcg_configs.csv` (4.1), `job_pairs.csv` (4.2), `candidates.csv` (4.3 and 4.5), `mult_generators.csv` (4.4), and `customer_ids.csv` (4.6).

```{admonition} A note on security
:class: tip
The cryptography code in this module is for learning only. Never use these toy implementations (small keys, no padding, deterministic encryption) to protect real data.
```
