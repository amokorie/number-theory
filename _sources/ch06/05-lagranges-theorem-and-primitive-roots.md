# 6.5 Lagrange's Theorem and Primitive Roots

In Lecture 4.4 we defined the **order** of $a$ modulo $n$ and called $a$ a **primitive root** when its order is $\varphi(n)$, so that the powers $a, a^2, \dots, a^{\varphi(n)}$ list every residue coprime to $n$ exactly once. Two questions were left open: *do primitive roots exist*, and *how many are there*? This lecture answers both. For a prime modulus the answer is **always yes, and there are exactly $\varphi(p-1)$ of them**; the proof combines Lagrange's theorem on polynomial congruences (Lecture 5.1) with the counting identity $\sum_{d \mid n}\varphi(d) = n$. We then lift primitive roots to prime powers $p^k$ and to $2p^k$ with Hensel-style arguments from Lecture 5.2, and show that no other moduli (besides $1, 2, 4$) have primitive roots. The data application is the **Diffie–Hellman key exchange**: it needs a generator of a large cyclic group, the **discrete logarithm** in that group is the hard problem that protects the key, and a bad choice of generator shrinks the key space drastically.

**Contents**

- 6.5.1 Orders of elements
- 6.5.2 Primitive roots modulo a prime
- 6.5.3 Primitive roots modulo $p^k$ and $2p^k$
- 6.5.4 Which moduli have primitive roots?
- 6.5.5 Consequences: counting solutions of $x^k \equiv 1$
- 6.5.6 Do it by hand
- 6.5.7 Counterexamples and flawed proofs
- 6.5.8 Now do it in Python
- 6.5.9 Data science connection
- 6.5.10 Exercises
- 6.5.11 Summary

```{admonition} Objectives for this lecture
**You will understand:**

- that $\operatorname{ord}_n(a^k) = \operatorname{ord}_n(a)/\gcd(k, \operatorname{ord}_n(a))$;
- why, modulo a prime $p$, there are exactly $\varphi(d)$ residues of order $d$ for every $d \mid p - 1$, and therefore exactly $\varphi(p-1)$ primitive roots;
- how a primitive root modulo $p$ gives one modulo $p^2$ (either $g$ or $g + p$) and then modulo every $p^k$ and $2p^k$;
- why $8$, $12$, $15$ and every other modulus not of the form $1, 2, 4, p^k, 2p^k$ has no primitive root;
- that a cyclic group of order $N$ has exactly $\gcd(k, N)$ solutions of $x^k = 1$.

**You will be able to:**

- compute the order of an element and the number of elements of each order modulo a prime by hand and in Python;
- write two-column proofs of the counting theorem, the lifting theorem, and the non-existence theorem;
- find a primitive root modulo $p^k$ from one modulo $p$;
- decide whether $n$ has a primitive root and count them;
- generate a generator for Diffie–Hellman with a safe prime, and measure how the cost of a discrete-logarithm attack grows with the size of the prime.
```

## 6.5.1 Orders of elements

Recall (Lecture 4.4): for $\gcd(a, n) = 1$, $\operatorname{ord}_n(a)$ is the least $m \ge 1$ with $a^m \equiv 1 \pmod n$, and $a^k \equiv 1$ iff $\operatorname{ord}_n(a) \mid k$. In particular $\operatorname{ord}_n(a) \mid \varphi(n)$ (Euler). This divisibility is a special case of **Lagrange's theorem** from group theory (the order of an element divides the order of the group); for the multiplicative group of residues modulo $n$ we proved it by hand with Euler's theorem.

```{admonition} Lemma 6.5.1 (Order of a power)
If $\operatorname{ord}_n(a) = m$ then $\operatorname{ord}_n(a^k) = \dfrac{m}{\gcd(k, m)}$. In particular $a^k$ has the same order $m$ as $a$ iff $\gcd(k, m) = 1$.
```

*Two-column proof.*

| Step | Statement | Reason |
|---|---|---|
| 1 | Let $g = \gcd(k, m)$, $k = gk'$, $m = gm'$, $\gcd(k', m') = 1$ | Division by the gcd |
| 2 | $(a^k)^j \equiv 1$ iff $m \mid kj$ | $\operatorname{ord}(a) = m$ |
| 3 | iff $gm' \mid gk'j$ iff $m' \mid k'j$ | Cancel $g$ |
| 4 | iff $m' \mid j$ | $\gcd(m', k') = 1$ (Euclid's Lemma) |
| 5 | So the least $j \ge 1$ with $(a^k)^j \equiv 1$ is $j = m' = m/g$ | Steps 2 to 4 |

**Example 6.5.1 (all orders modulo 7).** $\varphi(7) = 6$. Orders: $1 \to 1$; $6 \to 2$; $2, 4 \to 3$; $3, 5 \to 6$. Count by order $d$: $d = 1, 2, 3, 6$ give $1, 1, 2, 2$ elements, which are exactly $\varphi(1), \varphi(2), \varphi(3), \varphi(6)$. The next theorem says this is no accident.

## 6.5.2 Primitive roots modulo a prime

```{admonition} Theorem 6.5.2 (Counting elements by order)
Let $p$ be prime and $d \mid p - 1$. Then exactly $\varphi(d)$ residues $a \in \{1, \dots, p - 1\}$ have order $d$ modulo $p$. In particular there are exactly $\varphi(p - 1)$ primitive roots modulo $p$, and at least one exists.
```

*Two-column proof.* Let $\psi(d)$ be the number of residues of order $d$.

