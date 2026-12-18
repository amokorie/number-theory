# Module 1: Divisibility

Almost every idea in number theory comes back to one question: *when does one integer divide another?* This module builds that idea from the ground up, proves everything we use, and then shows where it shows up in data science: scheduling pipelines, splitting datasets, hashing records, and cleaning timestamps.

## Sections in this module

| Lecture | Topic | Data science thread |
|---|---|---|
| 1.1 | GCD and LCM | Aspect ratios and job schedules |
| 1.2 | The Division Algorithm | Time-of-day features, shards, and cross-validation folds |
| 1.3 | Euclid's Algorithm | Counting steps on large inputs; recovering a sensor's sampling interval from timestamps |
| 1.4 | Linear Combinations | Solving $ax+by=c$; which row totals can be built from fixed batch sizes |
| 1.5 | Congruences | Check digits on product codes, hash-bucket balance, and cyclic features |

## How each lecture is organized

Every lecture follows the same cycle:

**Understand → Do by Hand → Prove (with a two-column proof) → Implement in Python → Apply to Data → Practice → Say It Out Loud**

You will always do the mathematics by hand first. Python is used to check your work, to explore many cases quickly, and to apply the idea to a real dataset at the end of the lecture.

## What you will understand and be able to do by the end of Module 1

**You will understand:**

- that divisibility is about the existence of an integer multiplier, and that every idea in this module (gcd, lcm, remainders, congruences) is built from that one definition;
- that every integer leaves exactly one remainder when divided by a positive integer $b$, and that this is why remainders can be used to sort data into balanced groups and repeating cycles;
- that Euclid's Algorithm works because common divisors do not change when we replace a pair of numbers by a smaller pair, and that this makes it fast;
- that the gcd of two numbers can always be written as a combination of them, and what that says about which targets can be reached with two step sizes;
- that congruence modulo $n$ treats integers with the same remainder as "the same", and that this is the language of clocks, calendars, checksums, and hash tables;
- that a computer check is evidence, while a proof settles every case.

**You will be able to:**

*By hand*

- State the definitions of divisibility, gcd, lcm, relatively prime, and congruence modulo $n$, using correct symbols.
- Compute quotients, remainders, gcds, and lcms of small integers without a calculator, and carry out Euclid's Algorithm by hand.
- Write complete proofs of basic divisibility facts, using direct proof, proof by cases, and the Well-Ordering Principle.
- Decide whether a divisibility argument is valid, and find the exact step where an invalid one breaks.
- Produce counterexamples that disprove false statements.

*With data, in Python*

- Compute gcds, lcms, quotients, and remainders for entire columns of a `pandas` DataFrame, and confirm hand results.
- Use remainders to build time-of-day, weekday, shard, and fold features, and explain why they are balanced or unbalanced.
- Run a quick numerical search to look for a counterexample or to gain evidence for a conjecture, and explain why evidence is not a proof.

## Getting set up

All code in this course is Python 3. You need:

```python
import math
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
```

Datasets are Excel files (`.xlsx`) in the module's `data` folder. Wherever a suitable public dataset exists we use real data, and each section names its source, licence and access date. Module 1 uses four real datasets:

| File | Source and licence | Used in |
|---|---|---|
| `aic_artwork_images.xlsx` | Art Institute of Chicago public API, image sizes of 300 public-domain artworks (CC0) | 1.1, 1.2, 1.5 |
| `usgs_earthquakes_2025.xlsx` | U.S. Geological Survey earthquake catalog, all 29,336 events of magnitude 2.5+ in 2025 (public domain) | 1.2, 1.4 |
| `usgs_brandywine_discharge_2025-10.xlsx` | U.S. Geological Survey stream gauge 01481500, Brandywine Creek at Wilmington, DE, 15-minute flows for October 2025 (public domain) | 1.3 |
| `openlibrary_number_theory_isbns.xlsx` | Open Library catalog, 805 ISBN-13 codes of books on number theory (public domain) | 1.5 |

Where a lecture adds made-up values to real data (for example, simulated typos or clock errors to test a method), the text says so and the code uses a fixed random seed.

```{admonition} A note on proof and evidence
:class: tip
In this course a computer check is *evidence*, never a proof. Python can test a statement for every integer up to a million; a proof shows it for every integer. You will practice using code to find a pattern or a counterexample, and then using mathematics to settle the question.
```
