# 1.5 Congruences

A warehouse scans 13-digit product codes, and some scans contain typos. How can a computer notice a typo without looking the code up in a database? A web service spreads user ids over a handful of servers using a formula like $3k \bmod 10$. Why does that formula use every server, while $4k \bmod 10$ leaves half of them empty? Both questions are answered by **congruences**: a way of treating two integers as "the same" when they leave the same remainder. In this lecture we define congruence, prove that it behaves like equality in the ways we need, find out where it does *not* (cancellation), and use the gcd to decide exactly when division is possible.

**Contents**

- 1.5.1 Why congruences?
- 1.5.2 Definition and first properties
- 1.5.3 Arithmetic with congruences
- 1.5.4 Do it by hand
- 1.5.5 Cancellation, inverses, and linear congruences
- 1.5.6 Counterexamples and flawed proofs
- 1.5.7 Now do it in Python
- 1.5.8 Data science connection
- 1.5.9 Exercises
- 1.5.10 Summary

```{admonition} Objectives for this lecture
**You will understand:**

- that $a \equiv b \pmod n$ means $n \mid (a - b)$, and that this is the same as saying $a$ and $b$ leave the same remainder on division by $n$;
- that congruence is an *equivalence relation*, which is why it splits the integers into exactly $n$ classes;
- that you may add, subtract, and multiply congruent numbers and keep the congruence, but that you may **not** always divide;
- that division by $c$ modulo $n$ works exactly when $\gcd(c, n) = 1$, and that the extended Euclidean Algorithm from Lecture 1.4 is what finds the inverse;
- that a check digit works because a weighted sum is forced to be congruent to 0, and that the weights must be relatively prime to the modulus to catch every single-digit error.

**You will be able to:**

- decide whether $a \equiv b \pmod n$ by hand, in two ways (divisibility of $a - b$, and comparing remainders);
- prove that congruence is reflexive, symmetric, and transitive, and that it respects addition and multiplication;
- compute large powers modulo $n$ by repeated squaring, and find last digits;
- find the inverse of $c$ modulo $n$ when it exists, and solve $cx \equiv b \pmod n$, including the number of solutions;
- show by example why cancellation can fail, and give the corrected rule;
- use `%`, `pow(a, -1, n)`, and `np.bincount` to compute check digits, test codes, and measure hash-bucket balance.
```

## 1.5.1 Why congruences?

A clock shows 3 o'clock whether 3, 15, or 27 hours have passed since noon: the clock ignores multiples of 12. In Lecture 1.2 we sorted integers by their remainders. Congruence gives us a language and a set of rules for *computing with remainders* without ever writing down the large numbers behind them.

## 1.5.2 Definition and first properties

```{admonition} Definition 1.5.1 (Congruence)
Let $n$ be a positive integer. We say that $a$ is **congruent to $b$ modulo $n$**, and write

$$a \equiv b \pmod n,$$

if $n \mid (a - b)$. If $n \nmid (a - b)$, we write $a \not\equiv b \pmod n$. The number $n$ is called the **modulus**.
```

**Example 1.5.1.** $17 \equiv 5 \pmod 6$, because $17 - 5 = 12 = 6\cdot 2$. Also $-3 \equiv 11 \pmod 7$, because $-3 - 11 = -14 = 7\cdot(-2)$. But $20 \not\equiv 7 \pmod 6$, because $20 - 7 = 13$ is not a multiple of 6.

```{admonition} Theorem 1.5.2 (Same remainder)
$a \equiv b \pmod n$ if and only if $a$ and $b$ leave the same remainder when divided by $n$.
```

*Proof.* By the Division Algorithm write $a = q_1 n + r_1$ and $b = q_2 n + r_2$ with $0 \le r_1, r_2 < n$. Then $a - b = (q_1 - q_2)n + (r_1 - r_2)$. If $r_1 = r_2$, then $a - b = (q_1 - q_2)n$ is a multiple of $n$. Conversely, if $n \mid (a - b)$, then $n \mid (r_1 - r_2)$ (Theorem 1.1.3). But $-n < r_1 - r_2 < n$, and the only multiple of $n$ strictly between $-n$ and $n$ is 0. So $r_1 = r_2$. $\blacksquare$

**Notation warning.** The expression $a \bmod n$ (the remainder) is a *number*; the expression $a \equiv b \pmod n$ is a *statement about two numbers*. Theorem 1.5.2 connects them: $a \equiv b \pmod n$ exactly when $a \bmod n = b \bmod n$. In Python, `a % n` is the number and `(a - b) % n == 0` tests the statement.

```{admonition} Theorem 1.5.3 (Congruence is an equivalence relation)
For a fixed modulus $n$ and all integers $a, b, c$:

1. (**Reflexive**) $a \equiv a \pmod n$.
2. (**Symmetric**) If $a \equiv b$, then $b \equiv a$.
3. (**Transitive**) If $a \equiv b$ and $b \equiv c$, then $a \equiv c$.
```

*Proof.* (1) $a - a = 0 = n\cdot 0$. (2) If $n \mid (a - b)$, then $n \mid -(a - b) = b - a$. (3) If $n \mid (a - b)$ and $n \mid (b - c)$, then $n$ divides the sum $(a - b) + (b - c) = a - c$ (Theorem 1.1.3). $\blacksquare$

