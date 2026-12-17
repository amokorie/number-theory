# 7.4 Sums of Five Squares

Lecture 7.3 proved that four squares always suffice if zeros are allowed. So *five* squares with zeros allowed is no news: add a $0^2$. The interesting question is the one the syllabus topic is usually taken to mean: **which integers are sums of five *positive* squares?** Now zeros are forbidden, every one of the five terms must contribute at least $1$, and the smallest possible sum is $5$. This lecture shows that the answer is surprisingly clean: **every integer larger than $33$ is a sum of five positive squares**, and the twelve integers $1, 2, 3, 4, 6, 7, 9, 10, 12, 15, 18, 33$ are the only ones that are not. The proof for $n \ge 170$ is a short, clever use of Lagrange's four-square theorem together with the single number $169 = 13^2$; the finite range $34 \le n \le 169$ is checked by computer. The data application is a dynamic-programming problem: "change-making" with square-valued coins, where Lagrange's theorem says that four coins always suffice, and the five-positive-squares theorem tells us exactly when a total can be split into *exactly five non-empty* square-sized parts.

**Contents**

- 7.4.1 Zeros allowed or not?
- 7.4.2 The five positive squares theorem
- 7.4.3 How sharp is it? Four positive squares and the exceptions
- 7.4.4 Do it by hand
- 7.4.5 Counterexamples and flawed proofs
- 7.4.6 Now do it in Python
- 7.4.7 Data science connection
- 7.4.8 Exercises
- 7.4.9 Summary

```{admonition} Objectives for this lecture
**You will understand:**

- the difference between "a sum of five squares" (zeros allowed, always true) and "a sum of five *positive* squares" (true exactly for $n > 33$ and a few smaller $n$);
- how Lagrange's four-square theorem, applied to $n - 169$, together with the four decompositions $169 = 13^2 = 12^2 + 5^2 = 12^2 + 4^2 + 3^2 = 10^2 + 7^2 + 4^2 + 2^2$, proves the statement for all $n \ge 170$;
- why a finite check by computer is a legitimate part of a proof, and what exactly it covers;
- that the analogous statement for four positive squares has infinitely many exceptions.

**You will be able to:**

- write a given integer as a sum of five positive squares by hand, following the proof;
- explain why $33$ is not a sum of five positive squares, with a congruence argument;
- write a two-column proof of the theorem for $n \ge 170$;
- decide which integers are sums of exactly $k$ positive squares for small $k$ using dynamic programming in Python;
- distinguish a proved statement from a computer-verified one.
```

## 7.4.1 Zeros allowed or not?

**Convention.** In this lecture "a sum of $k$ squares" means $n = x_1^2 + \cdots + x_k^2$ with integers $x_i$ that may be $0$, and "a sum of $k$ **positive** squares" means all $x_i \ge 1$. Lagrange's theorem (Lecture 7.3) gives, immediately, that every positive integer is a sum of five squares (use the four squares plus $0^2$). This is true but dull; the sharper question is the second one. (If the syllabus intends the first meaning, that part is Lecture 7.3, Theorem 7.3.4; the content of this lecture is the positive version.)

Two easy observations frame the problem:

- A sum of five positive squares is at least $1 + 1 + 1 + 1 + 1 = 5$, so $1, 2, 3, 4$ are not sums of five positive squares.
- If $n$ is a sum of $k$ positive squares and $n \ge$ something, we can often *split* a square: $4 = 2^2 = 1 + 1 + 1 + 1$ turns one square into four, and $25 = 5^2 = 3^2 + 4^2$ turns one square into two. Increasing the number of terms is easy for some sizes and impossible for others, which is what the exceptions record.

## 7.4.2 The five positive squares theorem

```{admonition} Lemma 7.4.1 (Four decompositions of 169)
The integer $169 = 13^2$ is a sum of $j$ positive squares for each $j = 1, 2, 3, 4$:

$$169 = 13^2 = 12^2 + 5^2 = 12^2 + 4^2 + 3^2 = 10^2 + 7^2 + 4^2 + 2^2.$$

```

