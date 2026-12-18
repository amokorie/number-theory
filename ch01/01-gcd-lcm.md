# 1.1 GCD and LCM

Two pipeline jobs run every 6 and every 8 minutes. When do they next start in the same minute? An image is 1366 × 768 pixels. What is its aspect ratio in lowest terms? Both questions ask about integers that divide other integers, and both are answered by the **greatest common divisor** and the **least common multiple**. In this lecture we define divisibility carefully, prove the facts we need, learn to compute gcds and lcms by hand, and then let Python do it for whole columns of data.

**Contents**

- 1.1.1 Why divisibility?
- 1.1.2 Divisibility: definition and basic properties
- 1.1.3 Greatest common divisor
- 1.1.4 Least common multiple
- 1.1.5 Do it by hand
- 1.1.6 Counterexamples and flawed proofs
- 1.1.7 Now do it in Python
- 1.1.8 Data science connection
- 1.1.9 Exercises
- 1.1.10 Summary

```{admonition} Objectives for this lecture
**You will understand:**

- that $a \mid b$ is a statement about whether an integer multiplier exists ($b = ac$), not about a fraction;
- that a nonzero integer has only finitely many divisors, which is why a *greatest* common divisor always exists;
- that the gcd and the lcm answer two different questions: the gcd is the largest size that fits evenly into both numbers, and the lcm is the first point where both numbers' multiples meet. They are linked by $\gcd(a,b)\cdot\operatorname{lcm}(a,b)=|ab|$;
- that one counterexample disproves a claim, while a table of examples, or a computer check, only gives evidence;
- that reducing a ratio to lowest terms and lining up repeating jobs are both gcd and lcm questions.

**You will be able to:**

- state the definitions of *divides*, *common divisor*, *gcd*, *lcm*, and *relatively prime* using correct symbols;
- list the divisors of an integer and find the gcd and lcm of two small integers by listing and by prime factorization, then check your answer with $\gcd\cdot\operatorname{lcm}=|ab|$;
- prove that divisibility is transitive, that a common divisor divides every linear combination $bx+cy$, and that a divisor cannot exceed the number it divides;
- disprove a false divisibility claim with a counterexample, and point to the exact step where an invalid proof breaks;
- use `math.gcd`, `math.lcm`, `np.gcd`, and `np.lcm` to reduce every image's aspect ratio in a DataFrame and to compute a job schedule's hyperperiod.
```

## 1.1.1 Why divisibility?

Here are three questions that look unrelated.

1. A data engineer schedules four jobs with periods of 6, 8, 9, and 10 minutes. After how many minutes do all four start together again?
2. A photo dataset stores `width` and `height` for each image. How can we label each image's shape (16:9, 4:3, and so on) when the sizes are not exactly standard?
3. A dataset has 1,260 rows. Which numbers of equal-sized batches divide it with nothing left over?

Each one is a question about divisors and multiples. Before we can answer them reliably, we need a precise language, and that language starts with one definition.

## 1.1.2 Divisibility: definition and basic properties

```{admonition} Definition 1.1.1 (Divisibility)
Let $a$ and $b$ be integers with $a \neq 0$. We say that **$a$ divides $b$**, and write $a \mid b$, if there exists an integer $c$ such that

$$b = ac.$$

In that case $a$ is a **divisor** (or **factor**) of $b$, and $b$ is a **multiple** of $a$. If no such integer $c$ exists, we write $a \nmid b$.
```

**Example 1.1.1.** $3 \mid 18$ because $18 = 3 \cdot 6$. Also $-5 \mid 90$ because $90 = (-5)(-18)$. And $7 \mid 0$ because $0 = 7 \cdot 0$. But $5 \nmid 17$: the multiples of 5 near 17 are 15 and 20, and neither is 17.

**Example 1.1.2.** The positive divisors of 36 are 1, 2, 3, 4, 6, 9, 12, 18, and 36. Every one of them also has a negative partner, so the full set of divisors of 36 is $\{\pm1, \pm2, \pm3, \pm4, \pm6, \pm9, \pm12, \pm18, \pm36\}$.

```{admonition} Common Mistakes
:class: warning
**"$a \mid b$ means $a/b$ is a whole number."** It is the other way round: $a \mid b$ means $b/a$ is a whole number. Say it in words: "$a$ divides $b$" means $a$ goes into $b$ evenly.

**"Zero divides everything."** Definition 1.1.1 requires $a \neq 0$. The statement $0 \mid b$ would require $b = 0 \cdot c = 0$, so it only makes sense for $b = 0$, and we do not use it. The other direction is fine: **every** nonzero integer divides 0.

**"$a \mid b$ and $b \mid a$ means $a = b$."** Not quite; see Theorem 1.1.4 below.
```