Because of these three properties, congruence sorts the integers into exactly $n$ **residue classes**: all numbers with remainder $0$, all with remainder $1$, and so on up to remainder $n - 1$. Any list of $n$ integers, one from each class, is called a **complete residue system**; the usual one is $\{0, 1, \dots, n - 1\}$.

## 1.5.3 Arithmetic with congruences

```{admonition} Theorem 1.5.4 (Sums and products)
If $a \equiv b \pmod n$ and $c \equiv d \pmod n$, then

1. $a + c \equiv b + d \pmod n$,
2. $a - c \equiv b - d \pmod n$,
3. $ac \equiv bd \pmod n$.
```

*Two-column proof (parts 1 and 3).* Assume $a \equiv b$ and $c \equiv d \pmod n$.

| Step | Statement | Reason |
|---|---|---|
| 1 | $a - b = nk$ and $c - d = nm$ for integers $k, m$ | Given, definition of congruence |
| 2 | $(a + c) - (b + d) = n(k + m)$ | Add the equations in Step 1 |
| 3 | $a + c \equiv b + d \pmod n$ | Step 2 (part 1; part 2 is the same with subtraction) |
| 4 | $a = b + nk$ and $c = d + nm$ | Rearrange Step 1 |
| 5 | $ac = bd + n(bm + dk + nkm)$ | Multiply and expand Step 4 |
| 6 | $ac - bd = n(bm + dk + nkm)$, and $bm + dk + nkm \in \mathbb{Z}$ | Step 5 |
| 7 | $ac \equiv bd \pmod n$ | Step 6 (part 3) $\blacksquare$ |

This is a powerful tool: **you may replace any number in a sum or product by a congruent one.** In particular, repeated application gives $a \equiv b \Rightarrow a^k \equiv b^k \pmod n$ for every positive integer $k$.

```{admonition} Common Mistakes
:class: warning
**Adding the remainders and forgetting to reduce.** $(a + b) \bmod n$ is *not* $(a \bmod n) + (b \bmod n)$ in general; the sum may be $n$ or more (as in Example 1.2.8). The correct statement is $a + b \equiv (a \bmod n) + (b \bmod n) \pmod n$, and you must reduce again at the end.

**Using the rules on exponents.** You may reduce the *base* of $a^k$ modulo $n$, but you may **not** reduce the *exponent* modulo $n$. For example, $2^5 = 32 \equiv 2 \pmod 5$, but reducing the exponent $5 \bmod 5 = 0$ would wrongly give $2^0 = 1$.

**Cancelling.** From $ac \equiv bc$ you cannot always conclude $a \equiv b$. We deal with this below.
```

## 1.5.4 Do it by hand

**Example 1.5.2 (reduce, then compute).** Find the remainder of $123 \cdot 457 + 2024$ when divided by 9. First reduce each number: $123 = 13\cdot 9 + 6$, $457 = 50\cdot 9 + 7$, and $2024 = 224\cdot 9 + 8$, so $123 \equiv 6$, $457 \equiv 7$, and $2024 \equiv 8 \pmod 9$. Then

$$123\cdot 457 + 2024 \equiv 6\cdot 7 + 8 = 50 \equiv 5 \pmod 9.$$

The remainder is 5.

**Example 1.5.3 (last digits).** What is the last digit of $3^{2025}$? The last digit of a number is its remainder modulo 10. Compute powers of 3 modulo 10: $3^1 = 3$, $3^2 = 9$, $3^3 = 27 \equiv 7$, $3^4 = 81 \equiv 1$. Since $3^4 \equiv 1$, we get $3^{2025} = 3^{4\cdot 506 + 1} = (3^4)^{506}\cdot 3 \equiv 1^{506} \cdot 3 = 3 \pmod{10}$. The last digit is 3.

**Example 1.5.4 (repeated squaring).** Find $7^{100} \bmod 13$. Square repeatedly: $7^2 = 49 \equiv 10$, $7^4 \equiv 10^2 = 100 \equiv 9$, $7^8 \equiv 9^2 = 81 \equiv 3$, $7^{16} \equiv 3^2 = 9$, $7^{32} \equiv 81 \equiv 3$, $7^{64} \equiv 9$. Since $100 = 64 + 32 + 4$,

$$7^{100} = 7^{64}\cdot 7^{32}\cdot 7^{4} \equiv 9\cdot 3\cdot 9 = 243 = 18\cdot 13 + 9 \equiv 9 \pmod{13}.$$

Only six squarings were needed instead of 99 multiplications.

**Example 1.5.5 (divisibility by 9).** The number $N = 7623$ equals $7\cdot 1000 + 6\cdot 100 + 2\cdot 10 + 3$. Since $10 \equiv 1 \pmod 9$, we have $10^k \equiv 1$ for all $k$, so $N \equiv 7 + 6 + 2 + 3 = 18 \equiv 0 \pmod 9$. So $9 \mid 7623$ (indeed $7623 = 9\cdot 847$). In general, **a number is congruent to its digit sum modulo 9** (and modulo 3).

**Quick Check 1.** Is $38 \equiv 14 \pmod 8$? Is $-7 \equiv 3 \pmod 5$?

