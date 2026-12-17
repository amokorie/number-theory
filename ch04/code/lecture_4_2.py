import matplotlib
matplotlib.use('Agg')
import math
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def crt2(a, m, b, n):
    """Solve x = a (mod m), x = b (mod n). Return (x, lcm) or None if inconsistent."""
    g = math.gcd(m, n)
    if (b - a) % g:
        return None
    l = m // g * n
    k = (((b - a) // g) * pow(m // g, -1, n // g)) % (n // g)
    return (a + m * k) % l, l

def crt(residues, moduli):
    """Solve x = a_i (mod m_i) for all i by combining two at a time."""
    x, m = residues[0] % moduli[0], moduli[0]
    for a, n in zip(residues[1:], moduli[1:]):
        r = crt2(x, m, a, n)
        if r is None:
            return None
        x, m = r
    return x, m

print("Example 4.2.1:", crt2(3, 7, 1, 10))
print("Sun Tzu (Example 4.2.3):", crt([2, 3, 2], [3, 5, 7]))
print("Example 4.2.4:", crt([1, 2, 3], [4, 5, 7]))
print("Example 4.2.5 (job and report):", crt2(5, 12, 11, 18))
print("x=1 (4), x=2 (6):", crt2(1, 4, 2, 6), "| x=1 (4), x=3 (6):", crt2(1, 4, 3, 6))

# Consequence 1: count the solutions of x^2 = 1 (mod n) for several n
for n in [15, 21, 105, 8, 16, 60]:
    print(f"x^2 = 1 (mod {n}):", sum(1 for x in range(n) if x * x % n == 1), "solutions")

def bijection(m, n):
    pairs = {(x % m, x % n) for x in range(m * n)}
    return len(pairs) == m * n

coprime = [(m, n) for m in range(1, 31) for n in range(1, 31) if math.gcd(m, n) == 1]
other = [(m, n) for m in range(2, 31) for n in range(2, 31) if math.gcd(m, n) > 1]
print("coprime pairs with m, n <= 30:", len(coprime), "| all bijections:", all(bijection(m, n) for m, n in coprime))
print("non-coprime pairs:", len(other), "| any bijection:", any(bijection(m, n) for m, n in other))

jobs = pd.read_csv("../data/job_pairs.csv")
res = [crt2(r.offset_a, r.period_a, r.offset_b, r.period_b) for r in jobs.itertuples()]
jobs["collide"] = [r is not None for r in res]
jobs["first_day"] = [r[0] if r else np.nan for r in res]
jobs["lcm"] = [math.lcm(a, b) for a, b in zip(jobs.period_a, jobs.period_b)]
jobs["g"] = [math.gcd(a, b) for a, b in zip(jobs.period_a, jobs.period_b)]

def brute(r):                              # search one full cycle of length lcm
    return any(t % r.period_a == r.offset_a and t % r.period_b == r.offset_b for t in range(r.lcm))
print("theory agrees with brute-force search on all pairs:",
      all(brute(r) == c for r, c in zip(jobs.itertuples(), jobs.collide)))
print("pairs that ever collide:", int(jobs.collide.sum()), "of", len(jobs))
print("first three pairs (collide?, first day):", jobs.head(3)[["collide", "first_day"]].values.tolist())
print("coprime periods:", int((jobs.g == 1).sum()), "pairs; all collide:", bool(jobs[jobs.g == 1].collide.all()))
print("non-coprime periods:", int((jobs.g > 1).sum()), "pairs; share that collide:",
      round(float(jobs[jobs.g > 1].collide.mean()), 3))
print("median first collision day:", float(jobs.first_day.median()), "| longest wait:", int(jobs.first_day.max()))
print("first collision is always before the lcm:", bool((jobs.first_day.dropna() < jobs.lcm[jobs.collide]).all()))

fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
share = jobs.groupby("g").collide.mean()
ax[0].bar([str(g) for g in share.index[:12]], share.values[:12], color="#4C72B0")
ax[0].set_xlabel("gcd of the two periods (first 12 values)"); ax[0].set_ylabel("share of pairs that collide")
ax[0].set_title("Collision needs agreement mod the gcd")
c = jobs[jobs.collide]
ax[1].scatter(c.lcm, c.first_day, s=8, color="#C44E52")
ax[1].plot([0, c.lcm.max()], [0, c.lcm.max()], "k--", lw=1)
ax[1].set_xlabel("lcm of the two periods"); ax[1].set_ylabel("first collision day"); ax[1].set_title("First collision is below the lcm")
plt.tight_layout(); plt.savefig("../figures/fig_4_2_crt.png", dpi=130)