We now prove the basic properties. Read each proof slowly: they are our first examples of the **direct proof** method, where we unfold the definition, do some algebra, and fold the definition back up.

```{admonition} Theorem 1.1.2 (Transitivity)
If $a \mid b$ and $b \mid c$, then $a \mid c$.
```

*Two-column proof.* Assume $a \mid b$ and $b \mid c$. Prove $a \mid c$.

| Step | Statement | Reason |
|---|---|---|
| 1 | $a \mid b$ | Given |
| 2 | $b \mid c$ | Given |
| 3 | $b = ae$ for some integer $e$ | Step 1, definition of divides |
| 4 | $c = bf$ for some integer $f$ | Step 2, definition of divides |
| 5 | $c = (ae)f$ | Substitute Step 3 into Step 4 |
| 6 | $c = a(ef)$ | Associativity of multiplication |
| 7 | $ef$ is an integer | Products of integers are integers |
| 8 | $a \mid c$ | Steps 6 and 7, definition of divides $\blacksquare$ |

```{admonition} Theorem 1.1.3 (Divisibility of linear combinations)
If $a \mid b$ and $a \mid c$, then $a \mid (bx + cy)$ for all integers $x$ and $y$.
```

*Two-column proof.* Assume $a \mid b$ and $a \mid c$. Prove $a \mid (bx + cy)$ for all integers $x, y$.

| Step | Statement | Reason |
|---|---|---|
| 1 | $b = ae$ and $c = af$ for integers $e, f$ | Given, definition of divides |
| 2 | $bx + cy = aex + afy$ | Substitute Step 1 |
| 3 | $bx + cy = a(ex + fy)$ | Factor out $a$ (distributive law) |
| 4 | $ex + fy$ is an integer | Sums and products of integers are integers |
| 5 | $a \mid (bx + cy)$ | Steps 3 and 4, definition of divides $\blacksquare$ |

This theorem will return again and again. In words: *a common divisor of $b$ and $c$ divides every combination of them.* For example, $3 \mid 21$ and $3 \mid 12$, so $3 \mid (5\cdot 21 - 2 \cdot 12) = 81$.

Next we prove a fact about size. A divisor cannot be bigger than the number it divides (unless that number is zero).

```{admonition} Theorem 1.1.4 (Divisors are not larger)
Let $a, b$ be integers with $a \mid b$.

1. If $b \neq 0$, then $|a| \le |b|$.
2. If also $b \mid a$, then $a = \pm b$.
```

*Proof.* (1) Write $b = ac$. Since $b \neq 0$, we have $c \neq 0$, so $|c| \ge 1$ because $c$ is a nonzero integer. Then $|b| = |a||c| \ge |a|$.

(2) Suppose $a \mid b$ and $b \mid a$. Since $b \mid a$, Definition 1.1.1 gives $b \neq 0$. Write $b = ac$ and $a = bd$. Then $b = ac = bdc$, and dividing by $b \neq 0$ gives $dc = 1$. The only integer solutions of $dc = 1$ are $d = c = 1$ and $d = c = -1$. So $a = \pm b$. $\blacksquare$

Part (1) is what makes the next definition legitimate: a nonzero integer has only *finitely many* divisors, because every divisor lies between $-|b|$ and $|b|$.

## 1.1.3 Greatest common divisor

```{admonition} Definition 1.1.5 (Greatest common divisor)
Let $a$ and $b$ be integers, not both zero. The **greatest common divisor** of $a$ and $b$, written $\gcd(a, b)$, is the largest integer $d$ such that $d \mid a$ and $d \mid b$.
```

Why does this definition make sense? A number that divides both $a$ and $b$ is a **common divisor**. The number 1 is always a common divisor, so the set of common divisors is nonempty. By Theorem 1.1.4, if (say) $a \neq 0$ then every common divisor is at most $|a|$. A nonempty set of integers that is bounded above has a largest element, so the gcd exists and $\gcd(a,b) \ge 1$.

**Example 1.1.3.** Find $\gcd(12, 30)$ by listing.

- Positive divisors of 12: 1, 2, 3, 4, 6, 12.
- Positive divisors of 30: 1, 2, 3, 5, 6, 10, 15, 30.
- Common divisors: 1, 2, 3, 6. The largest is 6.

