"""Lecture 1.3 Euclid's Algorithm: every printed output in the e-text comes from this script.

Run from the ch01/code folder:  python lecture_1_3.py
Outputs are written to ../outputs/lecture_1_2/<key>.txt and injected into 03-euclidean-algorithm.md.
Data: ../data/usgs_brandywine_discharge_2025-10.xlsx (USGS, public domain).
"""
import io, os, contextlib, math
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "outputs", "lecture_1_3")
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

# ---------- A. Euclid's Algorithm with a trace ----------
def euclid(a, b, verbose=False):
    """Return (gcd, number of divisions)."""
    a, b = abs(a), abs(b)
    steps = 0
    while b != 0:
        q, r = divmod(a, b)            # a = q*b + r, 0 <= r < b   (a, b >= 0)
        if verbose:
            print(f"{a} = {q}*{b} + {r}")
        a, b = b, r
        steps += 1
    return a, steps

for a, b in [(1071, 462), (2024, 1001), (12378, 3054)]:
    g, s = euclid(a, b, verbose=True)
    print(f"gcd({a},{b}) = {g} after {s} divisions; math.gcd agrees: {g == math.gcd(a, b)}\n")

# ---------- B. Speed: Euclid versus listing divisors ----------
import time
def gcd_by_listing(a, b):
    return max(d for d in range(1, min(a, b) + 1) if a % d == 0 and b % d == 0)
a, b = 123456789, 987654321
t0 = time.perf_counter(); g1 = gcd_by_listing(a, b); t1 = time.perf_counter()
g2, s = euclid(a, b); t2 = time.perf_counter()
print("same answer:", g1 == g2, "| Euclid divisions:", s,
      "| listing is roughly", round((t1 - t0) / max(t2 - t1, 1e-9)), "times slower here")

# ---------- C. How many steps? random pairs and Fibonacci ----------
rng = np.random.default_rng(13)
rows = []
for digits in range(1, 19):
    lo, hi = 10 ** (digits - 1), 10 ** digits
    steps = [euclid(int(rng.integers(lo, hi)), int(rng.integers(lo, hi)))[1] for _ in range(300)]
    rows.append((digits, np.mean(steps), max(steps), 5 * digits))
steps_df = pd.DataFrame(rows, columns=["digits", "mean_steps", "max_steps", "bound_5d"])
with capture("steps_sample"):
    print(steps_df[steps_df["digits"].isin([1, 4, 9, 14, 18])].round(2).to_string(index=False))
    print("bound never exceeded:", bool((steps_df["max_steps"] <= steps_df["bound_5d"]).all()))

fib = [1, 1]
while len(fib) < 40: fib.append(fib[-1] + fib[-2])
with capture("fibonacci"):
    print([(fib[n + 1], fib[n], euclid(fib[n + 1], fib[n])[1]) for n in range(2, 9)])

# ---------- D. Real stream-gauge timestamps: the gcd of the gaps is the sampling interval ----------
b = pd.read_excel("../data/usgs_brandywine_discharge_2025-10.xlsx", sheet_name="readings")
with capture("gauge_load"):
    print(len(b), "readings from", b["datetime_local"].iloc[0], "to", b["datetime_local"].iloc[-1], b["tz"].iloc[0])
    print(b[["datetime_local", "unix_seconds", "discharge_cfs"]].head(3).to_string(index=False))

with capture("change_only"):
    q = b["discharge_cfs"].to_numpy()
    changed = np.r_[True, q[1:] != q[:-1]]        # keep a reading only when the value changed
    kept = b[changed]
    gaps = np.diff(kept["unix_seconds"])
    print("readings kept:", len(kept), "of", len(b))
    print("first gaps (s):", gaps[:8].tolist(), "| gcd of all gaps:", int(np.gcd.reduce(gaps)))

with capture("jitter"):
    rng = np.random.default_rng(1103)             # SIMULATED clock error on top of the real times
    t_j = kept["unix_seconds"].to_numpy().copy()
    off = rng.random(len(t_j)) < 0.05
    t_j[off] += rng.choice([-1, 1], off.sum())
    gaps_j = np.diff(t_j)
    print("clocks shifted by 1 s:", int(off.sum()), "| gcd of all gaps:", int(np.gcd.reduce(gaps_j)))
    print("gaps still multiples of 900:", int((gaps_j % 900 == 0).sum()), "of", len(gaps_j))

with capture("rounded"):
    print("gcd of gaps after rounding to nearest 60 s:",
          int(np.gcd.reduce((np.round(gaps_j / 60) * 60).astype(int))))

with capture("ex17"):
    keep95 = np.sort(gaps)[:int(0.95 * len(gaps))]
    print(len(keep95), "gaps kept | gcd:", int(np.gcd.reduce(keep95)))

# ---------- E. Figure ----------
fig, ax = plt.subplots(1, 2, figsize=(10, 3.6))
ax[0].plot(steps_df["digits"], steps_df["mean_steps"], "o-", label="mean (random pairs)")
ax[0].plot(steps_df["digits"], steps_df["max_steps"], "s--", label="max seen")
ax[0].plot(steps_df["digits"], steps_df["bound_5d"], ":", color="gray", label="5 × digits")
ax[0].set(title="Euclid's Algorithm: divisions needed", xlabel="digits of the numbers", ylabel="divisions")
ax[0].set_xticks(range(2, 19, 2)); ax[0].legend()
ax[1].hist(gaps // 900, bins=range(1, 40), color="#4C78A8")
ax[1].set(title="Brandywine Creek, change-only log: gaps", xlabel="gap ÷ 900 s (15 min)", ylabel="count")
plt.tight_layout(); plt.savefig("../figures/fig_1_3_euclid_sensor.png", dpi=150)
