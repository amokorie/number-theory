# Module 7: Diophantine Equations

A **Diophantine equation** asks for *integer* solutions of a polynomial equation. Module 7 studies four classical families: the Pythagorean equation $x^2 + y^2 = z^2$ (7.1), which integers are sums of two squares (7.2), four squares (7.3) and five positive squares (7.4), and Pell's equation $x^2 - dy^2 = 1$ (7.5). The tools come from the whole course: unique factorization and coprimality (Module 1), primes $\equiv 1$ or $3 \pmod 4$ and the quadratic character of $-1$ (Modules 4 and 5), the pigeonhole principle and descent arguments, and continued fractions (Module 6). Two proof styles appear repeatedly: **parametrization** (describe *all* solutions by a formula) and **descent** (assume a smallest counterexample and build a smaller one).

## Lectures in this module

| Lecture | Topic | Data science thread |
|---|---|---|
| 7.1 | Pythagorean Triples | Exact rotation of integer pixel coordinates by rational angles; float drift versus integer arithmetic |
| 7.2 | Sums of Two Squares | Which distances occur on a pixel grid; ties in nearest-neighbor searches |
| 7.3 | Sums of Four Squares | Empty bins of integer radial profiles in dimensions 2, 3 and 4 |
| 7.4 | Sums of Five Squares | Change-making with square coins (dynamic programming); splitting a total into exactly five non-empty square parts |
| 7.5 | Pell's Equation | Huge solutions: brute-force search, `int64` overflow and float64 failure |

## How each lecture is organized

**Understand → Do by Hand → Prove (with a two-column proof) → Implement in Python → Apply to Data → Practice → Say It Out Loud**

As in Modules 4 to 6, the main theorems are written as **two-column proofs** (Step | Statement | Reason). Watch how earlier results are reused: the parametrization of triples (7.1) is used in the descent for $x^4 + y^4 = z^2$ (7.1) and again in 7.2; the quadratic character of $-1$ (Lecture 5.3) drives 7.2 and the necessary conditions for $x^2 - dy^2 = -1$ in 7.5; Lagrange's four-square theorem (7.3) is the engine of the proof in 7.4; Lagrange's theorem on periodic continued fractions (6.3) is the engine of 7.5.

## What you will understand and be able to do by the end of Module 7

**You will understand:**

- how every primitive Pythagorean triple comes from a pair $(m, n)$, and how infinite descent proves that $x^4 + y^4 = z^2$ has no positive solutions;
- why an integer is a sum of two squares exactly when every prime $\equiv 3 \pmod 4$ divides it to an even power;
- why four squares always suffice, how the descent in Lagrange's proof works, and why three squares fail exactly for $4^a(8b + 7)$ (the failing direction proved, the converse cited);
- why every integer above $33$ is a sum of five **positive** squares, and which part of the proof is by hand and which is a finite computer check;
- why all solutions of Pell's equation are powers of one fundamental solution, how continued fractions find it, and why $x^2 - dy^2 = -1$ is sometimes unsolvable.

**You will be able to:**

*By hand*

- Generate and recover primitive triples from $(m, n)$; decide whether $n$ is a sum of two squares from its factorization and find representations with the product identity.
- Write an integer as a sum of four squares, and carry out the descent step on a given multiple $mp$.
- Write an integer $n \ge 170$ as a sum of five positive squares using $169$.
- Find the fundamental solution of Pell's equation for small $d$ from the convergents of $\sqrt d$ and produce further solutions.
- Write two-column proofs of the parametrization of triples, Fermat's descent, the characterization of sums of two squares, Lagrange's descent, the five-squares theorem for $n \ge 170$, and the structure theorem for Pell solutions; find counterexamples to false claims.

*With data, in Python*

- Rotate integer points exactly and measure the drift of floating-point rotation.
- Verify the two-square characterization, count representations, and show the tie structure of nearest-neighbor queries on a grid.
- Implement the four-square descent as an algorithm and measure empty radial bins in dimensions 2, 3 and 4.
- Use dynamic programming to find the least number of squares needed and the exceptions for five positive squares.
- Compute Pell solutions with exact integers and demonstrate overflow and rounding failures.

## Getting set up

```python
import math
import random
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
```

Module 7 uses one **real** data file: `aic_bedroom_grayscale_256.xlsx` (7.3), the grayscale pixel values of a $256 \times 256$ crop of Vincent van Gogh's *The Bedroom* (1889), from the Art Institute of Chicago's open-access image (CC0; the sheet `source` records the image address, processing and access date). The other lectures check algorithms on **simulated** inputs with fixed seeds (random pixel coordinates in 7.1, seed 7101; a query grid in 7.2, seed 7201) or compute exactly (7.4, 7.5). Each lecture's code file is `code/lecture_7_N.py`, run from the `code` folder.

```{admonition} A note on what is proved and what is cited
:class: tip
Facts used without proof are marked where they appear: Legendre's criterion for convergents (6.3, used in 7.5); Lagrange's theorem on the continued fraction of $\sqrt d$ and the position of the fundamental solution (7.5, verified by computer for all non-square $d \le 10^4$); Jacobi's formulas for the number of representations by two and four squares (7.2, 7.3, verified numerically); Legendre's three-square theorem (7.3, the easy direction is proved, the converse verified for $n \le 10^5$); the classical list of exceptions for four positive squares (7.4, verified up to $10^6$); the asymptotics $N/(2\pi)$ for primitive triples, the Landau–Ramanujan constant, and the history of Pell's equation (7.1, 7.2, 7.5; quoted from memory); the Hermite–Serret–Cornacchia algorithm (7.2, verified for primes $\equiv 1 \pmod 4$ below $10^5$); Wiles's theorem (7.1, cited). The five-positive-squares theorem is proved by hand for $n \ge 170$ and checked by a finite computer search for $34 \le n \le 169$.
```

```{admonition} An interpretation to confirm
:class: note
The syllabus topic "sums of five squares" is read here as **five positive squares**, since with zeros allowed it follows at once from Lecture 7.3. If the intended meaning is different, only Lecture 7.4 needs to change.
```