So $\gcd(12, 30) = 6$.

**Example 1.1.4 (negatives and zero).** Because $d \mid a$ exactly when $d \mid -a$, the signs of $a$ and $b$ do not matter: $\gcd(-8, 36) = \gcd(8, 36) = 4$. And since every nonzero integer divides 0, $\gcd(0, 5) = 5$. In general

$$\gcd(a, b) = \gcd(|a|, |b|), \qquad \gcd(a, 0) = |a| \quad (a \neq 0).$$

The symbol $\gcd(0,0)$ is undefined, because every integer divides 0 and there is no largest one.

```{admonition} Definition 1.1.6 (Relatively prime)
Integers $a$ and $b$ are **relatively prime** if $\gcd(a, b) = 1$.
```

For example, $\gcd(35, 18) = 1$: the divisors of 35 are 1, 5, 7, 35 and the divisors of 18 are 1, 2, 3, 6, 9, 18, and the only common one is 1. Note that 35 and 18 are relatively prime even though neither is prime. "Relatively prime" is a statement about a *pair*.

## 1.1.4 Least common multiple

```{admonition} Definition 1.1.7 (Least common multiple)
Let $a$ and $b$ be nonzero integers. The **least common multiple** of $a$ and $b$, written $\operatorname{lcm}(a, b)$, is the smallest **positive** integer $m$ such that $a \mid m$ and $b \mid m$.
```

This is well defined by the **Well-Ordering Principle** (every nonempty set of positive integers has a smallest element): the positive integer $|ab|$ is a common multiple of $a$ and $b$, so the set of positive common multiples is nonempty, and therefore has a smallest member.

**Example 1.1.5.** Find $\operatorname{lcm}(12, 30)$.

- Positive multiples of 30: 30, 60, 90, ...
- Is 30 a multiple of 12? $30 = 12 \cdot 2.5$, no. Is 60? $60 = 12 \cdot 5$, yes.

So $\operatorname{lcm}(12, 30) = 60$.

**A relationship worth noticing.** For these numbers, $\gcd(12, 30)\cdot\operatorname{lcm}(12, 30) = 6 \cdot 60 = 360 = 12 \cdot 30$. This is not an accident. The general fact

$$\gcd(a, b)\cdot \operatorname{lcm}(a, b) = |ab|$$

is true for all nonzero integers, and we will prove it in Lecture 1.4. For now, use it as a way to **check** your work, and see Exercise 15 for a numerical experiment.

## 1.1.5 Do it by hand

When the numbers are too big to list divisors comfortably, we can use **prime factorization**. (We assume for now that every integer greater than 1 factors into primes; Module 2 proves this carefully, along with the fact that the factorization is unique.)

**Recipe.** Write each number as a product of prime powers. Then

- $\gcd$ takes each prime to the **smaller** of its two exponents;
- $\operatorname{lcm}$ takes each prime to the **larger** of its two exponents.

**Example 1.1.6.** Find $\gcd(48, 180)$ and $\operatorname{lcm}(48, 180)$.

First factor: $48 = 2^4 \cdot 3$ and $180 = 2^2 \cdot 3^2 \cdot 5$.

| prime | exponent in 48 | exponent in 180 | min (gcd) | max (lcm) |
|---|---|---|---|---|
| 2 | 4 | 2 | 2 | 4 |
| 3 | 1 | 2 | 1 | 2 |
| 5 | 0 | 1 | 0 | 1 |

So $\gcd(48,180) = 2^2 \cdot 3 = 12$ and $\operatorname{lcm}(48,180) = 2^4 \cdot 3^2 \cdot 5 = 720$.

*Check:* $\gcd \cdot \operatorname{lcm} = 12 \cdot 720 = 8640$ and $48 \cdot 180 = 8640$. ✓

**Example 1.1.7 (more than two numbers).** The same idea works for three or more numbers. For the job schedule in Section 1.1.1, the periods are 6, 8, 9, 10. Factor: $6 = 2\cdot 3$, $8 = 2^3$, $9 = 3^2$, $10 = 2 \cdot 5$. Take the largest exponent of each prime: $2^3$, $3^2$, $5^1$. So

$$\operatorname{lcm}(6, 8, 9, 10) = 2^3 \cdot 3^2 \cdot 5 = 360.$$

All four jobs start together every 360 minutes, that is, every 6 hours.

