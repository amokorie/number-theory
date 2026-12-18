"""Lecture 1.1 GCD and LCM: every printed output in the e-text comes from this script.

Run from the ch01/code folder:  python lecture_1_1.py
Outputs are written to ../outputs/lecture_1_1/<key>.txt and injected into 01-gcd-lcm.md.
"""
import io, math, os, contextlib
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "outputs", "lecture_1_1")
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
    return max(set(divisors(a)) & set(divisors(b)))

def lcm_by_definition(a, b):
    """Smallest positive common multiple, found by searching multiples."""
    a, b = abs(a), abs(b)
    m = a
    while m % b != 0:
        m += a
    return m

with capture("definitions"):
    for a, b in [(12, 30), (-8, 36), (0, 5), (48, 180), (35, 18)]:
        g = gcd_by_definition(a, b)
        print(f"gcd({a},{b}) = {g}   built-in agrees: {g == math.gcd(a, b)}")
    print("lcm(12,30) =", lcm_by_definition(12, 30), "  lcm(48,180) =", lcm_by_definition(48, 180))

with capture("gcd_lcm_identity"):
    bad = [(a, b) for a in range(1, 200) for b in range(1, 200)
           if math.gcd(a, b) * math.lcm(a, b) != a * b]
    print("counterexamples to gcd*lcm = ab among 1..199:", bad)

# ---------- B. Counterexample hunting ----------
with capture("counterexamples"):
    found = [(a, b, c) for a in range(2, 13) for b in range(1, 13) for c in range(1, 13)
             if (b * c) % a == 0 and b % a != 0 and c % a != 0]
    print("first counterexamples (a, b, c):", found[:4])

# ---------- C. Real data: image sizes of public-domain artworks (AIC, CC0) ----------
img = pd.read_excel(os.path.join(HERE, "..", "data", "aic_artwork_images.xlsx"), sheet_name="images")
g = np.gcd(img["width"], img["height"])
img["gcd"] = g
img["ar_w"] = img["width"] // g
img["ar_h"] = img["height"] // g
img["aspect"] = img["ar_w"].astype(str) + ":" + img["ar_h"].astype(str)

with capture("aspect_exact"):
    print("images:", len(img))
    print(img["aspect"].value_counts().head(6).to_string())
    print("distinct reduced ratios:", img["aspect"].nunique())
    print("images whose sides are relatively prime (gcd = 1):", int((g == 1).sum()))

with capture("gcd_summary"):
    print(img.sort_values("gcd", ascending=False)
             .head(5)[["artwork_id", "width", "height", "gcd", "aspect"]].to_string(index=False))

# Nearest standard shape, measured by relative error of w/h
STANDARD = {"1:1": (1, 1), "4:5": (4, 5), "3:4": (3, 4), "2:3": (2, 3),
            "5:4": (5, 4), "4:3": (4, 3), "3:2": (3, 2), "16:9": (16, 9)}
def nearest_standard(w, h):
    r = w / h
    name, (p, q) = min(STANDARD.items(), key=lambda kv: abs(r - kv[1][0] / kv[1][1]))
    return name, abs(r - p / q) / (p / q)

img[["nearest", "rel_err"]] = img.apply(lambda s: pd.Series(nearest_standard(s.width, s.height)), axis=1)
with capture("aspect_nearest"):
    close = img[img["rel_err"] <= 0.01]
    print("within 1% of a standard shape:", len(close), "of", len(img))
    print(close["nearest"].value_counts().to_string())
    print("exactly a standard shape (rel_err = 0):", int((img["rel_err"] == 0).sum()))

# ---------- D. Illustrative example: job scheduling and the lcm ----------
periods = {"ingest": 6, "clean": 8, "features": 9, "report": 10}   # minutes (illustrative)
with capture("hyperperiod"):
    hyper = math.lcm(*periods.values())
    print("hyperperiod (minutes):", hyper, "=", hyper // 60, "hours")
    minutes = np.arange(1440)
    runs = np.array([(minutes % p == 0) for p in periods.values()])
    print("minutes when ALL four jobs start:", minutes[runs.all(axis=0)].tolist())
    print("minutes when at least two jobs start together:", int((runs.sum(axis=0) >= 2).sum()))

# ---------- E. Figure ----------
fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
ax[0].hist(np.log10(img["gcd"]), bins=20, color="#4C78A8")
ax[0].set(title="gcd(width, height) for 300 AIC images", xlabel="log10 of gcd", ylabel="images")
for k, (name, p) in enumerate(periods.items()):
    t = np.arange(0, 361, p)
    ax[1].scatter(t, [k] * len(t), s=14)
ax[1].set_yticks(range(len(periods)), list(periods))
ax[1].axvline(hyper, color="gray", ls="--")
ax[1].set(title="Job starts (illustrative); dashed = hyperperiod", xlabel="minute")
fig.tight_layout()
fig.savefig(os.path.join(HERE, "..", "figures", "fig_1_1_aspect_jobs.png"), dpi=150)

# ---------- F. Exercise answers (used in the hints) ----------
with capture("ex16"):
    L = np.lcm(img["width"].astype("int64"), img["height"].astype("int64"))
    k = L.idxmax()
    r = img.loc[k]
    print(f"artwork {r.artwork_id}: {r.width} x {r.height}, gcd = {r.gcd}, lcm = {L[k]}")
    print("gcd*lcm == w*h for every image:", bool((img["gcd"] * L == img["width"] * img["height"]).all()))
with capture("ex19"):
    for tol in (0.01, 0.03):
        lab = np.where(img["rel_err"] <= tol, img["nearest"], "none")
        print(f"tolerance {tol:.0%}:", pd.Series(lab).value_counts().to_dict())
