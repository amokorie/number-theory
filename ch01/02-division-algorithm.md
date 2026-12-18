# 1.2 The Division Algorithm

The U.S. Geological Survey's earthquake catalog stores the moment of every event as a single number: the count of seconds since midnight (UTC) on January 1, 1970. How do we recover the *hour of the day* from that number? How do we split 29,336 rows into five nearly equal folds for cross-validation, or send each record to one of eight servers? All three tasks use one fact about whole numbers: when you divide an integer by a positive integer, you get a quotient and a remainder, and both are uniquely determined. This lecture states that fact precisely, proves it, and puts it to work.

**Contents**

- 1.2.1 Why remainders?
- 1.2.2 The Division Algorithm
- 1.2.3 Do it by hand
- 1.2.4 Sorting integers by remainder
- 1.2.5 Counterexamples and flawed proofs
- 1.2.6 Now do it in Python
- 1.2.7 Data science connection
- 1.2.8 Exercises
- 1.2.9 Summary

```{admonition} Objectives for this lecture
**You will understand:**

- that dividing $a$ by $b$ always produces exactly one quotient $q$ and exactly one remainder $r$ with $0 \le r < |b|$, and that "exactly one" is a theorem that needs a proof;
- that the proof works by looking at the *smallest* nonnegative value in a list, which is how the Well-Ordering Principle is used;
- that remainders sort the integers into $b$ groups, and that facts about each group (for example, squares leave remainder 0 or 1 when divided by 3) can be proved by checking a few cases;
- that the quotient and remainder you get from Python's built-in `divmod` can disagree with the theorem when the divisor is negative;
- that a remainder feature is only as balanced as the data and the divisor allow.

**You will be able to:**

- state the Division Algorithm and find $q$ and $r$ by hand for positive and negative $a$ and $b$;
- write the proof of existence (Well-Ordering) and of uniqueness;
- prove a statement about all integers by splitting them into remainder classes;
- find a counterexample to a false claim about quotients or remainders, and locate the error in an invalid proof;
- use `//`, `%`, and `np.divmod` to build hour-of-day, weekday, shard, and fold columns, and check them against a trusted library.
```

## 1.2.1 Why remainders?

Think about a clock. Starting from 10 o'clock, five hours later it is 3 o'clock, not 15. The clock keeps only the *remainder* after dividing by 12. Calendars, hash tables, round-robin schedules, and cross-validation folds all do the same thing: they keep a remainder and discard the rest. Before we use remainders, we need to be sure they are well defined, and that is the job of the Division Algorithm.

## 1.2.2 The Division Algorithm

```{admonition} Theorem 1.2.1 (Division Algorithm)
Let $a$ and $b$ be integers with $b > 0$. Then there exist **unique** integers $q$ and $r$ such that

$$a = qb + r \quad \text{and} \quad 0 \le r < b.$$