**Quick Check 1.** Without writing anything down: is $\gcd(14, 21) = 7$? What is $\operatorname{lcm}(14,21)$?

**Quick Check 2.** True or false: if $a \mid b$ (with $a, b$ positive), then $\gcd(a, b) = a$.

```{admonition} Answers to Quick Checks
:class: dropdown
**1.** Yes: the divisors of 14 are 1, 2, 7, 14 and of 21 are 1, 3, 7, 21; the largest common one is 7. And $\operatorname{lcm}(14,21) = 14\cdot 21/7 = 42$.

**2.** True. Every divisor of $a$ is a common divisor of $a$ and $b$ (by transitivity), and no common divisor can exceed $a$ itself. So the largest common divisor is $a$.
```

## 1.1.6 Counterexamples and flawed proofs

A good mathematician learns to ask: *is this statement actually true?* There are two ways to test a statement. If you believe it, you prove it. If you doubt it, you look for a **counterexample**: one specific case where the hypotheses hold but the conclusion fails. One counterexample is enough to disprove a statement; no number of examples is enough to prove one.

**Example 1.1.8.** *Claim: if $a \mid bc$, then $a \mid b$ or $a \mid c$.*

This sounds reasonable, and it is true when $a$ is prime (Module 2 proves this). But in general it is **false**. Take $a = 6$, $b = 4$, $c = 3$. Then $bc = 12$ and $6 \mid 12$, but $6 \nmid 4$ and $6 \nmid 3$. The claim is disproved.

**Example 1.1.9.** *Claim: if $a \mid c$ and $b \mid c$, then $ab \mid c$.*

Take $a = 4$, $b = 6$, $c = 12$. Then $4 \mid 12$ and $6 \mid 12$, but $ab = 24$ and $24 \nmid 12$. The claim is false. (It becomes true if $\gcd(a, b) = 1$; we will see why in Lecture 1.4.)

Now a different skill: **checking an argument**. Here is a "proof" of the false claim in Example 1.1.9. Find the step that fails.

> *Attempted proof.* Suppose $a \mid c$ and $b \mid c$. Then $c = ak$ and $c = bm$ for integers $k, m$. Multiplying the two equations, $c^2 = ab\,km$. So $ab \mid c^2$. Dividing both sides by $c$, we get $ab \mid c$.

```{admonition} Where is the error?
:class: dropdown
The first three steps are correct: $ab \mid c^2$ is true. The last step is the problem. From $ab \mid c^2$ we cannot "divide both sides by $c$" and conclude $ab \mid c$. Check with the counterexample: $a=4$, $b=6$, $c=12$ gives $24 \mid 144$, which is true, but $24 \nmid 12$. Cancelling a common factor from *both sides of an equation* is allowed; cancelling it from *a divisibility statement* is not.
```

## 1.1.7 Now do it in Python

We now check our hand computations with Python. First, gcd and lcm written *directly from the definitions*, so that the code mirrors the mathematics.

```python
import math

def divisors(n):
    n = abs(n)
    return [d for d in range(1, n + 1) if n % d == 0]

def gcd_by_definition(a, b):
    """Largest common divisor, found by listing (a, b not both 0)."""
    if a == 0 and b == 0:
        raise ValueError("gcd(0, 0) is undefined")
    if a == 0: return abs(b)
    if b == 0: return abs(a)
    common = set(divisors(a)) & set(divisors(b))
    return max(common)

def lcm_by_definition(a, b):
    """Smallest positive common multiple, found by searching multiples."""
    a, b = abs(a), abs(b)
    m = a
    while m % b != 0:
        m += a
    return m

for a, b in [(12, 30), (-8, 36), (0, 5), (48, 180), (35, 18)]:
    g = gcd_by_definition(a, b)
    print(f"gcd({a},{b}) = {g}   built-in agrees: {g == math.gcd(a, b)}")
print("lcm(12,30) =", lcm_by_definition(12, 30), "  lcm(48,180) =", lcm_by_definition(48, 180))
```

Running this prints

<!-- output: definitions -->
```text
gcd(12,30) = 6   built-in agrees: True
gcd(-8,36) = 4   built-in agrees: True
gcd(0,5) = 5   built-in agrees: True
gcd(48,180) = 12   built-in agrees: True
gcd(35,18) = 1   built-in agrees: True
lcm(12,30) = 60   lcm(48,180) = 720
```

These match Examples 1.1.3, 1.1.4, 1.1.5, and 1.1.6. In practice, use the built-ins `math.gcd` and `math.lcm`; they are fast and work for very large integers. Our definition-based versions are for understanding, not speed.