| Step | Statement | Reason |
|---|---|---|
| 1 | Every $a \in \{1, \dots, p-1\}$ has an order $d$ dividing $p - 1$, so $\sum_{d \mid p-1}\psi(d) = p - 1$ | Fermat's Little Theorem, every element counted once |
| 2 | $\sum_{d \mid p-1}\varphi(d) = p - 1$ | The identity $\sum_{d \mid n}\varphi(d) = n$ (Module 3; Exercise 23 recalls the proof) |
| 3 | **Claim: $\psi(d) \le \varphi(d)$.** If $\psi(d) = 0$ this is clear | $\varphi(d) \ge 1$ |
| 4 | Suppose $a$ has order $d$. The $d$ numbers $a, a^2, \dots, a^d$ are pairwise distinct modulo $p$ | If $a^i \equiv a^j$, $1 \le i < j \le d$, then $a^{j-i} \equiv 1$ with $0 < j - i < d$ |
| 5 | Each of them satisfies $x^d \equiv 1 \pmod p$ | $(a^i)^d = (a^d)^i \equiv 1$ |
| 6 | By Lagrange's theorem (Theorem 5.1.2), $x^d \equiv 1$ has at most $d$ roots modulo $p$, so $a, \dots, a^d$ are **all** of them | Steps 4 and 5 |
| 7 | Every element of order $d$ is a root of $x^d \equiv 1$, hence is some $a^k$, $1 \le k \le d$ | Step 6 |
| 8 | By Lemma 6.5.1, $a^k$ has order $d$ iff $\gcd(k, d) = 1$; there are $\varphi(d)$ such $k$ | Lemma 6.5.1 |
| 9 | So $\psi(d) = \varphi(d)$ whenever $\psi(d) > 0$; in all cases $\psi(d) \le \varphi(d)$ | Steps 3 to 8 |
| 10 | If $\psi(d) < \varphi(d)$ for even one $d$, then $\sum\psi(d) < \sum\varphi(d)$, contradicting Steps 1 and 2 | Steps 1, 2, 9 |
| 11 | Hence $\psi(d) = \varphi(d)$ for every $d \mid p - 1$. For $d = p - 1$: $\psi(p - 1) = \varphi(p - 1) \ge 1$ | Step 10 |

**Remarks.** The proof is *non-constructive*: it proves that primitive roots exist without telling us how to find one. In practice we try $a = 2, 3, 5, \dots$ and use the **order test** of Lecture 4.4: $a$ is a primitive root modulo $p$ iff $a^{(p-1)/q} \not\equiv 1 \pmod p$ for every prime $q \mid p - 1$. The step "the $a^k$ are all the roots" used Lagrange's theorem in an essential way: for a composite modulus the equation $x^d \equiv 1$ can have more than $d$ roots, and the argument fails (as it must, since $8$ has no primitive root, Theorem 6.5.5).

## 6.5.3 Primitive roots modulo $p^k$ and $2p^k$

Throughout, $p$ is an **odd** prime. We need a lemma on how $p$-th powers raise the exponent of $p$ in $a - 1$.

```{admonition} Lemma 6.5.3 (Raising to the $p$-th power)
Let $p$ be an odd prime, $j \ge 1$, and $a = 1 + cp^j$ with $p \nmid c$. Then $a^p = 1 + c'p^{j+1}$ with $p \nmid c'$.
```

*Two-column proof.*

| Step | Statement | Reason |
|---|---|---|
| 1 | $a^p = 1 + p(cp^j) + \binom p2(cp^j)^2 + \sum_{i \ge 3}\binom pi(cp^j)^i$ | Binomial Theorem |
| 2 | The second term is $cp^{j+1}$ | Simplify |
| 3 | $p \mid \binom p2$ (as $p$ is odd), so the third term is divisible by $p^{2j+1}$, and $2j + 1 \ge j + 2$ because $j \ge 1$ | $\binom p2 = p(p-1)/2$ |
| 4 | Each term with $i \ge 3$ is divisible by $p^{3j}$, and $3j \ge j + 2$ | $j \ge 1$ |
| 5 | So $a^p \equiv 1 + cp^{j+1} \pmod{p^{j+2}}$, i.e., $a^p = 1 + c'p^{j+1}$ with $c' \equiv c \pmod p$ | Steps 2 to 4 |
| 6 | Hence $p \nmid c'$ | $p \nmid c$ |

```{admonition} Theorem 6.5.4 (Lifting primitive roots)
Let $p$ be an odd prime and $g$ a primitive root modulo $p$.
(a) Either $g$ or $g + p$ is a primitive root modulo $p^2$.
(b) Every primitive root modulo $p^2$ is a primitive root modulo $p^k$ for all $k \ge 1$.
(c) If $g$ is a primitive root modulo $p^k$ and $g$ is odd (replace $g$ by $g + p^k$ if needed), then $g$ is a primitive root modulo $2p^k$.
```

*Two-column proof of (a).*

| Step | Statement | Reason |
|---|---|---|
| 1 | $g$ and $g + p$ are both primitive roots modulo $p$ | They are congruent to $g$ modulo $p$ |
| 2 | Let $h$ be either of them and $m = \operatorname{ord}_{p^2}(h)$. Then $h^m \equiv 1 \pmod p$ so $(p - 1) \mid m$ | $\operatorname{ord}_p(h) = p - 1$ |
| 3 | $m \mid \varphi(p^2) = p(p - 1)$, so $m = p - 1$ or $m = p(p - 1)$ | Steps 2 and Euler's theorem |
| 4 | If $g^{p-1} \equiv 1 \pmod{p^2}$, then $(g + p)^{p-1} \equiv g^{p-1} + (p-1)g^{p-2}p \equiv 1 - pg^{p-2} \pmod{p^2}$ | Binomial Theorem, terms with $p^2$ vanish |
| 5 | $p \nmid g$, so $pg^{p-2} \not\equiv 0 \pmod{p^2}$, hence $(g + p)^{p-1} \not\equiv 1 \pmod{p^2}$ | Step 4 |
| 6 | So for at least one of $h = g, g + p$ we have $h^{p-1} \not\equiv 1 \pmod{p^2}$, so $m \ne p - 1$, so $m = p(p - 1) = \varphi(p^2)$ | Steps 3 and 5 |

*Two-column proof of (b).* Let $g$ be a primitive root modulo $p^2$.