We call $q$ the **quotient** and $r$ the **remainder**.
```

The word *unique* matters. It says that the answer exists, and that nobody can get a different answer by a cleverer method. Let us prove both halves.

*Two-column proof of existence.* Let $b > 0$. Prove there are integers $q, r$ with $a = qb + r$, $0 \le r < b$.

| Step | Statement | Reason |
|---|---|---|
| 1 | Let $S = \{a - xb : x \in \mathbb{Z},\ a - xb \ge 0\}$ | Definition of $S$ |
| 2 | $a - (-\vert a\vert )b = a + \vert a\vert b \ge a + \vert a\vert  \ge 0$, so $S \ne \emptyset$ | Take $x = -\vert a\vert $; $b \ge 1$ |
| 3 | $S$ has a smallest element $r = a - qb$ | Well-Ordering Principle |
| 4 | $a = qb + r$ and $r \ge 0$ | Rearrange Step 3; $r \in S$ |
| 5 | Suppose $r \ge b$ | Assumption for contradiction |
| 6 | $r - b = a - (q+1)b \ge 0$, so $r - b \in S$ | Step 5 and definition of $S$ |
| 7 | $r - b < r$, contradicting minimality of $r$ | $b > 0$ and Step 3 |
| 8 | Hence $0 \le r < b$ | Step 5 is impossible $\blacksquare$ |

*Two-column proof of uniqueness.* Suppose $a = qb + r = q'b + r'$ with $0 \le r, r' < b$.

| Step | Statement | Reason |
|---|---|---|
| 1 | $(q - q')b = r' - r$ | Subtract the two equations |
| 2 | $-b < r' - r < b$ | Both remainders lie in $[0, b)$ |
| 3 | $(q - q')b$ is a multiple of $b$ in $(-b, b)$, so it equals $0$ | The only such multiple is $0$ |
| 4 | $r' = r$ | Steps 1 and 3 |
| 5 | $q = q'$ | $(q - q')b = 0$ and $b \ne 0$ $\blacksquare$ |

**Allowing negative divisors.** The same statement holds for any nonzero $b$ if we require $0 \le r < |b|$.

```{admonition} Corollary 1.2.2
Let $a$ and $b$ be integers with $b \ne 0$. Then there exist unique integers $q$ and $r$ with $a = qb + r$ and $0 \le r < |b|$.
```

*Proof.* If $b > 0$ this is Theorem 1.2.1. If $b < 0$, then $|b| > 0$, so Theorem 1.2.1 gives unique $q'$ and $r$ with $a = q'|b| + r$ and $0 \le r < |b|$. Since $|b| = -b$, we get $a = (-q')b + r$, so take $q = -q'$. $\blacksquare$

**A useful connection to Lecture 1.1.** Notice that $a$ is divisible by $b$ exactly when the remainder is zero: $b \mid a \iff r = 0$. Every question about divisibility is a question about a remainder.

**A formula for $q$.** For $b > 0$, the quotient is $q = \lfloor a/b \rfloor$, the greatest integer not exceeding $a/b$, and $r = a - b\lfloor a/b \rfloor$. This is how most programming languages compute `//` and `%`, but see Section 1.2.6 for a trap when $b < 0$.

## 1.2.3 Do it by hand

**Recipe.** To find $q$ and $r$ for $a = qb + r$:

1. Find the largest multiple of $|b|$ that does **not exceed** $a$. That multiple is $q|b|$ (for $b>0$, it is $qb$).
2. The remainder is $r = a - qb$. Check that $0 \le r < |b|$.

**Example 1.2.1.** Divide $a = 95$ by $b = 12$. The multiples of 12 are 12, 24, 36, 48, 60, 72, 84, 96. The largest one not exceeding 95 is $84 = 7 \cdot 12$. So $q = 7$ and $r = 95 - 84 = 11$:

$$95 = 7\cdot 12 + 11.$$

**Example 1.2.2 (negative $a$).** Divide $a = -95$ by $b = 12$. The multiples of 12 around $-95$ are $\dots, -108, -96, -84, \dots$. The largest multiple that does **not exceed** $-95$ is $-96 = (-8)\cdot 12$, so $q = -8$ and $r = -95 - (-96) = 1$:

$$-95 = (-8)\cdot 12 + 1.$$

Note that $q = -7$ would give $r = -95 + 84 = -11$, which is negative and not allowed.

**Example 1.2.3 (negative divisor).** Divide $a = 100$ by $b = -7$. Work with $|b| = 7$: the largest multiple of 7 not exceeding 100 is $98 = 14\cdot 7$, with remainder $2$. Because $b = -7$, the quotient is $q = -14$:

$$100 = (-14)(-7) + 2.$$

**Example 1.2.4 (both negative).** Divide $a = -41$ by $b = -6$. The largest multiple of 6 not exceeding $-41$ is $-42$, with remainder $1$. In terms of $b = -6$, $-42 = 7\cdot(-6)$, so

$$-41 = 7\cdot(-6) + 1.$$

```{admonition} Common Mistakes
:class: warning
**Negative remainders.** The remainder is never negative. If a calculator gives $-95 \div 12 \approx -7.92$ and you write $q = -7$, you get a remainder of $-11$. Always round the quotient *down* (toward $-\infty$) when $b > 0$.

**"Remainder is always smaller than the quotient."** No. For $95 = 7\cdot 12 + 11$, the remainder 11 is bigger than the quotient 7. The only requirement is $0 \le r < |b|$.

**Dividing by zero.** The Division Algorithm requires $b \neq 0$. There is no $q$ and $r$ with $5 = q\cdot 0 + r$ and $0 \le r < 0$.
```

**Quick Check 1.** Find $q$ and $r$ for $a = 59$, $b = 8$ and for $a = -59$, $b = 8$.