*Proof.* $169$; $144 + 25 = 169$; $144 + 16 + 9 = 169$; $100 + 49 + 16 + 4 = 169$. $\blacksquare$

```{admonition} Theorem 7.4.2 (Five positive squares)
(a) Every integer $n \ge 170$ is a sum of five positive squares.
(b) Every integer $n$ with $34 \le n \le 169$ is a sum of five positive squares. *(Verified by computer, Section 7.4.6; no hand proof is given here.)*
(c) The integers $1, 2, 3, 4, 6, 7, 9, 10, 12, 15, 18, 33$ are **not** sums of five positive squares. *(Part of this is verified by computer; Exercise 22 gives a hand proof for $33$.)*
Hence the sums of five positive squares are exactly the integers $n \ge 5$ other than those twelve.
```

*Two-column proof of (a).* Let $n \ge 170$.

| Step | Statement | Reason |
|---|---|---|
| 1 | $m = n - 169 \ge 1$ | $n \ge 170$ |
| 2 | $m = a^2 + b^2 + c^2 + d^2$ for some integers $a, b, c, d \ge 0$ | Lagrange's four-square theorem (Theorem 7.3.4) |
| 3 | Let $k$ be the number of **nonzero** terms among $a, b, c, d$. Then $1 \le k \le 4$, and $m$ is a sum of $k$ positive squares | $m \ge 1$ so not all four are zero |
| 4 | $169$ is a sum of $5 - k$ positive squares (with $5 - k \in \{1, 2, 3, 4\}$) | Lemma 7.4.1 |
| 5 | Add the representations: $n = m + 169$ is a sum of $k + (5 - k) = 5$ positive squares | Steps 3 and 4 |

The recipe, in words: write $n - 169$ as a sum of four squares, delete the zeros, and then pad with a decomposition of $169$ into exactly as many positive squares as it takes to reach five terms. $\blacksquare$

*Why $169$?* We need a number $c$ that is *simultaneously* a sum of one, two, three and four positive squares. Perfect squares $c = t^2$ are the candidates (for $k = 1$), and one checks that $t = 13$ is the smallest that works for the other three (Exercise 12 asks you to check that $25$ fails). The threshold $170 = 169 + 1$ in (a) is therefore a property of this proof, not of the problem; the true threshold is $34$.

*Part (b) and (c): a finite, computer-assisted check.* There are $136$ integers from $34$ to $169$ and $12$ integers in the list in (c). For each integer $n$ in these ranges, an exhaustive search over the squares $1, 4, 9, \dots, \lfloor\sqrt n\rfloor^2$ either finds five positive squares adding to $n$ or proves that none exist. This is a **finite** verification: its correctness depends on the code (Section 7.4.6, which also reports the complete list of integers up to $10^6$ that are *not* sums of five positive squares). A finite computation like this is an accepted part of a proof when the code is open to inspection, but it is not a human-readable argument; for the single number $33$ we give one in Exercise 22.

## 7.4.3 How sharp is it? Four positive squares and the exceptions

For *four* positive squares the story is different: there are **infinitely many** exceptions.

**Fact (classical, cited, not proved here).** The positive integers that are *not* sums of four positive squares are $1, 2, 3, 5, 6, 8, 9, 11, 14, 17, 29, 41$ together with the numbers $2\cdot 4^k$, $6\cdot 4^k$ and $14\cdot 4^k$ for $k \ge 0$.

We verify by computer that this description is *exactly* right for all $n \le 10^6$ (Section 7.4.6). The infinite families explain why "four positive squares" has no finite exception list: if $n$ is such an exception, so is $4n$ for these particular families. In contrast, with five squares the extra freedom is enough to leave only the finitely many exceptions of Theorem 7.4.2.

