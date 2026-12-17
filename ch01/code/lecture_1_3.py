import math
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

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
print(steps_df.round(2).to_string(index=False))
print("bound never exceeded:", bool((steps_df["max_steps"] <= steps_df["bound_5d"]).all()))

fib = [1, 1]
while len(fib) < 40: fib.append(fib[-1] + fib[-2])
print("Fibonacci pairs (F_n+1, F_n):",
      [(fib[n + 1], fib[n], euclid(fib[n + 1], fib[n])[1]) for n in range(2, 9)])

# ---------- D. Sensor timestamps: the gcd of the gaps is the sampling interval ----------
s = pd.read_csv("../data/sensor_readings.csv")
gaps = np.diff(s["timestamp"])
print("first gaps (s):", gaps[:8].tolist(), "| gcd of all gaps:", int(np.gcd.reduce(gaps)))
gaps_j = np.diff(s["timestamp_jittered"])
print("with 1-second jitter, gcd of all gaps:", int(np.gcd.reduce(gaps_j)))
# robust fix: use only the typical gaps (the median is a multiple of the tick)
print("median gap:", float(np.median(gaps)), "| gcd of gaps after rounding to nearest 5 s:",
      int(np.gcd.reduce((np.round(gaps_j / 5) * 5).astype(int))))
print("readings:", len(s), "| gaps that are multiples of 15 in jittered data:",
      int((gaps_j % 15 == 0).sum()), "of", len(gaps_j))

# ---------- E. Figure ----------
fig, ax = plt.subplots(1, 2, figsize=(10, 3.6))
ax[0].plot(steps_df["digits"], steps_df["mean_steps"], "o-", label="mean (random pairs)")
ax[0].plot(steps_df["digits"], steps_df["max_steps"], "s--", label="max seen")
ax[0].plot(steps_df["digits"], steps_df["bound_5d"], ":", color="gray", label="5 × digits")
ax[0].set(title="Euclid's Algorithm: divisions needed", xlabel="digits of the numbers", ylabel="divisions")
ax[0].set_xticks(range(2, 19, 2)); ax[0].legend()
ax[1].hist(gaps / 15, bins=range(1, 30), color="#4C78A8")
ax[1].set(title="Gaps between readings, in units of 15 s", xlabel="gap ÷ 15", ylabel="count")
plt.tight_layout(); plt.savefig("../figures/fig_1_3_euclid_sensor.png", dpi=150)