**Quick Check 2.** What is $2^{10} \bmod 11$?

```{admonition} Answers to Quick Checks
:class: dropdown
**1.** $38 - 14 = 24 = 8\cdot 3$, so yes. $-7 - 3 = -10 = 5\cdot(-2)$, so yes.

**2.** $2^5 = 32 \equiv 10 \equiv -1 \pmod{11}$, so $2^{10} \equiv (-1)^2 = 1$. The answer is 1 (and indeed $1024 = 93\cdot 11 + 1$).
```

## 1.5.5 Cancellation, inverses, and linear congruences

Can we divide in a congruence? Not always. Notice that $6\cdot 2 = 12 \equiv 30 = 6\cdot 5 \pmod{18}$ (because $30 - 12 = 18$), but $2 \not\equiv 5 \pmod{18}$. The factor 6 cannot be cancelled. The problem is that 6 and the modulus 18 share a factor. The next theorem says that this is the only thing that can go wrong.

```{admonition} Theorem 1.5.5 (Cancellation)
If $ac \equiv bc \pmod n$ and $\gcd(c, n) = 1$, then $a \equiv b \pmod n$.
```

*Two-column proof.* Assume $ac \equiv bc \pmod n$ and $\gcd(n, c) = 1$. Prove $a \equiv b \pmod n$.

| Step | Statement | Reason |
|---|---|---|
| 1 | $n \mid (ac - bc)$ | Given, definition of congruence |
| 2 | $n \mid c(a - b)$ | Factor Step 1 |
| 3 | $\gcd(n, c) = 1$ | Given |
| 4 | $n \mid (a - b)$ | Steps 2, 3, Euclid's Lemma (Theorem 1.4.3) |
| 5 | $a \equiv b \pmod n$ | Step 4 $\blacksquare$ |

More generally, if $ac \equiv bc \pmod n$ and $d = \gcd(c, n)$, then $a \equiv b \pmod{n/d}$. (In the example, $d = 6$ and $a \equiv b \pmod 3$: indeed $2 \equiv 5 \pmod 3$.)

**Inverses.** When $\gcd(c, n) = 1$, Theorem 1.4.1 gives integers $x, y$ with $cx + ny = 1$, that is, $cx \equiv 1 \pmod n$. Such an $x$ is an **inverse of $c$ modulo $n$**, and it is unique modulo $n$.

```{admonition} Theorem 1.5.6 (Inverses)
An integer $c$ has an inverse modulo $n$ if and only if $\gcd(c, n) = 1$.
```

*Proof.* If $\gcd(c,n) = 1$, the extended Euclidean Algorithm produces $x$ with $cx \equiv 1$. Conversely, if $cx \equiv 1 \pmod n$, then $cx - 1 = nk$ for some integer $k$, so $cx - nk = 1$, and Theorem 1.4.2 gives $\gcd(c, n) = 1$. $\blacksquare$

**Example 1.5.6.** Find the inverse of 7 modulo 26. Run Euclid: $26 = 3\cdot 7 + 5$, $7 = 1\cdot 5 + 2$, $5 = 2\cdot 2 + 1$. Back: $1 = 5 - 2\cdot 2 = 5 - 2(7 - 5) = 3\cdot 5 - 2\cdot 7 = 3(26 - 3\cdot 7) - 2\cdot 7 = 3\cdot 26 - 11\cdot 7$. So $7\cdot(-11) \equiv 1 \pmod{26}$, and $-11 \equiv 15$. The inverse of 7 is 15. *Check:* $7 \cdot 15 = 105 = 4\cdot 26 + 1$ ✓.

**Example 1.5.7.** Find the inverse of 4 modulo 10. Since $\gcd(4, 10) = 2 \ne 1$, **there is none.** Check: $4x$ is always even and $10k + 1$ is always odd.

**Solving $cx \equiv b \pmod n$.** If $\gcd(c, n) = 1$, multiply both sides by the inverse of $c$. For example, to solve $7x \equiv 3 \pmod{11}$: since $7\cdot 8 = 56 = 5\cdot 11 + 1$, the inverse of 7 modulo 11 is 8, so $x \equiv 8\cdot 3 = 24 \equiv 2 \pmod{11}$. *Check:* $7\cdot 2 = 14 \equiv 3$ ✓.

```{admonition} Theorem 1.5.7 (Linear congruences)
Let $d = \gcd(c, n)$. The congruence $cx \equiv b \pmod n$ has a solution if and only if $d \mid b$. When it does, it has exactly $d$ solutions modulo $n$.
```

*Proof sketch.* The congruence says $cx - b = ny$ for some integer $y$, that is, $cx - ny = b$, which is the equation of Lecture 1.4 with unknowns $x$ and $-y$. By Theorem 1.4.6 it has a solution exactly when $d \mid b$, and then its solutions for $x$ are $x_0 + \tfrac{n}{d}t$ for $t \in \mathbb{Z}$. Among these, the values $t = 0, 1, \dots, d - 1$ give $d$ different residues modulo $n$, and $t = d$ returns to $x_0 + n \equiv x_0$. $\blacksquare$

