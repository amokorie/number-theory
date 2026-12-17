import math
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# ---------- A. Trial division: the proof of existence, as code ----------
def factorize_trial(n):
    """Prime factorization of n >= 2 as a sorted list, by trial division up to sqrt(n)."""
    factors, d = [], 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors

for n in [360, 1001, 2024, 7919, 65536, 600851475143]:
    f = factorize_trial(n)
    print(n, "=", " * ".join(map(str, f)), "| product check:", math.prod(f) == n)

# ---------- B. Smallest prime factor sieve ----------
def spf_sieve(N):
    """spf[k] = smallest prime factor of k, for 2 <= k <= N."""
    spf = np.arange(N + 1)
    for p in range(2, int(N ** 0.5) + 1):
        if spf[p] == p:                         # p is prime
            idx = np.arange(p * p, N + 1, p)
            mask = spf[idx] == idx              # not yet marked
            spf[idx[mask]] = p
    return spf

N = 10_000
spf = spf_sieve(N)
def factorize_spf(n):
    out = []
    while n > 1:
        out.append(int(spf[n])); n //= int(spf[n])
    return out
agree = all(factorize_spf(n) == factorize_trial(n) for n in range(2, N + 1))
print("sieve and trial division agree for 2..10000:", agree)
print("primes up to 10000:", int(sum(spf[k] == k for k in range(2, N + 1))))

# ---------- C. Uniqueness: every multiset of primes gives a different product ----------
from itertools import combinations_with_replacement
primes = [p for p in range(2, 30) if spf[p] == p]
seen = {}
for r in range(1, 6):
    for combo in combinations_with_replacement(primes, r):
        v = math.prod(combo)
        assert v not in seen, (combo, seen.get(v))   # would be a second factorization
        seen[v] = combo
print("distinct products from multisets of primes <30, up to 5 factors:", len(seen), "(no repeats)")

# ---------- D. Trial division cost ----------
n = 999_999_937                                 # a prime near 10^9
cnt = 0
d = 2
while d * d <= n:
    cnt += 1
    if n % d == 0: break
    d += 1
print("trial divisions needed to certify 999999937 is prime:", cnt, "(vs", n - 2, "if we tried every d)")

# ---------- E. Data: order quantities ----------
q = pd.read_csv("../data/order_quantities.csv")
big_spf = spf_sieve(5000)
q["spf"] = q["quantity"].apply(lambda v: int(big_spf[v]))
q["is_prime"] = q["quantity"] == q["spf"]
def distinct_primes(v):
    return len(set(factorize_trial(v)))
q["omega"] = q["quantity"].apply(distinct_primes)
q["Omega"] = q["quantity"].apply(lambda v: len(factorize_trial(v)))
print("quantities that are prime:", int(q["is_prime"].sum()), "of", len(q))
print("smallest-prime-factor shares (%):",
      (100 * q["spf"].value_counts(normalize=True).head(5)).round(1).to_dict())
print("distinct primes per quantity (omega):", q["omega"].value_counts().sort_index().to_dict())
smooth = q["quantity"].apply(lambda v: set(factorize_trial(v)) <= {2, 3, 5})
print("quantities whose only prime factors are 2, 3, 5:", int(smooth.sum()))
print("primes among 2..5000 (theory 1/ln x):", int((big_spf[2:] == np.arange(2, 5001)).sum()))

# ---------- F. Figure ----------
fig, ax = plt.subplots(1, 2, figsize=(10, 3.6))
q["omega"].value_counts().sort_index().plot.bar(ax=ax[0], color="#4C78A8")
ax[0].set(title="Distinct prime factors per order quantity", xlabel="number of distinct primes", ylabel="orders")
share = q["spf"].value_counts(normalize=True).head(6).sort_index() * 100
ax[1].bar([str(k) for k in share.index], share.values, color="#F58518")
ax[1].set(title="Smallest prime factor of an order quantity", xlabel="smallest prime factor", ylabel="% of orders")
plt.tight_layout(); plt.savefig("../figures/fig_2_1_factors.png", dpi=150)