| Step | Statement | Reason |
|---|---|---|
| 1 | $g^{p-1} = 1 + cp$ with $p \nmid c$ | $g^{p-1} \equiv 1 \pmod p$, and $g^{p-1} \not\equiv 1 \pmod{p^2}$ because $\operatorname{ord}_{p^2}(g) = p(p-1)$ |
| 2 | By Lemma 6.5.3 repeatedly, $g^{(p-1)p^{k-2}} = 1 + c_kp^{k-1}$ with $p \nmid c_k$, for every $k \ge 2$ | Induction on $k$ |
| 3 | In particular $g^{(p-1)p^{k-2}} \not\equiv 1 \pmod{p^k}$ | Step 2 |
| 4 | Let $m = \operatorname{ord}_{p^k}(g)$. Then $(p - 1) \mid m$ and $m \mid p^{k-1}(p - 1)$, so $m = (p-1)p^s$ with $0 \le s \le k - 1$ | Reduce modulo $p$; Euler's theorem |
| 5 | If $s \le k - 2$ then $m \mid (p-1)p^{k-2}$ and $g^{(p-1)p^{k-2}} \equiv 1 \pmod{p^k}$, contradicting Step 3 | Steps 3 and 4 |
| 6 | So $s = k - 1$ and $m = p^{k-1}(p - 1) = \varphi(p^k)$ | Steps 4 and 5 |

*Proof of (c).* $\varphi(2p^k) = \varphi(2)\varphi(p^k) = \varphi(p^k)$. If $g$ is odd and a primitive root modulo $p^k$, then $g^m \equiv 1 \pmod{2p^k}$ iff $g^m \equiv 1 \pmod{p^k}$ (since $g^m$ is odd, hence $\equiv 1 \pmod 2$ automatically), iff $\varphi(p^k) \mid m$. So the order modulo $2p^k$ is $\varphi(p^k) = \varphi(2p^k)$. $\blacksquare$

## 6.5.4 Which moduli have primitive roots?

```{admonition} Theorem 6.5.5 (Classification)
The integer $n \ge 1$ has a primitive root if and only if $n = 1, 2, 4, p^k$, or $2p^k$ with $p$ an odd prime and $k \ge 1$.
```

*Proof of sufficiency.* $n = 1, 2$: the residue $1$ has order $1 = \varphi(n)$. $n = 4$: $3$ has order $2 = \varphi(4)$. $n = p^k$ and $2p^k$: Theorems 6.5.2 and 6.5.4. $\blacksquare$

*Two-column proof of necessity.*

| Step | Statement | Reason |
|---|---|---|
| 1 | **Case $n = 2^k$, $k \ge 3$.** For odd $a$: $a^{2^{k-2}} \equiv 1 \pmod{2^k}$ | By induction: $k = 3$: $a^2 \equiv 1 \pmod 8$ for odd $a$; if $a^{2^{k-2}} = 1 + t2^k$ then $a^{2^{k-1}} = 1 + t2^{k+1} + t^22^{2k} \equiv 1 \pmod{2^{k+1}}$ |
| 2 | So every odd $a$ has order at most $2^{k-2} < 2^{k-1} = \varphi(2^k)$: no primitive root | Step 1 |
| 3 | **Case $n = ab$ with $\gcd(a, b) = 1$ and $a, b > 2$.** Then $\varphi(a)$ and $\varphi(b)$ are both even | $\varphi(m)$ is even for $m > 2$ (Module 3) |
| 4 | Let $L = \operatorname{lcm}(\varphi(a), \varphi(b)) = \dfrac{\varphi(a)\varphi(b)}{\gcd(\varphi(a), \varphi(b))} \le \dfrac{\varphi(a)\varphi(b)}{2}$ | Step 3: the gcd is at least 2 |
| 5 | For $\gcd(x, n) = 1$: $x^{\varphi(a)} \equiv 1 \pmod a$ and $x^{\varphi(b)} \equiv 1 \pmod b$, so $x^L \equiv 1 \pmod a$ and $\pmod b$, hence $\pmod n$ | Euler's theorem, CRT |
| 6 | $L \le \varphi(n)/2$ because $\varphi(n) = \varphi(a)\varphi(b)$, so no element has order $\varphi(n)$ | Steps 4 and 5 |
| 7 | Every $n$ outside $1, 2, 4, p^k, 2p^k$ falls under Case 1 or Case 2: either $n = 2^k$ with $k \ge 3$; or $n$ has two different odd prime factors, so take $a = p^e$ and $b = n/a$; or $n = 2^jp^e$ with $j \ge 2$, so take $a = 2^j \ge 4$ and $b = p^e$ | Unique factorization |

## 6.5.5 Consequences: counting solutions of $x^k \equiv 1$

```{admonition} Theorem 6.5.6 (Roots of unity)
Let $n$ have a primitive root $g$ (so $n = 1, 2, 4, p^k, 2p^k$) and let $N = \varphi(n)$. Then every unit modulo $n$ is $g^i$ for exactly one $i \in \{0, 1, \dots, N - 1\}$ (the **index** of the unit), and the congruence $x^k \equiv 1 \pmod n$ has exactly $\gcd(k, N)$ solutions.
```

*Proof.* The powers $g^0, \dots, g^{N-1}$ are $N$ distinct units (their number is $\varphi(n)$), so they are all of them. For $x = g^i$: $x^k \equiv 1$ iff $g^{ik} \equiv 1$ iff $N \mid ik$ iff $\dfrac{N}{\gcd(k, N)} \Bigm| i$. The number of $i \in \{0, \dots, N - 1\}$ with this property is $\gcd(k, N)$. $\blacksquare$