**A simple consequence for more squares.** If $n$ is a sum of five positive squares, then adding $1^2$ shows that $n + 1$ is a sum of *six* positive squares. Repeating, for every $k \ge 5$ every integer $n \ge k + 29$ is a sum of $k$ positive squares (Exercise 11).

## 7.4.4 Do it by hand

**Example 7.4.1 ($n = 170$).** $m = 170 - 169 = 1 = 1^2$ (one nonzero square, $k = 1$), so we need $169$ as $4$ positive squares: $10^2 + 7^2 + 4^2 + 2^2$. Thus $170 = 10^2 + 7^2 + 4^2 + 2^2 + 1^2 = 100 + 49 + 16 + 4 + 1$.

**Example 7.4.2 ($n = 174$).** $m = 5 = 2^2 + 1^2$, so $k = 2$ and we need $169$ as $3$ positive squares: $12^2 + 4^2 + 3^2$. Then $174 = 144 + 16 + 9 + 4 + 1$.

**Example 7.4.3 ($n = 175$).** $m = 6 = 2^2 + 1^2 + 1^2$, so $k = 3$ and we need $169$ as $2$ positive squares: $12^2 + 5^2$. Then $175 = 144 + 25 + 4 + 1 + 1$.

**Example 7.4.4 ($n = 200$).** $m = 31 = 5^2 + 2^2 + 1^2 + 1^2$ (it is $\equiv 7 \pmod 8$, so it needs all four squares: $k = 4$), so we need $169$ as $1$ positive square: $13^2$. Then $200 = 169 + 25 + 4 + 1 + 1$.

**Example 7.4.5 (a small number).** $n = 34 = 16 + 9 + 4 + 4 + 1$: five positive squares. The number $33$ is not: see Exercise 22.

**Example 7.4.6 (why $169$ is useful).** $169 = 13^2$ is a square, and it is also a sum of two, three and four positive squares (Lemma 7.4.1). The smaller squares do not work: $25 = 5^2 = 4^2 + 3^2$ is a sum of one and of two positive squares but not of three (Exercise 12).

```{admonition} Common Mistakes
:class: warning
**Confusing "five squares" with "five positive squares".** With zeros allowed there are no exceptions; with positive squares there are twelve.

**Forgetting that the number of nonzero terms $k$ can be any of $1, 2, 3, 4$.** The proof needs a decomposition of $169$ for each of the four cases.

**Believing that the threshold $170$ is the truth.** It is only what this proof gives; the computer check lowers it to $34$.

**Treating a computer search as a proof for all $n$.** The search covers a finite range. The proof for $n \ge 170$ is the two-column argument; the search handles $34 \le n \le 169$.

**Assuming the same theorem holds for four positive squares.** It does not: $2\cdot 4^k$, $6\cdot 4^k$ and $14\cdot 4^k$ are infinitely many exceptions.
```

**Quick Check 1.** What is the smallest sum of five positive squares?

**Quick Check 2.** Write $50$ as a sum of five positive squares.

**Quick Check 3.** Is $33$ a sum of five positive squares?

**Quick Check 4.** Is $6$ a sum of five positive squares? Is $8$?

```{admonition} Answers to Quick Checks
:class: dropdown
**1.** $5 = 1 + 1 + 1 + 1 + 1$.

**2.** $50 = 25 + 16 + 4 + 4 + 1$ (other answers are possible).

**3.** No (Exercise 22).

**4.** $6$: no. $8 = 4 + 1 + 1 + 1 + 1$: yes. (The only sums of five positive squares in $[5, 9]$ are $5$ and $8$.)
```

## 7.4.5 Counterexamples and flawed proofs

