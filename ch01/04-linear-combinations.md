# 1.4 Linear Combinations

A data pipeline can write rows in batches of 18 or in batches of 30. Can it deliver exactly 96 rows? Exactly 100? Can it ever deliver 42? These are questions about which numbers can be written as $18x + 30y$ with whole numbers $x$ and $y$. The answer turns out to be governed entirely by $\gcd(18, 30)$. In this lecture we prove that the gcd of two numbers is itself a combination of them, show how to find that combination by running Euclid's Algorithm backwards, and use it to settle exactly when equations like $ax + by = c$ have integer solutions. Along the way we pay two debts from Lecture 1.1: we prove $\gcd(a,b)\cdot\operatorname{lcm}(a,b) = |ab|$, and we repair the false claim "if $a \mid c$ and $b \mid c$ then $ab \mid c$."

**Contents**

- 1.4.1 Why combinations?
- 1.4.2 The gcd is a combination
- 1.4.3 Do it by hand: running Euclid backwards
- 1.4.4 Consequences
- 1.4.5 The equation $ax + by = c$
- 1.4.6 Counterexamples and flawed proofs
- 1.4.7 Now do it in Python
- 1.4.8 Data science connection
- 1.4.9 Exercises
- 1.4.10 Summary

```{admonition} Objectives for this lecture
**You will understand:**

- that the set of numbers $ax + by$ is not random: its smallest positive element is exactly $\gcd(a,b)$, and every other element is a multiple of it;
- that "the gcd is a combination" is an *existence* theorem, and that the extended Euclidean Algorithm is what actually *finds* the combination;
- that $a$ and $b$ are relatively prime exactly when some combination of them equals 1, and that this single fact powers Euclid's Lemma and the repaired claim about $ab \mid c$;
- that $ax + by = c$ has integer solutions exactly when $\gcd(a,b) \mid c$, and that when it does, there are infinitely many, spaced evenly along a line;
- that having an integer solution is not the same as having one with nonnegative values, and that this gap matters for real constraints such as batch sizes.

**You will be able to:**

- state and prove that $\gcd(a,b)$ is the smallest positive value of $ax + by$;
- compute $x$ and $y$ with $ax + by = \gcd(a,b)$ by hand, using back-substitution on the Euclidean Algorithm;
- prove Euclid's Lemma, and prove that $a \mid c$, $b \mid c$, $\gcd(a,b) = 1$ imply $ab \mid c$;
- prove $\gcd(a,b)\cdot\operatorname{lcm}(a,b) = |ab|$;
- decide whether $ax + by = c$ is solvable, write all of its integer solutions, and find the nonnegative ones;
- use Python to compute extended gcds and to test which targets can be reached with two batch sizes.
```

## 1.4.1 Why combinations?

An expression $ax + by$ with integers $x, y$ is called a **linear combination** of $a$ and $b$. We have already met them: Theorem 1.1.3 said a common divisor of $b$ and $c$ divides every combination $bx + cy$, and in Lecture 1.3 the remainder $r = a - qb$ was a combination of $a$ and $b$. Now we ask the reverse question: *which numbers are combinations?*

Try $a = 6$ and $b = 15$. Taking $x = 1, y = 0$ gives 6. Taking $x = -2, y = 1$ gives $-12 + 15 = 3$. Taking $x = 3, y = -1$ gives $18 - 15 = 3$. Every value you try is a multiple of 3, and 3 itself appears. That is not an accident, and $\gcd(6, 15) = 3$.

## 1.4.2 The gcd is a combination

```{admonition} Theorem 1.4.1 (Bézout's Identity)
Let $a$ and $b$ be integers, not both zero, and let $d = \gcd(a, b)$. Then there exist integers $x$ and $y$ with

$$ax + by = d.$$

Moreover, $d$ is the **smallest positive integer** that can be written in the form $ax + by$.
```

*Two-column proof.* Let $d = \gcd(a, b)$. Prove there are integers $x, y$ with $ax + by = d$.

| Step | Statement | Reason |
|---|---|---|
| 1 | Let $S = \{au + bv > 0 : u, v \in \mathbb{Z}\}$ | Definition |
| 2 | $S \ne \emptyset$ | $a, b$ not both zero, so $\lvert a \rvert$ or $\lvert b \rvert$ is in $S$ |
| 3 | $S$ has a smallest element $e = ax + by$ | Well-Ordering Principle |
| 4 | $a = qe + r$ with $0 \le r < e$ | Division Algorithm |
| 5 | $r = a(1 - qx) + b(-qy)$ | Substitute Step 3 into Step 4 |
| 6 | If $r > 0$ then $r \in S$ and $r < e$, a contradiction | Step 5 and minimality of $e$ |
| 7 | $r = 0$, so $e \mid a$; likewise $e \mid b$ | Steps 4 and 6; same argument for $b$ |
| 8 | $e \le d$ | $e$ is a common divisor and $d$ is the greatest |
| 9 | $d \mid a$ and $d \mid b$, so $d \mid (ax + by) = e$ | Theorem 1.1.3 |
| 10 | $d \le e$ | Step 9, Theorem 1.1.4 |
| 11 | $e = d$, so $ax + by = d$ | Steps 8 and 10 $\blacksquare$ |

