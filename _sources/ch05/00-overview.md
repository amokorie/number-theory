# Module 5: Congruences of Higher Degree

Module 4 solved congruences of degree one and built tests and ciphers from Fermat's and Euler's theorems. Module 5 asks the next question: what about $x^2 \equiv a \pmod m$, or $f(x) \equiv 0 \pmod m$ for a polynomial $f$ of any degree? We prove that over a prime modulus the familiar rule "a polynomial of degree $n$ has at most $n$ roots" survives (Lagrange), we reduce composite moduli to prime powers with the CRT and Hensel's lemma, and we study squares in detail: which numbers are squares modulo $p$, and how the answer for $p$ is tied to the answer for $q$ by the law of quadratic reciprocity.

## Lectures in this module

| Lecture | Topic | Data science thread |
|---|---|---|
| 5.1 | Polynomial Congruences | Lagrange's theorem as a collision bound for polynomial string hashing |
| 5.2 | Prime Power Moduli | Newton's iteration for inverses modulo $2^{64}$; reversible ID scrambling |
| 5.3 | Quadratic Residues | Why quadratic probing in a prime-size hash table reaches only half the slots |
| 5.4 | Quadratic Reciprocity | The Jacobi symbol and the Solovay–Strassen test compared with Fermat and Miller–Rabin |

## How each lecture is organized

**Understand → Do by Hand → Prove (with a two-column proof) → Implement in Python → Apply to Data → Practice → Say It Out Loud**

As in Module 4, the central theorems are written as **two-column proofs** (Step | Statement | Reason). The proofs in this module are chained: Lagrange's theorem (5.1) is used in Euler's criterion (5.3), which is used in Gauss's lemma (5.4), which gives reciprocity. Look at which earlier result each "Reason" cell cites.

## What you will understand and be able to do by the end of Module 5

**You will understand:**

- that modulo a prime a polynomial of degree $n$ has at most $n$ roots, that this fails for composite moduli, and exactly which step of the proof breaks;
- how a root modulo $p$ is lifted to a root modulo $p^k$ (Hensel's lemma), and why the lift can be unique, non-existent, or non-unique depending on the derivative;
- that exactly half of the nonzero residues modulo an odd prime are squares, and that Euler's criterion decides which half;
- how reciprocity turns a question about $p$ into a question about $q$, and why a Jacobi symbol equal to $+1$ proves nothing about squares when the bottom is composite;
- that a theorem can be a **worst-case guarantee** (quadratic probing, Euler liars) without describing typical behavior.

**You will be able to:**

*By hand*

- List the roots of a polynomial congruence for small moduli and combine prime-power roots with the CRT.
- Lift a root from modulo $p$ to modulo $p^2$ and $p^3$.
- Decide whether $a$ is a quadratic residue with Euler's criterion or by reciprocity, and solve $ax^2 + bx + c \equiv 0 \pmod p$ using the discriminant.
- Write two-column proofs of Lagrange's theorem, Hensel's lemma, Euler's criterion, Gauss's lemma, and quadratic reciprocity, and find counterexamples to false claims about roots and symbols.

*With data, in Python*

- Count roots by brute force and compare with Lagrange's bound.
- Compute inverses modulo $2^{64}$ with Newton's iteration.
- Implement the Legendre and Jacobi symbols and verify reciprocity on thousands of cases.
- Simulate hash-table probing and compare primality tests on a candidate list.

## Getting set up

```python
import math
import random
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
```

The data for 5.1 and 5.4 is **real** (Excel files; each has a `source` sheet with the licence and access date):

| File | Source and licence | Used in |
|---|---|---|
| `wikipedia_misspellings_equal_length.xlsx` | 1,487 common English misspellings and their corrections of the same length, from Wikipedia's "Lists of common misspellings/For machines" (CC BY-SA 4.0) | 5.1 |
| `ch01/data/usgs_earthquakes_2025.xlsx` | U.S. Geological Survey earthquake catalog, 2025 (public domain); the prime odd timestamps | 5.4 |
| `ch04/data/oeis_A001567_pseudoprimes_base2.xlsx` | OEIS sequence A001567, the base-2 Fermat pseudoprimes below $10^7$ (CC BY-SA 4.0) | 5.4 |

Lectures 5.2 and 5.3 check algorithms on **simulated** inputs (random odd multipliers and random hash-table fills) generated inside the code with fixed seeds; these are labelled as simulations where they appear.

```{admonition} A note on what is proved and what is cited
:class: tip
Two facts in this module are used without proof and are marked where they appear: the properties of the Jacobi symbol (they follow from the prime case by multiplying over prime factors, Exercise 5.4.12) and the theorem that at most half of the bases are Euler liars for an odd composite (see Rosen's section on Euler pseudoprimes).
```