**Resolving earlier forward references.** (a) *Number of solutions of $x^{p-1} \equiv 1 \pmod{p^2}$:* $N = \varphi(p^2) = p(p - 1)$ and $\gcd(p - 1, p(p-1)) = p - 1$, so there are exactly $p - 1$ solutions (not $p(p-1)$). This is the count that the forward references in Lecture 4.5 (Exercise 22) asked for. (b) *Orders of elements:* by Theorem 6.5.2 the number of elements of order $d$ modulo $p$ is $\varphi(d)$ (Lecture 4.6, Exercise 10). (c) *Park–Miller:* $16807 = 7^5$ passes the order test modulo $2^{31} - 1$ (checked by computer for each prime factor of $2^{31} - 2$), so the multiplicative generator has the maximal period $2^{31} - 2$.

**Index arithmetic (preview).** If $g$ is a primitive root modulo $n$ and $a \equiv g^{i}$, write $\operatorname{ind}_g a = i \pmod{\varphi(n)}$. Then $\operatorname{ind}(ab) = \operatorname{ind} a + \operatorname{ind} b$: multiplication becomes addition, exactly like logarithms. Computing $\operatorname{ind}_g a$ for large $p$ is the **discrete logarithm problem**.

## 6.5.6 Do it by hand

**Example 6.5.2 (primitive roots modulo 13).** $\varphi(12) = 4$ primitive roots. Test $2$: $2^{12/2} = 2^6 = 64 \equiv -1$ and $2^{12/3} = 2^4 = 16 \equiv 3$; neither is 1, so $2$ is a primitive root. All primitive roots: $2^k$ with $\gcd(k, 12) = 1$: $k = 1, 5, 7, 11$: $2, 2^5 = 32 \equiv 6, 2^7 = 128 \equiv 11, 2^{11} = 2048 \equiv 7$. So $\{2, 6, 7, 11\}$.

**Example 6.5.3 (elements of each order modulo 13).** The orders are divisors of $12$: $d = 1, 2, 3, 4, 6, 12$ with $\varphi(d) = 1, 1, 2, 2, 2, 4$ elements, total $12$. For instance order 3: $2^{12/3 \cdot k}$ with $\gcd(k, 3) = 1$: $2^4 = 3$ and $2^8 = 9$.

**Example 6.5.4 (lifting to $p^2$ and $p^3$).** $p = 5$, $g = 2$ is a primitive root ($2, 4, 3, 1$). Check $2^4 = 16 \not\equiv 1 \pmod{25}$, so $2$ is a primitive root modulo $25$ (order $20$). Now $g = 7 \equiv 2 \pmod 5$ is also a primitive root modulo 5, but $7^4 = 2401 = 96\cdot 25 + 1 \equiv 1 \pmod{25}$, so $7$ is **not** a primitive root modulo 25, while $7 + 5 = 12$ is: $12^4 = 20736 = 829\cdot 25 + 11 \not\equiv 1$. By Theorem 6.5.4(b), $2$ is a primitive root modulo $125$, and since $2$ is even, $2 + 125 = 127$ is a primitive root modulo $250$.

**Example 6.5.5 (counting roots of unity).** $x^4 \equiv 1 \pmod{25}$: $N = 20$, $\gcd(4, 20) = 4$ solutions: $1, 7, 18, 24$ ($7^2 = 49 \equiv -1$, so $7^4 \equiv 1$; $18 \equiv -7$, $24 \equiv -1$). And $x^{p-1} \equiv 1 \pmod{p^2}$ for $p = 5$ has $p - 1 = 4$ solutions.

**Example 6.5.6 (a modulus with no primitive root).** Modulo $8$: $1^2 = 3^2 = 5^2 = 7^2 \equiv 1$, so every unit has order $1$ or $2$ while $\varphi(8) = 4$. Modulo $15$: $\varphi(15) = 8$ but $\operatorname{lcm}(\varphi(3), \varphi(5)) = \operatorname{lcm}(2, 4) = 4$, so every unit has order at most 4.

```{admonition} Common Mistakes
:class: warning
**Believing every modulus has a primitive root.** Only $1, 2, 4, p^k, 2p^k$ do; $8, 12, 15, 21, \dots$ do not.

**Believing a primitive root modulo $p$ is automatically one modulo $p^2$.** Not always: $7$ modulo $5$ versus $25$. Use $g$ or $g + p$.

**Confusing "the order of $a$ is $d$" with "$a^d = a$".** Order $d$ means $a^d \equiv 1$ and no smaller positive power is.

**Using the order test with the wrong exponents.** Test $a^{\varphi(n)/q}$ for each *prime* $q$ dividing $\varphi(n)$, not for each divisor.

**Forgetting that $a$ must be coprime to $n$.** Only units have orders.
```

**Quick Check 1.** How many primitive roots does 11 have?

**Quick Check 2.** If $\operatorname{ord}_{17}(3) = 16$, what is $\operatorname{ord}_{17}(3^6)$?

**Quick Check 3.** Does 10 have a primitive root?

```{admonition} Answers to Quick Checks
:class: dropdown
**1.** $\varphi(10) = 4$ (they are $2, 6, 7, 8$).

**2.** $16/\gcd(6, 16) = 16/2 = 8$.

**3.** $10 = 2\cdot 5$ is of the form $2p^k$, so yes: $\varphi(10) = 4$ and $3$ has order $4$ modulo $10$ ($3, 9, 7, 1$).
```

## 6.5.7 Counterexamples and flawed proofs

```{admonition} Where is the error?
A student argues: *"$\operatorname{ord}_7(2) = 3$, so by Lemma 6.5.1 and Euler's theorem the order of $2$ modulo $49$ is also $3$."*

**What is wrong?** The order modulo $49$ is a multiple of the order modulo 7 (so $3 \mid \operatorname{ord}_{49}(2)$) and divides $\varphi(49) = 42$, but nothing forces equality. Here $2^3 = 8 \not\equiv 1 \pmod{49}$, so the order is bigger: $\operatorname{ord}_{49}(2) = 21$. Lifting the modulus can multiply the order by a power of $p$.
```

