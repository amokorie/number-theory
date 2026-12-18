"""Lecture 3.5 Euler's phi-function: every printed output in the e-text comes from this script.

Run from the code folder:  python lecture_3_5.py
Outputs are written to ../outputs/lecture_3_5/<key>.txt and injected into 05-euler-phi.md.
Data: ../../ch01/data/usgs_earthquakes_2025.xlsx (USGS, public domain; the Module 1 data folder).
"""
import io, os, contextlib
import math
from collections import Counter
import numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "outputs", "lecture_3_5")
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

def factor_counts(n):
    f, d = Counter(), 2
    while d * d <= n:
        while n % d == 0: f[d] += 1; n //= d
        d += 1
    if n > 1: f[n] += 1
    return f
def phi_def(n): return sum(1 for k in range(1, n + 1) if math.gcd(k, n) == 1)
def phi(n): return math.prod(p**(e-1)*(p-1) for p, e in factor_counts(n).items()) if n > 1 else 1
for n in [1, 9, 10, 12, 36, 97, 360, 1000, 1009]:
    print(f"phi({n}) = {phi_def(n)} (definition), {phi(n)} (formula)")
print("formula = definition for n<=2000:", all(phi(n) == phi_def(n) for n in range(1, 2001)))
print("sum_{d|n} phi(d) = n for n<=500:", all(sum(phi(d) for d in range(1, n+1) if n % d == 0) == n for n in range(1, 501)))
print("phi(n) even for n>=3 (n<=2000):", all(phi(n) % 2 == 0 for n in range(3, 2001)))
print("phi(n)=phi(2n) for odd n<=1000:", all(phi(n) == phi(2*n) for n in range(1, 1001, 2)))
print("phi(n) = n-1 exactly for primes (n<=500):", [n for n in range(2, 501) if phi(n) == n - 1][:12], "...")
# multiplicative check
rng = np.random.default_rng(11)
ok = 0; tot = 0
while tot < 2000:
    a, b = int(rng.integers(2, 500)), int(rng.integers(2, 500))
    if math.gcd(a, b) == 1:
        tot += 1; ok += phi(a*b) == phi(a)*phi(b)
print("phi(ab)=phi(a)phi(b) on", ok, "of", tot, "coprime pairs")
print("non-coprime: phi(2*2)=", phi(4), " vs phi(2)^2 =", phi(2)**2)
# reduced fractions: usable cyclic strides
def cyc_stats(m, s):
    g = math.gcd(s, m); return m // g
# ---------- Real data: one hash table per day, sized to that day's earthquake count ----------
eq = pd.read_excel("../../ch01/data/usgs_earthquakes_2025.xlsx", sheet_name="events")
t = (eq["unix_seconds"] // 86400).value_counts().sort_index().rename("table_size").reset_index(drop=True).to_frame()
with capture("tables"):
    t["phi_m"] = t.table_size.apply(phi)
    t["good_share"] = t.phi_m / t.table_size           # share of strides 1..m that visit every slot
    print(len(t), "daily tables, sizes", int(t.table_size.min()), "to", int(t.table_size.max()))
    print("mean share of strides that reach every slot:", round(float(t.good_share.mean()), 3), "| 6/pi^2:", round(6 / math.pi**2, 3))
    print("worst three days (m, phi(m), share):")
    print(t.sort_values("good_share").head(3)[["table_size", "phi_m", "good_share"]].round(3).to_string(index=False))

with capture("tables_check"):
    m = int(t.sort_values("good_share").iloc[0].table_size)
    full = [s_ for s_ in range(1, m + 1) if len({(i * s_) % m for i in range(m)}) == m]
    print(f"m = {m}: strides that visit all slots, counted by brute force: {len(full)} | phi({m}) = {phi(m)}")
    for s_ in (2, 3, 7, 11):
        g_ = math.gcd(s_, m)
        print(f"  stride {s_}: gcd = {g_}, slots visited = {m // g_}")

with capture("tables_prime"):
    t["prime_size"] = t.table_size.apply(lambda m: len(factor_counts(m)) == 1 and list(factor_counts(m).values())[0] == 1)
    print("days with a prime count:", int(t.prime_size.sum()),
          "| mean share among them:", round(float(t[t.prime_size].good_share.mean()), 3),
          "| among the others:", round(float(t[~t.prime_size].good_share.mean()), 3))

with capture("ex18"):
    w = t.sort_values("good_share").drop_duplicates("table_size").head(5)
    for _, r in w.iterrows():
        f_ = factor_counts(int(r.table_size))
        print(int(r.table_size), "=", " * ".join(f"{p}^{e}" if e > 1 else str(p) for p, e in sorted(f_.items())),
              "| phi(m)/m =", round(float(r.good_share), 3))

# phi(n)/n distribution
ns = np.arange(2, 20001); ph = np.array([phi(int(n)) for n in ns])
print("min phi(n)/n for n<=20000:", round(float((ph/ns).min()), 4), "at n =", int(ns[(ph/ns).argmin()]), "| mean phi(n)/n:", round(float((ph/ns).mean()), 4), "| 6/pi^2:", round(6/math.pi**2, 4))
# Euler totient of primorials
fig, ax = plt.subplots(1, 2, figsize=(10, 3.6))
nn = np.arange(2, 2001); ax[0].scatter(nn, ph[:1999], s=3, color="#4C78A8"); ax[0].plot(nn, nn - 1, "k--", lw=0.8)
ax[0].set(title="φ(n) for n ≤ 2000 (dashed: n−1, reached by primes)", xlabel="n", ylabel="φ(n)")
ax[1].hist(t.good_share, bins=20, color="#F58518")
ax[1].set(title="Daily tables: share of full-cycle strides", xlabel="φ(m)/m", ylabel="days")
plt.tight_layout(); plt.savefig("../figures/fig_3_5_phi.png", dpi=150)
