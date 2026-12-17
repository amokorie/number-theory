import matplotlib
matplotlib.use('Agg')
import math
import random
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def two_square_flags(N):
    flag = np.zeros(N + 1, dtype=bool)
    for x in range(math.isqrt(N) + 1):
        ys = np.arange(0, math.isqrt(N - x * x) + 1)
        flag[x * x + ys * ys] = True
    return flag

def spf_sieve(N):
    spf = np.arange(N + 1)
    for p in range(2, math.isqrt(N) + 1):
        if spf[p] == p:
            idx = np.arange(p * p, N + 1, p)
            m = spf[idx] == idx
            spf[idx[m]] = p
    return spf

def criterion(n, spf):
    """Theorem 7.2.4: every prime = 3 (mod 4) occurs to an even power."""
    while n > 1:
        q, e = int(spf[n]), 0
        while n % q == 0:
            n //= q; e += 1
        if q % 4 == 3 and e % 2: return False
    return True

N = 300_000
flag = two_square_flags(N)
spf = spf_sieve(N)
mismatch = [n for n in range(1, N + 1) if flag[n] != criterion(n, spf)]
print("n <= 300000: sums of two squares:", int(flag[1:].sum()), "| mismatches with Theorem 7.2.4:", len(mismatch))
print("n <= 30 that are sums of two squares:", [n for n in range(1, 31) if flag[n]])

def is_prime(n):
    return n > 1 and all(n % q for q in range(2, math.isqrt(n) + 1))

def sqrt_minus_one(p):
    for g in range(2, p):
        a = pow(g, (p - 1) // 4, p)
        if a * a % p == p - 1: return min(a, p - a)

def hsc(p):
    """Hermite-Serret-Cornacchia: run Euclid on (p, a) until the remainder is below sqrt(p)."""
    a, b = p, sqrt_minus_one(p)
    r = math.isqrt(p)
    while b > r:
        a, b = b, a % b
    s = math.isqrt(p - b * b)
    return b, s

primes = [p for p in range(5, 100_000) if p % 4 == 1 and is_prime(p)]
fails = [p for p in primes if sum(t * t for t in hsc(p)) != p]
print("primes = 1 mod 4 below 10^5:", len(primes), "| Hermite-Serret-Cornacchia failures:", len(fails), "| hsc(10009) =", hsc(10009))
print("odd primes = 3 mod 4 below 1000 with a representation:",
      sum(flag[p] for p in range(3, 1000) if is_prime(p) and p % 4 == 3))

# Jacobi's formula r2(n) = 4 (d1 - d3), checked against a direct count on a grid
R = 1000
xs = np.arange(-R, R + 1)
r2 = np.bincount((xs[:, None] ** 2 + xs[None, :] ** 2).ravel(), minlength=R * R + 1)
M = 3000
d1 = np.zeros(M + 1, dtype=np.int64); d3 = np.zeros(M + 1, dtype=np.int64)
for d in range(1, M + 1):
    if d % 4 == 1: d1[d::d] += 1
    elif d % 4 == 3: d3[d::d] += 1
print("r2(n) == 4 (d1 - d3) for all 1 <= n <= 3000:", bool(np.all(r2[1:M + 1] == 4 * (d1[1:M + 1] - d3[1:M + 1]))),
      "| r2(5), r2(25), r2(3), r2(10) =", [int(r2[n]) for n in (5, 25, 3, 10)])

# (1) tie-free k: cumulative number of non-origin grid points up to squared distance n
cum = np.cumsum(r2[1:])                                       # cum[n-1] = r2(1) + ... + r2(n)
tie_free = sorted(set(int(c) for c in cum[:200]))
print("tie-free k up to 100:", [k for k in tie_free if k <= 100])
print("number of tie-free k in 1..100:", sum(k <= 100 for k in tie_free))

# (2) five nearest neighbors of a grid point, with 200 random orderings of the table
side = 21
gx, gy = np.meshgrid(np.arange(-side, side + 1), np.arange(-side, side + 1))
P = np.column_stack([gx.ravel(), gy.ravel()])
P = P[~np.all(P == 0, axis=1)]
d2 = (P ** 2).sum(axis=1)
rg = np.random.default_rng(7201)
outcomes = set()
for _ in range(200):
    perm = rg.permutation(len(P))
    order = perm[np.argsort(d2[perm], kind="stable")][:5]
    outcomes.add(frozenset(map(tuple, P[order])))
print("distinct sets of '5 nearest neighbors' over 200 row orders:", len(outcomes))
print("squared distances of the 5 nearest:", sorted(d2)[:5], "| points at squared distance 1 and 2:", int((d2 == 1).sum()), int((d2 == 2).sum()))

# (3) share of integers up to N that are sums of two squares
Ns = [10**2, 10**3, 10**4, 10**5, 10**6, 10**7]
big = two_square_flags(Ns[-1])
share = [float(big[1:N + 1].mean()) for N in Ns]
scaled = [s * math.sqrt(math.log(N)) for s, N in zip(share, Ns)]
print(pd.DataFrame({"N": Ns, "share": share, "share*sqrt(ln N)": scaled}).to_string(index=False, float_format=lambda v: f"{v:.4f}"))

fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
n_ = np.arange(1, 61)
ax[0].bar(n_, r2[1:61], color="#4C72B0")
ax[0].set_xlabel("squared distance n"); ax[0].set_ylabel("number of grid points r2(n)")
ax[0].set_title("Grid points at squared distance n")
ax[1].semilogx(Ns, scaled, "o-", color="#C44E52", label="share of n <= N that are sums of two squares, times sqrt(ln N)")
ax[1].axhline(0.7642, color="gray", ls=":", label="Landau-Ramanujan constant, about 0.7642 (cited)")
ax[1].set_xlabel("N"); ax[1].legend(fontsize=7); ax[1].set_title("Possible distances thin out slowly")
plt.tight_layout(); plt.savefig("../figures/fig_7_2_grid.png", dpi=130)
