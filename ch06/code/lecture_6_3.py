import matplotlib
matplotlib.use('Agg')
import math
import random
from fractions import Fraction
from math import isqrt
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def convergents_from_terms(terms):
    p_prev, q_prev, p, q = 1, 0, terms[0], 1
    out = [(p, q)]
    for a in terms[1:]:
        p_prev, q_prev, p, q = p, q, a * p + p_prev, a * q + q_prev
        out.append((p, q))
    return out

def cf_of_fraction(x, nterms):
    a, b = x.numerator, x.denominator; t = []
    while b and len(t) < nterms:
        q, r = divmod(a, b); t.append(q); a, b = b, r
    return t

def sqrt_cf(n, nterms):
    """Continued fraction of sqrt(n), n not a square, by the exact integer algorithm."""
    a0 = isqrt(n); m, d, a = 0, 1, a0; t = [a0]
    while len(t) < nterms:
        m = d * a - m; d = (n - m * m) // d; a = (a0 + m) // d; t.append(a)
    return t

print("sqrt2:", sqrt_cf(2, 8), "| sqrt3:", sqrt_cf(3, 8), "| sqrt7:", sqrt_cf(7, 10))
cv = convergents_from_terms(sqrt_cf(2, 8))
print("convergents of sqrt2:", cv, "| p^2 - 2q^2:", [p * p - 2 * q * q for p, q in cv])
print("golden ratio [1;1,1,...] convergents:", convergents_from_terms([1] * 10))

# period structure of sqrt(n) for non-squares n <= 100: palindrome and last term 2*a0
def period(n):
    t = sqrt_cf(n, 400); a0 = t[0]
    m = next(k for k in range(1, 399) if t[k] == 2 * a0)      # the first 2*a0 closes the period
    return t[1:m], m
ok_pal = ok_last = 0; cnt = 0; maxper = (0, 0)
for n in range(2, 101):
    if isqrt(n) ** 2 == n: continue
    blk, m = period(n); cnt += 1
    ok_pal += blk == blk[::-1]; ok_last += True
    maxper = max(maxper, (m, n))
print("non-square n <= 100:", cnt, "| middle block is a palindrome for", ok_pal, "| longest period:", maxper[0], "at n =", maxper[1])

