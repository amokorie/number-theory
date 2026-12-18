# 1.3 Euclid's Algorithm

Listing all the divisors of two numbers works for 12 and 30, but not for two 30-digit numbers. Yet a computer finds the gcd of two 30-digit numbers in well under a millisecond. The method is over 2,000 years old, and it uses nothing more than the Division Algorithm from Lecture 1.2, applied again and again. This lecture proves that the method works, shows why it is fast, and uses it to recover the sampling interval of a real stream gauge from nothing but its timestamps.

**Contents**

- 1.3.1 Why a faster method?
- 1.3.2 The key lemma
- 1.3.3 Euclid's Algorithm
- 1.3.4 Do it by hand
- 1.3.5 How fast is it?
- 1.3.6 Counterexamples and flawed proofs
- 1.3.7 Now do it in Python
- 1.3.8 Data science connection
- 1.3.9 Exercises
- 1.3.10 Summary

```{admonition} Objectives for this lecture
**You will understand:**

- that $\gcd(a, b)$ does not change when you replace $a$ by its remainder $r$ on division by $b$, because the pairs $(a,b)$ and $(b,r)$ have exactly the same common divisors;
- that the algorithm must stop, because the remainders form a strictly decreasing list of nonnegative integers;
- that the number of divisions grows with the *number of digits* of the inputs, not with their size, which is why the method is fast;
- that the slowest cases for the algorithm are consecutive Fibonacci numbers;
- that the gcd of the gaps between timestamps reveals a regular sampling interval, and that one noisy reading can destroy that signal.

**You will be able to:**

- state and prove the lemma $\gcd(a, b) = \gcd(b, r)$ when $a = qb + r$;
- carry out Euclid's Algorithm by hand, writing every division in the form $a = qb + r$;
- explain why the last nonzero remainder is the gcd;
- find a counterexample to a false claim about gcds, and identify the error in an invalid argument;
- implement the algorithm in Python, count its divisions, compare it with `math.gcd`, and apply `np.gcd.reduce` to a column of time gaps.
```

## 1.3.1 Why a faster method?

In Lecture 1.1 we found $\gcd(a, b)$ by listing every divisor. For $a = 123456789$ and $b = 987654321$ that means checking up to 123 million candidates. Euclid's Algorithm needs three divisions. To see why it works, we start with a lemma about what the Division Algorithm does to a gcd.

## 1.3.2 The key lemma

```{admonition} Lemma 1.3.1
If $a = qb + r$ for integers $a, b, q, r$ with $b \neq 0$, then

$$\gcd(a, b) = \gcd(b, r).$$

```

The idea is that the pairs $(a, b)$ and $(b, r)$ have exactly the *same set of common divisors*, so they have the same greatest one.

*Two-column proof.* Assume $a = qb + r$. Prove $\gcd(a, b) = \gcd(b, r)$.

| Step | Statement | Reason |
|---|---|---|
| 1 | Let $d$ be any common divisor of $a$ and $b$ | Setup |
| 2 | $r = a\cdot 1 + b\cdot(-q)$ | Rearrange $a = qb + r$ |
| 3 | $d \mid r$ | Steps 1, 2, Theorem 1.1.3 |
| 4 | So $d$ is a common divisor of $b$ and $r$ | Steps 1 and 3 |
| 5 | Let $c$ be any common divisor of $b$ and $r$ | Setup |
| 6 | $a = b\cdot q + r\cdot 1$ | Given |
| 7 | $c \mid a$, so $c$ is a common divisor of $a$ and $b$ | Steps 5, 6, Theorem 1.1.3 |
| 8 | $(a,b)$ and $(b,r)$ have the same common divisors | Steps 4 and 7 |
| 9 | $\gcd(a, b) = \gcd(b, r)$ | Same set, so same greatest element $\blacksquare$ |

## 1.3.3 Euclid's Algorithm

Let $a \ge b > 0$. (Signs do not matter for gcds, and we may swap so that $a \ge b$.) Apply the Division Algorithm repeatedly:

$$
\begin{aligned}
a &= q_1 b + r_1, & 0 \le r_1 &< b,\\
b &= q_2 r_1 + r_2, & 0 \le r_2 &< r_1,\\
r_1 &= q_3 r_2 + r_3, & 0 \le r_3 &< r_2,\\
&\;\;\vdots
\end{aligned}
$$

