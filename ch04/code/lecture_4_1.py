import matplotlib
matplotlib.use('Agg')
import math
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def period(m, a, c, x0=0):
    """Length of the cycle that the sequence x -> (a*x + c) % m falls into."""
    seen, x, i = {}, x0, 0
    while x not in seen:
        seen[x] = i
        x = (a * x + c) % m
        i += 1
    return i - seen[x]

def prime_factors(n):
    s, p = set(), 2
    while p * p <= n:
        while n % p == 0:
            s.add(p); n //= p
        p += 1
    if n > 1: s.add(n)
    return s

def hull_dobell(m, a, c):
    return (math.gcd(c, m) == 1
            and all((a - 1) % p == 0 for p in prime_factors(m))
            and (m % 4 != 0 or (a - 1) % 4 == 0))

# 1. Example 4.1.4 and the inverse from Example 4.1.1
print("x_0..x_16 for 5x+3 mod 16:", [(5**k * 0 + 3 * sum(5**j for j in range(k))) % 16 for k in range(17)])
print("period:", period(16, 5, 3), "| inverse of 7 mod 20:", pow(7, -1, 20))
print("solutions of 6x = 9 (mod 15):", [x for x in range(15) if (6 * x - 9) % 15 == 0])
print("stride 6 mod 15 visits:", sorted({(6 * k) % 15 for k in range(15)}))

# 2. Hull-Dobell against brute force for every (m, a, c) with m <= 64
checked = full = mismatches = 0
for m in range(2, 65):
    for a in range(m):
        for c in range(m):
            f = period(m, a, c) == m
            checked += 1; full += f; mismatches += (f != hull_dobell(m, a, c))
print("triples checked:", checked, "| full period:", full, "| disagreements with Hull-Dobell:", mismatches)

bad = 0
for m in range(1, 61):
    for s in range(1, m + 1):
        visited = len({(k * s) % m for k in range(m)})
        bad += (visited != m // math.gcd(s, m))
print("pairs (m, s) with m <= 60 where #visited != m/gcd:", bad)

a, m = 65539, 2**31
xs = [1]
for _ in range(1001):
    xs.append(a * xs[-1] % m)
print("x_{k+2} = 6 x_{k+1} - 9 x_k (mod 2^31) for k < 1000:",
      all((xs[k + 2] - 6 * xs[k + 1] + 9 * xs[k]) % m == 0 for k in range(1000)))

cfg = pd.read_csv("../data/lcg_configs.csv")
cfg["period"] = [period(r.modulus, r.multiplier, r.increment) for r in cfg.itertuples()]
cfg["full"] = cfg.period == cfg.modulus
cfg["hd"] = [hull_dobell(r.modulus, r.multiplier, r.increment) for r in cfg.itertuples()]
print("configs with full period:", int(cfg.full.sum()), "of", len(cfg), "| Hull-Dobell agrees on:", int((cfg.full == cfg.hd).sum()))
print("first four configs (modulus, multiplier, increment, period):",
      cfg.head(4)[["modulus", "multiplier", "increment", "period"]].values.tolist())
by_mod = cfg.groupby("modulus").full.agg(["sum", "count"])
print(by_mod.T.to_string())
print("median period / modulus:", round(float((cfg.period / cfg.modulus).median()), 3))

def serial_pairs(m, a, c, n=None, x0=1):
    n = n or m
    x, out = x0, []
    for _ in range(n):
        out.append(x); x = (a * x + c) % m
    return np.array(out)

fig, ax = plt.subplots(1, 3, figsize=(12, 3.6))
share = by_mod["sum"] / by_mod["count"]
ax[0].bar(range(len(share)), share.values, color="#4C72B0")
ax[0].set_xticks(range(len(share))); ax[0].set_xticklabels(share.index, rotation=60)
ax[0].set_xlabel("modulus"); ax[0].set_ylabel("share with full period"); ax[0].set_title("Full period by modulus")
for k, (a_, c_, title) in enumerate([(1, 3, "a = 1, c = 3 (stride)"), (137, 187, "a = 137, c = 187")]):
    s = serial_pairs(256, a_, c_)
    ax[k + 1].scatter(s[:-1], s[1:], s=6, color="#C44E52")
    ax[k + 1].set_title(f"m = 256, {title}"); ax[k + 1].set_xlabel("$x_k$"); ax[k + 1].set_ylabel("$x_{k+1}$")
plt.tight_layout(); plt.savefig("../figures/fig_4_1_lcg.png", dpi=130)
print("both settings full period:", period(256, 1, 3) == 256, period(256, 137, 187) == 256)
