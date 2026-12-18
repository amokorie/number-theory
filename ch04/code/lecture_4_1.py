"""Lecture 4.1 Linear congruences and recurrences: every printed output in the e-text comes from this script.

Run from the code folder:  python lecture_4_1.py
Outputs are written to ../outputs/lecture_4_1/<key>.txt and injected into 01-linear-recurrences.md.
Data: ../data/lcg_parameters_in_use.xlsx (published generator parameters, from Wikipedia; facts, CC BY-SA 4.0 text).
"""
import io, os, contextlib
import math
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "outputs", "lecture_4_1")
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

# ---------- Real data: generators used in real software ----------
gens = pd.read_excel("../data/lcg_parameters_in_use.xlsx", sheet_name="generators", dtype=str)
for col in ["modulus", "multiplier", "increment"]:
    gens[col] = gens[col].apply(int)              # exact Python integers (some exceed 2^63)
mixed = gens[gens.increment != 0].copy()          # c = 0 generators are studied in Lecture 4.4

def hd_report(m, a, c):
    """Which Hull-Dobell conditions fail (empty string if none)."""
    why = []
    if math.gcd(c, m) != 1: why.append(f"gcd(c, m) = {math.gcd(c, m)}")
    bad = [p for p in sorted(prime_factors(m)) if (a - 1) % p != 0]
    if bad: why.append(f"a - 1 not divisible by {bad}")
    if m % 4 == 0 and (a - 1) % 4 != 0: why.append("4 | m but 4 does not divide a - 1")
    return "; ".join(why)

with capture("gens_hd"):
    mixed["full_period"] = [hull_dobell(r.modulus, r.multiplier, r.increment) for r in mixed.itertuples()]
    mixed["fails"] = [hd_report(r.modulus, r.multiplier, r.increment) for r in mixed.itertuples()]
    print(len(gens), "published generators;", len(mixed), "have c != 0")
    print("full period by Hull-Dobell:", int(mixed.full_period.sum()), "of", len(mixed))
    print(mixed.loc[~mixed.full_period, ["source", "modulus_formula", "fails"]].to_string(index=False))

with capture("gens_small"):
    # For m = 2^k the Hull-Dobell conditions only involve c mod 2 and a mod 4,
    # so the same a and c reduced mod 2^16 must give full period 2^16: check by brute force.
    pow2 = mixed[[m & (m - 1) == 0 for m in mixed.modulus]]
    ok = [period(2**16, r.multiplier % 2**16, r.increment % 2**16) == 2**16 for r in pow2.itertuples()]
    print("power-of-2 generators:", len(pow2), "| reduced to m = 2^16, brute-force full period in", sum(ok), "cases")

def serial_pairs(m, a, c, n=None, x0=1):
    n = n or m
    x, out = x0, []
    for _ in range(n):
        out.append(x); x = (a * x + c) % m
    return np.array(out)

fig, ax = plt.subplots(1, 3, figsize=(12, 3.6))
s0 = serial_pairs(2**16, 65539 % 2**16, 0, n=3000)
ax[0].scatter(s0[:-1], s0[1:], s=3, color="#4C72B0")
ax[0].set_title("RANDU multiplier, m = 2^16"); ax[0].set_xlabel("$x_k$"); ax[0].set_ylabel("$x_{k+1}$")
for k, (a_, c_, title) in enumerate([(1, 3, "a = 1, c = 3 (stride)"), (137, 187, "a = 137, c = 187")]):
    s = serial_pairs(256, a_, c_)
    ax[k + 1].scatter(s[:-1], s[1:], s=6, color="#C44E52")
    ax[k + 1].set_title(f"m = 256, {title}"); ax[k + 1].set_xlabel("$x_k$"); ax[k + 1].set_ylabel("$x_{k+1}$")
plt.tight_layout(); plt.savefig("../figures/fig_4_1_lcg.png", dpi=130)
print("both settings full period:", period(256, 1, 3) == 256, period(256, 137, 187) == 256)