and stop when a remainder is 0.

```{admonition} Theorem 1.3.2 (Euclid's Algorithm)
The process above stops after finitely many steps, and the last nonzero remainder equals $\gcd(a, b)$. (If $r_1 = 0$ already, then the gcd is $b$.)
```

*Proof.* *It stops.* The remainders satisfy $b > r_1 > r_2 > \cdots \ge 0$. A strictly decreasing list of nonnegative integers cannot go on forever, so some remainder is eventually 0; in fact there are at most $b$ steps.

*It is correct.* Say the last nonzero remainder is $r_n$, so that the final step is $r_{n-1} = q_{n+1} r_n + 0$. Apply Lemma 1.3.1 at every step:

$$\gcd(a, b) = \gcd(b, r_1) = \gcd(r_1, r_2) = \cdots = \gcd(r_{n-1}, r_n) = \gcd(r_n, 0) = r_n.$$

The last equality holds because $\gcd(x, 0) = x$ for $x > 0$ (Lecture 1.1). $\blacksquare$

## 1.3.4 Do it by hand

**Recipe.** Write each division as an equation $\text{dividend} = q \cdot \text{divisor} + \text{remainder}$. The divisor and the remainder become the next dividend and divisor. Stop when the remainder is 0. The answer is the previous remainder, which is the last divisor you used.

**Example 1.3.1.** Find $\gcd(1071, 462)$.

$$
\begin{aligned}
1071 &= 2\cdot 462 + 147\\
462 &= 3\cdot 147 + 21\\
147 &= 7\cdot 21 + 0
\end{aligned}
$$

The last nonzero remainder is 21, so $\gcd(1071, 462) = 21$. *Check:* $1071 = 21\cdot 51$ and $462 = 21\cdot 22$, and $\gcd(51, 22) = 1$.

**Example 1.3.2.** Find $\gcd(2024, 1001)$.

$$
\begin{aligned}
2024 &= 2\cdot 1001 + 22\\
1001 &= 45\cdot 22 + 11\\
22 &= 2\cdot 11 + 0
\end{aligned}
$$

So $\gcd(2024, 1001) = 11$. *Check with factorizations:* $2024 = 2^3\cdot 11\cdot 23$ and $1001 = 7\cdot 11\cdot 13$, so the only shared prime is 11.

**Example 1.3.3 (a longer one).** Find $\gcd(12378, 3054)$.

$$
\begin{aligned}
12378 &= 4\cdot 3054 + 162\\
3054 &= 18\cdot 162 + 138\\
162 &= 1\cdot 138 + 24\\
138 &= 5\cdot 24 + 18\\
24 &= 1\cdot 18 + 6\\
18 &= 3\cdot 6 + 0
\end{aligned}
$$

So $\gcd(12378, 3054) = 6$, found in 6 divisions.

```{admonition} Common Mistakes
:class: warning
**Stopping one step too late.** The answer is the last *nonzero remainder*, not the final 0.

**Dropping the bigger number.** In each step the new pair is (old divisor, remainder), not (quotient, remainder).

**Starting with $a < b$.** Nothing breaks: the first step is $a = 0\cdot b + a$, which simply swaps the two numbers. But it wastes a line.
```

**Quick Check 1.** Use Euclid's Algorithm to find $\gcd(84, 36)$.

**Quick Check 2.** Why can we say $\gcd(a, b) = \gcd(b, r)$ without computing either side?

```{admonition} Answers to Quick Checks
:class: dropdown
**1.** $84 = 2\cdot 36 + 12$, $36 = 3\cdot 12 + 0$, so $\gcd = 12$.

**2.** Because any common divisor of $a$ and $b$ divides $r = a - qb$, and any common divisor of $b$ and $r$ divides $a = qb + r$; the two pairs share the same common divisors.
```

## 1.3.5 How fast is it?

Each division replaces the pair $(a, b)$ by a smaller pair. Experiments, and a theorem of the French mathematician Gabriel Lamé (1795–1870), show that the number of divisions is at most about five times the number of digits of the smaller number. So doubling the number of digits only doubles the work, instead of squaring or exponentiating it as listing divisors would. We will test this claim with code in Section 1.3.7.