**Example 1.5.8.** $6x \equiv 4 \pmod{10}$: here $d = \gcd(6, 10) = 2$ divides 4, so there are 2 solutions modulo 10. Trying $x = 4$ ($24 \equiv 4$ ✓), the other is $4 + 10/2 = 9$ ($54 \equiv 4$ ✓). By contrast, $6x \equiv 3 \pmod{10}$ has no solution, since $2 \nmid 3$.

## 1.5.6 Counterexamples and flawed proofs

**Example 1.5.9.** *Claim: if $a^2 \equiv b^2 \pmod n$, then $a \equiv b \pmod n$.* False. Take $n = 7$, $a = 3$, $b = 4$: $9 \equiv 2$ and $16 \equiv 2 \pmod 7$, so $a^2 \equiv b^2$, but $3 - 4 = -1$ is not a multiple of 7. (In fact $4 \equiv -3 \pmod 7$, so the squares agree because $(-3)^2 = 3^2$.)

**Example 1.5.10.** *Claim: if $a \equiv b \pmod n$ and $a \equiv b \pmod m$, then $a \equiv b \pmod{nm}$.* False. Take $n = m = 2$, $a = 0$, $b = 2$: both congruences hold, but $2 \not\equiv 0 \pmod 4$. (It becomes true when $\gcd(n, m) = 1$, by Theorem 1.4.4.)

An argument to examine:

> *Claim:* $2^{n} \equiv 2^{n \bmod 5} \pmod 5$ for all $n \ge 0$. *"Proof":* Since $n \equiv n \bmod 5 \pmod 5$, and $2^a \equiv 2^b$ whenever $a \equiv b$, the claim follows.

```{admonition} Where is the error?
:class: dropdown
The step "$2^a \equiv 2^b$ whenever $a \equiv b$" is not Theorem 1.5.4. That theorem lets you replace the **base** by a congruent number, not the **exponent**. The claim is false: $n = 5$ gives $2^5 = 32 \equiv 2 \pmod 5$, but $2^{5 \bmod 5} = 2^0 = 1$. (The true periodicity is in the exponent modulo the *order* of 2, which here is 4: $2^4 = 16 \equiv 1 \pmod 5$.)
```

## 1.5.7 Now do it in Python

**Testing congruence two ways.** We code the definition ($n$ divides the difference) and check that it always agrees with the same-remainder criterion of Theorem 1.5.2.

```python
def congruent(a, b, n):
    """a ≡ b (mod n) means n divides a - b."""
    return (a - b) % n == 0

print("17 ≡ 5 (mod 6):", congruent(17, 5, 6), "| -3 ≡ 11 (mod 7):", congruent(-3, 11, 7),
      "| 20 ≡ 7 (mod 6):", congruent(20, 7, 6))

assert all(congruent(a, b, n) == (a % n == b % n)
           for n in range(1, 15) for a in range(-40, 41) for b in range(-40, 41))
print("same-remainder criterion verified on", 14 * 81 * 81, "cases")
```

<!-- output: congruent -->
```text
17 ≡ 5 (mod 6): True | -3 ≡ 11 (mod 7): True | 20 ≡ 7 (mod 6): False
same-remainder criterion verified on 91854 cases
```

These match Example 1.5.1.

**Arithmetic and powers.**

```python
print("7^100 mod 13 =", pow(7, 100, 13), "| last digit of 3^2025 =", pow(3, 2025, 10))
print("6*2 ≡ 6*5 (mod 18):", congruent(6*2, 6*5, 18), "| but 2 ≡ 5 (mod 18):", congruent(2, 5, 18))
```

<!-- output: powers -->
```text
7^100 mod 13 = 9 | last digit of 3^2025 = 3
6*2 ≡ 6*5 (mod 18): True | but 2 ≡ 5 (mod 18): False
```

Python's three-argument `pow(base, exponent, modulus)` uses repeated squaring and agrees with Examples 1.5.3, 1.5.4, and the cancellation failure.

**Cancellation works exactly when $\gcd(c, n) = 1$.** For modulus 12 we test every $a$, $b$, and $c$:

```python
import math
ok = all(congruent(a, b, 12) for a in range(12) for b in range(12) for c in range(1, 12)
         if math.gcd(c, 12) == 1 and congruent(a*c, b*c, 12))
print("cancellation always works when gcd(c, 12) = 1:", ok)
```

The output is `True`. (Evidence only; Theorem 1.5.5 is the proof.)

**Inverses and linear congruences.** We reuse `ext_gcd` from Lecture 1.4.

```python
def ext_gcd(a, b):
    x0, y0, x1, y1 = 1, 0, 0, 1
    while b != 0:
        q, r = divmod(a, b)
        a, b = b, r
        x0, x1 = x1, x0 - q * x1
        y0, y1 = y1, y0 - q * y1
    return a, x0, y0

def inverse_mod(a, n):
    g, x, _ = ext_gcd(a % n, n)
    return None if g != 1 else x % n

print("inverse of 7 mod 26:", inverse_mod(7, 26), "| built-in:", pow(7, -1, 26))
print("inverse of 4 mod 10:", inverse_mod(4, 10))
print("residues mod 12 with an inverse:", [a for a in range(12) if inverse_mod(a, 12) is not None])

def solve_linear_congruence(a, b, n):
    """All x in 0..n-1 with a*x ≡ b (mod n)."""
    return [x for x in range(n) if (a * x - b) % n == 0]

print("6x ≡ 4 (mod 10):", solve_linear_congruence(6, 4, 10), "| 6x ≡ 3 (mod 10):",
      solve_linear_congruence(6, 3, 10))
```