**Testing a conjecture.** Python can test the relationship $\gcd(a,b)\cdot\operatorname{lcm}(a,b) = ab$ on thousands of cases:

```python
bad = [(a, b) for a in range(1, 200) for b in range(1, 200)
       if math.gcd(a, b) * math.lcm(a, b) != a * b]
print("counterexamples to gcd*lcm = ab among 1..199:", bad)
```

The output is

<!-- output: gcd_lcm_identity -->
```text
counterexamples to gcd*lcm = ab among 1..199: []
```

That is, no counterexamples among 39,601 pairs. This is strong *evidence*, but it is not a proof.

**Hunting for counterexamples.** The same technique finds counterexamples to false claims:

```python
found = [(a, b, c) for a in range(2, 13) for b in range(1, 13) for c in range(1, 13)
         if (b * c) % a == 0 and b % a != 0 and c % a != 0]
print("first counterexamples (a, b, c):", found[:4])
```

This prints

<!-- output: counterexamples -->
```text
first counterexamples (a, b, c): [(4, 2, 2), (4, 2, 6), (4, 2, 10), (4, 6, 2)]
```

The first triple is a counterexample to Example 1.1.8's claim: $4 \mid 2\cdot 2$, yet $4 \nmid 2$. Code found a counterexample faster than we did, but to *explain* why such counterexamples exist you still need mathematics.

## 1.1.8 Data science connection

Both of the opening data questions are now answerable.

**Aspect ratios in real image data.** The file `aic_artwork_images.xlsx` holds the pixel sizes of 300 digital images of public-domain artworks, taken from the Art Institute of Chicago's public API (data licensed CC0; accessed December 17, 2026; the `source` sheet gives the exact query). Columns: `artwork_id`, `year` (negative means BCE), `width`, `height`. This is real data, not simulated.

An image's shape is the ratio $w : h$ reduced to lowest terms, which means dividing both by $\gcd(w, h)$. NumPy's `np.gcd` works on whole columns at once.

```python
import numpy as np
import pandas as pd

img = pd.read_excel("../data/aic_artwork_images.xlsx", sheet_name="images")
g = np.gcd(img["width"], img["height"])
img["gcd"] = g
img["ar_w"] = img["width"] // g
img["ar_h"] = img["height"] // g
img["aspect"] = img["ar_w"].astype(str) + ":" + img["ar_h"].astype(str)

print("images:", len(img))
print(img["aspect"].value_counts().head(6).to_string())
print("distinct reduced ratios:", img["aspect"].nunique())
print("images whose sides are relatively prime (gcd = 1):", int((g == 1).sum()))
```

Output:

<!-- output: aspect_exact -->
```text
images: 300
aspect
3:4          6
4:5          4
1:1          3
1783:2250    2
1489:2250    2
4:3          2
distinct reduced ratios: 283
images whose sides are relatively prime (gcd = 1): 133
```

This is what real data looks like. The 300 images reduce to 283 *different* exact ratios, and in 133 of them the width and height are relatively prime, so the "reduced" ratio is the image size itself (for example $1783 : 2250$). Scans of paintings are cropped to the object, not to a camera's standard frame, so exact reduction rarely lands on a tidy ratio.

The images with the largest gcd are the ones that *do* reduce cleanly:

<!-- output: gcd_summary -->
```text
 artwork_id  width  height  gcd aspect
     109819   6578    6578 6578    1:1
     181145   5792    5792 5792    1:1
     185963   4080    4080 4080    1:1
      64339   3933   11799 3933    1:3
     102611   5792    8688 2896    2:3
```

Notice artwork 64339: $11799 = 3 \cdot 3933$, so $3933 \mid 11799$ and the gcd is the width itself. Whenever $a \mid b$ we get $\gcd(a, b) = |a|$, (try proving this: it follows from Theorem 1.1.4).

**Exact versus approximate.** A data scientist who needs shape labels (for example, to batch images for a model that expects one shape) uses a tolerance rather than exact reduction. The script compares each $w/h$ with eight standard shapes and keeps those within 1%:

<!-- output: aspect_nearest -->
```text
within 1% of a standard shape: 84 of 300
nearest
4:5     21
5:4     17
4:3     13
3:4     13
2:3      7
1:1      6
3:2      5
16:9     2
exactly a standard shape (rel_err = 0): 18
```

