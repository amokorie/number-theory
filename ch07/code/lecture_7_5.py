import matplotlib
matplotlib.use('Agg')
import math
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def is_square(n):
    return math.isqrt(n) ** 2 == n

def period(d):
    """Length r of the period of the continued fraction of sqrt(d): the first k >= 1 with a_k = 2 a_0."""
    a0 = math.isqrt(d); m, q, a = 0, 1, a0
    k = 0
    while True:
        m = q * a - m; q = (d - m * m) // q; a = (a0 + m) // q; k += 1
        if a == 2 * a0: return k

def pell_cf(d):
    """First convergent with x^2 - d y^2 = 1, and the first with = -1 if it comes earlier (Theorem 7.5.7)."""
    a0 = math.isqrt(d); m, q, a = 0, 1, a0
    p_prev, p, q_prev, qq = 1, a0, 0, 1
    neg = None; k = 0
    while True:
        val = p * p - d * qq * qq
        if val == -1 and neg is None: neg = (p, qq, k)
        if val == 1: return p, qq, k, neg
        m = q * a - m; q = (d - m * m) // q; a = (a0 + m) // q
        p_prev, p = p, a * p + p_prev
        q_prev, qq = qq, a * qq + q_prev
        k += 1

for d in (2, 3, 5, 6, 7, 13, 14, 61):
    x, y, k, neg = pell_cf(d)
    print(f"d={d:>3}: r={period(d)}, fundamental (x, y)=({x}, {y}) at index {k}, check x^2-dy^2={x*x - d*y*y}, x^2-dy^2=-1 solution: {neg[:2] if neg else None}")

# Theorem 7.5.7 (b), non-square d <= 10^4: index and solvability pattern
nonsq = [d for d in range(2, 10_001) if not is_square(d)]
bad = []
for d in nonsq:
    x, y, k, neg = pell_cf(d); r = period(d)
    ok = (k == r - 1 and neg is None) if r % 2 == 0 else (k == 2 * r - 1 and neg is not None and neg[2] == r - 1)
    if not ok: bad.append(d)
print("non-square d <= 10^4:", len(nonsq), "| violations of Theorem 7.5.7(b):", len(bad))

# minimality by brute force for d <= 60 (y <= 10^6) and all solutions for d = 2, 3, 5, 6, 7 (y <= 3*10^5)
ys = np.arange(1, 10**6 + 1, dtype=np.int64)
mism = []
for d in [d for d in range(2, 61) if not is_square(d)]:
    t = d * ys * ys + 1
    r_ = np.rint(np.sqrt(t.astype(np.float64))).astype(np.int64)
    hit = np.flatnonzero(r_ * r_ == t)
    xb, yb = int(r_[hit[0]]), int(ys[hit[0]])
    if (xb, yb) != pell_cf(d)[:2]: mism.append(d)
print("d <= 60: brute-force fundamental solution equals the continued-fraction one for all d:", not mism)

def powers(d, ymax):
    x1, y1, *_ = pell_cf(d); out = []; x, y = x1, y1
    while y <= ymax:
        out.append((x, y)); x, y = x1 * x + d * y1 * y, x1 * y + y1 * x
    return out
ys2 = np.arange(1, 300_001, dtype=np.int64)
allsol = {}
for d in (2, 3, 5, 6, 7):
    t = d * ys2 * ys2 + 1
    r_ = np.rint(np.sqrt(t.astype(np.float64))).astype(np.int64)
    hit = np.flatnonzero(r_ * r_ == t)
    allsol[d] = [(int(r_[h]), int(ys2[h])) for h in hit]
print("all solutions with y <= 3*10^5 equal the powers of the fundamental solution (Theorem 7.5.5):",
      all(allsol[d] == powers(d, 300_000) for d in allsol), "| counts:", {d: len(v) for d, v in allsol.items()})
print("d = 2: first five solutions:", powers(2, 10**4)[:5])

# necessary conditions for x^2 - d y^2 = -1 (Theorem 7.5.8) versus actual solvability, d <= 1000
def small_factors(n):
    f, q = [], 2
    while q * q <= n:
        if n % q == 0:
            f.append(q)
            while n % q == 0: n //= q
        q += 1
    if n > 1: f.append(n)
    return f
