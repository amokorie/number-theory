"""Lecture 3.1 The sum of divisors: every printed output in the e-text comes from this script.

Run from the code folder:  python lecture_3_1.py
Outputs are written to ../outputs/lecture_3_1/<key>.txt and injected into 01-sum-of-divisors.md.
Data: ../../ch02/data/openlibrary_math_page_counts.xlsx (Open Library, public domain; the Module 2 data folder).
"""
import io, os, contextlib
import math
from collections import Counter
import numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "outputs", "lecture_3_1")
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
# ---------- Real data: page counts of mathematics books (Open Library, Module 2 data) ----------
books = pd.read_excel("../../ch02/data/openlibrary_math_page_counts.xlsx", sheet_name="books")
b = books[(books["pages"] >= 16) & (books["pages"] <= 2000)].copy()
with capture("pages_classes"):
    b["sigma"] = b["pages"].apply(sigma)
    b["index"] = b["sigma"] / b["pages"]
    b["class"] = b["pages"].apply(cls)
    print(len(b), "books | classes:", b["class"].value_counts().to_dict())
    print("perfect page counts:", sorted(set(b.loc[b["class"] == "perfect", "pages"])))
    print(b.sort_values("index", ascending=False).drop_duplicates("pages").head(4)[["pages", "sigma", "index"]].round(3).to_string(index=False))

with capture("pages_vs_integers"):
    rng_cls = Counter(cls(n) for n in range(16, 2001))
    print("share abundant, books (%):", round(float((b["class"] == "abundant").mean() * 100), 1),
          "| all integers 16..2000 (%):", round(100 * rng_cls["abundant"] / 1985, 1))
    odd = b["pages"] % 2 == 1
    print("share abundant among odd page counts (%):", round(float((b.loc[odd, "class"] == "abundant").mean() * 100), 1),
          "| among even page counts (%):", round(float((b.loc[~odd, "class"] == "abundant").mean() * 100), 1))
    print("mean index, books:", round(float(b["index"].mean()), 3),
          "| integers 16..2000:", round(float(np.mean([sigma(n) / n for n in range(16, 2001)])), 3))

with capture("ex17"):
    print("perfect page counts:", sorted(b.loc[b["class"] == "perfect", "pages"].tolist()))
    print("five largest deficient page counts:", sorted(set(b.loc[b["class"] == "deficient", "pages"]))[-5:])
    top = b.sort_values("index", ascending=False).drop_duplicates("pages").head(10)
    print("odd page counts among the ten highest indices:", top.loc[top["pages"] % 2 == 1, "pages"].tolist())

fig, ax = plt.subplots(1, 2, figsize=(10, 3.6))
ns = np.arange(1, 1001); ax[0].scatter(ns, [sigma(int(n)) / n for n in ns], s=4, color="#4C78A8")
ax[0].axhline(2, color="k", ls="--"); ax[0].set(title="Abundancy index σ(n)/n, n ≤ 1000", xlabel="n", ylabel="σ(n)/n")
ax[1].hist(b["index"], bins=30, color="#F58518")
ax[1].axvline(2, color="k", ls="--")
ax[1].set(title="σ(n)/n for real book page counts", xlabel="σ(n)/n", ylabel="books")
plt.tight_layout(); plt.savefig("../figures/fig_3_1_sigma.png", dpi=150)