<!-- output: inverses -->
```text
inverse of 7 mod 26: 15 | built-in: 15
inverse of 4 mod 10: None
residues mod 12 with an inverse: [1, 5, 7, 11]
6x ≡ 4 (mod 10): [4, 9] | 6x ≡ 3 (mod 10): []
```

These are Examples 1.5.6, 1.5.7, and 1.5.8. Notice that the residues modulo 12 with an inverse are exactly 1, 5, 7, 11, the numbers relatively prime to 12, as Theorem 1.5.6 predicts.

## 1.5.8 Data science connection

### Check digits: catching typos with a congruence

Product codes in stores use the EAN-13 rule, and so do book numbers: every ISBN-13 is an EAN-13 barcode beginning with 978 or 979. A code has 13 digits $d_1 d_2 \dots d_{13}$, and it is valid exactly when

$$d_1 + 3d_2 + d_3 + 3d_4 + \cdots + d_{13} \equiv 0 \pmod{10}.$$

The last digit $d_{13}$ is the **check digit**, chosen to make the sum work.

The data for this section is **real**: 805 ISBN-13 codes of 235 books catalogued under the subject "number theory" in Open Library (file `openlibrary_number_theory_isbns.xlsx`, sheet `isbns`; the sheet `source` gives the query, the licence and the access date). Read the codes as text, never as numbers, so that no digit is lost.

```python
import pandas as pd

books = pd.read_excel("../data/openlibrary_number_theory_isbns.xlsx", sheet_name="isbns", dtype={"isbn13": str})

def is_valid(code, w=(1, 3)):
    s = sum(int(d) * w[i % 2] for i, d in enumerate(code))
    return s % 10 == 0          # sum of weighted digits ≡ 0 (mod 10)

print(len(books), "ISBN-13 codes from", books["work_id"].nunique(), "books")
print(books[["title", "isbn13"]].head(3).to_string(index=False))
print("all real codes pass the check:", bool(books["isbn13"].apply(is_valid).all()))
```

<!-- output: isbn_load -->
```text
805 ISBN-13 codes from 235 books
                                        title        isbn13
Elementary Number Theory and Its Applications 9780201870732
Elementary Number Theory and Its Applications 9780201578898
Elementary Number Theory and Its Applications 9780201119589
all real codes pass the check: True
```

(The first book is one of the reference texts for this course.)

**By hand.** Take the first code, $9780201870732$. Its 12-digit body is $978020187073$, and the weighted sum is $9 + 21 + 8 + 0 + 2 + 0 + 1 + 24 + 7 + 0 + 7 + 9 = 88$. We need a check digit $c$ with $88 + c \equiv 0 \pmod{10}$, so $c = 2$, which is the last digit of the printed code.

**Why one-digit errors are always caught.** If one digit changes by $\delta$ (with $1 \le |\delta| \le 9$) in a position with weight $w \in \{1, 3\}$, the sum changes by $w\delta$. Since $\gcd(w, 10) = 1$, Euclid's Lemma says $10 \mid w\delta$ would force $10 \mid \delta$, which is impossible for $1 \le |\delta| \le 9$. So the new sum is *not* congruent to 0, and the error is detected. This is where relative primality matters: a weight like 2 would let a change of $\delta = 5$ slip through, since $2 \cdot 5 = 10 \equiv 0$.

**Why some swaps are missed.** Swapping adjacent digits $x, y$ in positions with weights $1$ and $3$ changes the sum by $(1 - 3)(y - x) = -2(y - x)$. This is $\equiv 0 \pmod{10}$ exactly when $5 \mid (y - x)$, that is, when the two digits differ by 5 (0 and 5, 1 and 6, and so on).

**Testing the theory on typos.** The codes are real, but we need typos to test. We *simulate* them from the real codes with a fixed seed: for each code, one copy with a single digit changed, and one copy with two different adjacent digits swapped.

```python
import numpy as np
rng = np.random.default_rng(3175)
def one_digit_error(code):
    i = int(rng.integers(0, 13)); new = (int(code[i]) + int(rng.integers(1, 10))) % 10
    return code[:i] + str(new) + code[i + 1:]
def adjacent_swap(code):
    while True:
        j = int(rng.integers(0, 12))
        if code[j] != code[j + 1]:
            return code[:j] + code[j + 1] + code[j] + code[j + 2:]
books["one_digit_error"] = books["isbn13"].apply(one_digit_error)
books["swap_error"] = books["isbn13"].apply(adjacent_swap)

for col in ["isbn13", "one_digit_error", "swap_error"]:
    valid = books[col].apply(is_valid)
    print(f"{col:16s} passes the check: {int(valid.sum()):4d} of {len(books)}")
```

<!-- output: typos -->
```text
isbn13           passes the check:  805 of 805
one_digit_error  passes the check:    0 of 805
swap_error       passes the check:   70 of 805
```

Reading the result: all 805 real codes pass, none of the 805 one-digit errors pass (as the proof predicts), and some swaps slip through. We can confirm that every undetected swap involves digits differing by exactly 5:

```python
undetected = books[books["swap_error"].apply(is_valid)]
def swapped_pair_diff(row):
    a, b = row["isbn13"], row["swap_error"]
    i = next(k for k in range(13) if a[k] != b[k])
    return abs(int(a[i]) - int(a[i + 1]))
print("digit differences for undetected swaps:",
      sorted(set(undetected.apply(swapped_pair_diff, axis=1))))
print("undetected:", len(undetected), "| observed fraction:", round(len(undetected) / len(books), 3),
      "| theory for uniformly random digits: 10/90 =", round(10 / 90, 3))
```

<!-- output: swap_diffs -->
```text
digit differences for undetected swaps: [5]
undetected: 70 | observed fraction: 0.087 | theory for uniformly random digits: 10/90 = 0.111
```

Every missed swap had a digit difference of exactly 5, as the theory says. The *rate* is below the $10/90 \approx 11.1\%$ that we would expect if the digits were random, and the reason is in the data: real ISBNs are not random strings. Every code here begins 978, and the adjacent pairs 9,7 and 7,8 differ by 2 and 1, so a swap that lands in the prefix is always caught. A theorem tells us *which* errors are missed; how *often* that happens depends on the data.

### Hashing: why the multiplier must be coprime to the number of buckets

A hash function $h(k) = ak \bmod m$ sends each key $k$ to one of $m$ buckets. If $\gcd(a, m) = 1$, this map visits every bucket evenly: if $ak \equiv ak' \pmod m$, then by cancellation (Theorem 1.5.5) $k \equiv k' \pmod m$, so different keys in the same block of $m$ never collide. If $\gcd(a, m) = d > 1$, then $ak \bmod m$ is always a multiple of $d$, so only $m/d$ buckets are ever used. Let us test this on the 300 real artwork ids from Lecture 1.1:

```python
art = pd.read_excel("../data/aic_artwork_images.xlsx", sheet_name="images")
ids = art["artwork_id"].to_numpy()
for a, m in [(3, 10), (4, 10), (7, 12), (8, 12)]:
    buckets = (a * ids) % m
    counts = np.bincount(buckets, minlength=m)
    print(f"h(k) = {a}k mod {m}: gcd = {math.gcd(a, m)}, buckets used = {(counts > 0).sum()} of {m}, max load = {counts.max()}")
```

<!-- output: hashing -->
```text
h(k) = 3k mod 10: gcd = 1, buckets used = 10 of 10, max load = 38
h(k) = 4k mod 10: gcd = 2, buckets used = 5 of 10, max load = 72
h(k) = 7k mod 12: gcd = 1, buckets used = 12 of 12, max load = 32
h(k) = 8k mod 12: gcd = 4, buckets used = 3 of 12, max load = 105
```

With $\gcd(a, m) = 1$ every bucket is used and the busiest bucket holds close to a fair share ($300/10 = 30$ and $300/12 = 25$). With $\gcd = 2$ only half the buckets are used and the busiest holds about twice as many ids; with $\gcd = 4$ only a quarter of the buckets are used (3 of 12) and the busiest holds about a third of all the ids. The number of buckets used equals $m/\gcd(a, m)$ in every row. This is the same phenomenon we saw in Lecture 1.2 when only the even ids were kept and we used 8 shards.

![Hash bucket loads and check-digit pass rates](figures/fig_1_5_checkdigits_hash.png)

*Figure 1.5. Left: bucket loads for $3k \bmod 10$ (all 10 buckets used) and $4k \bmod 10$ (only 5 used). Right: share of codes that pass the check digit: all 805 real ISBNs pass, no simulated one-digit errors pass, and fewer than one in ten simulated swaps pass.*

### Cyclic features: hours on a clock

A model that sees hours as the numbers $0, \dots, 23$ thinks 23:00 and 01:00 are 22 apart, though they are two hours apart on the clock. Congruence modulo 24 fixes this: the distance between hours $h_1$ and $h_2$ is $\min\big((h_1 - h_2) \bmod 24,\ (h_2 - h_1) \bmod 24\big)$.

```python
def circ_dist(h1, h2, n=24):
    d = (h1 - h2) % n
    return min(d, n - d)
print("distance 23:00 to 01:00 =", circ_dist(23, 1), "| plain difference =", abs(23 - 1))
```

<!-- output: circ -->
```text
distance 23:00 to 01:00 = 2 | plain difference = 22
```

**Looking ahead.** Module 2 develops the prime numbers and unique factorization, which sharpen several results of this module. Module 4 returns to congruences to solve systems of them and to build public-key cryptography.

## 1.5.9 Exercises

### Quick Check

1. Is $52 \equiv 17 \pmod 7$? Is $100 \equiv 7 \pmod 9$?
2. What is $-7 \bmod 5$?
3. What is $100 \bmod 7$?
4. Does 6 have an inverse modulo 15? Does 7?

### Basic Practice

5. Find the last digit of $7^{2024}$.
6. Find the inverse of 5 modulo 12 and the inverse of 7 modulo 15. Check by multiplying.
7. Solve $7x \equiv 3 \pmod{11}$.
8. Solve $9x \equiv 6 \pmod{12}$. How many solutions are there modulo 12, and why?

### Intermediate Practice