```{admonition} Where is the error?
A student argues: *"Let $n \ge 170$. By Lagrange, $n - 169 = a^2 + b^2 + c^2 + d^2$. Therefore $n = 13^2 + a^2 + b^2 + c^2 + d^2$ is a sum of five positive squares."*

**What is wrong?** The four numbers $a, b, c, d$ are only known to be nonnegative; some of them may be $0$. For example $n = 170$: $n - 169 = 1 = 1^2 + 0^2 + 0^2 + 0^2$, which would give $170 = 13^2 + 1^2 + 0 + 0 + 0$, a sum of only two positive squares. The fix is the one in the proof: count the nonzero terms ($k$) and use a decomposition of $169$ into exactly $5 - k$ positive squares.
```

**Is it true?** "Every integer $n \ge 5$ is a sum of five positive squares." False: $6, 7, 9, 10, 12, 15, 18, 33$ are not (together with $1$ to $4$, these are the twelve exceptions).

**Is it true?** "If $n$ is a sum of five positive squares then so is $4n$." True: multiply every square by $4$ (use $(2x_i)^2$). This explains why the exceptions to the *four*-positive-squares problem multiply by $4$ in families, and shows the contrast: here the exceptions stop at $33$.

## 7.4.6 Now do it in Python

```python
import math
import random
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

N = 1_000_000
sq = [i * i for i in range(1, math.isqrt(N) + 1)]
layers = {}
cur = np.zeros(N + 1, dtype=bool); cur[sq] = True       # exactly one positive square
layers[1] = cur.copy()
for k in range(2, 6):                                    # exactly k positive squares
    new = np.zeros(N + 1, dtype=bool)
    for s in sq:
        new[s:] |= cur[:N + 1 - s]
    cur = new; layers[k] = cur.copy()

ex5 = [n for n in range(1, N + 1) if not layers[5][n]]
print("n <= 10^6 that are NOT sums of five positive squares:", ex5)
fam = {1, 2, 3, 5, 6, 8, 9, 11, 14, 17, 29, 41}
for b in (2, 6, 14):
    m = b
    while m <= N: fam.add(m); m *= 4
ex4 = {n for n in range(1, N + 1) if not layers[4][n]}
print("n <= 10^6 not sums of four positive squares:", len(ex4), "| equals {1,2,3,5,6,8,9,11,14,17,29,41} + {2,6,14}*4^k:", ex4 == fam,
      "| largest:", max(ex4))
print("exceptions for 2, 3 positive squares up to 40: ",
      {k: [n for n in range(1, 41) if not layers[k][n]] for k in (2, 3)})

# the proof of Theorem 7.4.2(a) as an algorithm: one least-count representation of m, then pad with a decomposition of 169
def least_count_table(limit):
    count = np.zeros(limit + 1, dtype=np.int8); choice = np.zeros(limit + 1, dtype=np.int64)
    reached = np.zeros(limit + 1, dtype=bool); reached[0] = True
    cur = reached.copy(); sq_ = [i * i for i in range(1, math.isqrt(limit) + 1)]
    for k in range(1, 5):
        nxt = np.zeros(limit + 1, dtype=bool)
        for s in sq_:
            cand = np.zeros(limit + 1, dtype=bool); cand[s:] = cur[:limit + 1 - s]
            fresh = cand & ~reached & ~nxt
            choice[fresh] = s; nxt |= fresh
        count[nxt] = k; reached |= nxt; cur = nxt
    return count, choice

LIM = 100_000
cnt, ch = least_count_table(LIM)
print("least number of squares needed, n <= 10^5:", {k: int((cnt[1:] == k).sum()) for k in range(1, 5)})
PAD = {1: [10, 7, 4, 2], 2: [12, 4, 3], 3: [12, 5], 4: [13]}      # squares-roots of 169 into 5-k positive squares

def five_positive(n):
    m = n - 169; k = int(cnt[m]); parts = []
    while m > 0:
        s = int(ch[m]); parts.append(math.isqrt(s)); m -= s
    return parts + PAD[len(parts)]

fails = [n for n in range(170, LIM + 1) if (lambda r: len(r) != 5 or min(r) < 1 or sum(t * t for t in r) != n)(five_positive(n))]
print("n in [170, 10^5] where the algorithm fails:", len(fails), "| examples:", {n: five_positive(n) for n in (170, 174, 175, 200, 250)})

# part (b): 34..169 by exhaustive search (restated, to show it is a finite check)
low = [n for n in range(34, 170) if not layers[5][n]]
print("n in [34, 169] that are not sums of five positive squares:", low)
print("169 as 1, 2, 3, 4 positive squares:", [sum(t * t for t in v) for v in PAD.values()])
```