Only 18 images are *exactly* a standard shape, but 84 are within 1% of one. The gcd answers an exact question ("what is this ratio in lowest terms?"); the tolerance answers an approximate one ("which standard shape is this closest to?"). Knowing which question you are asking is part of the data work.

**Job schedules (illustrative).** The next example uses four made-up job periods to show the idea; it is not a dataset. Jobs with periods $p_1, \dots, p_k$ all start in the same minute again after $\operatorname{lcm}(p_1, \dots, p_k)$ minutes, called the **hyperperiod**.

```python
import math
periods = {"ingest": 6, "clean": 8, "features": 9, "report": 10}   # minutes
hyper = math.lcm(*periods.values())
print("hyperperiod (minutes):", hyper, "=", hyper // 60, "hours")

minutes = np.arange(1440)                      # one day, in minutes
runs = np.array([(minutes % p == 0) for p in periods.values()])
print("minutes when ALL four jobs start:", minutes[runs.all(axis=0)].tolist())
print("minutes when at least two jobs start together:", int((runs.sum(axis=0) >= 2).sum()))
```

Output:

<!-- output: hyperperiod -->
```text
hyperperiod (minutes): 360 = 6 hours
minutes when ALL four jobs start: [0, 360, 720, 1080]
minutes when at least two jobs start together: 168
```

This matches Example 1.1.7: all four jobs collide every 360 minutes, which is four times in a day. Smaller collisions happen too: any two jobs start together at every multiple of their own lcm, for example jobs with periods 6 and 8 at every multiple of 24 minutes. An engineer who wants to spread the load can look for periods whose lcm is large; two periods that are relatively prime have the largest possible lcm, their product.

![gcd of image sides, and job start times](figures/fig_1_1_aspect_jobs.png)

*Figure 1.1. Left: distribution of $\gcd(\text{width}, \text{height})$ for the 300 Art Institute of Chicago images (log scale); most gcds are tiny. Right: start times of the four illustrative jobs over six hours; the dashed line marks the hyperperiod.*

**Looking ahead.** Computing $\gcd(a, b)$ by listing all divisors is far too slow for large numbers. In Lecture 1.2 we prove the Division Algorithm, and in Lecture 1.3 we use it to build **Euclid's Algorithm**, which finds gcds for numbers with hundreds of digits in a fraction of a second.

## 1.1.9 Exercises

### Quick Check

1. List all positive divisors of 36.
2. Is $-4 \mid 28$? Is $4 \mid -28$?
3. What is $\gcd(0, -9)$?
4. True or false: if $\gcd(a, b) = 1$ then at least one of $a, b$ is prime.
5. What is $\operatorname{lcm}(7, 9)$, and how is it related to 7 and 9?

### Basic Practice

6. Find $\gcd(84, 126)$ and $\operatorname{lcm}(84, 126)$ using prime factorization. Verify with $\gcd\cdot\operatorname{lcm} = |ab|$.
7. Find $\gcd(-45, 75)$ and $\operatorname{lcm}(-45, 75)$.
8. Find all positive integers $d$ such that $d \mid 24$ and $d \mid 36$.
9. Prove: if $a \mid b$, then $a \mid bc$ for every integer $c$.

### Intermediate Practice

10. Prove: if $a \mid b$ and $c \mid d$ (all nonzero), then $ac \mid bd$.
11. Prove: if $a \mid b$ and $a \mid (b + c)$, then $a \mid c$. (Hint: write $c$ as a combination of $b$ and $b + c$.)
12. Three jobs run every 4, 6, and 10 minutes. When do they first all start together again?

### Conceptual Understanding

13. **Valid or invalid?** A student writes: "Since $\gcd(12, 18) = 6$ and $\gcd(12, 30) = 6$, we have $18 = 30$." Is the reasoning valid? What is wrong with it? Give two different numbers $b \neq c$ with $\gcd(12, b) = \gcd(12, c)$.
14. **Counterexample or proof?** For each claim, either prove it or give a counterexample.
   - (a) If $a \mid c$ and $b \mid c$ and $\gcd(a,b)=1$, then $ab \mid c$. *(Try small cases to decide whether to expect a proof. We prove this in Lecture 1.4; for now, gather evidence only.)*
   - (b) If $a \mid b^2$, then $a \mid b$.
   - (c) If $a \mid b$ and $a \nmid c$, then $a \nmid (b + c)$.
