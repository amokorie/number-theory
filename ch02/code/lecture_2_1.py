"""Lecture 2.1 The Fundamental Theorem (existence): every printed output in the e-text comes from this script.

Run from the code folder:  python lecture_2_1.py
Outputs are written to ../outputs/lecture_2_1/<key>.txt and injected into 01-fundamental-theorem.md.
Data: ../data/census_county_population_2024.xlsx (U.S. Census Bureau, public domain).
"""
import io, os, contextlib
import math
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "outputs", "lecture_2_1")
os.makedirs(OUT, exist_ok=True)

@contextlib.contextmanager
def capture(key):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        yield
    text = buf.getvalue().rstrip("\n")
    with open(os.path.join(OUT, key + ".txt"), "w") as f:
        f.write(text + "\n")
    print(f"[{key}]\n{text}\n")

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

# ---------- E. Real data: U.S. county populations (Census Bureau, July 2024 estimates) ----------
cty = pd.read_excel("../data/census_county_population_2024.xlsx", sheet_name="counties", dtype={"state_fips": str, "county_fips": str})
q = cty.rename(columns={"pop_estimate_2024": "quantity"})
with capture("county_load"):
    print(len(q), "counties | smallest:", q["quantity"].min(), "| largest:", q["quantity"].max())
    print(q[["county", "state", "quantity"]].head(3).to_string(index=False))

with capture("county_factors"):
    q["factors"] = q["quantity"].apply(factorize_trial)
    q["spf"] = q["factors"].str[0]
    q["is_prime"] = q["factors"].str.len() == 1
    q["omega"] = q["factors"].apply(lambda f: len(set(f)))   # distinct primes
    q["Omega"] = q["factors"].str.len()                       # primes with repetition
    print("populations that are prime:", int(q["is_prime"].sum()), "of", len(q))
    print("smallest-prime-factor shares (%):",
          (100 * q["spf"].value_counts(normalize=True).head(5)).round(1).to_dict())
    print("distinct primes per population:", q["omega"].value_counts().sort_index().to_dict())
    smooth = q["factors"].apply(lambda f: set(f) <= {2, 3, 5})
    print("populations whose only prime factors are 2, 3, 5:", int(smooth.sum()))

with capture("prime_expected"):
    expected = (1 / np.log(q["quantity"])).sum()
    print("expected number of primes if populations behaved like random integers:", round(float(expected), 1))
    print(q.loc[q["is_prime"], ["county", "state", "quantity"]].head(5).to_string(index=False))

with capture("ex18"):
    print("divisible by 7:", int((q["quantity"] % 7 == 0).sum()), "| len/7 =", round(len(q) / 7, 1))

with capture("ex19"):
    top = q.sort_values(["omega", "quantity"], ascending=[False, True]).head(5)
    for _, r in top.iterrows():
        print(f"{r['county']}, {r['state']}: {r['quantity']} = {' * '.join(map(str, r['factors']))}")

# ---------- F. Figure ----------
fig, ax = plt.subplots(1, 2, figsize=(10, 3.6))
q["omega"].value_counts().sort_index().plot.bar(ax=ax[0], color="#4C78A8")
ax[0].set(title="Distinct prime factors per county population", xlabel="number of distinct primes", ylabel="counties")
share = q["spf"].value_counts(normalize=True).head(6).sort_index() * 100
ax[1].bar([str(k) for k in share.index], share.values, color="#F58518")
ax[1].set(title="Smallest prime factor of a county population", xlabel="smallest prime factor", ylabel="% of counties")
plt.tight_layout(); plt.savefig("../figures/fig_2_1_factors.png", dpi=150)