Which inputs make the algorithm slowest? Look at what happens with consecutive **Fibonacci numbers** $1, 1, 2, 3, 5, 8, 13, 21, 34, \dots$ (each term is the sum of the previous two). For $a = 34$ and $b = 21$:

$$34 = 1\cdot 21 + 13,\quad 21 = 1\cdot 13 + 8,\quad 13 = 1\cdot 8 + 5,\quad 8 = 1\cdot 5 + 3,\quad 5 = 1\cdot 3 + 2,\quad 3 = 1\cdot 2 + 1,\quad 2 = 2\cdot 1 + 0.$$

Every quotient is 1, which makes the remainders shrink as slowly as possible: each step peels off just one Fibonacci number. This is the worst case for the algorithm.

## 1.3.6 Counterexamples and flawed proofs

**Example 1.3.4.** *Claim: $\gcd(a, b) = \gcd(a + b,\, a - b)$.* This looks plausible: it is similar in shape to the lemma. Test it on $a = 12$, $b = 8$: $\gcd(12, 8) = 4$ and $\gcd(20, 4) = 4$, so it works. But one success proves nothing. Try $a = 3$, $b = 1$: $\gcd(3, 1) = 1$, while $\gcd(4, 2) = 2$. The claim is false. (What *is* true is that a common divisor of $a$ and $b$ divides both $a + b$ and $a - b$, so $\gcd(a,b)$ always *divides* $\gcd(a+b, a-b)$.)

**Example 1.3.5.** *Claim: if $a = qb + r$, then $\gcd(a, b) = \gcd(q, r)$.* This is false. For $a = 20$, $b = 6$: $20 = 3\cdot 6 + 2$, so $q = 3$, $r = 2$. But $\gcd(20, 6) = 2$ while $\gcd(q, r) = \gcd(3, 2) = 1$. The lemma replaces $(a, b)$ by $(b, r)$, not $(q, r)$.

Now check this argument:

> *Claim: $\gcd(a,b)$ is always the last remainder in the algorithm.* Proof: the remainders get smaller and smaller until the last one is the smallest, and the gcd is the smallest common divisor.

```{admonition} Where is the error?
:class: dropdown
Two errors. First, the gcd is the *greatest* common divisor, not the smallest (the smallest positive common divisor is always 1). Second, "the last remainder" would be 0; the claim should say the last **nonzero** remainder. The real reason the last nonzero remainder is the gcd is Lemma 1.3.1, applied at every step.
```

## 1.3.7 Now do it in Python

The following function follows the algorithm line by line and counts the divisions.

```python
import math

def euclid(a, b, verbose=False):
    """Return (gcd, number of divisions)."""
    a, b = abs(a), abs(b)
    steps = 0
    while b != 0:
        q, r = divmod(a, b)            # a = q*b + r, 0 <= r < b   (a, b >= 0)
        if verbose:
            print(f"{a} = {q}*{b} + {r}")
        a, b = b, r
        steps += 1
    return a, steps

for a, b in [(1071, 462), (2024, 1001), (12378, 3054)]:
    g, s = euclid(a, b, verbose=True)
    print(f"gcd({a},{b}) = {g} after {s} divisions; math.gcd agrees: {g == math.gcd(a, b)}\n")
```

The printed work reproduces Examples 1.3.1 to 1.3.3 exactly: three divisions for $(1071, 462)$, three for $(2024, 1001)$, and six for $(12378, 3054)$, and `math.gcd` agrees each time.

**Speed.** For $a = 123456789$ and $b = 987654321$ we compare Euclid with the divisor-listing method from Lecture 1.1:

```python
import time
def gcd_by_listing(a, b):
    return max(d for d in range(1, min(a, b) + 1) if a % d == 0 and b % d == 0)

a, b = 123456789, 987654321
t0 = time.perf_counter(); g1 = gcd_by_listing(a, b); t1 = time.perf_counter()
g2, s = euclid(a, b); t2 = time.perf_counter()
print("same answer:", g1 == g2, "| Euclid divisions:", s,
      "| listing is roughly", round((t1 - t0) / max(t2 - t1, 1e-9)), "times slower here")
```