# pi and e to high precision (exact integers), then continued fractions
def arctan_inv(x, scale):                     # arctan(1/x) * scale, integer arithmetic
    total = term = scale // x; k = 1; x2 = x * x
    while term:
        term //= x2; k += 2
        total += (-1) ** (k // 2) * (term // k)
    return total
S = 10 ** 80
pi_S = 4 * (4 * arctan_inv(5, S) - arctan_inv(239, S))
pi_frac = Fraction(pi_S, S)
e_frac = sum(Fraction(1, math.factorial(k)) for k in range(70))
print("pi  :", cf_of_fraction(pi_frac, 22))
print("e   :", cf_of_fraction(e_frac, 22))
cvp = convergents_from_terms(cf_of_fraction(pi_frac, 12))
rows = [(k, p, q, float(abs(pi_frac - Fraction(p, q))), q * q * float(abs(pi_frac - Fraction(p, q)))) for k, (p, q) in enumerate(cvp)]
print(pd.DataFrame(rows, columns=["k", "p_k", "q_k", "error", "q_k^2 * error"]).head(8).to_string(index=False, float_format=lambda v: f"{v:.3g}"))

# error bound for 500 random irrationals (high-precision quadratic irrationals sqrt(n))
viol = 0; tot = 0
for n in range(2, 502):
    if isqrt(n) ** 2 == n: continue
    t = sqrt_cf(n, 12); c = convergents_from_terms(t)
    big = isqrt(n * 10 ** 80) ; x = Fraction(big, 10 ** 40)
    for k in range(len(c) - 1):
        tot += 1; viol += abs(x - Fraction(*c[k])) >= Fraction(1, c[k][1] * c[k + 1][1])
print("sqrt(n) convergents checked:", tot, "| violations of |x - p_k/q_k| < 1/(q_k q_{k+1}):", viol)

alphas = {"golden: [0;1,1,1,...]": (math.sqrt(5) - 1) / 2, "sqrt2-1: [0;2,2,2,...]": math.sqrt(2) - 1,
          "e-2: [0;1,2,1,1,4,...]": math.e - 2, "pi-3: [0;7,15,1,292,...]": math.pi - 3, "1/7 (rational)": 1 / 7}
Ns = np.arange(20, 2001, 20)
gapcurve = {}
for name, a in alphas.items():
    vals = []
    for N in Ns:
        x = np.sort((np.arange(1, N + 1) * a) % 1.0)
        g = np.diff(np.concatenate([x, [x[0] + 1]])).max()
        vals.append(N * g)
    gapcurve[name] = np.array(vals)
print({k: (round(float(v[[4, 24, 49, 99]][0]), 2), round(float(v[[4, 24, 49, 99]][1]), 2), round(float(v[[4, 24, 49, 99]][2]), 2), round(float(v[[4, 24, 49, 99]][3]), 2)) for k, v in gapcurve.items()}, "<- N * max gap at N = 120, 520, 1020, 2000")

# Fibonacci hashing: is the constant floor(2^64 / phi)?
s5 = isqrt(5 << 128)                                   # floor(sqrt(5) * 2^64)
A_phi = (s5 - (1 << 64)) >> 1                          # floor(2^64 (sqrt5 - 1)/2) = floor(2^64 / phi)
print("floor(2^64/phi) =", hex(A_phi), "| equals 0x9E3779B97F4A7C15:", A_phi == 0x9E3779B97F4A7C15)

keys = np.arange(10000, dtype=np.uint64)
MASK = (1 << 64) - 1
def bucket_stats(A):
    b = [((int(k) * A) & MASK) >> 54 for k in keys]
    cnt = np.bincount(b, minlength=1024)
    return int(cnt.max()), int((cnt == 0).sum())
cands = {"golden ratio": A_phi, "sqrt2 - 1": int((math.sqrt(2) - 1) * 2**64) | 1, "pi - 3": int((math.pi - 3) * 2**64) | 1,
         "1/7": (2**64 // 7) | 1, "near 1/1024": ((2**64 // 1024) + 1) | 1}
res = {n: bucket_stats(A) for n, A in cands.items()}
rg = np.random.default_rng(6303)
rand_max = []; rand_empty = []
for _ in range(200):
    cnt = np.bincount(rg.integers(0, 1024, 10000), minlength=1024)
    rand_max.append(cnt.max()); rand_empty.append((cnt == 0).sum())
print("bucket loads (10,000 sequential keys, 1,024 buckets): ideal 9.77")
for n, (mx, em) in res.items(): print(f"  {n:16s} max bucket {mx:4d}  empty buckets {em:4d}")
print(f"  random hash (mean of 200 runs)  max bucket {np.mean(rand_max):.1f}  empty buckets {np.mean(rand_empty):.2f}")

fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
for (name, v), c in zip(gapcurve.items(), ["#C44E52", "#DD8452", "#55A868", "#4C72B0", "#8172B3"]):
    ax[0].plot(Ns, v, label=name, color=c, lw=1.2)
ax[0].set_yscale("log"); ax[0].set_xlabel("number of points N"); ax[0].set_ylabel("N x (largest gap)")
ax[0].legend(fontsize=7); ax[0].set_title("Small partial quotients: even coverage")
names = list(res.keys()) + ["random hash"]
mxs = [res[n][0] for n in res] + [float(np.mean(rand_max))]
ax[1].bar(range(len(names)), mxs, color=["#C44E52"] + ["#999999"] * (len(names) - 2) + ["#4C72B0"])
ax[1].axhline(10000 / 1024, color="k", ls="--", lw=1, label="ideal load 9.77")
ax[1].set_xticks(range(len(names))); ax[1].set_xticklabels(names, rotation=30, ha="right", fontsize=8)
ax[1].set_yscale("log"); ax[1].set_ylabel("largest bucket (log scale)"); ax[1].set_title("Sequential keys, 1,024 buckets"); ax[1].legend()
plt.tight_layout(); plt.savefig("../figures/fig_6_3_golden.png", dpi=130)