**Is it true?** "If $g$ is a primitive root modulo $p$ then $g^{(p-1)/2} \equiv -1$." True: $g^{(p-1)/2}$ is a square root of 1 (since its square is $g^{p-1} \equiv 1$), hence $\pm 1$ by Lagrange, and it is not $1$ because the order is $p - 1$.

**Is it true?** "A primitive root modulo an odd prime is a quadratic residue." False: by the previous statement and Euler's criterion, $\left(\tfrac gp\right) = g^{(p-1)/2} = -1$, so every primitive root is a quadratic **non**-residue.

## 6.5.8 Now do it in Python

```python
import math
import random
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def is_prime(n):
    return n > 1 and all(n % q for q in range(2, int(n**0.5) + 1))

def phi(n):
    r, m, q = n, n, 2
    while q * q <= m:
        if m % q == 0:
            while m % q == 0: m //= q
            r -= r // q
        q += 1
    if m > 1: r -= r // m
    return r

def mult_order(a, n):
    k, x = 1, a % n
    while x != 1:
        x = x * a % n; k += 1
    return k

def prime_factors(n):
    f, q = [], 2
    while q * q <= n:
        if n % q == 0:
            f.append(q)
            while n % q == 0: n //= q
        q += 1
    if n > 1: f.append(n)
    return f

def is_primitive_root(g, n):
    if math.gcd(g, n) != 1: return False
    N = phi(n)
    return all(pow(g, N // q, n) != 1 for q in prime_factors(N))

# Theorem 6.5.2: for primes p < 500, the number of elements of order d equals phi(d) for every d | p-1
bad = 0; checked = 0
for p in [q for q in range(2, 500) if is_prime(q)]:
    counts = {}
    for a in range(1, p):
        d = mult_order(a, p); counts[d] = counts.get(d, 0) + 1
    for d in [d for d in range(1, p) if (p - 1) % d == 0]:
        checked += 1; bad += counts.get(d, 0) != phi(d)
print("(prime, divisor) pairs checked:", checked, "| mismatches with phi(d):", bad)
print("orders mod 7:", {a: mult_order(a, 7) for a in range(1, 7)}, "| primitive roots mod 13:", [g for g in range(1, 13) if is_primitive_root(g, 13)])
print("primitive roots mod 25 among 1..24:", [g for g in range(1, 25) if is_primitive_root(g, 25)])
print("7 mod 25: 7^4 mod 25 =", pow(7, 4, 25), "| 12 is primitive mod 25:", is_primitive_root(12, 25), "| ord_49(2) =", mult_order(2, 49))

# Number of primitive roots = phi(p-1), and the theorem 6.5.4 (a): g or g+p is a primitive root mod p^2; (b): then mod p^k
ps = [q for q in range(3, 200) if is_prime(q)]
cnt_ok = all(sum(is_primitive_root(g, p) for g in range(1, p)) == phi(p - 1) for p in ps)
lift_a = all(any(is_primitive_root(h, p * p) for h in (g, g + p)) for p in ps for g in range(1, p) if is_primitive_root(g, p))
fail_g = sum(not is_primitive_root(g, p * p) for p in ps for g in range(1, p) if is_primitive_root(g, p))
lift_b = all(is_primitive_root(g, p**k) for p in [3, 5, 7, 11, 13] for g in range(1, p * p) if is_primitive_root(g, p * p) for k in (3, 4))
print("primitive roots mod p counted = phi(p-1) for odd primes < 200:", cnt_ok, "| (a) holds:", lift_a, "| primitive roots mod p that fail mod p^2:", fail_g, "| (b) holds (k=3,4):", lift_b)

# Theorem 6.5.5: brute-force classification for n <= 400
def has_pr(n):
    return n == 1 or any(is_primitive_root(g, n) for g in range(1, n))
def predicted(n):
    if n in (1, 2, 4): return True
    m = n // 2 if n % 2 == 0 and (n // 2) % 2 == 1 else n
    if m % 2 == 0: return False
    ps_ = prime_factors(m)
    return len(ps_) == 1
mismatch = [n for n in range(1, 401) if has_pr(n) != predicted(n)]
print("moduli n <= 400 with a primitive root:", sum(has_pr(n) for n in range(1, 401)), "| mismatches with the classification:", mismatch)
print("n <= 30 with a primitive root:", [n for n in range(1, 31) if has_pr(n)])

# Theorem 6.5.6: number of solutions of x^k = 1 mod p^2 is gcd(k, phi(p^2)); x^(p-1) = 1 mod p^2 has p-1 solutions
bad = 0; tot = 0
for n in [9, 25, 27, 49, 121, 169, 14, 18]:
    for k in range(1, 40):
        sols = sum(pow(x, k, n) == 1 for x in range(n) if math.gcd(x, n) == 1)
        tot += 1; bad += sols != math.gcd(k, phi(n))
print("x^k = 1 counts checked:", tot, "| mismatches with gcd(k, phi(n)):", bad)
print("solutions of x^(p-1) = 1 mod p^2 for p = 3,5,7,11,13:", [sum(pow(x, p - 1, p * p) == 1 for x in range(p * p)) for p in (3, 5, 7, 11, 13)])
```

All checks confirm the theory: for every prime below 500 and every divisor $d$ of $p - 1$ there are exactly $\varphi(d)$ residues of order $d$; every prime below 200 has exactly $\varphi(p - 1)$ primitive roots; one of $g$, $g + p$ is a primitive root modulo $p^2$ (and some primitive roots modulo $p$ fail modulo $p^2$, as $7$ modulo $25$ does); the brute-force list of moduli with primitive roots matches the classification; and $x^k \equiv 1$ has $\gcd(k, \varphi(n))$ solutions.

## 6.5.9 Data science connection