The code confirms Theorem 7.4.2: the proof's algorithm succeeds for every $n$ from $170$ to $10^5$, the search finds no exception in $[34, 169]$, and over the whole range up to $10^6$ the only integers that are not sums of five positive squares are the twelve listed. It also confirms the classical description of the exceptions for four positive squares up to $10^6$.

## 7.4.7 Data science connection

**Change-making with square coins, and splitting into exactly five parts.** Suppose you must split a workload of $n$ units (say, $n$ rows or $n$ pixels) into batches whose sizes are perfect squares, because each batch is a $k\times k$ block. How many batches do you need at least? That is the **coin-change problem** with coin values $1, 4, 9, 16, \dots$, and the classical **dynamic program** solves it: $\text{best}(n) = 1 + \min_s \text{best}(n - s)$ over squares $s \le n$. Lagrange's theorem says $\text{best}(n) \le 4$ for every $n$, and Legendre's theorem says $\text{best}(n) = 4$ exactly when $n = 4^a(8b+7)$. A second, stricter requirement is that *every* one of exactly five batches must be non-empty: then the question is whether $n$ is a sum of five **positive** squares, and Theorem 7.4.2 says the answer is yes for every $n \ge 34$ and fails for exactly twelve small totals. A scheduler that insists on "exactly five non-empty square-size tiles" is therefore guaranteed to succeed for any total above $33$.

We compute, with the layered dynamic program of Section 7.4.6 (the set of totals reachable with exactly $k$ positive squares is the previous set shifted by each square): **(1)** the distribution of the least number of squares, **(2)** the number of ordered ways to write $n$ as a sum of five positive squares for $n \le 300$ (this shows how close the small totals come to being exceptions), and **(3)** how many of the twelve exceptions each layer explains.

```python
# (1) distribution of the least number of squares needed, n <= 10^5 (the table `cnt` from above)
dist = {k: int((cnt[1:] == k).sum()) for k in range(1, 5)}
share = {k: v / LIM for k, v in dist.items()}
print("least number of squares, n <= 10^5:", dist)
print("share needing exactly 4 (the numbers 4^a(8b+7)):", round(share[4], 4), "| 1/6 =", round(1 / 6, 4))
print("largest least-count over n <= 10^5:", int(cnt[1:].max()))

# (2) number of ORDERED representations n = x1^2 + ... + x5^2 with all xi >= 1, n <= 300
M = 300
c1 = np.zeros(M + 1, dtype=np.int64)
for t in range(1, math.isqrt(M) + 1): c1[t * t] = 1
c = c1.copy()
for _ in range(4):
    c = np.convolve(c, c1)[:M + 1]
five = c
print("smallest counts of ordered five-positive-square representations for 34 <= n <= 60:", {n: int(five[n]) for n in range(34, 61)})
print("n <= 300 with five[n] == 0:", [n for n in range(1, M + 1) if five[n] == 0])
lo = 34 + int(np.argmin(five[34:]))
print("smallest count among 34 <= n <= 300:", int(five[lo]), "at n =", lo)

fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
nn = np.arange(1, 201)
ax[0].plot(nn, cnt[1:201], ".", ms=5, color="#4C72B0")
ax[0].set_xlabel("total n"); ax[0].set_ylabel("least number of squares needed"); ax[0].set_yticks([1, 2, 3, 4])
ax[0].set_title("Square coins: never more than 4 (Lagrange)")
ax[1].semilogy(np.arange(1, M + 1), np.where(five[1:] > 0, five[1:], np.nan), ".", ms=4, color="#C44E52")
ax[1].axvline(33.5, color="gray", ls=":")
ax[1].set_xlabel("total n"); ax[1].set_ylabel("ordered representations as 5 positive squares")
ax[1].set_title("Zero before 34, positive after (gaps = no representation)")
plt.tight_layout(); plt.savefig("../figures/fig_7_4_coins.png", dpi=130)
```