15. **Is it true?** State a conjecture about $\gcd(a, b)\cdot\operatorname{lcm}(a, b)$ and $ab$, test it on at least five pairs by hand, and explain in two sentences why a table of examples does not prove it.

### Python Practice

16. Use `np.lcm` on the `width` and `height` columns of `aic_artwork_images.xlsx` to find the image with the largest lcm of its two sides. Check your answer with $\gcd\cdot\operatorname{lcm} = wh$. What does that lcm mean for tiling copies of the image into a square?
17. Add a fifth job with period 7 minutes to the `periods` dictionary. What is the new hyperperiod, and how many times per day do all five jobs start together? Explain why the answer changed by exactly a factor of 7.
18. Write `gcd_list(nums)` that returns the gcd of a list of integers using only `math.gcd` and a loop. Test it on `[84, 126, 210]` and compare with `math.gcd(*nums)`.

### Visualization Practice

19. Using `aic_artwork_images.xlsx`, make a bar chart of how many images fall within 1% of each standard shape, plus one bar for "no standard shape". Then make a second chart with a 3% tolerance. Write two sentences on how the choice of tolerance changes the story.

### Challenge

20. Prove: $\gcd(a, b) = \gcd(a, b - a)$. (Hint: show that the pairs $(a, b)$ and $(a, b-a)$ have exactly the same set of common divisors, using Theorem 1.1.3 twice.) Then use it to compute $\gcd(1071, 462)$ by repeatedly subtracting; this is the idea behind Euclid's Algorithm.
21. A web client sends a heartbeat every 12 seconds and a second client every 18 seconds, both starting at time 0. Find the first time $t > 0$ they send together, and the number of joint heartbeats in one hour. Explain your answer using the lcm.

### Hints and Solutions

```{admonition} Solutions to Quick Check
:class: dropdown
1. 1, 2, 3, 4, 6, 9, 12, 18, 36.
2. Yes to both: $28 = (-4)(-7)$ and $-28 = 4 \cdot (-7)$.
3. 9.
4. False. $\gcd(8, 15) = 1$ and neither 8 nor 15 is prime.
5. $\operatorname{lcm}(7,9) = 63 = 7 \cdot 9$, because 7 and 9 are relatively prime.
```

```{admonition} Solutions to Basic Practice
:class: dropdown
**6.** $84 = 2^2\cdot 3\cdot 7$ and $126 = 2\cdot 3^2 \cdot 7$. So $\gcd = 2\cdot 3\cdot 7 = 42$ and $\operatorname{lcm} = 2^2\cdot 3^2\cdot 7 = 252$. Check: $42 \cdot 252 = 10584 = 84 \cdot 126$.

**7.** Signs do not matter for gcd: $\gcd(-45, 75) = \gcd(45, 75) = 15$ (since $45 = 3^2\cdot 5$, $75 = 3\cdot 5^2$). The lcm is the smallest *positive* common multiple: $3^2 \cdot 5^2 = 225$.

**8.** These are the common divisors of 24 and 36, which are exactly the positive divisors of $\gcd(24, 36) = 12$: 1, 2, 3, 4, 6, 12.

**9.** Since $a \mid b$, write $b = ae$. Then $bc = a(ec)$ and $ec$ is an integer, so $a \mid bc$.
```

```{admonition} Solutions to Intermediate Practice
:class: dropdown
**10.** Write $b = ae$ and $d = cf$. Then $bd = (ae)(cf) = (ac)(ef)$ with $ef$ an integer, so $ac \mid bd$.

**11.** We have $c = (b + c) - b = (b+c)\cdot 1 + b \cdot (-1)$. Since $a$ divides both $b + c$ and $b$, Theorem 1.1.3 says $a$ divides this combination, so $a \mid c$.

**12.** $4 = 2^2$, $6 = 2 \cdot 3$, $10 = 2 \cdot 5$. Largest exponents: $2^2, 3, 5$. So $\operatorname{lcm} = 60$: they first all start together after 60 minutes.
```