**Diffie–Hellman key exchange.** Two parties publicly agree on a prime $p$ and a generator $g$. Alice picks a secret $a$ and sends $A = g^a \bmod p$; Bob picks $b$ and sends $B = g^b \bmod p$; both compute the shared secret $s = B^a = A^b = g^{ab} \bmod p$ (Diffie and Hellman, "New Directions in Cryptography," *IEEE Transactions on Information Theory*, 1976). An eavesdropper sees $p, g, A, B$ and would have to find $a$ from $A = g^a$, the **discrete logarithm**. Primitive roots matter in two ways. First, if $g$ is a primitive root, the public value $A$ can be *any* of the $p - 1$ units, so the secret $a$ is hidden among $p - 1$ possibilities; if $g$ has small order $d$, only $d$ different public values exist and an attacker needs only $d$ guesses. Second, a **safe prime** $p = 2q + 1$ ($q$ prime) makes the order test trivial: the possible orders are $1, 2, q, 2q$, and $g$ is a primitive root iff $g^2 \not\equiv 1$ and $g^q \not\equiv 1$.

We run three experiments (all computed; no external data). **(1)** For the safe prime $p = 1019$, count the elements of each order. **(2)** For a small safe prime, verify that all key-exchange outputs agree and count how many different public values each choice of $g$ yields. **(3)** Measure the cost of the discrete logarithm for safe primes of $b$ bits: brute force (try $a = 0, 1, 2, \dots$) against baby-step giant-step (BSGS), which finds $a$ in about $\sqrt p$ steps by writing $a = im + j$ with $m = \lceil\sqrt p\,\rceil$ and matching $A\,g^{-im}$ with the table of $g^j$ (the method itself is cited, not proved here; its correctness is Exercise 22).

```python
def is_prime_mr(n):
    if n < 2: return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % q == 0: return n == q
    d, s = n - 1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):      # deterministic for n < 3.3e24
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True

def safe_prime(bits, rg):
    while True:
        q = rg.getrandbits(bits - 1) | (1 << (bits - 2)) | 1
        if is_prime_mr(q) and is_prime_mr(2 * q + 1): return 2 * q + 1, q

def generator(p, q, rg):                       # safe prime: order test needs only g^2 and g^q
    while True:
        g = rg.randrange(2, p - 1)
        if pow(g, 2, p) != 1 and pow(g, q, p) != 1: return g

# (1) orders modulo the safe prime 1019 (q = 509)
p0, q0 = 1019, 509
print("1019 and 509 prime:", is_prime(1019), is_prime(509))
orders = pd.Series([mult_order(a, p0) for a in range(1, p0)]).value_counts().sort_index()
print("elements of each order mod 1019:", orders.to_dict(), "| phi(d):", {d: phi(d) for d in orders.index})

# (2) key exchange with a primitive root and with a generator of small order
rg = random.Random(6505)
p, q = safe_prime(24, rg)
g = generator(p, q, rg)
a, b = rg.randrange(2, p - 1), rg.randrange(2, p - 1)
A, B = pow(g, a, p), pow(g, b, p)
print("p =", p, "| g =", g, "| shared secrets agree:", pow(B, a, p) == pow(A, b, p))
bad_g = p - 1                                    # order 2
print("public values reachable with a primitive root g:", len({pow(g, x, p) for x in range(1, p)}), "of", p - 1,
      "| with g = p - 1 (order 2):", len({pow(bad_g, x, p) for x in range(1, p)}))

# (3) cost of discrete logs: brute force vs baby-step giant-step on safe primes of b bits
def dlog_brute(g, h, p):
    x, steps = 1, 0
    while x != h:
        x = x * g % p; steps += 1
    return steps, steps
def dlog_bsgs(g, h, p):
    m = math.isqrt(p) + 1
    table = {}; x = 1
    for j in range(m):
        table.setdefault(x, j); x = x * g % p
    factor = pow(g, -m, p); y = h; steps = m
    for i in range(m):
        steps += 1
        if y in table: return i * m + table[y], steps
        y = y * factor % p
    return None, steps

rows = []
for bits in range(12, 41, 4):
    p, q = safe_prime(bits, rg); g = generator(p, q, rg)
    bf = []; bs = []
    for _ in range(5):
        x = rg.randrange(2, p - 1); h = pow(g, x, p)
        xx, s = dlog_bsgs(g, h, p); assert pow(g, xx, p) == h; bs.append(s)
        if bits <= 20: bf.append(dlog_brute(g, h, p)[0])
    rows.append((bits, p, np.mean(bf) if bf else np.nan, np.mean(bs)))
cost = pd.DataFrame(rows, columns=["bits", "p", "brute_steps", "bsgs_steps"])
print(cost.to_string(index=False, float_format=lambda v: f"{v:,.0f}"))

# share of primitive roots equals phi(p-1)/(p-1)
pp = [q for q in range(3, 2000) if is_prime(q)]
share = [sum(is_primitive_root(g, p) for g in range(1, p)) / (p - 1) for p in pp]
theory = [phi(p - 1) / (p - 1) for p in pp]
print("share of primitive roots equals phi(p-1)/(p-1) for all", len(pp), "primes < 2000:", np.allclose(share, theory))

fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
ax[0].plot(pp, share, ".", ms=4, color="#4C72B0", label="measured share of primitive roots")
ax[0].plot(pp, theory, "x", ms=3, color="#C44E52", label="phi(p-1)/(p-1)")
ax[0].set_xlabel("prime p"); ax[0].set_ylabel("share of residues that are primitive roots"); ax[0].legend(fontsize=8)
ax[0].set_title("Exactly phi(p-1) primitive roots")
ax[1].loglog(cost.bits, cost.bsgs_steps, "o-", color="#4C72B0", label="baby-step giant-step (about sqrt p)")
okb = cost.brute_steps.notna()
ax[1].loglog(cost.bits[okb], cost.brute_steps[okb], "s-", color="#C44E52", label="brute force (about p/2)")
ax[1].set_xlabel("bits of the safe prime"); ax[1].set_ylabel("steps to find the discrete log (mean of 5)"); ax[1].legend(fontsize=8)
ax[1].set_title("Cost of the discrete logarithm")
plt.tight_layout(); plt.savefig("../figures/fig_6_5_dh.png", dpi=130)
```