Both methods give the same gcd (it is 9), and Euclid needs 3 divisions. The listing method is slower by a factor of hundreds of thousands on a typical computer; your exact number will differ because timing depends on the machine.

**Counting divisions for random pairs.** We draw 300 random pairs of $d$-digit numbers for each $d$ from 1 to 18, record the average and maximum number of divisions, and compare with the bound $5d$.

```python
import numpy as np, pandas as pd
rng = np.random.default_rng(13)
rows = []
for digits in range(1, 19):
    lo, hi = 10 ** (digits - 1), 10 ** digits
    steps = [euclid(int(rng.integers(lo, hi)), int(rng.integers(lo, hi)))[1] for _ in range(300)]
    rows.append((digits, np.mean(steps), max(steps), 5 * digits))
steps_df = pd.DataFrame(rows, columns=["digits", "mean_steps", "max_steps", "bound_5d"])
print(steps_df.round(2).to_string(index=False))
print("bound never exceeded:", bool((steps_df["max_steps"] <= steps_df["bound_5d"]).all()))
```

A sample of the output (the rows for 1, 4, 9, 14 and 18 digits):

<!-- output: steps_sample -->
```text
 digits  mean_steps  max_steps  bound_5d
      1        2.29          5         5
      4        8.31         15        20
      9       17.88         27        45
     14       27.15         39        70
     18       35.45         49        90
bound never exceeded: True
```

(The full table has all 18 rows.) The average number of divisions grows by about two for every extra digit, a straight line, and the bound $5d$ is never exceeded. In 5,400 random trials this is evidence for Lamé's theorem; it is not a proof.

**Fibonacci inputs.** Try the worst case:

```python
fib = [1, 1]
while len(fib) < 40: fib.append(fib[-1] + fib[-2])
print([(fib[n + 1], fib[n], euclid(fib[n + 1], fib[n])[1]) for n in range(2, 9)])
```

<!-- output: fibonacci -->
```text
[(3, 2, 2), (5, 3, 3), (8, 5, 4), (13, 8, 5), (21, 13, 6), (34, 21, 7), (55, 34, 8)]
```

Each time we move up one Fibonacci number, the algorithm needs exactly one more division, and the pair $(34, 21)$ needs 7, matching the hand computation in Section 1.3.5.

## 1.3.8 Data science connection

The data for this section is **real**: one month of readings from a U.S. Geological Survey stream gauge, Brandywine Creek at Wilmington, Delaware (site 01481500). The gauge reports the creek's discharge (flow, in cubic feet per second) every 15 minutes. The file `usgs_brandywine_discharge_2025-10.xlsx` (sheet `readings`) covers 1 to 31 October 2025, with columns `datetime_local`, `unix_seconds` and `discharge_cfs`; the sheet `source` gives the query, the licence and the access date.

```python
b = pd.read_excel("../data/usgs_brandywine_discharge_2025-10.xlsx", sheet_name="readings")
print(len(b), "readings from", b["datetime_local"].iloc[0], "to", b["datetime_local"].iloc[-1], b["tz"].iloc[0])
print(b[["datetime_local", "unix_seconds", "discharge_cfs"]].head(3).to_string(index=False))
```

<!-- output: gauge_load -->
```text
2976 readings from 2025-10-01 00:00 to 2025-10-31 23:45 EDT
  datetime_local  unix_seconds  discharge_cfs
2025-10-01 00:00    1759291200            132
2025-10-01 00:15    1759292100            132
2025-10-01 00:30    1759293000            132
```

**A log with missing readings.** Many data loggers save space by storing a reading only when the value *changes* ("change-only" or "report-by-exception" logging). We apply that rule to the real readings and then pretend we do not know the gauge's interval. Can we recover it?

Every kept timestamp is the starting time plus a multiple of the true interval $T$, so every *gap* between kept timestamps is a multiple of $T$, and therefore $T$ divides the gcd of all the gaps. If enough different gaps are present, the gcd *equals* $T$. NumPy's `np.gcd.reduce` applies `np.gcd` across a whole array:

```python
q = b["discharge_cfs"].to_numpy()
changed = np.r_[True, q[1:] != q[:-1]]        # keep a reading only when the value changed
kept = b[changed]
gaps = np.diff(kept["unix_seconds"])
print("readings kept:", len(kept), "of", len(b))
print("first gaps (s):", gaps[:8].tolist(), "| gcd of all gaps:", int(np.gcd.reduce(gaps)))
```

