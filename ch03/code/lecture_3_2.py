import math, time
from collections import Counter
import numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

N = 200_000
def divisor_sieve(N):
    """tau[n], sigma[n] for all n <= N by adding each d to its multiples."""
    tau = np.zeros(N + 1, dtype=np.int64); sig = np.zeros(N + 1, dtype=np.int64)
    for d in range(1, N + 1):
        tau[d::d] += 1; sig[d::d] += d
    return tau, sig
t0 = time.perf_counter(); tau, sig = divisor_sieve(N); t1 = time.perf_counter()
print("sieve for all n <= 200000 done; tau(360), sigma(360):", int(tau[360]), int(sig[360]))

# per-number via factorization for comparison on a sample
def factor_counts(n):
    f, d = Counter(), 2
    while d * d <= n:
        while n % d == 0: f[d] += 1; n //= d
        d += 1
    if n > 1: f[n] += 1
    return f
def sigma_f(n): return math.prod((p**(e+1)-1)//(p-1) for p, e in factor_counts(n).items())
rng = np.random.default_rng(7)
sample = rng.integers(2, N + 1, 2000)
print("sieve agrees with factor formula on 2000 random n:", all(int(sig[n]) == sigma_f(int(n)) for n in sample))

# phi, mu via exponents for small range
def phi(n): return math.prod(p**(e-1)*(p-1) for p, e in factor_counts(n).items()) if n > 1 else 1
def mu(n):
    f = factor_counts(n)
    return 0 if any(e > 1 for e in f.values()) else (-1) ** len(f)
def omega(n): return len(factor_counts(n))
# multiplicativity tests on random coprime pairs
pairs = []
while len(pairs) < 3000:
    a, b = int(rng.integers(2, 400)), int(rng.integers(2, 400))
    if math.gcd(a, b) == 1 and a * b <= N: pairs.append((a, b))
tests = {"tau": lambda n: int(tau[n]), "sigma": lambda n: int(sig[n]), "phi": phi, "mu": mu,
         "n^2": lambda n: n*n, "omega": omega, "gcd(n,12)": lambda n: math.gcd(n, 12), "n+1": lambda n: n + 1}
for name, f in tests.items():
    ok = sum(f(a*b) == f(a)*f(b) for a, b in pairs)
    print(f"{name:10s} satisfies f(ab)=f(a)f(b) on {ok}/{len(pairs)} coprime pairs")
# complete multiplicativity: non-coprime
print("tau(2*2) =", int(tau[4]), "vs tau(2)^2 =", int(tau[2])**2, "| n^2: (2*2)^2 =", 16, "= 4*4")
# sum over divisors of a multiplicative function is multiplicative
def F_of(f, n): return sum(f(d) for d in range(1, n + 1) if n % d == 0)
print("sum_{d|n} mu(d) for n=1..12:", [F_of(mu, n) for n in range(1, 13)])
print("sum_{d|n} phi(d) for n=1..12:", [F_of(phi, n) for n in range(1, 13)])
print("tau as sum of f=1 and sigma as sum of f(d)=d are multiplicative:",
      F_of(lambda d: 1, 12) == F_of(lambda d: 1, 3)*F_of(lambda d: 1, 4), F_of(lambda d: d, 12) == F_of(lambda d: d, 3)*F_of(lambda d: d, 4))
# timing story
t2 = time.perf_counter(); _ = [sigma_f(int(n)) for n in range(2, 20001)]; t3 = time.perf_counter()
print("per-number factor formula for 20000 values took (s):", round(t3-t2, 2), "| sieve for 200000 values took (s):", round(t1-t0, 2))
# data: summary of tau, sigma over ids
ids = np.arange(1, 10001)
df = pd.DataFrame({"n": ids, "tau": tau[ids], "sigma_over_n": sig[ids] / ids})
df["prime"] = df["tau"] == 2
print("share of n<=10^4 with tau(n)=2 (primes):", round(float(df['prime'].mean()*100),2), "| max tau:", int(df['tau'].max()), "at n =", int(df.loc[df['tau'].idxmax(),'n']))
print("mean tau(n) for n<=10^4:", round(float(df['tau'].mean()),3), "| ln(10^4):", round(math.log(10**4),3))
print("mean tau(n) for n<=200000:", round(float(tau[1:].mean()),3), "| ln(200000):", round(math.log(200000),3))
fig, ax = plt.subplots(1, 2, figsize=(10, 3.6))
ns = np.arange(1, N + 1); run = np.cumsum(tau[1:]) / ns
ax[0].plot(ns / 1000, run, label="average τ(n) up to x"); ax[0].plot(ns / 1000, np.log(ns), "--", label="ln x")
ax[0].set(title="Average number of divisors", xlabel="x (thousands)", ylabel="average"); ax[0].legend()
ax[0].ticklabel_format(style="plain")
ax[1].scatter(sig[1:2001]/np.arange(1,2001), tau[1:2001], s=4, color="#4C78A8")
ax[1].set(title="τ(n) against σ(n)/n, n ≤ 2000", xlabel="σ(n)/n", ylabel="τ(n)")
plt.tight_layout(); plt.savefig("../figures/fig_3_2_multiplicative.png", dpi=150)