![Figure 6.5](figures/fig_6_5_dh.png)

*Figure 6.5. Left: for every prime below 2,000, the measured share of residues that are primitive roots coincides with $\varphi(p - 1)/(p - 1)$. Right: the average number of steps to compute a discrete logarithm modulo a safe prime of $b$ bits, by brute force (only measured up to 20 bits) and by baby-step giant-step.*

**Reading the result.** Modulo $1019$ the elements have orders $1, 2, 509, 1018$ in numbers $1, 1, 508, 508$, which equal $\varphi(1), \varphi(2), \varphi(509), \varphi(1018)$ as Theorem 6.5.2 predicts; half of the nonzero residues (508 of 1,018) are primitive roots. For the 24-bit safe prime $p = 11{,}096{,}507$ the shared secrets agree, a primitive root reaches all $11{,}096{,}506$ possible public values, and $g = p - 1$ reaches only $2$. In the cost table, going from 12 to 20 bits (a factor of about $346$ in $p$) raised brute-force steps from $1{,}720$ to $396{,}642$ (about $230\times$) and BSGS steps from $86$ to $1{,}390$ (about $16\times$). Over the whole 12 to 40 bit range BSGS needed $1{,}142{,}537$ steps at 40 bits, against an expected brute-force cost near $p/2 \approx 2.8\times 10^{11}$ (not measured). Theory: brute force grows like $p$ and BSGS like $\sqrt p$, so each added bit of $p$ doubles the first and multiplies the second by about $\sqrt 2$. Both costs are still exponential in the number of bits, which is why real deployments use much larger primes. I have not verified current key-size guidance or the speed of index-calculus attacks here, so consult a current standard before choosing parameters. These toy sizes offer no security.

**Looking ahead.** Module 7 returns to equations in integers: Pythagorean triples, sums of squares, and Pell's equation, whose solutions we already met as the convergents of $\sqrt 2$ and $\sqrt 3$ in Lecture 6.3.

## 6.5.10 Exercises

### Quick Check

1. How many primitive roots does 13 have? 17?
2. If $\operatorname{ord}_{11}(2) = 10$, what is $\operatorname{ord}_{11}(2^4)$?
3. Does $12$ have a primitive root? Does $18$?
4. True or false: a primitive root modulo an odd prime is a quadratic residue.

### Basic Practice

5. Find the order of $2$ and of $3$ modulo $17$, and list all primitive roots modulo $17$.
6. Find a primitive root modulo $19$ using the order test, and count how many there are.
7. Show that $3$ is a primitive root modulo $7$ and determine whether it is a primitive root modulo $49$.
8. For each divisor $d$ of $12$ list the elements of order $d$ modulo $13$ (use $2$ as a primitive root).

### Intermediate Practice

