import math
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# ---------- A. gcd and lcm straight from the definitions ----------
def divisors(n):
    n = abs(n)
    return [d for d in range(1, n + 1) if n % d == 0]

def gcd_by_definition(a, b):
    """Largest common divisor, found by listing (a, b not both 0)."""
    if a == 0 and b == 0:
        raise ValueError("gcd(0, 0) is undefined")
    if a == 0: return abs(b)
    if b == 0: return abs(a)
    common = set(divisors(a)) & set(divisors(b))
    return max(common)

def lcm_by_definition(a, b):
    """Smallest positive common multiple, found by searching multiples."""
    a, b = abs(a), abs(b)
    m = a
    while m % b != 0:
        m += a
    return m

for a, b in [(12, 30), (-8, 36), (0, 5), (48, 180), (35, 18)]:
    g = gcd_by_definition(a, b)
    print(f"gcd({a},{b}) = {g}   built-in agrees: {g == math.gcd(a, b)}")
print("lcm(12,30) =", lcm_by_definition(12, 30), "  lcm(48,180) =", lcm_by_definition(48, 180))

# gcd(a,b) * lcm(a,b) = |ab|  -- test it (proved in Lecture 1.4)
bad = [(a, b) for a in range(1, 200) for b in range(1, 200)
       if math.gcd(a, b) * math.lcm(a, b) != a * b]
print("counterexamples to gcd*lcm = ab among 1..199:", bad)

# ---------- B. Counterexample hunting ----------
# Claim: "if a | bc then a | b or a | c"
found = [(a, b, c) for a in range(2, 13) for b in range(1, 13) for c in range(1, 13)
         if (b * c) % a == 0 and b % a != 0 and c % a != 0]
print("first counterexamples (a, b, c):", found[:4])
# Claim: "if a | c and b | c then ab | c"
found2 = [(a, b, c) for a in range(2, 13) for b in range(2, 13) for c in range(1, 60)
          if c % a == 0 and c % b == 0 and c % (a * b) != 0]
print("first counterexamples (a, b, c):", found2[:4])

# ---------- C. Data: reducing image aspect ratios ----------
img = pd.read_csv("../data/image_metadata.csv")
g = np.gcd(img["width"], img["height"])
img["ar_w"] = img["width"] // g
img["ar_h"] = img["height"] // g
img["aspect"] = img["ar_w"].astype(str) + ":" + img["ar_h"].astype(str)
print(img["aspect"].value_counts().head(8))
print("distinct aspect ratios:", img["aspect"].nunique())
odd = img[img["ar_w"] > 40]
print("images with an 'ugly' reduced ratio (width part > 40):", len(odd))

# ---------- D. Data: job scheduling and the least common multiple ----------
jobs = pd.read_csv("../data/job_schedule.csv")
hyper = math.lcm(*jobs["period_min"])
print("hyperperiod (minutes):", hyper, "=", hyper // 60, "hours")
print("np.lcm.reduce agrees:", int(np.lcm.reduce(jobs["period_min"])) == hyper)
minutes = np.arange(1440)
runs = np.array([(minutes % p == 0) for p in jobs["period_min"]])
all_run = runs.all(axis=0)
print("minutes in a day when ALL four jobs start:", minutes[all_run].tolist())
print("jobs starting in the same minute (>=2):", int((runs.sum(axis=0) >= 2).sum()))

# ---------- E. Figure ----------
fig, ax = plt.subplots(1, 2, figsize=(10, 3.6))
img["aspect"].value_counts().head(8).plot.barh(ax=ax[0], color="#4C78A8").invert_yaxis()
ax[0].set(title="Most common reduced aspect ratios", xlabel="images")
for k, (name, p) in enumerate(zip(jobs["job"], jobs["period_min"])):
    t = np.arange(0, 361, p)
    ax[1].scatter(t, [k] * len(t), s=14)
ax[1].set_yticks(range(len(jobs)), jobs["job"])
ax[1].axvline(hyper, color="gray", ls="--")
ax[1].set(title=f"Job start times (lcm = {hyper} min)", xlabel="minutes")
plt.tight_layout(); plt.savefig("../figures/fig_1_1_aspect_jobs.png", dpi=150)
