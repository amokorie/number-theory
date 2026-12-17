import math
from collections import Counter
import numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

def factor_counts(n):
    f, d = Counter(), 2
    while d * d <= n:
        while n % d == 0:
            f[d] += 1; n //= d
        d += 1
    if n > 1: f[n] += 1
    return f
def sigma_brute(n): return sum(d for d in range(1, n + 1) if n % d == 0)
def sigma(n): return math.prod((p ** (e + 1) - 1) // (p - 1) for p, e in factor_counts(n).items())
def tau(n): return math.prod(e + 1 for e in factor_counts(n).values())
for n in [12, 28, 360, 1001, 7919, 2**10]:
    print(n, "sigma_brute", sigma_brute(n), "sigma formula", sigma(n), "tau", tau(n))
print("formula = brute for n<=2000:", all(sigma(n) == sigma_brute(n) for n in range(1, 2001)))
print("sigma(p)=p+1 for primes <50; sigma(2^k)=2^(k+1)-1 for k<=10:",
      all(sigma(p) == p + 1 for p in [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47]),
      all(sigma(2**k) == 2**(k+1) - 1 for k in range(11)))
print("sigma(6)*? multiplicativity: sigma(4)*sigma(9) =", sigma(4)*sigma(9), "sigma(36) =", sigma(36), "| sigma(2)*sigma(4)=", sigma(2)*sigma(4), "sigma(8)=", sigma(8))
# classification
def cls(n):
    s = sigma(n) - n
    return "perfect" if s == n else ("abundant" if s > n else "deficient")
N = 10000
c = Counter(cls(n) for n in range(2, N + 1))
print("n in 2..10000:", dict(c), "| perfect:", [n for n in range(2, N + 1) if cls(n) == "perfect"])
print("smallest abundant numbers:", [n for n in range(2, 100) if cls(n) == "abundant"][:10], "| smallest odd abundant <1000:", [n for n in range(1, 1000, 2) if cls(n) == "abundant"][:3])
b = pd.read_csv("../data/batch_sizes.csv")
b["sigma"] = b["batch_size"].apply(sigma); b["abund"] = b["sigma"] / b["batch_size"] - 1
b["class"] = b["batch_size"].apply(cls)
print("batch classes:", b["class"].value_counts().to_dict())
print(b.sort_values("abund", ascending=False).head(4)[["batch_size", "sigma", "abund"]].round(3).to_string(index=False))
print("share abundant among batch sizes (%):", round(float((b['class']=='abundant').mean()*100),1), "| mean abundancy index sigma/n:", round(float((b['sigma']/b['batch_size']).mean()),3))
print("median sigma/n for prime batch sizes:", round(float((b[b['batch_size'].apply(tau)==2]['sigma']/b[b['batch_size'].apply(tau)==2]['batch_size']).median()),3), "| count primes:", int((b['batch_size'].apply(tau)==2).sum()))
fig, ax = plt.subplots(1, 2, figsize=(10, 3.6))
ns = np.arange(1, 1001); ax[0].scatter(ns, [sigma(int(n)) / n for n in ns], s=4, color="#4C78A8")
ax[0].axhline(2, color="k", ls="--"); ax[0].set(title="Abundancy index σ(n)/n, n ≤ 1000", xlabel="n", ylabel="σ(n)/n")
ax[1].hist(b["sigma"] / b["batch_size"], bins=30, color="#F58518")
ax[1].set(title="σ(n)/n for simulated batch sizes", xlabel="σ(n)/n", ylabel="jobs")
plt.tight_layout(); plt.savefig("../figures/fig_3_1_sigma.png", dpi=150)