<!-- output: change_only -->
```text
readings kept: 534 of 2976
first gaps (s): [21600, 27000, 900, 3600, 900, 8100, 23400, 17100] | gcd of all gaps: 900
```

The gaps look irregular (6 hours, 7.5 hours, 15 minutes, 1 hour), but they are all multiples of 900, and the gcd of all 533 gaps is exactly 900 seconds, which is 15 minutes. We have recovered the sampling interval from a log that is missing more than four fifths of the readings. A missing reading only turns a gap of 900 into a gap of 1800 or 2700, still a multiple of 900.

**One noisy clock ruins it.** Real loggers sometimes record a time that is off by a second. To see what that does, we *simulate* such errors: shift about 5% of the kept timestamps by one second (the data stay real; only this clock error is made up, with a fixed seed so you get the same result).

```python
rng = np.random.default_rng(1103)             # SIMULATED clock error on top of the real times
t_j = kept["unix_seconds"].to_numpy().copy()
off = rng.random(len(t_j)) < 0.05
t_j[off] += rng.choice([-1, 1], off.sum())
gaps_j = np.diff(t_j)
print("clocks shifted by 1 s:", int(off.sum()), "| gcd of all gaps:", int(np.gcd.reduce(gaps_j)))
print("gaps still multiples of 900:", int((gaps_j % 900 == 0).sum()), "of", len(gaps_j))
```

<!-- output: jitter -->
```text
clocks shifted by 1 s: 28 | gcd of all gaps: 1
gaps still multiples of 900: 478 of 533
```

A single gap that is off by one second makes the gcd collapse to 1. Most gaps are still exact multiples of 900, so the signal is there, but the gcd is fragile. A common repair is to round each gap to a coarse grid before taking the gcd:

```python
print("gcd of gaps after rounding to nearest 60 s:",
      int(np.gcd.reduce((np.round(gaps_j / 60) * 60).astype(int))))
```

<!-- output: rounded -->
```text
gcd of gaps after rounding to nearest 60 s: 900
```

This works because each timestamp is off by at most one second, so a gap is off by at most two seconds, and a gap of $900k \pm 2$ rounds to the nearest multiple of 60 back to $900k$. It would fail if the clock error could reach 30 seconds.