**Quick Check 2.** List five integers (some negative) that leave remainder 3 when divided by 7.

```{admonition} Answers to Quick Checks
:class: dropdown
**1.** $59 = 7\cdot 8 + 3$, so $q = 7$, $r = 3$. For $-59$: the largest multiple of 8 not exceeding $-59$ is $-64 = (-8)\cdot 8$, so $-59 = (-8)\cdot 8 + 5$: $q = -8$, $r = 5$.

**2.** Numbers of the form $7q + 3$, for example $-11, -4, 3, 10, 17$.
```

## 1.2.4 Sorting integers by remainder

Divide any integer by $b = 2$: the remainder is 0 or 1. So every integer has the form $2k$ (even) or $2k + 1$ (odd). Divide by 3: every integer has exactly one of the forms $3k$, $3k+1$, $3k+2$. In general, every integer falls into exactly one of $b$ **remainder classes**. This is the engine of **proof by cases**: to prove something about *every* integer, prove it for each remainder class.

```{admonition} Theorem 1.2.3 (Squares modulo 3)
For every integer $n$, the number $n^2$ has the form $3k$ or $3k + 1$. In particular, no perfect square has the form $3k + 2$.
```

*Proof.* By the Division Algorithm, $n$ has one of three forms.

- If $n = 3m$, then $n^2 = 9m^2 = 3(3m^2)$, which has the form $3k$.
- If $n = 3m + 1$, then $n^2 = 9m^2 + 6m + 1 = 3(3m^2 + 2m) + 1$, which has the form $3k + 1$.
- If $n = 3m + 2$, then $n^2 = 9m^2 + 12m + 4 = 3(3m^2 + 4m + 1) + 1$, which has the form $3k+1$.

In every case $n^2$ is $3k$ or $3k+1$. $\blacksquare$

**Example 1.2.5.** Show that the number $3n^2 - 1$ is never a perfect square. If $n$ is any integer, then $3n^2 - 1 = 3(n^2 - 1) + 2$ has the form $3k + 2$. By Theorem 1.2.3, no perfect square has that form. So $3n^2-1$ is never a square.

**Example 1.2.6.** Show that the product of two consecutive integers is even. Let the integers be $n$ and $n+1$. If $n$ is even, then $2 \mid n$, so $2 \mid n(n+1)$. If $n$ is odd, then $n + 1$ is even, so $2 \mid n(n+1)$. Either way the product is even.

## 1.2.5 Counterexamples and flawed proofs

**Example 1.2.7.** *Claim: the quotient $q$ is the number $a/b$ rounded to the nearest integer.* This is false. Take $a = 2$, $b = 3$. Then $2 = 0\cdot 3 + 2$, so $q = 0$, but $2/3 \approx 0.67$ rounds to 1. The quotient comes from rounding *down*, not to the nearest integer.

**Example 1.2.8.** *Claim: the remainder of $a + b$ divided by $n$ is the sum of the remainders of $a$ and $b$.* This is false. Take $n = 7$, $a = 1$, $b = 6$. The remainders are 1 and 6, which sum to 7, but $a + b = 7 = 1\cdot 7 + 0$ has remainder 0, and 7 is not a legal remainder for $n = 7$. (The correct statement is that the remainder of $a+b$ equals the remainder of the *sum of the remainders*; we prove this properly in Lecture 1.5.)

Now an argument to check. Here is a proof of the uniqueness part of Theorem 1.2.1, written by a student. Find the flaw.

> Suppose $a = qb + r = q'b + r'$ with $0 \le r, r' < b$. Subtracting, $(q-q')b = r' - r$. Since $0 \le r, r' < b$, the difference $r' - r$ is between $0$ and $b$. A multiple of $b$ between $0$ and $b$ must be $0$. So $r' = r$ and $q' = q$.

```{admonition} Where is the error?
:class: dropdown
The claim "$r' - r$ is between 0 and $b$" is wrong: if $r' < r$, then $r' - r$ is *negative*. The correct statement is that $r' - r$ lies strictly between $-b$ and $b$. The conclusion of the proof is still true, but the written argument skips the negative case, so it is incomplete as a proof.
```

## 1.2.6 Now do it in Python

The code below follows the proof: the remainder is the smallest nonnegative value of $a - xb$, and the quotient is whatever $x$ produced it.