9. Prove that $a \equiv b \pmod n$ and $b \equiv c \pmod n$ imply $a \equiv c \pmod n$ using only the definition.
10. Prove that if $a \equiv b$ and $c \equiv d \pmod n$, then $a - c \equiv b - d$ and $ac \equiv bd \pmod n$.
11. Prove that a positive integer is divisible by 3 if and only if its digit sum is. (Hint: $10 \equiv 1 \pmod 3$.)
12. Prove that if $\gcd(c, n) = 1$ and $ac \equiv bc \pmod n$, then $a \equiv b \pmod n$.

### Conceptual Understanding

13. **Valid or invalid?** A student argues: "$3^2 \equiv 4^2 \pmod 7$, so $3 \equiv 4 \pmod 7$." Is the reasoning valid? Explain what went wrong, using the word "cancellation."
14. **Counterexample or proof?** For each claim, prove it or find a counterexample.
    - (a) If $a \equiv b \pmod n$ and $a \equiv b \pmod m$, then $a \equiv b \pmod{nm}$.
    - (b) Same as (a), assuming $\gcd(n, m) = 1$.
    - (c) If $ab \equiv 0 \pmod n$, then $a \equiv 0$ or $b \equiv 0 \pmod n$.
15. **Is it true?** Make a conjecture about the possible last digits of a perfect square. Test it for $n = 0, 1, \dots, 9$, and explain why this ten-case table is in fact a proof for all integers (what reduction makes it a proof?).

### Python Practice

16. Write `check_digit(body12)` that returns the check digit for a 12-digit string, and verify that appending it to each of 100 random bodies yields a valid code.
17. Using the ISBN codes in `openlibrary_number_theory_isbns.xlsx`, find the fraction of one-digit errors detected if the weights were $(1, 2, 1, 2, \dots)$ instead of $(1, 3, 1, 3, \dots)$. (Generate the new codes yourself by recomputing check digits.) Explain the result.
18. For $m = 12$ and every $a$ from 1 to 11, count how many buckets $a k \bmod m$ uses on the artwork ids, and compare with $m/\gcd(a, m)$.

### Visualization Practice

19. Make a heat map of the multiplication table modulo 12 ($i \cdot j \bmod 12$ for $0 \le i, j \le 11$). Mark the rows that contain a 1. Which rows are they, and what do they have in common?

### Challenge

20. Prove that in the EAN-13 check, any error in a single digit is detected. State exactly where $\gcd(w, 10) = 1$ is used.
21. Prove that the EAN-13 check misses an adjacent swap of digits $x \ne y$ exactly when $|x - y| = 5$. Then compute the exact fraction of ordered pairs $(x, y)$ of different digits for which the swap is missed, and compare it with the fraction observed in the ISBN data. Why are the two different?

### Hints and Solutions

```{admonition} Solutions to Quick Check
:class: dropdown
1. $52 - 17 = 35 = 7\cdot 5$, so yes. $100 - 7 = 93$ is not a multiple of 9 ($93 = 10\cdot 9 + 3$), so no.
2. $-7 = (-2)\cdot 5 + 3$, so $-7 \bmod 5 = 3$.
3. $100 = 14\cdot 7 + 2$, so $100 \bmod 7 = 2$.
4. No for 6: $\gcd(6, 15) = 3$. Yes for 7: $\gcd(7, 15) = 1$, and the inverse is 13 because $7\cdot 13 = 91 = 6\cdot 15 + 1$.
```

```{admonition} Solutions to Basic Practice
:class: dropdown
**5.** Powers of 7 modulo 10: $7, 9, 3, 1, \dots$ with period 4. Since $2024 = 4 \cdot 506$, $7^{2024} \equiv 1 \pmod{10}$. The last digit is 1.

**6.** $5 \cdot 5 = 25 = 2\cdot 12 + 1$, so the inverse of 5 modulo 12 is 5. $7\cdot 13 = 91 = 6 \cdot 15 + 1$, so the inverse of 7 modulo 15 is 13.

**7.** $x \equiv 2 \pmod{11}$ (see Section 1.5.5).

**8.** $\gcd(9, 12) = 3$ and $3 \mid 6$, so there are 3 solutions modulo 12. Dividing everything by 3 gives $3x \equiv 2 \pmod 4$, with solution $x \equiv 2 \pmod 4$. So $x \equiv 2, 6, 10 \pmod{12}$. Check: $9\cdot 2 = 18 \equiv 6$ ✓, $9\cdot 6 = 54 \equiv 6$ ✓, $9\cdot 10 = 90 \equiv 6$ ✓.
```

```{admonition} Solutions to Intermediate Practice
:class: dropdown
**9.** See Theorem 1.5.3 (3): $a - c = (a - b) + (b - c)$ is a sum of two multiples of $n$.

**10.** See Theorem 1.5.4.

**11.** Write $N = a_k 10^k + \cdots + a_1 10 + a_0$. Since $10 \equiv 1 \pmod 3$, $10^j \equiv 1$ for every $j$, so $N \equiv a_k + \cdots + a_0 \pmod 3$. Hence $3 \mid N$ exactly when $3$ divides the digit sum.

**12.** See Theorem 1.5.5.
```

