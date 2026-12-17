import math
from collections import Counter
import numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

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
t = pd.read_csv("../data/probe_tables.csv")
t["g"] = [math.gcd(a, b) for a, b in zip(t.table_size, t.stride)]
t["visited"] = t.table_size // t.g
t["full_cycle"] = t.g == 1
t["phi_m"] = t.table_size.apply(phi)
print("tables where stride is coprime to size (full cycle):", int(t.full_cycle.sum()), "of", len(t), "=", round(100*t.full_cycle.mean(), 1), "%")
print("first four rows (m, s, gcd, slots visited):", t.head(4)[["table_size","stride","g","visited"]].values.tolist())
print("average of phi(m)/m over tables (predicts share of coprime strides):", round(float((t.phi_m/t.table_size).mean()), 3))
print("worst table by slots visited:", t.sort_values("visited").head(1)[["table_size","stride","g","visited"]].values.tolist())
# prime sizes vs composite
t["prime_size"] = t.table_size.apply(lambda m: len(factor_counts(m)) == 1 and list(factor_counts(m).values())[0] == 1)
print("prime table sizes:", int(t.prime_size.sum()), "| share coprime stride among prime sizes:", round(100*t[t.prime_size].full_cycle.mean(),1), "% vs among others:", round(100*t[~t.prime_size].full_cycle.mean(),1), "%")
# phi(n)/n distribution
ns = np.arange(2, 20001); ph = np.array([phi(int(n)) for n in ns])
print("min phi(n)/n for n<=20000:", round(float((ph/ns).min()), 4), "at n =", int(ns[(ph/ns).argmin()]), "| mean phi(n)/n:", round(float((ph/ns).mean()), 4), "| 6/pi^2:", round(6/math.pi**2, 4))
# Euler totient of primorials
fig, ax = plt.subplots(1, 2, figsize=(10, 3.6))
nn = np.arange(2, 2001); ax[0].scatter(nn, ph[:1999], s=3, color="#4C78A8"); ax[0].plot(nn, nn - 1, "k--", lw=0.8)
ax[0].set(title="φ(n) for n ≤ 2000 (dashed: n−1, reached by primes)", xlabel="n", ylabel="φ(n)")
ax[1].hist(t.visited / t.table_size, bins=20, color="#F58518")
ax[1].set(title="Fraction of slots a stride visits", xlabel="slots visited / table size", ylabel="tables")
plt.tight_layout(); plt.savefig("../figures/fig_3_5_phi.png", dpi=150)