```python
def division_algorithm(a, b):
    """Return (q, r) with a = q*b + r and 0 <= r < |b|  (b != 0)."""
    if b == 0:
        raise ValueError("b must be nonzero")
    r = a % abs(b)          # Python's % with a positive modulus gives 0 <= r < modulus
    q = (a - r) // b        # exact division
    return q, r

for a, b in [(95, 12), (-95, 12), (100, -7), (-41, -6), (0, 9)]:
    q, r = division_algorithm(a, b)
    print(f"{a:>5} = ({q})({b}) + {r}   valid: {q*b + r == a and 0 <= r < abs(b)}")
```

Output:

<!-- output: da_examples -->
```text
   95 = (7)(12) + 11   valid: True
  -95 = (-8)(12) + 1   valid: True
  100 = (-14)(-7) + 2   valid: True
  -41 = (7)(-6) + 1   valid: True
    0 = (0)(9) + 0   valid: True
```

These match Examples 1.2.1 to 1.2.4.

**A trap.** Python has a built-in `divmod`. It matches the theorem when $b > 0$, but not when $b < 0$:

```python
print("divmod(100, -7) =", divmod(100, -7), "  division_algorithm(100, -7) =", division_algorithm(100, -7))
```

<!-- output: divmod_trap -->
```text
divmod(100, -7) = (-15, -5)   division_algorithm(100, -7) = (-14, 2)
```

Python's `%` gives a result with the *same sign as the divisor*, so $100 = (-15)(-7) + (-5)$ has a negative remainder. That is a perfectly good equation, but it does not satisfy $0 \le r < |b|$, and so it is not the Division Algorithm. In data science work the divisor is almost always positive, so `%` is safe, but you should know the difference.

**Checking existence and uniqueness by brute force.** For every $a$ from $-100$ to $100$ and every nonzero $b$ from $-12$ to $12$, we count the pairs $(q, r)$ with $a = qb + r$ and $0 \le r < |b|$:

```python
count = 0
for a in range(-100, 101):
    for b in [x for x in range(-12, 13) if x != 0]:
        pairs = [(q, r) for q in range(-120, 121) for r in range(abs(b)) if q*b + r == a]
        assert len(pairs) == 1
        count += 1
print("pairs (a, b) checked:", count)
```

The output is `pairs (a, b) checked: 4824`: every case had exactly one answer. As always, this is evidence and not a proof; the proof is above.

**Hunting for counterexamples.** The false claims from Section 1.2.5 are easy to refute by search:

```python
bad = [(a, b) for a in range(1, 50) for b in range(2, 10)
       if division_algorithm(a, b)[0] != round(a / b)]
print("rounding claim fails, e.g.:", bad[:3])
```

<!-- output: counterexamples -->
```text
rounding claim fails, e.g.: [(2, 3), (3, 2), (3, 4)]
```

The first pair, $(a, b) = (2, 3)$, is the one we found by hand.

**Squares modulo 3, by experiment.** Theorem 1.2.3 predicts that $n^2 \bmod 3 \in \{0, 1\}$:

```python
print("squares mod 3:", sorted({(n*n) % 3 for n in range(-1000, 1001)}))
```

<!-- output: squares_mod3 -->
```text
squares mod 3: [0, 1]
```

The output agrees with the theorem.

## 1.2.7 Data science connection

The data for this section is **real**: every earthquake of magnitude 2.5 or more recorded anywhere in the world during 2025, from the U.S. Geological Survey's Comprehensive Earthquake Catalog (file `usgs_earthquakes_2025.xlsx`, sheet `events`; the sheet `source` gives the query, the licence and the access date). Each row has an `event_id`, the time in UTC as text (`time_utc`), the same instant as a Unix timestamp in seconds (`unix_seconds`), the location, depth, `magnitude`, and an `event_type` (almost all are earthquakes, but the catalog also lists mining explosions and a few other events).

```python
import numpy as np
import pandas as pd

eq = pd.read_excel("../data/usgs_earthquakes_2025.xlsx", sheet_name="events")
print(len(eq), "events;", eq["time_utc"].iloc[0], "to", eq["time_utc"].iloc[-1], "(UTC)")
print(eq[["event_id", "time_utc", "unix_seconds", "magnitude", "event_type"]].head(3).to_string(index=False))
```