```{admonition} Solutions to Conceptual Understanding
:class: dropdown
**13.** Invalid. Equal gcds with a third number do not make two numbers equal: $\gcd(12, 18) = \gcd(12, 30) = 6$ but $18 \neq 30$. Another pair: $\gcd(12, 5) = \gcd(12, 7) = 1$. The error is treating "has the same gcd with 12" as "is the same number".

**14.** (a) Evidence: it holds for $(a,b,c) = (4, 9, 36)$, $(3,5,30)$. It is true, and we prove it in Lecture 1.4. (b) False: $a = 4$, $b = 2$ gives $4 \mid 4$ but $4 \nmid 2$. (c) True. Proof: suppose $a \mid (b+c)$. Since $a \mid b$, Theorem 1.1.3 gives $a \mid (b+c) - b = c$, contradicting $a \nmid c$.

**15.** Conjecture: $\gcd(a,b)\cdot\operatorname{lcm}(a,b)=|ab|$. Examples: $(4,6)$: $2\cdot 12 = 24$; $(5,7)$: $1\cdot 35$; $(8,12)$: $4 \cdot 24 = 96$; $(9, 15)$: $3\cdot 45 = 135$; $(10, 25)$: $5 \cdot 50 = 250$. All agree. A table cannot prove it because it covers only finitely many of the infinitely many pairs; a proof has to handle every pair at once.
```

```{admonition} Hints for Python and Challenge problems
:class: dropdown
**16.** `np.lcm(img["width"], img["height"])` returns a column; use `.idxmax()` to find the row. The script gives:

<!-- output: ex16 -->
```text
artwork 14655: 19848 x 24629, gcd = 1, lcm = 488836392
gcd*lcm == w*h for every image: True
```

Because the sides are relatively prime, the lcm is the full product $wh$: you would need 24,629 copies across and 19,848 copies down before a grid of copies first forms a square.

**17.** The new hyperperiod is $\operatorname{lcm}(6,8,9,10,7)=2520$; the factor of 7 appears because 7 is relatively prime to 360.

**18.** Start with `g = 0`, then for each `x` set `g = math.gcd(g, x)` (since $\gcd(0, x) = |x|$).

**19.** Label each image with its nearest shape when the relative error is at most the tolerance, and with "none" otherwise; then use `value_counts()` and `plot.bar`. The counts are:

<!-- output: ex19 -->
```text
tolerance 1%: {'none': 216, '4:5': 21, '5:4': 17, '4:3': 13, '3:4': 13, '2:3': 7, '1:1': 6, '3:2': 5, '16:9': 2}
tolerance 3%: {'none': 124, '4:5': 47, '3:4': 28, '4:3': 27, '5:4': 24, '2:3': 22, '3:2': 15, '1:1': 8, '16:9': 5}
```

Tripling the tolerance more than doubles the number of labelled images (84 to 176), so the "shape mix" of a dataset depends on a choice the analyst makes, not only on the data.

**20.** If $d \mid a$ and $d \mid b$, then $d \mid (b - a)$ by Theorem 1.1.3. Conversely, if $d \mid a$ and $d \mid (b - a)$, then $d \mid a + (b - a) = b$. So both pairs have the same common divisors, hence the same greatest one. Then $\gcd(1071, 462) = \gcd(462, 609) = \dots = 21$.

**21.** $\operatorname{lcm}(12, 18) = 36$ seconds. In 3600 seconds they coincide at $t = 0, 36, \dots, 3600$, so $3600/36 = 100$ times after time 0 (101 including time 0).
```

## 1.1.10 Summary

A nonzero integer $a$ **divides** $b$ when $b = ac$ for some integer $c$. Divisibility is transitive, and a common divisor of $b$ and $c$ divides every combination $bx + cy$. A nonzero integer has only finitely many divisors, so the **greatest common divisor** $\gcd(a,b)$ exists whenever $a$ and $b$ are not both zero, and the **least common multiple** exists by the Well-Ordering Principle. We compute both by listing, or from prime factorizations by taking minimum or maximum exponents, and we check with $\gcd(a,b)\operatorname{lcm}(a,b) = |ab|$. A single counterexample disproves a claim, while checking many cases only gives evidence. In Python, `math.gcd`, `math.lcm`, `np.gcd`, and `np.lcm` apply these ideas to single numbers or to entire DataFrame columns, which is how we reduced aspect ratios and found a pipeline's hyperperiod.

```{admonition} Say it out loud
:class: note
Prepare a 60-second explanation for a classmate: *Why is "if $a \mid bc$ then $a \mid b$ or $a \mid c$" false, and what would you need to assume to make it true?* Use the counterexample $a=6$, $b=4$, $c=3$, and practice saying each symbol in words.
```

*Parallel reading:* Burton, *Elementary Number Theory*, Section 2.3 (The Greatest Common Divisor) and the start of Section 2.4 (for the lcm); Rosen, *Elementary Number Theory and Its Applications*, Section 1.2 (Divisibility) and Section 2.1 (Greatest common divisors).
