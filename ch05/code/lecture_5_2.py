import matplotlib
matplotlib.use('Agg')
import math
import random
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def f(x): return x * x - 2
def df(x): return 2 * x

def hensel_lift(f, df, r, p, k):
    """Lift a root r mod p^k to a root mod p^(k+1) when df(r) is not divisible by p."""
    c = (f(r) // p**k) % p
    inv = pow(df(r) % p, -1, p)
    t = (-c * inv) % p
    return r + t * p**k

for r0 in [3, 4]:
    r, p = r0, 7
    chain = [r]
    for k in range(1, 6):
        r = hensel_lift(f, df, r, p, k)
        chain.append(r % p**(k + 1))
    print("start", r0, "-> roots mod 7, 7^2, ...:", chain)

def count_roots_pk(p, k):
    m = p**k
    return sum((x * x - 2) % m == 0 for x in range(m))
print("number of roots of x^2 = 2 mod 7^k, k = 1..4:", [count_roots_pk(7, k) for k in range(1, 5)])

# vanishing derivative examples
print("x^2+x+7 mod 27:", [x for x in range(27) if (x * x + x + 7) % 27 == 0])
print("x^2-1 mod 2^k, k = 1..8:", [sum((x * x - 1) % 2**k == 0 for x in range(2**k)) for k in range(1, 9)])
print("x^2-1 mod 16:", [x for x in range(16) if (x * x - 1) % 16 == 0], "| mod 120 count:", sum((x * x - 1) % 120 == 0 for x in range(120)))
print("x^2+3 mod 3 and mod 9:", [x for x in range(3) if (x * x + 3) % 3 == 0], [x for x in range(9) if (x * x + 3) % 9 == 0])
print("x^2 = 2 mod 5831 (7^3 * 17): count =", sum((x * x - 2) % 5831 == 0 for x in range(5831)))

MASK = (1 << 64) - 1
def inv_newton(a, iters=5):
    x = a
    for _ in range(iters):
        x = (x * (2 - a * x)) & MASK
    return x

rng = random.Random(5202)
odds = [rng.getrandbits(64) | 1 for _ in range(10000)]
ok = all((a * inv_newton(a)) & MASK == 1 for a in odds)
print("odd 64-bit multipliers tested:", len(odds), "| all inverses correct after 5 iterations:", ok)
print("agree with pow(a, -1, 2**64):", all(inv_newton(a) == pow(a, -1, 1 << 64) for a in odds[:1000]))
print("after 4 iterations (should fail for some):", sum((a * inv_newton(a, 4)) & MASK != 1 for a in odds), "of", len(odds))

# number of correct low bits after each iteration
def correct_bits(a, x):
    d = (a * x - 1) & MASK
    return 64 if d == 0 else (d & -d).bit_length() - 1
bits = np.array([[correct_bits(a, inv_newton(a, j)) for j in range(0, 6)] for a in odds[:2000]])
print("minimum correct bits after 0..5 iterations:", bits.min(axis=0).tolist())
print("mean correct bits after 0..5 iterations:", np.round(bits.mean(axis=0), 2).tolist())

# scrambling IDs: multiply by an odd constant, then unscramble
A = 0x9E3779B97F4A7C15            # an odd 64-bit constant (the golden-ratio constant used in multiplicative hashing)
ids = list(range(1, 100001))
scr = [(A * i) & MASK for i in ids]
print("A is odd:", A % 2 == 1, "| 100,000 sequential IDs map to distinct values:", len(set(scr)) == len(ids))
Ainv = inv_newton(A)
print("unscrambled correctly:", all((s * Ainv) & MASK == i for s, i in zip(scr, ids)))

fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
js = np.arange(0, 6)
ax[0].plot(js, np.minimum(3 * 2.0**js, 64), "k--", label="guaranteed: 3 * 2^j (capped at 64)")
ax[0].plot(js, bits.mean(axis=0), "o-", color="#4C72B0", label="mean over 2,000 random odd a")
ax[0].plot(js, bits.min(axis=0), "s-", color="#C44E52", label="minimum over 2,000 random odd a")
ax[0].set_xlabel("Newton iterations j"); ax[0].set_ylabel("correct low bits of the inverse"); ax[0].legend(fontsize=7); ax[0].set_title("Bits of accuracy double each step")
ax[1].scatter(ids[:300], [s / 2**64 for s in scr[:300]], s=6, color="#4C72B0")
ax[1].set_xlabel("sequential ID i"); ax[1].set_ylabel("(A * i mod 2^64) / 2^64"); ax[1].set_title("Scrambled IDs: reversible, but lattice-like")
plt.tight_layout(); plt.savefig("../figures/fig_5_2_newton.png", dpi=130)
