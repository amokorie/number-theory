import matplotlib
matplotlib.use('Agg')
import math
import random
from fractions import Fraction
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def is_prime(n):
    return n > 1 and all(n % q for q in range(2, int(n**0.5) + 1))

def mult_order(g, m):
    """Least k >= 1 with g^k = 1 mod m (needs gcd(g, m) = 1)."""
    k, x = 1, g % m
    while x != 1:
        x = x * g % m; k += 1
    return k

def expansion(a, b, base=10):
    """Return (pre-period digits, repeating digits) of a/b in the given base by tracking remainders."""
    seen = {}; digits = []; r = a % b
    while r not in seen and r != 0:
        seen[r] = len(digits)
        r *= base; digits.append(r // b); r %= b
    if r == 0: return digits, []
    s = seen[r]; return digits[:s], digits[s:]

def split_b(b, base=10):
    """b = (primes dividing base)^stuff * b' with gcd(b', base) = 1; return (pre-period length, b')."""
    t = 0; bp = b
    for p in [q for q in range(2, base + 1) if is_prime(q) and base % q == 0]:
        e = 0
        while bp % p == 0: bp //= p; e += 1
        t = max(t, e)
    return t, bp

print("1/7 :", expansion(1, 7), "| 3/11:", expansion(3, 11), "| 1/12:", expansion(1, 12), "| 1/6:", expansion(1, 6), "| 7/40:", expansion(7, 40))
print("1/13:", expansion(1, 13), "| 1/41:", expansion(1, 41), "| 1/101:", expansion(1, 101))
print("repeating blocks to fractions: 0.(142857) =", Fraction(142857, 10**6 - 1), "| 0.1(6) =", Fraction(16 - 1, 90), "| 0.(18) =", Fraction(18, 99))

# Theorem 6.4.3 checked for every reduced a/b with b <= 400 (and a < b), in base 10 and base 2
bad = {10: 0, 2: 0}; checked = 0
for base, bmax in ((10, 400), (2, 120)):
    for b in range(2, bmax + 1):
        for a in range(1, b):
            if math.gcd(a, b) != 1: continue
            pre, rep = expansion(a, b, base); t, bp = split_b(b, base)
            exp_period = 0 if bp == 1 else mult_order(base, bp)
            bad[base] += (len(rep) != exp_period) or (len(pre) > t)
            checked += 1
print("reduced fractions checked:", checked, "| mismatches with Theorem 6.4.3 (period, and pre-period <= t) in base 10, base 2:", bad[10], bad[2])
# exact pre-period: it equals t = max(alpha, beta) for a/b in lowest terms with b' > 1... check separately for base 10
exact_pre = all(len(expansion(a, b)[0]) == split_b(b)[0] for b in range(2, 301) for a in range(1, b) if math.gcd(a, b) == 1 and split_b(b)[1] > 1)
print("pre-period equals max(alpha, beta) whenever the expansion does not terminate (b <= 300):", exact_pre)

full = [p for p in range(3, 200) if is_prime(p) and p not in (5,) and mult_order(10, p) == p - 1]
print("full-reptend primes < 200:", full)
print("period of 1/p divides p-1 for all primes 3 < p < 2000:", all((p - 1) % mult_order(10, p) == 0 for p in range(3, 2000) if is_prime(p) and p != 5))
print("cyclic number 142857 times 1..6:", [142857 * k for k in range(1, 7)])

def cf_terms(x):
    a, b = x.numerator, x.denominator; t = []
    while b:
        q, r = divmod(a, b); t.append(q); a, b = b, r
    return t
def convergents(t):
    p_prev, q_prev, p, q = 1, 0, t[0], 1; out = [(p, q)]
    for a in t[1:]:
        p_prev, q_prev, p, q = p, q, a * p + p_prev, a * q + q_prev; out.append((p, q))
    return out

def recover(N, L, Pmax):
    X = Fraction(N, 1 << L)
    cands = [(p, q) for p, q in convergents(cf_terms(X)) if q <= Pmax and (p << L) // q == N]
    return Fraction(*cands[-1]) if cands else None

rg = random.Random(6404)
Pmax = 2**20
primes = []
while len(primes) < 200:
    p = rg.randrange(2**15, 2**20) | 1
    if is_prime(p): primes.append(p)
Ls = [20, 30, 36, 40, 41, 42, 46, 50, 60]
succ = []
for L in Ls:
    ok = 0
    for p in primes:
        a = rg.randrange(1, p); N = (a << L) // p
        ok += recover(N, L, Pmax) == Fraction(a, p)
    succ.append(ok / len(primes))
print("observed bits L ->  share of 200 primes recovered exactly:", dict(zip(Ls, succ)))
print("theory: guaranteed for L >= 2 log2(P) + 1 =", 2 * 20 + 1)

bal = []
for p in [q for q in range(3, 400) if is_prime(q) and mult_order(2, q) == q - 1]:
    x, ones = 5 % p or 1, 0
    for _ in range(p - 1):
        x *= 2
        if x >= p: x -= p; ones += 1
    bal.append((p, ones, (p - 1) // 2))
print("primes < 400 with 2 a primitive root:", len(bal), "| one period has exactly (p-1)/2 ones for", sum(o == h for _, o, h in bal), "of them")

fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
ns = [n for n in range(3, 301) if math.gcd(n, 10) == 1]
per = [mult_order(10, n) for n in ns]
col = ["#C44E52" if (is_prime(n) and mult_order(10, n) == n - 1) else "#999999" for n in ns]
ax[0].scatter(ns, per, s=9, c=col)
ax[0].plot([3, 300], [2, 299], "k--", lw=0.8, label="n - 1")
ax[0].set_xlabel("denominator n (coprime to 10)"); ax[0].set_ylabel("period of 1/n"); ax[0].legend()
ax[0].set_title("Red: full-reptend primes (period n - 1)")
ax[1].plot(Ls, succ, "o-", color="#4C72B0")
ax[1].axvline(41, color="k", ls="--", lw=1, label="2 log2(P) + 1 = 41")
ax[1].set_xlabel("observed bits L"); ax[1].set_ylabel("share of fractions recovered"); ax[1].legend()
ax[1].set_title("A rational bit stream is predictable")
plt.tight_layout(); plt.savefig("../figures/fig_6_4_period.png", dpi=130)