Notice what the proof says about *all* combinations: since $d$ divides $a$ and $b$, every combination $au + bv$ is a multiple of $d$. And conversely, every multiple $kd$ is a combination, namely $a(kx) + b(ky)$. So:

$$\{\,au + bv : u, v \in \mathbb{Z}\,\} = \{\text{all multiples of } \gcd(a,b)\}.$$

## 1.4.3 Do it by hand: running Euclid backwards

The proof shows that $x$ and $y$ exist but does not say how to find them. For that, we run the Euclidean Algorithm from Lecture 1.3 and then substitute backwards, writing each remainder as a combination of the two numbers before it.

**Example 1.4.1.** Write $\gcd(240, 46)$ as $240x + 46y$.

*Forward pass* (Euclid's Algorithm):

$$
\begin{aligned}
240 &= 5\cdot 46 + 10\\
46 &= 4\cdot 10 + 6\\
10 &= 1\cdot 6 + 4\\
6 &= 1\cdot 4 + 2\\
4 &= 2\cdot 2 + 0
\end{aligned}
$$

So $\gcd(240, 46) = 2$.

*Backward pass.* Solve each equation for its remainder and substitute, always keeping the two *original* numbers 240 and 46 as the unknown "building blocks":

$$
\begin{aligned}
2 &= 6 - 1\cdot 4\\
&= 6 - (10 - 1\cdot 6) = 2\cdot 6 - 10\\
&= 2(46 - 4\cdot 10) - 10 = 2\cdot 46 - 9\cdot 10\\
&= 2\cdot 46 - 9(240 - 5\cdot 46) = 47\cdot 46 - 9\cdot 240.
\end{aligned}
$$

So $2 = 240\cdot(-9) + 46\cdot 47$. *Check:* $-2160 + 2162 = 2$. ✓

**Example 1.4.2.** Write $\gcd(35, 18)$ as $35x + 18y$. Euclid: $35 = 1\cdot 18 + 17$, $18 = 1\cdot 17 + 1$, so the gcd is 1. Back: $1 = 18 - 17 = 18 - (35 - 18) = 2\cdot 18 - 35$. So $1 = 35\cdot(-1) + 18\cdot 2$.

**The combination is not unique.** If $ax + by = d$, then also $a(x + b) + b(y - a) = d$, because the added terms $ab$ and $-ab$ cancel. Example 1.4.2 also has $35\cdot 17 + 18\cdot(-33) = 1$.

```{admonition} Common Mistakes
:class: warning
**"$ax + by = 21$ means $\gcd(a,b) = 21$."** No. For $a = 6$ and $b = 15$ we have $6\cdot 1 + 15\cdot 1 = 21$, but $\gcd(6, 15) = 3$. Writing a number as a combination only shows that the gcd *divides* it. The gcd is the **smallest positive** such number.

**Substituting too early.** In the backward pass, keep the original numbers (here 240 and 46) as symbols. If you replace them by their values partway through, you lose track of the coefficients.

**Sign errors.** Always check at the end by multiplying out: $240(-9) + 46(47)$ must equal 2.
```

**Quick Check 1.** Write $\gcd(14, 10)$ as $14x + 10y$.

**Quick Check 2.** Is 12 a combination of 6 and 15? Is 10?

```{admonition} Answers to Quick Checks
:class: dropdown
**1.** $14 = 1\cdot 10 + 4$, $10 = 2\cdot 4 + 2$, $4 = 2\cdot 2$, so the gcd is 2, and $2 = 10 - 2\cdot 4 = 10 - 2(14 - 10) = 3\cdot 10 - 2\cdot 14$. So $2 = 14\cdot(-2) + 10\cdot 3$.

**2.** The combinations of 6 and 15 are exactly the multiples of $\gcd(6,15) = 3$. Since $3 \mid 12$, yes: $12 = 6\cdot 2 + 15 \cdot 0$. Since $3 \nmid 10$, no.
```

## 1.4.4 Consequences

```{admonition} Theorem 1.4.2 (Relatively prime pairs)
Integers $a$ and $b$ are relatively prime if and only if there exist integers $x, y$ with $ax + by = 1$.
```

*Proof.* If $\gcd(a,b) = 1$, Theorem 1.4.1 gives $x, y$ with $ax + by = 1$. Conversely, suppose $ax + by = 1$ and let $d$ be a positive common divisor of $a$ and $b$. Then $d \mid ax + by = 1$, so $d = 1$. Thus the only positive common divisor is 1, and $\gcd(a, b) = 1$. $\blacksquare$

The next result is the missing piece for the false claims of Lecture 1.1.

```{admonition} Theorem 1.4.3 (Euclid's Lemma)
If $a \mid bc$ and $\gcd(a, b) = 1$, then $a \mid c$.
```

*Two-column proof.* Assume $a \mid bc$ and $\gcd(a, b) = 1$. Prove $a \mid c$.

| Step | Statement | Reason |
|---|---|---|
| 1 | $ax + by = 1$ for some integers $x, y$ | $\gcd(a,b) = 1$ and Bézout (Theorem 1.4.1) |
| 2 | $c = acx + bcy$ | Multiply Step 1 by $c$ |
| 3 | $a \mid acx$ | $a$ is a factor |
| 4 | $a \mid bc$, so $a \mid bcy$ | Given |
| 5 | $a \mid (acx + bcy)$ | Steps 3, 4, Theorem 1.1.3 |
| 6 | $a \mid c$ | Steps 2 and 5 $\blacksquare$ |

Recall the false claim "if $a \mid bc$ then $a \mid b$ or $a \mid c$" with $a = 6$, $b = 4$, $c = 3$. Euclid's Lemma shows what was missing: $\gcd(6, 4) = 2 \ne 1$, so the lemma does not apply. If we assume $\gcd(a, b) = 1$, then $a \mid bc$ forces $a \mid c$.

```{admonition} Theorem 1.4.4 (Repairing the claim from Lecture 1.1)
If $a \mid c$, $b \mid c$, and $\gcd(a, b) = 1$, then $ab \mid c$.
```

*Proof.* Write $c = ak$. Since $b \mid c = ak$ and $\gcd(b, a) = 1$, Euclid's Lemma gives $b \mid k$, say $k = bm$. Then $c = abm$, so $ab \mid c$. $\blacksquare$

The counterexample $a = 4$, $b = 6$, $c = 12$ from Lecture 1.1 fails the hypothesis, since $\gcd(4, 6) = 2$.

**Paying our other debt: the gcd–lcm identity.**

```{admonition} Theorem 1.4.5
For positive integers $a$ and $b$, $\gcd(a,b)\cdot \operatorname{lcm}(a,b) = ab$.
```

*Two-column proof.* Prove $\gcd(a,b)\cdot\operatorname{lcm}(a,b) = ab$ for positive $a, b$.

| Step | Statement | Reason |
|---|---|---|
| 1 | $d = \gcd(a, b)$, $a = dr$, $b = ds$ | Definition of gcd |
| 2 | $d = ax + by = d(rx + sy)$, so $rx + sy = 1$ | Bézout (Theorem 1.4.1) |
| 3 | $\gcd(r, s) = 1$ | Step 2, Theorem 1.4.2 |
| 4 | $m = ab/d = drs = as = br$ is a positive common multiple | Step 1 |
| 5 | Let $c = au = bv$ be any positive common multiple | Setup |
| 6 | $dru = dsv$, so $ru = sv$ | Step 1, cancel $d$ |
| 7 | $r \mid sv$, so $r \mid v$; write $v = rk$ | Steps 3, 6, Euclid's Lemma (Theorem 1.4.3) |
| 8 | $c = bv = ds\cdot rk = mk$ | Steps 1 and 7 |
| 9 | $m \mid c$, so $m \le c$ | Step 8, Theorem 1.1.4 |
| 10 | $\operatorname{lcm}(a, b) = m = ab/d$ | Steps 4 and 9 $\blacksquare$ |

## 1.4.5 The equation $ax + by = c$

An equation to be solved in integers is called a **Diophantine equation**, after the ancient mathematician Diophantus. The simplest kind is $ax + by = c$.

```{admonition} Theorem 1.4.6 (Linear Diophantine equations)
Let $a, b, c$ be integers with $a, b$ not both zero, and let $d = \gcd(a, b)$.

1. The equation $ax + by = c$ has an integer solution if and only if $d \mid c$.
2. If $(x_0, y_0)$ is one solution, then **all** integer solutions are

$$x = x_0 + \frac{b}{d}\,t, \qquad y = y_0 - \frac{a}{d}\,t, \qquad t \in \mathbb{Z}.$$

```

*Proof of (1).* If $ax + by = c$ has a solution, then $d$ divides $a$ and $b$, so $d \mid ax + by = c$. Conversely, if $c = dk$, take $x_1, y_1$ with $ax_1 + by_1 = d$ (Theorem 1.4.1). Then $a(kx_1) + b(ky_1) = dk = c$.

*Proof of (2).* Each pair in the formula is a solution: $a(x_0 + \tfrac bd t) + b(y_0 - \tfrac ad t) = ax_0 + by_0 + \tfrac{ab}{d}t - \tfrac{ab}{d}t = c$. Conversely, let $(x, y)$ be any solution. Subtracting $ax_0 + by_0 = c$ gives $a(x - x_0) = -b(y - y_0)$. Divide by $d$:

$$\tfrac{a}{d}(x - x_0) = -\tfrac{b}{d}(y - y_0).$$

Here $\gcd(\tfrac ad, \tfrac bd) = 1$ (shown in the proof of Theorem 1.4.5). So $\tfrac{b}{d}$ divides $\tfrac{a}{d}(x - x_0)$ and is relatively prime to $\tfrac ad$; by Euclid's Lemma, $\tfrac bd \mid (x - x_0)$. Write $x - x_0 = \tfrac bd t$. Substituting back gives $y - y_0 = -\tfrac ad t$. $\blacksquare$

**Example 1.4.3.** Solve $18x + 30y = 96$.

*Step 1.* $\gcd(18, 30) = 6$, and $6 \mid 96$ (since $96 = 6\cdot 16$), so solutions exist.

*Step 2.* Find a combination for 6: $30 = 1\cdot 18 + 12$, $18 = 1\cdot 12 + 6$, so $6 = 18 - 12 = 18 - (30 - 18) = 2\cdot 18 - 1\cdot 30$.

*Step 3.* Multiply by $96/6 = 16$: $96 = 18\cdot 32 + 30\cdot(-16)$. So $(x_0, y_0) = (32, -16)$. *Check:* $576 - 480 = 96$ ✓.

*Step 4.* All solutions: $x = 32 + 5t$, $y = -16 - 3t$ (since $b/d = 5$ and $a/d = 3$).

**Nonnegative solutions.** If $x$ and $y$ count batches, they cannot be negative. We need $32 + 5t \ge 0$, that is $t \ge -6.4$, and $-16 - 3t \ge 0$, that is $t \le -5.33$. The only integer in this range is $t = -6$, giving $(x, y) = (2, 2)$. *Check:* $36 + 60 = 96$ ✓. So 96 rows can be written with exactly two batches of 18 and two of 30.

**Example 1.4.4.** Solve $18x + 30y = 100$. Since $\gcd(18, 30) = 6$ and $6 \nmid 100$, there is **no** integer solution. (A quick sanity check: the left side is always a multiple of 6, and 100 is not.)

**Example 1.4.5.** Solve $7x + 11y = 100$ in nonnegative integers. Here $\gcd = 1$. To find a solution, try $y = 0, 1, 2, \dots$ until $100 - 11y$ is a multiple of 7. For $y = 4$ we get $100 - 44 = 56 = 7\cdot 8$, so $(x_0, y_0) = (8, 4)$. All solutions: $x = 8 + 11t$, $y = 4 - 7t$. For $x \ge 0$ we need $t \ge 0$, and for $y \ge 0$ we need $t \le 0$, so $t = 0$ and the only nonnegative solution is $(8, 4)$.

**Quick Check 3.** For which of $c = 14, 20, 21, 35$ does $6x + 15y = c$ have integer solutions?

```{admonition} Answer to Quick Check 3
:class: dropdown
$\gcd(6, 15) = 3$ divides 21 only (and not 14, 20, or 35). So only $c = 21$.
```

## 1.4.6 Counterexamples and flawed proofs

**Example 1.4.6.** *Claim: if $\gcd(a, b) = 1$ and $\gcd(a, c) = 1$, then $\gcd(a, b + c) = 1$.* False. Take $a = 2$, $b = 1$, $c = 1$. Then $\gcd(2, 1) = 1$, $\gcd(2, 1) = 1$, but $\gcd(2, 1 + 1) = \gcd(2, 2) = 2$. (What *is* true: if $\gcd(a,b) = 1$ and $\gcd(a,c) = 1$ then $\gcd(a, bc) = 1$; see Exercise 10.)

**Example 1.4.7.** *Claim: if $a \mid bc$ then $a \mid b$ or $a \mid c$.* We disproved this in Lecture 1.1 with $a = 6$, $b = 4$, $c = 3$. Theorem 1.4.3 shows exactly which extra hypothesis rescues part of it.

Here is an argument to examine.

> *Claim:* If $a \mid bc$ and $\gcd(a,b) = 1$ then $a \mid c$. *"Proof":* Since $a$ and $b$ share no common factor, all of $a$ must go into $c$.

```{admonition} Where is the error?
:class: dropdown
The idea is right, but the argument is not a proof. "All of $a$ must go into $c$" is exactly what needs to be shown. The words "share no common factor" are used loosely, and the argument never uses the equation $ax + by = 1$, which is what makes the claim true. The real proof multiplies that equation by $c$ (Theorem 1.4.3).
```

## 1.4.7 Now do it in Python

**Extended Euclidean Algorithm.** We run the Euclidean Algorithm and keep track of the coefficients at every step, so that no backward pass is needed.

```python
import math

def ext_gcd(a, b):
    """Return (g, x, y) with g = gcd(a, b) = a*x + b*y   (a, b >= 0, not both 0)."""
    x0, y0, x1, y1 = 1, 0, 0, 1
    while b != 0:
        q, r = divmod(a, b)
        a, b = b, r
        x0, x1 = x1, x0 - q * x1
        y0, y1 = y1, y0 - q * y1
    return a, x0, y0

for a, b in [(1071, 462), (12378, 3054), (35, 18), (240, 46)]:
    g, x, y = ext_gcd(a, b)
    print(f"gcd({a},{b}) = {g} = ({a})({x}) + ({b})({y})   check: {a*x + b*y == g}")
```

<!-- output: ext_gcd -->
```text
gcd(1071,462) = 21 = (1071)(-3) + (462)(7)   check: True
gcd(12378,3054) = 6 = (12378)(132) + (3054)(-535)   check: True
gcd(35,18) = 1 = (35)(-1) + (18)(2)   check: True
gcd(240,46) = 2 = (240)(-9) + (46)(47)   check: True
```

The last two lines match Examples 1.4.1 and 1.4.2.

**The smallest positive combination.** Theorem 1.4.1 says the smallest positive value of $6x + 15y$ is 3. We look at many values:

```python
a, b = 6, 15
combos = sorted({a*x + b*y for x in range(-20, 21) for y in range(-20, 21) if a*x + b*y > 0})
print("smallest positive values of 6x + 15y:", combos[:6], "| gcd(6,15) =", math.gcd(6, 15))
```

<!-- output: combos -->
```text
smallest positive values of 6x + 15y: [3, 6, 9, 12, 15, 18] | gcd(6,15) = 3
```

All values are multiples of 3, and every multiple of 3 shows up, just as the theorem says.

**Solving $ax + by = c$.**

```python
def solve_linear_diophantine(a, b, c):
    """One solution (x0, y0) of ax + by = c, or None if gcd(a, b) does not divide c."""
    g, x, y = ext_gcd(abs(a), abs(b))
    if c % g != 0:
        return None
    k = c // g
    return (x * k * (1 if a >= 0 else -1), y * k * (1 if b >= 0 else -1))

print("18x + 30y = 96  ->", solve_linear_diophantine(18, 30, 96))
print("18x + 30y = 100 ->", solve_linear_diophantine(18, 30, 100))
x0, y0 = solve_linear_diophantine(18, 30, 96)
print("general solutions (t = -2..2):",
      [(x0 + (30 // 6) * t, y0 - (18 // 6) * t) for t in range(-2, 3)])
```

<!-- output: diophantine -->
```text
18x + 30y = 96  -> (32, -16)
18x + 30y = 100 -> None
general solutions (t = -2..2): [(22, -10), (27, -13), (32, -16), (37, -19), (42, -22)]
```

This reproduces Example 1.4.3: the particular solution $(32, -16)$, no solution for 100, and the family $(32 + 5t, -16 - 3t)$.

**Testing a repaired claim.** Theorem 1.4.4 says that if $\gcd(a, b) = 1$ and $a, b$ both divide $c$, then $ab \mid c$. A search for violations:

```python
viol = [(a, b, c) for a in range(2, 30) for b in range(2, 30) for c in range(1, 400)
        if math.gcd(a, b) == 1 and c % a == 0 and c % b == 0 and c % (a * b) != 0]
print("violations of 'coprime a,b dividing c => ab | c':", viol)
```

The output is `[]`. No violations among about 300,000 cases. This is evidence; Theorem 1.4.4 is the proof.

## 1.4.8 Data science connection

An archive stores the earthquake catalog one day at a time, and its storage system writes records only in full blocks of 18 or of 30 (these block sizes are illustrative). Each day's records must fill whole blocks exactly. The daily totals are **real**: we count the events per day in the 2025 USGS catalog from Lecture 1.2 (`usgs_earthquakes_2025.xlsx`), using the Division Algorithm once more, since the day number is the quotient of the Unix timestamp by 86400.

```python
import math
import numpy as np, pandas as pd

eq = pd.read_excel("../data/usgs_earthquakes_2025.xlsx", sheet_name="events")
req = (eq["unix_seconds"] // 86400).value_counts().sort_index().rename("target_rows").reset_index()
req["date"] = pd.to_datetime(req["unix_seconds"] * 86400, unit="s").dt.date
print(req[["date", "target_rows"]].head(3).to_string(index=False))
print("days:", len(req), "| fewest events:", req["target_rows"].min(), "| most:", req["target_rows"].max())
```

<!-- output: daily_counts -->
```text
      date  target_rows
2025-01-01          102
2025-01-02           72
2025-01-03           79
days: 365 | fewest events: 35 | most: 685
```

For which days can the records be packed exactly?

**Step 1: Use the gcd.** Since $\gcd(18, 30) = 6$, a total $c$ can be built with integer block counts only if $6 \mid c$.

**Step 2: Check nonnegative counts.** Negative block counts do not make sense, so we search for $x, y \ge 0$ with $18x + 30y = c$, choosing the solution with the fewest blocks.

```python
A, B = 18, 30
g = math.gcd(A, B)
req["solvable_int"] = req["target_rows"] % g == 0

def nonneg_solution(c):
    """Smallest-batch-count solution with x, y >= 0, or None."""
    best = None
    for x in range(c // A + 1):
        rem = c - A * x
        if rem % B == 0:
            y = rem // B
            if best is None or x + y < best[0] + best[1]:
                best = (x, y)
    return best

req["nonneg"] = req["target_rows"].apply(nonneg_solution)
req["feasible"] = req["nonneg"].notna()
print("gcd(18, 30) =", g)
print("days:", len(req), "| divisible by gcd:", int(req["solvable_int"].sum()),
      "| achievable with non-negative block counts:", int(req["feasible"].sum()))
print(req.loc[req["feasible"], ["date", "target_rows", "nonneg"]].head(3).to_string(index=False))
```

<!-- output: feasible -->
```text
gcd(18, 30) = 6
days: 365 | divisible by gcd: 58 | achievable with non-negative block counts: 58
      date  target_rows nonneg
2025-01-01          102 (4, 1)
2025-01-02           72 (4, 0)
2025-01-05           60 (0, 2)
```

Reading this result: only 58 of the 365 days, about 16%, have a total that is a multiple of 6, and every one of those 58 can actually be packed. On the other 307 days no schedule of full blocks fits the records *exactly*. That is close to the $1/6 \approx 17\%$ we would expect if the daily totals had no preference for any remainder modulo 6.

Do integer solutions always give nonnegative ones? Not for small totals:

```python
unreach = [c for c in range(6, 200, 6) if nonneg_solution(c) is None]
print("multiples of 6 below 200 that cannot be formed:", unreach)
print("days with fewer than 48 events:", int((req["target_rows"] < 48).sum()),
      "| of those, multiples of 6:", int(((req["target_rows"] < 48) & req["solvable_int"]).sum()))
```

<!-- output: unreach -->
```text
multiples of 6 below 200 that cannot be formed: [6, 12, 24, 42]
days with fewer than 48 events: 10 | of those, multiples of 6: 0
```

The totals 6, 12, 24, and 42 are multiples of 6 but cannot be built from blocks of 18 and 30, because they are too small or fall in a gap. (Divide by 6: blocks of $3$ and $5$ cannot make 1, 2, 4, or 7.) Every multiple of 6 from 48 up works. In 2025 a few quiet days had fewer than 48 events, but none of them had exactly 42, so the nonnegativity condition happened not to bite. On a quieter catalog it could.

![Integer solutions and remainders](figures/fig_1_4_diophantine.png)

*Figure 1.4. Left: the integer solutions of $18x + 30y = 96$ and $18x + 30y = 90$ lie on straight lines, evenly spaced. Right: the remainder of each day's event count (2025 USGS catalog) when divided by 6; only remainder 0 is solvable.*

**Looking ahead.** In Lecture 1.5 we use the identity $ax + by = 1$ to define *inverses* in modular arithmetic, which is what makes solving congruences such as $7x \equiv 3 \pmod{11}$ possible.

## 1.4.9 Exercises

### Quick Check

1. Write $\gcd(14, 10)$ as a combination $14x + 10y$.
2. Is it true that every integer is a combination of 4 and 9? Why?
3. Does $6x + 15y = 10$ have an integer solution?
4. If $ax + by = 1$, what is $\gcd(a, b)$?

### Basic Practice

5. Use the extended Euclidean Algorithm by hand to write $\gcd(99, 78)$ as $99x + 78y$. Check by multiplying out.
6. Solve $14x + 35y = 21$ in integers, giving all solutions.
7. Find all solutions of $7x + 11y = 100$ in nonnegative integers.
8. Does $24x + 36y = 100$ have integer solutions? Does $24x + 36y = 108$?

### Intermediate Practice

9. Prove that $\gcd(ka, kb) = k\gcd(a, b)$ for every positive integer $k$. (Hint: use Theorem 1.4.1.)
10. Prove that if $\gcd(a, b) = 1$ and $\gcd(a, c) = 1$, then $\gcd(a, bc) = 1$. (Hint: multiply the two equations $ax + by = 1$ and $au + cv = 1$.)
11. Prove that $\gcd(n, n + 1) = 1$ for every integer $n$ using Theorem 1.4.2.
12. Show that if $\gcd(a, b) = d$, then $\gcd(a/d, b/d) = 1$.

### Conceptual Understanding

13. **Valid or invalid?** A student says: "I found $12\cdot 5 + 18 \cdot (-3) = 6$, so $\gcd(12, 18) = 6$." Another says: "$12 \cdot 1 + 18\cdot 1 = 30$, so $\gcd(12, 18) = 30$." Which conclusion is justified by the calculation, and what extra argument is needed for the first one?
14. **Counterexample or proof?** For each, prove it or give a counterexample.
    - (a) If $a \mid bc$ and $\gcd(a, c) = 1$, then $a \mid b$.
    - (b) If $\gcd(a, b) = 1$, then $\gcd(a + b, ab) = 1$.
    - (c) If $d \mid ax + by$ for all integers $x, y$, then $d \mid \gcd(a, b)$.
15. **Is it true?** For the coprime pairs $(3, 5)$, $(4, 7)$, and $(5, 8)$, find the largest positive integer that is *not* of the form $ax + by$ with $x, y \ge 0$. Conjecture a formula in terms of $a$ and $b$. Explain why finding it for three pairs does not prove it.

### Python Practice

16. Test `ext_gcd` on 1,000 random pairs of numbers up to $10^6$. Count the cases where $ax + by = \gcd(a,b)$ fails.
17. Change the block sizes to 12 and 20 in the daily-count problem. What is the gcd, what fraction of the 365 days is achievable, and what is the largest multiple of the gcd that cannot be formed?
18. Write `all_nonneg_solutions(a, b, c)` that returns every pair $(x, y)$ with $x, y \ge 0$ and $ax + by = c$. Use it to find how many ways there are to make $c = 300$ from batches of 18 and 30.

### Visualization Practice

19. For $a = 6$ and $b = 15$, plot $ax + by$ over a grid of $x, y \in \{-10, \dots, 10\}$ as a heat map or scatter plot coloured by value. What pattern do you see among the values, and how is it explained by the gcd?

### Challenge

20. Prove that if $\gcd(a, b) = 1$, then $\gcd(a + b, ab) = 1$. (Hint: first show $\gcd(a + b, a) = 1$ and $\gcd(a+b, b) = 1$, then use Exercise 10.)
21. For coprime $a, b$, the *Frobenius number* is the largest integer that cannot be written as $ax + by$ with $x, y \ge 0$. Use code to compute it for all coprime pairs with $2 \le a < b \le 12$ and check your conjecture from Exercise 15.

### Hints and Solutions

```{admonition} Solutions to Quick Check
:class: dropdown
1. $2 = 14\cdot(-2) + 10\cdot 3$ (see Quick Check 1 above).
2. Yes. $\gcd(4, 9) = 1$, and the combinations of 4 and 9 are exactly the multiples of 1, which is every integer. For example, $1 = 4\cdot(-2) + 9\cdot 1$.
3. No. $\gcd(6, 15) = 3 \nmid 10$.
4. $\gcd(a,b) = 1$ (Theorem 1.4.2).
```

```{admonition} Solutions to Basic Practice
:class: dropdown
**5.** $99 = 1\cdot 78 + 21$; $78 = 3\cdot 21 + 15$; $21 = 1\cdot 15 + 6$; $15 = 2\cdot 6 + 3$; $6 = 2\cdot 3 + 0$. So $\gcd = 3$. Back-substitute: $3 = 15 - 2\cdot 6 = 15 - 2(21 - 15) = 3\cdot 15 - 2\cdot 21 = 3(78 - 3\cdot 21) - 2\cdot 21 = 3\cdot 78 - 11\cdot 21 = 3\cdot 78 - 11(99 - 78) = 14\cdot 78 - 11\cdot 99$. So $3 = 99\cdot(-11) + 78\cdot 14$. Check: $-1089 + 1092 = 3$ ✓.

**6.** $\gcd(14, 35) = 7$ and $7 \mid 21$. Dividing by 7: $2x + 5y = 3$, which has the solution $(-1, 1)$. In general $x = -1 + 5t$, $y = 1 - 2t$ (check $t = 1$: $(4, -1)$, and $56 - 35 = 21$ ✓).

**7.** The only nonnegative solution is $(x, y) = (8, 4)$; see Example 1.4.5.

**8.** $\gcd(24, 36) = 12$. Since $12 \nmid 100$, there is no integer solution for 100. Since $12 \mid 108$ (because $108 = 12\cdot 9$), solutions exist for 108; the simplest is $x = 0$, $y = 3$, because $36\cdot 3 = 108$.
```

```{admonition} Solutions to Intermediate Practice
:class: dropdown
**9.** By Theorem 1.4.1, $\gcd(ka, kb)$ is the smallest positive value of $ka\cdot u + kb \cdot v = k(au + bv)$. The smallest positive value of this is $k$ times the smallest positive value of $au + bv$, which is $k\gcd(a,b)$.

**10.** From $ax + by = 1$ and $au + cv = 1$, multiply: $1 = (ax + by)(au + cv) = a(axu + xcv + byu) + bc(yv)$. So $1$ is a combination of $a$ and $bc$, and $\gcd(a, bc) = 1$ by Theorem 1.4.2.

**11.** $1 = (n + 1)\cdot 1 + n\cdot(-1)$.

**12.** By Theorem 1.4.1, $d = ax + by = d\left(\tfrac ad x + \tfrac bd y\right)$, so $\tfrac ad x + \tfrac bd y = 1$, and Theorem 1.4.2 gives $\gcd(a/d, b/d) = 1$.
```

```{admonition} Solutions to Conceptual Understanding
:class: dropdown
**13.** The first calculation shows $\gcd(12,18) \mid 6$. To conclude that it *equals* 6, we also need to know that 6 is the *smallest* positive combination, or that 6 divides both 12 and 18 (it does: $12 = 6\cdot 2$, $18 = 6\cdot 3$) so that 6 is a common divisor and $\gcd \ge 6$. Together with $\gcd \mid 6$ this gives $\gcd = 6$. The second calculation shows only $\gcd \mid 30$, which proves nothing about the gcd being 30.

**14.** (a) True. Since $a \mid bc = cb$ and $\gcd(a, c) = 1$, Euclid's Lemma (with the roles of $b$ and $c$ swapped) gives $a \mid b$. (b) True; see Exercise 20. (c) True. Taking $(x, y) = (1, 0)$ and $(0, 1)$ shows $d \mid a$ and $d \mid b$. Since $\gcd(a, b) = ax + by$ for some integers $x, y$ (Theorem 1.4.1), $d$ divides $\gcd(a, b)$.

**15.** The largest non-representable positive integers: $(3, 5) \to 7$, $(4, 7) \to 17$, $(5, 8) \to 27$. Conjecture: $ab - a - b$ (check: $15 - 8 = 7$, $28 - 11 = 17$, $40 - 13 = 27$). Three examples do not prove a formula for all coprime pairs.
```

```{admonition} Hints for Python, Visualization, and Challenge problems
:class: dropdown
**16.** Use `rng = np.random.default_rng(1)` and loop; the count of failures should be 0.

**17.** The gcd is 4, so only totals divisible by 4 can be formed; divide by 4 to get blocks of 3 and 5 again, so the largest multiple of 4 that cannot be formed is $4\cdot 7 = 28$. Our run gives:

<!-- output: ex17 -->
```text
gcd(12, 20) = 4 | achievable days: 94 of 365
multiples of 4 that cannot be formed: [4, 8, 16, 28]
```

**18.** Loop over $x$ from 0 to $c // a$ and keep pairs where $(c - ax)$ is divisible by $b$. For $c = 300$:

<!-- output: ex18 -->
```text
4 ways: [(0, 10), (5, 7), (10, 4), (15, 1)]
```

**19.** Use `plt.scatter` with `c=values`; every value is a multiple of 3 and every multiple of 3 appears.

**20.** $\gcd(a + b, a) = \gcd(b, a) = 1$ by Lemma 1.3.1 (or Exercise 11 style argument), similarly $\gcd(a+b, b) = 1$. Exercise 10 then gives $\gcd(a + b, ab) = 1$.

**21.** Compute the largest $c < ab$ that is not representable, for each coprime pair, and compare with $ab - a - b$.
```

## 1.4.10 Summary

The set of all combinations $ax + by$ is exactly the set of multiples of $\gcd(a,b)$, and $\gcd(a, b)$ is the smallest positive combination (**Bézout's Identity**). The extended Euclidean Algorithm finds the coefficients by back-substituting through the divisions. Two numbers are relatively prime exactly when some combination equals 1, which gives **Euclid's Lemma** ($a \mid bc$ and $\gcd(a,b) = 1$ imply $a \mid c$), the repaired claim ($a \mid c$, $b \mid c$, $\gcd(a,b)=1$ imply $ab \mid c$), and the identity $\gcd(a,b)\operatorname{lcm}(a,b) = ab$. The equation $ax + by = c$ has integer solutions exactly when $\gcd(a,b) \mid c$, and then the solutions form an evenly spaced family; nonnegative solutions need a separate check. In Python, `ext_gcd` produces the coefficients and a short loop finds nonnegative solutions. For batch sizes 18 and 30, only multiples of 6 are reachable, and even among those a few small totals (6, 12, 24, 42) are not.

```{admonition} Say it out loud
:class: note
In 60 seconds, explain to a classmate *why you cannot deliver exactly 100 rows using batches of 18 and 30*, and then explain why you *can* deliver exactly 96. Use the words "greatest common divisor" and "divides."
```

*Parallel reading:* Burton, *Elementary Number Theory*, Section 2.3 (Theorem 2.3 and its corollaries) and Section 2.5 (The Diophantine Equation $ax + by = c$); Rosen, *Elementary Number Theory and Its Applications*, Section 2.1 and Section 2.5 (Linear diophantine equations).
