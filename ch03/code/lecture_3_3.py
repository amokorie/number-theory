"""Lecture 3.3 Perfect numbers: every printed output in the e-text comes from this script.

Run from the code folder:  python lecture_3_3.py
Outputs are written to ../outputs/lecture_3_3/<key>.txt and injected into 03-perfect-numbers.md.
Data: ../../ch02/data/census_county_population_2024.xlsx (U.S. Census Bureau, public domain; the Module 2 data folder).
"""
import io, os, contextlib
import math
import numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "outputs", "lecture_3_3")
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

N = 1_000_000
sig = np.zeros(N + 1, dtype=np.int64)
for d in range(1, N + 1):
    sig[d::d] += d
n = np.arange(N + 1)
s = sig - n                         # sum of proper divisors s(n)
perfect = np.flatnonzero((s == n) & (n > 1))
print("perfect numbers up to 10^6:", perfect.tolist())
def is_prime(m):
    if m < 2: return False
    d = 2
    while d * d <= m:
        if m % d == 0: return False
        d += 1
    return True
print("Euclid forms 2^(p-1)(2^p-1) with 2^p-1 prime, p<=20:",
      [(p, 2**(p-1)*(2**p-1)) for p in range(2, 21) if is_prime(2**p-1)])
# sigma(2^(p-1)(2^p-1)) = (2^p -1) * 2^p for p=13 -> 33550336
p = 13; Nn = 2**(p-1)*(2**p-1)
print("p=13:", Nn, "sigma =", (2**p - 1) * (1 + (2**p - 1)), "= 2n:", (2**p-1)*(1+(2**p-1)) == 2*Nn)
# classification densities
cls = np.where(s == n, 0, np.where(s > n, 1, -1))
cls[:2] = -1
for X in (10**3, 10**4, 10**5, 10**6):
    print(f"n<={X}: abundant {100*np.mean(cls[2:X+1]==1):.2f}% deficient {100*np.mean(cls[2:X+1]==-1):.2f}% perfect count {int((cls[2:X+1]==0).sum())}")
odd_ab = [k for k in range(1, 5001, 2) if s[k] > k]
print("odd abundant numbers < 5000:", odd_ab)
print("first 8 abundant:", [k for k in range(2, 100) if s[k] > k][:8], "| abundant multiples of 6 beyond 6 (12,18,24,30,36...)")
# amicable pairs
am = [(a, int(s[a])) for a in range(2, 100000) if int(s[a]) > a and int(s[a]) <= N and int(s[int(s[a])]) == a]
print("amicable pairs with smaller member < 100000:", am)
# ---------- Real data: U.S. county populations (Module 2 data) ----------
def sigma_f(m):
    """sigma(m) from the factorization, for m beyond the sieve range."""
    total, d = 1, 2
    while d * d <= m:
        if m % d == 0:
            pk, term = 1, 1
            while m % d == 0:
                m //= d; pk *= d; term += pk
            total *= term
        d += 1
    return total * (m + 1) if m > 1 else total
cty = pd.read_excel("../../ch02/data/census_county_population_2024.xlsx", sheet_name="counties")
with capture("county_classes"):
    pop = cty["pop_estimate_2024"]
    sp = pop.apply(sigma_f) - pop                       # sum of proper divisors
    c = np.where(sp == pop, "perfect", np.where(sp > pop, "abundant", "deficient"))
    print(len(pop), "counties:", pd.Series(c).value_counts().to_dict())
    print("share abundant (%):", round(100 * float(np.mean(c == "abundant")), 1),
          "| even populations that are abundant (%):", round(100 * float(np.mean(c[pop % 2 == 0] == "abundant")), 1))
    print("odd abundant populations:", int(((pop % 2 == 1) & (c == "abundant")).sum()), "of", int((pop % 2 == 1).sum()), "odd")
fig, ax = plt.subplots(1, 2, figsize=(10, 3.6))
xs = [10**k for k in range(2, 7)]
ax[0].plot(xs, [100*np.mean(cls[2:X+1]==1) for X in xs], "o-"); ax[0].set_xscale("log")
ax[0].set(title="Share of abundant numbers up to x", xlabel="x", ylabel="% abundant")
ratio = sig[2:3001] / n[2:3001]
ax[1].scatter(n[2:3001], ratio, s=3, color="#4C78A8"); ax[1].axhline(2, color="k", ls="--")
ax[1].set(title="σ(n)/n for 2 ≤ n ≤ 3000 (dashed: perfect = 2)", xlabel="n", ylabel="σ(n)/n")
plt.tight_layout(); plt.savefig("../figures/fig_3_3_perfect.png", dpi=150)

# ---------- aliquot orbits: n -> s(n), the sum of proper divisors ----------
def orbit(n, cap=N, steps=60):
    seen = [n]
    for _ in range(steps):
        n = int(s[n]) if n <= cap else None
        if n is None: return seen, "escaped"
        if n == 0 or n == 1: return seen + [n], "reaches 1"
        if n in seen:
            i = seen.index(n); L = len(seen) - i
            return seen + [n], f"cycle of length {L}"
        seen.append(n)
    return seen, "unresolved"
print("orbit of 12:", orbit(12)[0], orbit(12)[1])
print("orbit of 220:", orbit(220)[0], orbit(220)[1])
print("orbit of 6:", orbit(6)[0], orbit(6)[1])
from collections import Counter
res = Counter(orbit(k)[1] for k in range(2, 1001))
print("endings for starting values 2..1000:", dict(res))
print("starting values 2..1000 that are not resolved within 60 steps:", [k for k in range(2, 1001) if orbit(k)[1] in ("unresolved", "escaped")])