```{admonition} Solutions to Conceptual Understanding
:class: dropdown
**13.** Invalid. $3^2 = 9 \equiv 2 \equiv 16 = 4^2 \pmod 7$ is true, but squares cannot be "uncancelled": $a^2 \equiv b^2$ only gives $n \mid (a - b)(a + b)$. Here $4 \equiv -3 \pmod 7$, so $3^2 \equiv (-3)^2$, and $3 \not\equiv 4$. Cancellation of a factor requires it to be relatively prime to the modulus, and "taking square roots" is not even a cancellation.

**14.** (a) False: $n = m = 2$, $a = 0$, $b = 2$. (b) True: $n \mid (a - b)$, $m \mid (a - b)$, and $\gcd(n, m) = 1$ imply $nm \mid (a - b)$ by Theorem 1.4.4. (c) False: take $a = 4$, $b = 5$, $n = 10$. Then $ab = 20 \equiv 0 \pmod{10}$, but $4 \not\equiv 0$ and $5 \not\equiv 0 \pmod{10}$. (It becomes true when $n$ is prime; Module 2 proves this.)

**15.** The last digit of $n^2$ depends only on the last digit of $n$, because $n \equiv r \pmod{10}$ implies $n^2 \equiv r^2$ (Theorem 1.5.4). So checking $r = 0, \dots, 9$ covers *all* integers: the squares are $0, 1, 4, 9, 16, 25, 36, 49, 64, 81$, with last digits $0, 1, 4, 9, 6, 5, 6, 9, 4, 1$. So the last digit of a square is one of $0, 1, 4, 5, 6, 9$. This table is a proof because congruence reduces infinitely many cases to ten.
```

```{admonition} Hints for Python, Visualization, and Challenge problems
:class: dropdown
**16.** `s = sum(int(d) * (1 if i % 2 == 0 else 3) for i, d in enumerate(body12))`, then `(10 - s % 10) % 10`.

**17.** With weights $1, 2$: changing a digit with weight 2 by 5 changes the sum by $10 \equiv 0$, so that error is not detected. Expect a detection rate below 100%. Roughly 5% of one-digit errors should slip through: 6 of the 13 positions have weight 2, and in each of them exactly one of the 9 possible replacement digits changes the sum by $2\cdot 5 = 10 \equiv 0$. Our run (simulated errors with seed 17) gives:

<!-- output: ex17 -->
```text
weights (1, 2): one-digit errors detected: 768 of 805 (95.4%)
```

**18.** `len(set((a * ids) % 12))` versus `12 // math.gcd(a, 12)`.

**19.** Use `plt.imshow` on the table; the rows with a 1 are $i = 1, 5, 7, 11$, the numbers relatively prime to 12.

**20.** A change $\delta$ in a position with weight $w \in \{1,3\}$ changes the sum by $w\delta$. If it were $\equiv 0 \pmod{10}$, then $10 \mid w\delta$, and since $\gcd(w, 10) = 1$, Euclid's Lemma gives $10 \mid \delta$, impossible for $0 < |\delta| < 10$.

**21.** Adjacent weights are $1$ and $3$ in either order, so a swap changes the sum by $\pm 2(y - x)$. This is $\equiv 0 \pmod{10}$ iff $5 \mid (y - x)$, iff $|y - x| = 5$ (since $0 < |y - x| \le 9$). The ordered pairs with $|x - y| = 5$ are $(0,5), (5,0), (1,6), (6,1), (2,7), (7,2), (3,8), (8,3), (4,9), (9,4)$: 10 of the 90 ordered pairs of different digits, a fraction $1/9 \approx 11.1\%$. The ISBN data show a lower rate because the digits are not random: the shared prefix 978 contains no pair of adjacent digits that differ by 5.
```

## 1.5.10 Summary

We write $a \equiv b \pmod n$ when $n \mid (a - b)$, which is the same as saying $a$ and $b$ leave the same remainder modulo $n$. Congruence is reflexive, symmetric, and transitive, so it splits the integers into $n$ residue classes, and it respects addition, subtraction, and multiplication, so we can reduce numbers early and often: this is how we find last digits and compute large powers by repeated squaring. Division is the delicate operation: $c$ can be cancelled, or inverted, modulo $n$ exactly when $\gcd(c, n) = 1$, and the extended Euclidean Algorithm finds the inverse. The congruence $cx \equiv b \pmod n$ has a solution when $\gcd(c, n) \mid b$, and then it has $\gcd(c, n)$ solutions modulo $n$. In Python we tested congruences, computed inverses, and solved linear congruences. On data, a weighted check-digit sum modulo 10 detected every one-digit error but missed the roughly 11% of adjacent swaps whose digits differ by 5, and hash multipliers that share a factor with the number of buckets left buckets empty.

```{admonition} Say it out loud
:class: note
In 60 seconds, explain to a classmate *why $4k \bmod 10$ is a bad hash function but $3k \bmod 10$ is a good one*. Use the words "relatively prime" and "common factor," and give the number of buckets each one uses.
```

*Parallel reading:* Burton, *Elementary Number Theory*, Section 4.2 (Basic Properties of Congruence) and Section 4.4 (Linear Congruences); Rosen, *Elementary Number Theory and Its Applications*, Section 3.1 (Introduction to congruences), Section 3.2 (Linear congruences), and Section 4.4 (hashing functions).