![Figure 7.4](figures/fig_7_4_coins.png)

*Figure 7.4. Left: the least number of positive squares whose sum is $n$, for $n \le 200$; it never exceeds $4$. Right: the number of ordered representations of $n$ as a sum of five positive squares on a logarithmic axis; gaps are the exceptional totals (none occur after $33$).*

**Reading the result.** (All numbers are computed.) Up to $10^6$ the only integers that are not sums of five positive squares are $1, 2, 3, 4, 6, 7, 9, 10, 12, 15, 18, 33$, and the search finds none in $[34, 169]$; the algorithm of the proof produced a valid representation for each of the $99{,}831$ integers from $170$ to $10^5$ (for example $170 = 1^2 + 10^2 + 7^2 + 4^2 + 2^2$ and $250 = 9^2 + 10^2 + 7^2 + 4^2 + 2^2$). For four positive squares, exactly $36$ integers up to $10^6$ are exceptions, they coincide with the cited description (the twelve small numbers plus $2\cdot 4^k$, $6\cdot 4^k$, $14\cdot 4^k$), and the largest is $917{,}504 = 14\cdot 4^8$. Among $n \le 10^5$ the least number of squares needed is $1$ for $316$ integers ($0.3\%$), $2$ for $23{,}712$ ($23.7\%$), $3$ for $59{,}308$ ($59.3\%$) and $4$ for $16{,}664$ ($16.66\%$, close to $1/6 = 16.67\%$), and never more than $4$. For $34 \le n \le 300$ the number of ordered representations as five positive squares is at least $20$ (smallest at $n = 57$), so after $33$ no total is anywhere near being an exception in this range; before $34$ the count is $0$ for exactly the twelve exceptions. (The proof of part (a) relies on the representations of $169$; the rest rests on the exhaustive search, which is a finite check, not an argument for all $n$.)

**Looking ahead.** Lecture 7.5 turns from sums of squares to the equation $x^2 - dy^2 = 1$, Pell's equation, whose solutions come from the continued fraction of $\sqrt d$ (Lecture 6.3).

## 7.4.8 Exercises

### Quick Check

1. What is the smallest sum of five positive squares?
2. Write $50$ and $100$ as sums of five positive squares.
3. Which of $6, 34, 60, 33$ are sums of five positive squares?
4. True or false: every positive integer is a sum of five squares (zeros allowed).

### Basic Practice

5. Use the recipe of Theorem 7.4.2(a) to write $250 = 81 + 169$ as a sum of five positive squares.
6. Use the recipe for $n = 300$ (take $300 - 169 = 131$ and write it as a sum of three squares).
7. Use the recipe for $n = 500$.
8. List all $n \le 50$ that are not sums of five positive squares.

### Intermediate Practice

9. Prove that no integer $n < 5$ is a sum of five positive squares.
10. Prove that the four decompositions of $169$ in Lemma 7.4.1 add up to $169$.
11. Prove that for every $k \ge 5$, every integer $n \ge k + 29$ is a sum of $k$ positive squares.
12. Prove that $25$ is not a sum of three positive squares, and explain why this prevents $25$ from replacing $169$ in the proof of Theorem 7.4.2.

### Conceptual Understanding