<!-- output: eq_load -->
```text
29336 events; 2025-01-01 00:13:22 to 2025-12-31 23:57:05 (UTC)
  event_id            time_utc  unix_seconds  magnitude event_type
us6000pjr6 2025-01-01 00:13:22    1735690402        4.2 earthquake
us6000pgrt 2025-01-01 01:00:50    1735693250        4.0 earthquake
us6000pgru 2025-01-01 01:07:10    1735693630        4.4 earthquake
```

**Time features from a single number.** A Unix timestamp counts seconds since midnight UTC on 1 January 1970. There are $86400 = 24 \cdot 3600$ seconds in a day, so dividing by 86400 splits the timestamp into the *day number* (the quotient) and *seconds into the day* (the remainder). Dividing that remainder by 3600 gives the hour. Unix day 0 was a Thursday, so with Monday $= 0$ the weekday is $(\text{day} + 3) \bmod 7$.

```python
days, secs_in_day = np.divmod(eq["unix_seconds"], 86400)
eq["hour"] = secs_in_day // 3600
eq["weekday"] = (days + 3) % 7            # Unix day 0 was a Thursday; Monday = 0

check = pd.to_datetime(eq["unix_seconds"], unit="s")
print("hour matches pandas:   ", bool((eq["hour"] == check.dt.hour).all()))
print("weekday matches pandas:", bool((eq["weekday"] == check.dt.day_of_week).all()))
```

<!-- output: time_features -->
```text
hour matches pandas:    True
weekday matches pandas: True
```

We rebuilt the calendar features from nothing but division with remainder, and `pandas`' calendar agrees on every one of the 29,336 rows.

**What the remainders show.** Earthquakes do not keep office hours, so we expect the counts per weekday to be roughly equal:

```python
names = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
wd = eq["weekday"].value_counts().sort_index()
print(dict(zip(names, wd.tolist())))
busiest_day = days.value_counts().idxmax()
print("busiest single day:", pd.to_datetime(busiest_day * 86400, unit="s").date(),
      "with", days.value_counts().max(), "events")
```

<!-- output: weekday_counts -->
```text
{'Mon': 3996, 'Tue': 4149, 'Wed': 4495, 'Thu': 4190, 'Fri': 4218, 'Sat': 4004, 'Sun': 4284}
busiest single day: 2025-07-30 with 685 events
```

