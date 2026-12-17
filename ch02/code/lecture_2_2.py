import math
from collections import Counter
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def factor_counts(n):
    """Prime factorization as a dict {prime: exponent}."""
    f, d = Counter(), 2
    while d * d <= n:
        while n % d == 0:
            f[d] += 1; n //= d
        d += 1
    if n > 1: f[n] += 1
    return f

# ---------- A. gcd and lcm from exponents ----------
def gcd_lcm_from_exponents(a, b):
    fa, fb = factor_counts(a), factor_counts(b)
    primes = set(fa) | set(fb)
    g = math.prod(p ** min(fa[p], fb[p]) for p in primes)
    l = math.prod(p ** max(fa[p], fb[p]) for p in primes)
    return g, l

for a, b in [(48, 180), (84, 126), (1001, 2024), (360, 7560)]:
    g, l = gcd_lcm_from_exponents(a, b)
    print(f"a={a}, b={b}: gcd={g}, lcm={l} | agrees with math: {g == math.gcd(a, b) and l == math.lcm(a, b)}")

# ---------- B. Number of divisors and perfect squares ----------
def tau(n):
    return math.prod(e + 1 for e in factor_counts(n).values())

def tau_brute(n):
    return sum(1 for d in range(1, n + 1) if n % d == 0)

print("tau(360) =", tau(360), "| tau(720) =", tau(720), "| tau(7919) =", tau(7919))
print("formula matches brute force for n <= 2000:", all(tau(n) == tau_brute(n) for n in range(1, 2001)))
odd_tau = [n for n in range(1, 2001) if tau(n) % 2 == 1]
print("n <= 2000 with an odd number of divisors are exactly the squares:",
      odd_tau == [k * k for k in range(1, 45)])

# ---------- C. Highly composite numbers (record holders for tau) ----------
best, record = 0, []
for n in range(1, 10001):
    t = tau(n)
    if t > best:
        best = t; record.append((n, t))
print("record-setting tau up to 10000:", record[-8:])

# ---------- D. Unique factorization can fail: numbers a + b*sqrt(-5) ----------
# Represent a + b*sqrt(-5) as the pair (a, b); norm N(a, b) = a^2 + 5 b^2 is multiplicative.
def mul(x, y):
    (a, b), (c, d) = x, y
    return (a * c - 5 * b * d, a * d + b * c)
def norm(x):
    return x[0] ** 2 + 5 * x[1] ** 2
print("2*3 =", mul((2, 0), (3, 0)), "| (1+sqrt-5)(1-sqrt-5) =", mul((1, 1), (1, -1)))
print("norms of 2, 3, 1+sqrt(-5), 1-sqrt(-5):", norm((2, 0)), norm((3, 0)), norm((1, 1)), norm((1, -1)))
# any element of norm 2 or 3 would be a proper factor of 2, 3 or 1 +- sqrt(-5); search for one:
hits = [(a, b) for a in range(-3, 4) for b in range(-2, 3) if norm((a, b)) in (2, 3)]
print("elements with norm 2 or 3:", hits)

# ---------- E. Data: row counts and equal-size splits ----------
rc = pd.read_csv("../data/row_counts.csv")
rc["tau"] = rc["n_rows"].apply(tau)
for k in [2, 3, 4, 5, 6, 8, 10]:
    rc[f"div_{k}"] = rc["n_rows"] % k == 0
print("shares divisible by k (%):", {k: round(float(100 * rc[f"div_{k}"].mean()), 1) for k in [2, 3, 4, 5, 6, 8, 10]})
print(rc.sort_values("tau", ascending=False).head(4)[["n_rows", "tau"]].to_string(index=False))
print("datasets with a prime row count (only 2 equal splits: 1 and n):", int((rc["tau"] == 2).sum()))
print("datasets that can be split evenly into 2..10 folds, all nine ways:",
      int(rc["n_rows"].apply(lambda n: all(n % k == 0 for k in range(2, 11))).sum()), "(needs a multiple of 2520)")
print("median tau:", float(rc["tau"].median()), "| tau(2520) =", tau(2520))

# ---------- F. Figure ----------
fig, ax = plt.subplots(1, 2, figsize=(10, 3.6))
ns = np.arange(1, 2001); ts = np.array([tau(int(n)) for n in ns])
ax[0].scatter(ns, ts, s=4, color="#4C78A8")
ax[0].set(title="Number of divisors τ(n)", xlabel="n", ylabel="τ(n)")
ks = [2, 3, 4, 5, 6, 8, 10]
ax[1].bar([str(k) for k in ks], [100 * rc[f"div_{k}"].mean() for k in ks], color="#F58518", label="observed")
ax[1].plot(range(len(ks)), [100 / k for k in ks], "ko", label="1/k")
ax[1].set(title="Row counts divisible by k", xlabel="k", ylabel="% of datasets"); ax[1].legend()
plt.tight_layout(); plt.savefig("../figures/fig_2_2_divisors.png", dpi=150)