13. **Valid or invalid?** "Every integer is a sum of five squares, so every integer is a sum of five positive squares." Decide.
14. **Is it true?** "Every integer $n \ge 5$ is a sum of five positive squares." Decide.
15. **Counterexample or proof?** "If $n$ is a sum of five positive squares then so is $4n$." Decide.
16. **Where is the error?** "$n - 169$ is a sum of four squares, so $n$ is a sum of five positive squares." Correct it.

### Python Practice

17. Verify by computer that the only integers $n \le 10^6$ that are not sums of five positive squares are the twelve listed.
18. Run `five_positive(n)` for every $n$ from $170$ to $10^5$ and verify that each output is valid.
19. Dynamic programming for **cubes**: compute the least number of cubes needed for each $n \le 10^4$, and find the integers that need the most. (The answer is cited in the literature as $9$ for a few numbers such as $23$ and $239$; check this for your range.)
20. Compute the share of $n \le 10^5$ whose least number of squares is $1, 2, 3, 4$ and compare the share needing $4$ with $1/6$.

### Visualization Practice

21. Plot the number of ordered representations of $n$ as a sum of five positive squares for $n \le 300$, on a logarithmic axis, and mark the exceptions.

### Challenge

22. Prove by hand that $33$ is not a sum of five positive squares. (Hint: consider the squares $1, 4, 9, 16, 25$ modulo $8$.)
23. Prove that $2\cdot 4^k$ is not a sum of four positive squares for $k = 0, 1$ (that is, for $2$ and $8$), and explain why the argument does not obviously extend to larger $k$.

### Hints and Solutions

```{admonition} Solutions to Quick Check
:class: dropdown
1. $5$.
2. $50 = 25 + 16 + 4 + 4 + 1$; $100 = 64 + 25 + 9 + 1 + 1$.
3. $34 = 16 + 9 + 4 + 4 + 1$ and $60 = 25 + 16 + 9 + 9 + 1$ are; $6$ and $33$ are not.
4. True: Lagrange plus $0^2$.
```

```{admonition} Solutions to Basic Practice
:class: dropdown
5. $81 = 9^2$ ($k = 1$), so pad with $169 = 10^2 + 7^2 + 4^2 + 2^2$: $250 = 9^2 + 10^2 + 7^2 + 4^2 + 2^2 = 81 + 100 + 49 + 16 + 4$.
6. $131 = 121 + 9 + 1 = 11^2 + 3^2 + 1^2$ ($k = 3$), so pad with $169 = 12^2 + 5^2$: $300 = 121 + 9 + 1 + 144 + 25$.
7. $500 - 169 = 331 = 225 + 81 + 25 = 15^2 + 9^2 + 5^2$ ($k = 3$), so $500 = 15^2 + 9^2 + 5^2 + 12^2 + 5^2 = 225 + 81 + 25 + 144 + 25$.
8. $1, 2, 3, 4, 6, 7, 9, 10, 12, 15, 18, 33$ (all that occur below $50$; confirmed by the computer search).
```

```{admonition} Solutions to Intermediate Practice
:class: dropdown
9. Each of the five terms is at least $1$, so the sum is at least $5$.
10. $13^2 = 169$; $144 + 25 = 169$; $144 + 16 + 9 = 169$; $100 + 49 + 16 + 4 = 169$.
11. For $n \ge k + 29$, $n - (k - 5) \ge 34$ is a sum of five positive squares, and adding $k - 5$ copies of $1^2$ gives $k$ positive squares.
12. The positive squares below $25$ are $1, 4, 9, 16$. If the largest of the three is $16$, the other two must add to $9$, but the sums of two numbers from $\{1, 4\}$ are $2, 5, 8$. If the largest is $9$, the other two add to $16$ with both at most $9$, but the sums from $\{1, 4, 9\}$ are $2, 5, 8, 10, 13, 18$. If the largest is at most $4$, the sum is at most $12$. So $25$ is not a sum of three positive squares, and in the case $k = 2$ the proof would need $25$ as a sum of $5 - 2 = 3$ positive squares.
```