![Euclid's Algorithm step counts and sensor gaps](figures/fig_1_3_euclid_sensor.png)

*Figure 1.3. Left: the number of divisions in Euclid's Algorithm grows linearly with the number of digits, well below the bound of 5 times the number of digits. Right: gaps between the kept readings of the Brandywine Creek change-only log, measured in units of 15 minutes.*

**Looking ahead.** Running Euclid's Algorithm *backwards* writes the gcd as a combination $ax + by$. This is Lecture 1.4, and it lets us solve equations like "which row counts can I build from batches of 18 and 30?"

## 1.3.9 Exercises

### Quick Check

1. Use Euclid's Algorithm to find $\gcd(84, 36)$.
2. True or false: $\gcd(100, 35) = \gcd(35, 30)$.
3. How many divisions does Euclid's Algorithm need for $\gcd(21, 21)$?
4. What is the gcd of two consecutive integers $n$ and $n+1$?

### Basic Practice

5. Find $\gcd(1260, 198)$ using Euclid's Algorithm, writing out every equation.
6. Find $\gcd(987, 610)$ and count the divisions. What do you notice about the numbers?
7. Find $\gcd(-252, 105)$.
8. Use Euclid's Algorithm to reduce the fraction $\dfrac{2024}{1001}$ to lowest terms.

### Intermediate Practice

9. Prove that if $a = qb + r$, then $\gcd(a, b) = \gcd(b, r)$ even when $a$ is negative.
10. Prove that for every positive integer $n$, $\gcd(n, n+1) = 1$ using Lemma 1.3.1 (not by listing).
11. Show that $\gcd(a, b) = \gcd(a, b - ka)$ for every integer $k$.
12. Prove that $\gcd(n + 1, n^2 + 1)$ divides 2 for every positive integer $n$. (Hint: $n^2 + 1 = (n-1)(n+1) + 2$.)

### Conceptual Understanding

13. **Valid or invalid?** A student says: "Euclid's Algorithm on $(a, b)$ with $a$ much larger than $b$ takes about $a/b$ steps, because we subtract $b$ from $a$ that many times." What is wrong with this claim?
14. **Counterexample or proof?** Decide whether this is true for all positive integers $a > b$: $\gcd(a, b) = \gcd(a - b, b)$. Prove it or find a counterexample, then explain how it relates to the algorithm in this lecture.
15. **Is it true?** Conjecture the largest possible number of divisions needed when the smaller number is a 2-digit number. Test it on at least five pairs, and explain why testing cannot prove your conjecture.

### Python Practice

16. Modify `euclid` so it also returns the list of quotients. For $(12378, 3054)$, what is the list? Compare with Example 1.3.3.
17. Using the change-only log of the Brandywine Creek readings (`usgs_brandywine_discharge_2025-10.xlsx`), compute the gcd of the gaps after dropping the 5% largest gaps. Does it still equal 900? Explain.
18. For every pair $(a, b)$ with $1 \le b \le a \le 200$, find the pair needing the most divisions. What kind of numbers are they?

### Visualization Practice

19. Make a scatter plot of the number of divisions for 2,000 random pairs of numbers up to $10^6$ against $\log_{10}$ of the smaller number. Add the line $5 d$ where $d$ is the number of digits. Describe the pattern in one sentence.

### Challenge

20. Show that if $a > b > 0$ and $a = qb + r$ with $r > 0$, then $r < a/2$. Use this to show that every two steps of Euclid's Algorithm at least halve the remainder, so the number of divisions is at most about $2\log_2 a$.
21. A sensor has true sampling interval $T$ seconds, and some readings are missing. If the gaps between its kept readings are $g_1, \dots, g_k$ (all multiples of $T$) and $\gcd(g_1, \dots, g_k) = G$, explain why $T$ divides $G$, and give an example where $G > T$ because the data are too sparse.

### Hints and Solutions

```{admonition} Solutions to Quick Check
:class: dropdown
1. $84 = 2\cdot 36 + 12$, $36 = 3 \cdot 12 + 0$: $\gcd = 12$.
2. True: $100 = 2\cdot 35 + 30$, so by Lemma 1.3.1 $\gcd(100, 35) = \gcd(35, 30)$ (both equal 5).
3. One division: $21 = 1\cdot 21 + 0$.
4. 1, because $n + 1 = 1\cdot n + 1$ and then $n = n \cdot 1 + 0$.
```

```{admonition} Solutions to Basic Practice
:class: dropdown
**5.** $1260 = 6\cdot 198 + 72$; $198 = 2\cdot 72 + 54$; $72 = 1\cdot 54 + 18$; $54 = 3\cdot 18 + 0$. So $\gcd = 18$. Check: $1260 = 2^2\cdot 3^2\cdot 5\cdot 7$ and $198 = 2\cdot 3^2\cdot 11$, so $\gcd = 2\cdot 3^2 = 18$.

**6.** $\gcd(987, 610) = 1$ in 14 divisions. Both numbers are consecutive Fibonacci numbers ($610$ and $987$), so every quotient (except the last) is 1: this is the worst case.

**7.** $\gcd(-252, 105) = \gcd(252, 105)$: $252 = 2\cdot 105 + 42$, $105 = 2\cdot 42 + 21$, $42 = 2\cdot 21 + 0$. So $\gcd = 21$.

**8.** $\gcd(2024, 1001) = 11$ (Example 1.3.2). Divide both by 11: $\dfrac{2024}{1001} = \dfrac{184}{91}$.
```

```{admonition} Solutions to Intermediate Practice
:class: dropdown
**9.** The proof of Lemma 1.3.1 uses only that $r = a - qb$ and $a = qb + r$ with integers, so it works for any sign of $a$.

**10.** $n + 1 = 1\cdot n + 1$, so by the Lemma $\gcd(n+1, n) = \gcd(n, 1) = 1$.

**11.** Write $a' = b - ka$. A common divisor of $a$ and $b$ divides $b - ka$ by Theorem 1.1.3; a common divisor of $a$ and $b - ka$ divides $(b - ka) + ka = b$. The two pairs have the same common divisors.

**12.** Let $d = \gcd(n+1, n^2+1)$. Since $d \mid n + 1$, $d \mid (n-1)(n+1)$. Also $d \mid n^2 + 1$. So $d$ divides $(n^2 + 1) - (n-1)(n+1) = 2$.
```

```{admonition} Solutions to Conceptual Understanding
:class: dropdown
**13.** The algorithm does not subtract $b$ repeatedly; one division by $b$ replaces all of those subtractions at once (that is what the quotient $q$ records), so the work depends on the number of digits, not the size of $a/b$.

**14.** True. The pairs $(a, b)$ and $(a - b, b)$ have the same common divisors (Exercise 11). Repeating this subtraction $q$ times is exactly one division with remainder, so Euclid's Algorithm is a fast shortcut for repeated subtraction.

**15.** A reasonable conjecture is 10 divisions. The pair $(144, 89)$ needs exactly 10, and a search over all pairs with a 2-digit smaller number and $a < 1000$ finds nothing larger. Testing five pairs cannot establish this for all pairs; Lamé's theorem gives the bound $5 \cdot 2 = 10$, and $(144, 89)$ shows it cannot be improved.
```

```{admonition} Hints for Python, Visualization, and Challenge problems
:class: dropdown
**16.** Append `q` to a list inside the loop; for $(12378, 3054)$ it is $[4, 18, 1, 5, 1, 3]$.

**17.** Use `np.sort(gaps)[:int(0.95*len(gaps))]`. Our run gives:

<!-- output: ex17 -->
```text
506 gaps kept | gcd: 900
```

The gcd is still 900, because plenty of gaps of 900, 1800, 2700, ... seconds remain and their gcd is 900. It would change only if every remaining gap were a multiple of a larger number.

**18.** Loop over all pairs, use `euclid`, and `max`. The most divisions is 10, reached by pairs such as $(144, 89)$ and $(199, 144)$: consecutive Fibonacci numbers, or numbers built from them.

**19.** Use `np.random.default_rng(seed).integers(1, 10**6, size=(2000, 2))`; the points rise roughly linearly with the number of digits and stay below the line.

**20.** If $b \le a/2$ then $r < b \le a/2$. If $b > a/2$ then $a = 1\cdot b + r$ with $r = a - b < a/2$. So $r < a/2$ in both cases. Applying this to consecutive steps $r_k = q\,r_{k+1} + r_{k+2}$ gives $r_{k+2} < r_k/2$. After $2m$ steps the remainder is below $a/2^m$, and a nonzero remainder is at least 1, so $m < \log_2 a$. The number of divisions is therefore at most $2\log_2 a$ plus a small constant.

**21.** Every gap is a multiple of $T$, so $T$ divides every $g_i$ and hence divides their gcd $G$. If the only gaps seen are 1800, 3600 and 5400 seconds (every other reading was lost), then $G = 1800$ while $T = 900$.
```

## 1.3.10 Summary

**Euclid's Algorithm** computes $\gcd(a, b)$ by repeating the Division Algorithm. The key is Lemma 1.3.1: if $a = qb + r$, then $\gcd(a, b) = \gcd(b, r)$, because the two pairs have exactly the same common divisors. The remainders decrease, so the process stops, and the last nonzero remainder is the gcd. The number of divisions grows in proportion to the number of digits of the inputs, with consecutive Fibonacci numbers as the slowest case. In Python, we implemented the algorithm, compared it with `math.gcd`, and saw that the step count stays well below the bound $5d$ in 5,400 random trials. On a column of timestamps, `np.gcd.reduce` on the gaps recovers the 15-minute interval of a real stream gauge from a change-only log, but a single noisy clock can destroy the answer unless the gaps are cleaned first.

```{admonition} Say it out loud
:class: note
In 60 seconds, explain to a classmate *why Euclid's Algorithm gives the right answer*, using $\gcd(1071, 462)$ as your example. Your explanation should include the sentence "the pairs have exactly the same common divisors" and say why that matters.
```

*Parallel reading:* Burton, *Elementary Number Theory*, Section 2.4 (The Euclidean Algorithm); Rosen, *Elementary Number Theory and Its Applications*, Section 2.2 (The Euclidean algorithm).