nonsq1000 = [d for d in range(2, 1001) if not is_square(d)]
solv = {d for d in nonsq1000 if pell_cf(d)[3] is not None}
cond = {d for d in nonsq1000 if d % 4 != 0 and all(q % 4 != 3 for q in small_factors(d))}
print("non-square d <= 1000:", len(nonsq1000), "| -1 solvable:", len(solv), "| pass the necessary conditions:", len(cond),
      "| solvable but fail conditions:", len(solv - cond), "| pass but unsolvable (first ten):", sorted(cond - solv)[:10])

rows = []
for d in nonsq1000:
    x, y, k, neg = pell_cf(d)
    rows.append((d, period(d), len(str(x)), math.log10(x), x, y))
df = pd.DataFrame(rows, columns=["d", "r", "digits_x1", "log10_x1", "x1", "y1"])
big = df.loc[df.digits_x1.idxmax()]
print("largest fundamental solution for d <= 1000: d =", int(big.d), "| digits of x1:", int(big.digits_x1), "| period r =", int(big.r))
print("median digits of x1:", int(df.digits_x1.median()), "| d with x1 >= 2^53:", int((df.x1 >= 2**53).sum()),
      "| x1 >= 2^63:", int((df.x1 >= 2**63).sum()), "| y1 > 10^7:", int((df.y1 > 10**7).sum()), "of", len(df))

# (2) checking the equation in float64 and in int64
def float_check(x, y, d):
    return float(x) * float(x) - d * float(y) * float(y) == 1.0
def int64_check(x, y, d):
    if x >= 2**63 or y >= 2**63: return None
    with np.errstate(over="ignore"):
        return int(np.int64(x) * np.int64(x) - np.int64(d) * np.int64(y) * np.int64(y)) == 1
fc = [float_check(x, y, d) for d, x, y in zip(df.d, df.x1, df.y1)]
ic = [int64_check(x, y, d) for d, x, y in zip(df.d, df.x1, df.y1)]
print("float64 verifies the (true) fundamental solution for", sum(fc), "of", len(fc), "values of d")
print("int64 verifies it for", sum(1 for v in ic if v), "of", len(ic), "| int64 could not even store x1 for", sum(1 for v in ic if v is None))
d61 = pell_cf(61)[:2]
print("d = 61:", d61, "| exact check:", d61[0] ** 2 - 61 * d61[1] ** 2, "| float64 check gives:", float(d61[0]) ** 2 - 61 * float(d61[1]) ** 2)
wrapped = sum(1 for x, ok in zip(df.x1, ic) if ok and x * x >= 2**63)
print("int64 'passes' although x1^2 itself overflowed int64 for", wrapped, "values of d (wraparound is arithmetic mod 2^64)")
xf, yf = 3 + 2**63, 2                                        # NOT a solution of x^2 - 2 y^2 = 1
with np.errstate(over="ignore"):
    w = int(np.uint64(xf) * np.uint64(xf) - np.uint64(2) * np.uint64(yf) * np.uint64(yf))
print("false positive in 64-bit unsigned arithmetic: wrapped value", w, "| true value equals 1:", xf * xf - 2 * yf * yf == 1)
print("correlation between log10(x1) and the period r:", round(float(np.corrcoef(df.r, df.log10_x1)[0, 1]), 3))

fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
ax[0].scatter(df.d, df.log10_x1, s=6, color="#4C72B0")
ax[0].axhline(math.log10(2**53), color="#DD8452", ls="--", label="2^53 (float64 exact integers)")
ax[0].axhline(math.log10(2**63), color="#C44E52", ls="--", label="2^63 (int64 overflow)")
ax[0].set_xlabel("d"); ax[0].set_ylabel("log10 of the fundamental x1"); ax[0].legend(fontsize=8)
ax[0].set_title("Size of the smallest solution")
ax[1].scatter(df.r, df.log10_x1, s=6, color="#C44E52")
ax[1].set_xlabel("period length r of the continued fraction of sqrt(d)"); ax[1].set_ylabel("log10 of x1")
ax[1].set_title("Longer period, larger solution")
plt.tight_layout(); plt.savefig("../figures/fig_7_5_pell.png", dpi=130)