```{admonition} Solutions to Conceptual Understanding
:class: dropdown
13. Invalid: zeros are allowed in the first statement but not in the second; $6$ is a sum of five squares ($4 + 1 + 1 + 0 + 0$) but not of five positive ones.
14. False: $6, 7, 9, 10, 12, 15, 18, 33$ are counterexamples.
15. True: $(2x_i)^2 = 4x_i^2$ and $2x_i \ge 1$ whenever $x_i \ge 1$.
16. Some of the four squares may be $0$; count the nonzero terms and use a decomposition of $169$ into exactly $5 - k$ positive squares.
```

```{admonition} Hints for Python, Visualization, and Challenge problems
:class: dropdown
**17.** Reuse `layers[5]` from Section 7.4.6.

**18.** Reuse `least_count_table` and `five_positive`.

**19.** The same layered table with cubes instead of squares, up to $9$ layers.

**20.** Use `cnt` from Section 7.4.7.

**21.** Use `five` from Section 7.4.7 and mask the zeros.

**22.** The squares that can occur are $1, 4, 9, 16, 25$ (each at most $33 - 4 = 29$), congruent to $1, 4, 1, 0, 1 \pmod 8$. Let $a$ be the number of terms in $\{1, 9, 25\}$ (each $\equiv 1 \pmod 8$), $b$ the number of terms equal to $4$, and $c$ the number equal to $16$. Then $a + b + c = 5$ and $a + 4b \equiv 33 \equiv 1 \pmod 8$. If $b$ is odd, then $a \equiv 5 \pmod 8$, so $a = 5$, contradicting $a + b \le 5$ with $b \ge 1$. If $b$ is even, then $a \equiv 1 \pmod 8$, so $a = 1$ and $(b, c) \in \{(0, 4), (2, 2), (4, 0)\}$. The first two give sums of at least $4\cdot 16 + 1 = 65$ and $2\cdot 16 + 2\cdot 4 + 1 = 41$. The third gives $4\cdot 4 + t$ with $t \in \{1, 9, 25\}$, i.e., $17, 25$ or $41$. None equals $33$.

**23.** For $2$: the smallest sum of four positive squares is $4 > 2$. For $8$: the possible sums of four positive squares from $\{1, 4\}$ are $4, 7, 10, 13, 16$ and none is $8$. For $2\cdot 4^k$ with larger $k$ the squares involved can be larger, and a case analysis modulo $8$ and $16$ is needed; no short argument is given here.
```

## 7.4.9 Summary

With zeros allowed, every integer is a sum of five squares, trivially from Lagrange's theorem. With **positive** squares, every integer $n \ge 34$ is a sum of five positive squares, and the only integers that are not are $1, 2, 3, 4, 6, 7, 9, 10, 12, 15, 18, 33$. For $n \ge 170$ the proof is: write $n - 169$ as a sum of four squares, count its nonzero terms $k$, and add a decomposition of $169$ into $5 - k$ positive squares. The range $34 \le n \le 169$ and the list of exceptions are verified by a finite computer search. In contrast, four positive squares have infinitely many exceptions ($2\cdot 4^k$, $6\cdot 4^k$, $14\cdot 4^k$, plus twelve small numbers; cited, and verified up to $10^6$). In data terms, change-making with square coins never needs more than four coins, and splitting any total above $33$ into exactly five non-empty square-size parts is always possible.

```{admonition} Say it out loud
:class: note
In 60 seconds, explain to a classmate why the proof of the five-positive-squares theorem needs the number $169$ to be a sum of one, two, three *and* four positive squares, and what each case corresponds to.
```

*Parallel reading:* Burton, *Elementary Number Theory*, Chapter 13 (Section 13.3 Sums of More Than Two Squares; its problems discuss sums of five positive squares); Rosen, *Elementary Number Theory and Its Applications*, Chapter 11 (the sections on sums of squares; I could not confirm the section numbers, so check your edition).