Wednesday stands out, and the quotient (the day number) tells us why: one Wednesday, 30 July 2025, had far more events than any other day. It followed the magnitude 8.8 Kamchatka earthquake of 29 July 2025 at 23:24 UTC ([USGS event us6000qw60](https://earthquake.usgs.gov/earthquakes/eventpage/us6000qw60)), and the aftershocks filled the catalog. One remainder class can be inflated by a single event in the quotient.

Now compare natural earthquakes with the **mining explosions** in the same catalog:

```python
mines = eq[eq["event_type"] == "mining explosion"]
print(len(mines), "mining explosions; events per UTC hour:")
print(mines["hour"].value_counts().sort_index().to_dict())
quakes = eq[eq["event_type"] == "earthquake"]
h = quakes["hour"].value_counts()
print("earthquakes per UTC hour: min", h.min(), " max", h.max())
```

<!-- output: mining_hours -->
```text
232 mining explosions; events per UTC hour:
{0: 2, 2: 1, 14: 4, 15: 5, 16: 7, 17: 9, 18: 23, 19: 52, 20: 65, 21: 28, 22: 23, 23: 13}
earthquakes per UTC hour: min 1133  max 1304
```

Earthquakes are spread almost evenly over the 24 remainder classes, but the explosions are bunched between 18 and 23 UTC, which is midday to late afternoon in the Mountain time zone. Most of them are in Wyoming, where blasting happens during the working day. A remainder feature (hour of day) separates human activity from natural activity without any other information.

![Earthquakes and mining explosions by hour](figures/fig_1_2_hours_shards.png)

*Figure 1.2. Events per UTC hour in 2025, computed from Unix timestamps with division and remainder. Left: earthquakes of magnitude 2.5 or more (nearly flat). Right: mining explosions (concentrated in working hours).*

**Folds.** To make 5 cross-validation folds, assign row $i$ to fold $i \bmod 5$:

```python
eq["fold"] = np.arange(len(eq)) % 5
print(f"{len(eq)} = 5*{len(eq)//5} + {len(eq)%5}")
print("rows per fold:", eq["fold"].value_counts().sort_index().tolist())
```

<!-- output: folds -->
```text
29336 = 5*5867 + 1
rows per fold: [5868, 5867, 5867, 5867, 5867]
```

The Division Algorithm predicts the fold sizes exactly: $29336 = 5 \cdot 5867 + 1$, so remainder class 0 gets one extra row and the others get 5,867 each.

**Shards.** To spread records across 8 servers, a system assigns record id $u$ to shard $u \bmod 8$. The earthquake ids are text, so we use the integer artwork ids from the Art Institute of Chicago data of Lecture 1.1:

```python
art = pd.read_excel("../data/aic_artwork_images.xlsx", sheet_name="images")
ids = art["artwork_id"]
print("artworks per shard (id mod 8):", np.bincount(ids % 8, minlength=8).tolist())
```

<!-- output: shards -->
```text
artworks per shard (id mod 8): [40, 39, 33, 44, 46, 28, 33, 37]
```

With 300 ids the shards are roughly, not perfectly, balanced. Unlike the folds, the remainder cannot control how the ids happen to be spread.

**When the divisor interacts with the data.** Suppose only the *even* ids were present. Then every id is $2m$, and its remainder mod 8 is even, so only shards 0, 2, 4, 6 could ever be used:

```python
even = ids[ids % 2 == 0]
print(len(even), "even ids")
print("even ids per shard (mod 8):", np.bincount(even % 8, minlength=8).tolist())
print("even ids per shard (mod 7):", np.bincount(even % 7, minlength=7).tolist())
```

<!-- output: even_ids -->
```text
152 even ids
even ids per shard (mod 8): [40, 0, 33, 0, 46, 0, 33, 0]
even ids per shard (mod 7): [19, 15, 23, 17, 28, 22, 28]
```

Half the servers sit idle with modulus 8, while modulus 7 spreads the same ids across all seven. The reason is that 8 and the ids share the common divisor 2; in Lecture 1.5 we will see that choosing a divisor *relatively prime* to the structure of the data fixes this.

**Looking ahead.** In Lecture 1.3 we use the Division Algorithm repeatedly to compute gcds quickly. In Lecture 1.5, we study what remainders *do* under addition and multiplication.

## 1.2.8 Exercises

### Quick Check

1. Find $q$ and $r$ for $a = 200$, $b = 13$.
2. What are the possible remainders when an integer is divided by 9?
3. True or false: for $a = -17$ and $b = 5$, we have $q = -3$ and $r = -2$.
4. If $b \mid a$, what is the remainder when $a$ is divided by $b$?

### Basic Practice

5. Find $q$ and $r$ for each pair $(a, b)$: $(-17, 5)$, $(-1000, -9)$, $(0, 7)$, $(2024, 100)$.
6. The timestamp $t = 1704110400$ is given in Unix seconds. Find the day number, the hour, minute, and second of the day, and the weekday ($0$ = Monday).
7. Write every integer in the form $4k$, $4k+1$, $4k+2$, or $4k+3$: which form does $-13$ have? Which form does $2024$ have?
8. Prove that the product of any three consecutive integers is divisible by 3.

### Intermediate Practice

9. Prove that the square of every integer has the form $4k$ or $4k + 1$.
10. Prove that $n^3 - n$ is divisible by 6 for every integer $n$. (Hint: write $n = 6k + r$ for $r = 0, 1, \dots, 5$ and factor $n^3 - n = (n-1)n(n+1)$.)
11. Use Exercise 9 to show that $n^2 + 2$ is never a perfect square when $n$ is an odd integer.
12. Show that if $a$ leaves remainder 3 and $b$ leaves remainder 5 when divided by 7, then $a + b$ leaves remainder 1 when divided by 7.

### Conceptual Understanding

13. **Valid or invalid?** A student claims: "the remainder of $a$ divided by $b$ is always less than $b/2$." Is that true? Give a counterexample or a proof.
14. **Why is the remainder required to be at least 0?** Show that if we allowed *any* remainder with $|r| < b$, the quotient and remainder would not be unique. (Give an example with a specific $a$ and $b$.)
15. **Is it true?** Make a conjecture about the possible remainders of a perfect square when divided by 8. Test it on at least eight values of $n$ by hand, and then explain why your table is evidence and not a proof.

### Python Practice

16. Write `da(a, b)` that returns $(q, r)$ for any nonzero $b$ using only `//` and `%` (and an `if` for the sign of $b$). Test it against `division_algorithm` on 1,000 random pairs.
17. Using `usgs_earthquakes_2025.xlsx`, find which weekday had the most events and which UTC hour had the most. Then remove the busiest single day and find the busiest weekday again. How do you know your weekday numbers are correct? (Compare with `pandas`.)
18. Using the artwork ids in `aic_artwork_images.xlsx`, compute the number of ids handled by each shard for the moduli $m = 6, 7, 8, 9, 10$. Which modulus gives the smallest ratio of busiest-shard load to quietest-shard load?

### Visualization Practice

19. Plot the remainder $a \bmod 7$ for $a = -20, \dots, 20$ as a line chart. Describe the pattern and explain why it repeats. On the same axes, plot Python's `a % -7`. What do you notice?

### Challenge

20. Suppose all user ids in a dataset are multiples of 4. With $m = 8$ shards using the rule $u \bmod 8$, how many shards can ever be used, and why? Prove your answer with the Division Algorithm. Then find a modulus near 8 that uses all of its shards.
21. Prove that among any $b$ consecutive integers exactly one is divisible by $b$. Use this to explain why a column of $n$ consecutive row numbers, split into $b$ folds by $i \bmod b$, has fold sizes that differ by at most 1.

### Hints and Solutions

```{admonition} Solutions to Quick Check
:class: dropdown
1. $200 = 15\cdot 13 + 5$, so $q = 15$, $r = 5$.
2. $0, 1, 2, 3, 4, 5, 6, 7, 8$.
3. False. $-17 = (-3)(5) - 2$ has a negative remainder. The correct answer is $-17 = (-4)(5) + 3$, so $q = -4$, $r = 3$.
4. The remainder is 0.
```

```{admonition} Solutions to Basic Practice
:class: dropdown
**5.** $(-17, 5)$: $q=-4, r=3$. $(-1000,-9)$: $q = 112$, $r = 8$ (check: $112\cdot(-9) = -1008$, and $-1008 + 8 = -1000$). $(0,7)$: $q=0, r=0$. $(2024,100)$: $q=20, r=24$.

**6.** Day number $19723$; seconds into the day $= 43200$, so $12{:}00{:}00$; weekday $= (19723 + 3) \bmod 7 = 0$, Monday. This is 1 January 2024 at noon UTC.

**7.** $-13 = 4(-4) + 3$, so $-13$ has the form $4k+3$. $2024 = 4\cdot 506$, so it has the form $4k$.

**8.** Let the integers be $n, n+1, n+2$. By the Division Algorithm $n = 3m$, $3m+1$, or $3m+2$. If $n = 3m$, then $3 \mid n$. If $n = 3m+2$, then $n + 1 = 3(m+1)$. If $n = 3m + 1$, then $n + 2 = 3(m+1)$. In every case one factor is a multiple of 3, so the product is.
```

```{admonition} Solutions to Intermediate Practice
:class: dropdown
**9.** Write $n = 2m$ or $n = 2m+1$. Then $n^2 = 4m^2$ or $n^2 = 4m^2 + 4m + 1 = 4(m^2 + m) + 1$.

**10.** $n^3 - n = (n-1)n(n+1)$. With $n = 6k + r$: if $r = 0$, $n = 6k$. If $r = 1$, $n - 1 = 6k$. If $r = 2$, then $n = 2(3k+1)$ and $n + 1 = 3(2k+1)$. If $r = 3$, then $n = 3(2k+1)$ and $n - 1 = 2(3k+1)$. If $r = 4$, then $n - 1 = 3(2k+1)$ and $n = 2(3k+2)$. If $r = 5$, then $n + 1 = 6(k+1)$. In each case the product has a factor of 6, or a factor of 2 and a factor of 3 in different terms, so $6 \mid n^3 - n$.

**11.** If $n$ is odd, $n^2 = 4k + 1$ by Exercise 9, so $n^2 + 2 = 4k + 3$. Squares have the form $4k$ or $4k + 1$, so $4k + 3$ is not a square.

**12.** Write $a = 7s + 3$ and $b = 7t + 5$. Then $a + b = 7(s + t) + 8 = 7(s + t + 1) + 1$, and $0 \le 1 < 7$.
```

```{admonition} Solutions to Conceptual Understanding
:class: dropdown
**13.** False. $a = 11$, $b = 12$ gives $r = 11$, which is more than $b/2 = 6$.

**14.** Let $a = 7$, $b = 5$. Then $7 = 1\cdot 5 + 2$ and also $7 = 2\cdot 5 + (-3)$, both with $|r| < 5$. Without $r \ge 0$ the pair is not unique.

**15.** Conjecture: a square leaves remainder 0, 1, or 4 when divided by 8. Check $n=0,\dots,7$: squares $0,1,4,9,16,25,36,49$ with remainders $0,1,4,1,0,1,4,1$. A table of eight cases shows the pattern but does not prove it for all integers; a proof splits $n$ into the classes $n = 8k + r$ for $r = 0, \dots, 7$.
```

```{admonition} Hints for Python, Visualization, and Challenge problems
:class: dropdown
**16.** For $b < 0$ use `r = a % (-b)` and `q = (a - r) // b`.

**17.** Count with `eq["weekday"].value_counts()` and `eq["hour"].value_counts()`, and compare with `check.dt.day_of_week`. Our run gives:

<!-- output: ex17 -->
```text
busiest weekday: Wed 4495 | busiest UTC hour: 23 1318
without the busiest day, busiest weekday: Sun 4284
```

**18.** Use `np.bincount(ids % m, minlength=m)` and compute `max/min`. Our run gives:

<!-- output: ex18 -->
```text
m =  6: loads [50, 51, 51, 43, 51, 54]  max/min = 1.26
m =  7: loads [44, 39, 49, 33, 47, 41, 47]  max/min = 1.48
m =  8: loads [40, 39, 33, 44, 46, 28, 33, 37]  max/min = 1.64
m =  9: loads [40, 42, 36, 28, 31, 37, 25, 29, 32]  max/min = 1.68
m = 10: loads [27, 38, 25, 27, 36, 27, 34, 22, 30, 34]  max/min = 1.73
```

With only 300 ids the ranking is driven by chance; a different sample of ids could order the moduli differently.

**19.** Python's `%` with a negative divisor gives values in $(-7, 0]$, so the second curve is the first shifted down by 7 wherever it is nonzero.

**20.** Write $u = 4m$. Then $u \bmod 8$ is $0$ (if $m$ is even) or $4$ (if $m$ is odd), so only two shards are used. A modulus coprime to 4, such as 7 or 9, uses all of its shards.

**21.** Among $n, n+1, \dots, n + b - 1$ the remainders of $n, n+1, \dots$ are consecutive residues that cover each class $0, \dots, b-1$ exactly once, so exactly one is $0$. For the folds, the sizes are $\lfloor n/b \rfloor$ or $\lceil n/b \rceil$.
```

## 1.2.9 Summary

The **Division Algorithm** says that for integers $a$ and $b \neq 0$ there is exactly one pair $(q, r)$ with $a = qb + r$ and $0 \le r < |b|$. We proved existence with the Well-Ordering Principle, by taking the smallest nonnegative value of $a - xb$, and uniqueness by showing that two representations differ by a multiple of $b$ smaller than $b$ in size. Divisibility is the special case $r = 0$. Splitting the integers into remainder classes gives a method of proof by cases, which we used to show that squares leave remainder 0 or 1 modulo 3. In Python, `//` and `%` implement the algorithm for positive divisors, but `divmod` can return a negative remainder when the divisor is negative. We used remainders to build hour-of-day and weekday columns from the raw timestamps of 29,336 real earthquakes, which exposed a burst of aftershocks and the working hours of mining explosions, and to assign rows to folds and shards. We saw that a shard rule can leave servers idle when the divisor shares a factor with the data.

```{admonition} Say it out loud
:class: note
In 60 seconds, explain to a classmate *why the remainder in the Division Algorithm has to be nonnegative and less than $|b|$*, using $a = 7$, $b = 5$ to show what goes wrong if we drop either condition. Practice saying "$a$ equals $q$ times $b$ plus $r$, where $r$ is at least zero and less than the absolute value of $b$."
```

*Parallel reading:* Burton, *Elementary Number Theory*, Section 2.2 (The Division Algorithm); Rosen, *Elementary Number Theory and Its Applications*, Section 1.2 (Divisibility) and Section 4.4 (Computer file storage and hashing functions) for the sharding example.