9. Prove, as a two-column proof, that if $g$ is a primitive root modulo an odd prime $p$ then $g^{(p-1)/2} \equiv -1 \pmod p$.
10. Prove that no primitive root modulo an odd prime $p$ is a quadratic residue, and that when $p - 1$ is a power of 2 (a Fermat prime) *every* quadratic non-residue is a primitive root. (Hint: Euler's criterion, Lecture 5.3.)
11. Prove that the number of primitive roots modulo $p^k$ is $\varphi(p^{k-1}(p-1))$.
12. Prove that if $g$ is a primitive root modulo $n$, then $g^k$ is a primitive root iff $\gcd(k, \varphi(n)) = 1$.

### Conceptual Understanding

13. **Valid or invalid?** "$\operatorname{ord}_7(2) = 3$, so $\operatorname{ord}_{49}(2) = 3$." Decide; compute the true value.
14. **Is it true?** "If $g$ is a primitive root modulo $p$, it is a primitive root modulo $p^2$." Use $p = 5$, $g = 7$.
15. **Counterexample or proof?** "Every integer $n > 2$ has a primitive root." Decide using $n = 8$ and $n = 15$.
16. **Where is the error?** "There are $5$ elements of order $5$ modulo $11$, because $5 \mid 10$." Correct it.

### Python Practice

17. Verify Theorem 6.5.2 for all primes below 1,000 (count elements of each order and compare with $\varphi(d)$).
18. For $n \le 200$ list the $n$ that have a primitive root and the number of primitive roots, and compare with $\varphi(\varphi(n))$.
19. For each prime $p < 1000$ find the smallest primitive root and plot it against $p$. What is the largest value? (No bound is proved here.)
20. Run the Diffie–Hellman toy with a 30-bit safe prime. Show that if Alice uses $g$ of order $q$ (a square), the shared secret lies in a subgroup of size $q$, and count the distinct secrets over 1,000 random exchanges.

### Visualization Practice

21. Plot $x \mapsto g^x \bmod 17$ for $x = 0, \dots, 31$ with $g = 3$ (primitive) and $g = 2$ (order 8).

### Challenge

22. Prove that baby-step giant-step is correct: if $a = im + j$ with $0 \le j < m$, then $A\,g^{-im} = g^j$.
23. Prove Wilson's theorem from primitive roots: the product of all units modulo $p$ is $g^{0 + 1 + \cdots + (p-2)}$; show it is $\equiv -1$.

### Hints and Solutions

```{admonition} Solutions to Quick Check
:class: dropdown
1. $\varphi(12) = 4$ for 13; $\varphi(16) = 8$ for 17.
2. $10/\gcd(4, 10) = 10/2 = 5$.
3. $12 = 4\cdot 3$ is not of the form $1, 2, 4, p^k, 2p^k$: no. $18 = 2\cdot 3^2$: yes.
4. False: $g^{(p-1)/2} \equiv -1$, so $\left(\tfrac gp\right) = -1$.
```

```{admonition} Solutions to Basic Practice
:class: dropdown
5. $\operatorname{ord}_{17}(2) = 8$ ($2^8 = 256 = 15\cdot 17 + 1$ and $2^4 = 16 \ne 1$). $\operatorname{ord}_{17}(3) = 16$ ($3^8 \equiv -1$). Primitive roots: $3^k$ with $\gcd(k, 16) = 1$: $3, 10, 5, 11, 14, 7, 12, 6$, i.e., $\{3, 5, 6, 7, 10, 11, 12, 14\}$.
6. $18 = 2\cdot 3^2$; test $2$: $2^9 = 512 = 26\cdot 19 + 18 \equiv -1 \ne 1$ and $2^6 = 64 \equiv 7 \ne 1$, so $2$ is a primitive root modulo $19$. There are $\varphi(18) = 6$.
7. $3$ modulo 7: $3^2 = 2$, $3^3 = 6$, order 6, yes. Modulo 49: $3^6 = 729 = 14\cdot 49 + 43 \not\equiv 1$, so $3$ is a primitive root modulo 49.
8. Order 1: $\{1\}$; order 2: $\{12\}$; order 3: $\{3, 9\}$; order 4: $\{5, 8\}$; order 6: $\{4, 10\}$; order 12: $\{2, 6, 7, 11\}$. (Check by computer.)
```

```{admonition} Solutions to Intermediate Practice
:class: dropdown
9. $y = g^{(p-1)/2}$ satisfies $y^2 = g^{p-1} \equiv 1$, so $y \equiv \pm 1$ (Lagrange: $y^2 - 1$ has at most 2 roots). $y \not\equiv 1$ because $0 < (p-1)/2 < p - 1 = \operatorname{ord}(g)$. So $y \equiv -1$.
10. By Euler's criterion $\left(\tfrac gp\right) \equiv g^{(p-1)/2} \equiv -1$. The primitive roots are $\varphi(p-1)$ of the $(p-1)/2$ non-residues; if $p - 1 = 2^s$ then $\varphi(p-1) = 2^{s-1} = (p-1)/2$, so *every* non-residue is a primitive root. Check with $p = 17$: 8 primitive roots, 8 non-residues.
11. Theorem 6.5.4(b) and the count of generators of a cyclic group of order $N = \varphi(p^k)$ is $\varphi(N)$ (Exercise 12).
12. By Theorem 6.5.6 the powers of $g$ are all the units and $\operatorname{ord}(g^k) = N/\gcd(k, N)$ by Lemma 6.5.1; this equals $N$ iff $\gcd(k, N) = 1$.
```

```{admonition} Solutions to Conceptual Understanding
:class: dropdown
13. Invalid: $2^3 = 8 \not\equiv 1 \pmod{49}$. The order modulo 49 is a multiple of 3 dividing 42 and not 3; $2^{21} \equiv 1$, so it is $21$ (check by computer).
14. False: $7 \equiv 2$ is a primitive root modulo 5 but $7^4 \equiv 1 \pmod{25}$.
15. False: $8$ and $15$ have none (Examples 6.5.6).
16. The number of elements of order 5 is $\varphi(5) = 4$, not 5.
```

```{admonition} Hints for Python, Visualization, and Challenge problems
:class: dropdown
**17.** Reuse the code of Section 6.5.8 with `range(2, 1000)`.

**18.** Compare `sum(is_primitive_root(g, n) for g in range(1, n))` with `phi(phi(n))`.

**19.** For the smallest primitive roots: start at $g = 2$ and use the order test.

**20.** A generator of order $q$ is $g^2$ for a primitive root $g$ (a square); the shared secret then lies in the subgroup of squares, which has $q = (p-1)/2$ elements: one bit of the secret leaks (whether it is a square).

**21.** Use `[pow(3, x, 17) for x in range(32)]`.

**22.** $g^j = g^{a - im} = g^ag^{-im} = A\,g^{-im}$.

**23.** $\prod_{x \in \text{units}}x = \prod_{i=0}^{p-2}g^i = g^{(p-1)(p-2)/2} = (g^{(p-1)/2})^{p-2} \equiv (-1)^{p-2}$, which is $-1$ for odd $p$ (and the case $p = 2$ is trivial).
```

## 6.5.11 Summary

Modulo a prime $p$, the number of residues of order $d$ is exactly $\varphi(d)$ for each $d \mid p - 1$, so there are $\varphi(p-1) \ge 1$ primitive roots. The proof combines **Lagrange's theorem** (at most $d$ roots of $x^d \equiv 1$) with the identity $\sum_{d \mid n}\varphi(d) = n$. Lifting: for odd $p$, $g$ or $g + p$ is a primitive root modulo $p^2$, any primitive root modulo $p^2$ works modulo all $p^k$ (the key is that $a = 1 + cp^j$ gives $a^p = 1 + c'p^{j+1}$), and an odd one works modulo $2p^k$. Primitive roots exist **exactly** for $n = 1, 2, 4, p^k, 2p^k$. When a primitive root exists, $x^k \equiv 1$ has $\gcd(k, \varphi(n))$ solutions and multiplication becomes addition of indices. In cryptography this structure is the basis of Diffie–Hellman: the generator must have large order, and the difficulty of the discrete logarithm protects the shared secret.

```{admonition} Say it out loud
:class: note
In 60 seconds, explain to a classmate why there are exactly $\varphi(d)$ elements of order $d$ modulo a prime, naming the two facts (Lagrange's theorem and the identity $\sum_{d \mid n}\varphi(d) = n$) that the proof combines.
```

*Parallel reading:* Burton, *Elementary Number Theory*, Chapter 8 (Section 8.1 The Order of an Integer Modulo $n$, Section 8.2 Primitive Roots for Primes, Section 8.3 Composite Numbers Having Primitive Roots, Section 8.4 The Theory of Indices); Rosen, *Elementary Number Theory and Its Applications*, Section 8.1 (Order and Primitive Roots), Section 8.2 (Primitive Roots for Primes), Section 8.3 (The Existence of Primitive Roots), and Section 8.4 (Index Arithmetic).
