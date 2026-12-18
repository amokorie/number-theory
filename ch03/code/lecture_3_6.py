"""Lecture 3.6 Mobius inversion: every printed output in the e-text comes from this script.

Run from the code folder:  python lecture_3_6.py
Outputs are written to ../outputs/lecture_3_6/<key>.txt and injected into 06-mobius-inversion.md.
Data: ../../ch01/data/aic_artwork_images.xlsx (Art Institute of Chicago, CC0; the Module 1 data folder).
"""
import io, os, contextlib
import math
from collections import Counter
import numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "outputs", "lecture_3_6")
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
def mu(n):
    f = factor_counts(n)
    return 0 if any(e > 1 for e in f.values()) else (-1) ** len(f)
def divisors(n): return [d for d in range(1, n + 1) if n % d == 0]
def phi(n): return math.prod(p**(e-1)*(p-1) for p, e in factor_counts(n).items()) if n > 1 else 1

print("mu(1..30):", [mu(n) for n in range(1, 31)])
print("sum_{d|n} mu(d) = [n=1] for n<=1000:", all(sum(mu(d) for d in divisors(n)) == (1 if n == 1 else 0) for n in range(1, 1001)))
# inversion: g(n)=sum_{d|n} f(d)  =>  f(n)=sum_{d|n} mu(d) g(n/d)
f = lambda n: (n * n) % 7 + n      # arbitrary function
g = lambda n: sum(f(d) for d in divisors(n))
print("inversion recovers f for n<=500:", all(f(n) == sum(mu(d) * g(n // d) for d in divisors(n)) for n in range(1, 501)))
print("phi(n) = sum mu(d) n/d for n<=500:", all(phi(n) == sum(mu(d) * (n // d) for d in divisors(n)) for n in range(1, 501)))
# squarefree
sqf = [n for n in range(1, 101) if mu(n) != 0]
print("squarefree n<=100:", len(sqf), "| first:", sqf[:15])
N = 10**5
sf = sum(1 for n in range(1, N + 1) if mu(n) != 0)
print("squarefree share up to 10^5:", round(sf / N, 4), "| 6/pi^2:", round(6 / math.pi**2, 4))
# Mertens function
M = np.cumsum([0] + [mu(n) for n in range(1, 10001)])
print("Mertens M(10), M(100), M(1000), M(10000):", [int(M[x]) for x in (10, 100, 1000, 10000)], "| max |M(x)| for x<=10000:", int(abs(M).max()), "vs sqrt(x) at 10000:", 100)
# coprime counting
def count_coprime(N, m):
    return sum(mu(d) * (N // d) for d in divisors(m))
print("integers <=1000 coprime to 30 via Mobius:", count_coprime(1000, 30), "| brute:", sum(1 for k in range(1, 1001) if math.gcd(k, 30) == 1))
print("integers <=10^6 coprime to 2310 via Mobius:", count_coprime(10**6, 2310), "| brute:", sum(1 for k in range(1, 10**6 + 1) if math.gcd(k, 2310) == 1), "| 10^6*phi(2310)/2310:", round(10**6 * phi(2310) / 2310, 1))
# ---------- Real data: (width, height) pairs of artwork images (AIC, Module 1) ----------
art = pd.read_excel("../../ch01/data/aic_artwork_images.xlsx", sheet_name="images")
a, b = art["width"].values, art["height"].values
g = np.gcd(a, b)
with capture("pairs"):
    print(len(art), "image sizes | share of (width, height) pairs with gcd 1:", round(float((g == 1).mean()), 4),
          "| 6/pi^2:", round(6 / math.pi**2, 4))
    gc = pd.Series(g).value_counts(normalize=True)
    print("gcd shares for gcd = 1, 2, 3, 4 (%):", {d: round(100 * float(gc.get(d, 0)), 1) for d in (1, 2, 3, 4)})
    print("theory 100 * (6/pi^2)/d^2 for d = 1..4:", [round(100 * 6 / math.pi**2 / d**2, 1) for d in (1, 2, 3, 4)])
    print("pairs with gcd >= 10:", int((g >= 10).sum()), "| largest gcds:", [int(x) for x in sorted(g)[-3:]])
    print("images with a 3000-pixel side:", int(((a == 3000) | (b == 3000)).sum()))
# Mobius formula for the count of coprime pairs in [1,K]^2
K = 200
brute = sum(1 for x in range(1, K+1) for y in range(1, K+1) if math.gcd(x, y) == 1)
mob = sum(mu(d) * (K // d) ** 2 for d in range(1, K + 1))
print(f"coprime pairs in [1,{K}]^2: brute {brute}, Mobius {mob}, share {brute/K**2:.4f}")
Ks = [10, 50, 100, 500, 1000]
shares = []
for K in Ks:
    mob = sum(mu(d) * (K // d) ** 2 for d in range(1, K + 1)); shares.append(mob / K**2)
print("share of coprime pairs for K =", Ks, ":", [round(s, 4) for s in shares])

fig, ax = plt.subplots(1, 2, figsize=(10, 3.6))
ax[0].plot(range(10001), M); ax[0].plot(range(10001), np.sqrt(np.arange(10001)), "k--", lw=0.8); ax[0].plot(range(10001), -np.sqrt(np.arange(10001)), "k--", lw=0.8)
ax[0].set(title="Mertens function M(x) (dashed: ±√x)", xlabel="x", ylabel="M(x)")
ds = [1, 2, 3, 4, 5, 6]; ax[1].bar([str(d) for d in ds], [100*float((g == d).mean()) for d in ds], color="#F58518", label="observed")
ax[1].plot(range(6), [100*6/math.pi**2/d**2 for d in ds], "ko", label="(6/π²)/d²")
ax[1].set(title="gcd(table size, stride)", xlabel="gcd", ylabel="% of tables"); ax[1].legend()
plt.tight_layout(); plt.savefig("../figures/fig_3_6_mobius.png", dpi=150)
