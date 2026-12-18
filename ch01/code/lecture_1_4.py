"""Lecture 1.4 Linear combinations: every printed output in the e-text comes from this script.

Run from the ch01/code folder:  python lecture_1_4.py
Outputs are written to ../outputs/lecture_1_2/<key>.txt and injected into 04-linear-combinations.md.
Data: ../data/usgs_earthquakes_2025.xlsx (USGS, public domain).
"""
import io, os, contextlib, math
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "outputs", "lecture_1_4")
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

# ---------- A. Extended Euclidean Algorithm ----------
def ext_gcd(a, b):
    """Return (g, x, y) with g = gcd(a, b) = a*x + b*y   (a, b >= 0, not both 0)."""
    x0, y0, x1, y1 = 1, 0, 0, 1
    while b != 0:
        q, r = divmod(a, b)
        a, b = b, r
        x0, x1 = x1, x0 - q * x1
        y0, y1 = y1, y0 - q * y1
    return a, x0, y0

with capture("ext_gcd"):
  for a, b in [(1071, 462), (12378, 3054), (35, 18), (240, 46)]:
    g, x, y = ext_gcd(a, b)
    print(f"gcd({a},{b}) = {g} = ({a})({x}) + ({b})({y})   check: {a*x + b*y == g}")

# ---------- B. Smallest positive combination equals the gcd (brute-force look) ----------
a, b = 6, 15
combos = sorted({a*x + b*y for x in range(-20, 21) for y in range(-20, 21) if a*x + b*y > 0})
with capture("combos"):
    print("smallest positive values of 6x + 15y:", combos[:6], "| gcd(6,15) =", math.gcd(6, 15))

# ---------- C. Counterexample hunts and evidence ----------
bad = [(a, b, c) for a in range(2, 12) for b in range(1, 12) for c in range(1, 12)
       if math.gcd(a, b) == 1 and math.gcd(a, c) == 1 and math.gcd(a, b + c) != 1]
print("gcd(a,b)=gcd(a,c)=1 but gcd(a,b+c)>1, e.g.:", bad[:3])
viol = [(a, b, c) for a in range(2, 30) for b in range(2, 30) for c in range(1, 400)
        if math.gcd(a, b) == 1 and c % a == 0 and c % b == 0 and c % (a * b) != 0]
print("violations of 'coprime a,b dividing c => ab | c':", viol)

# ---------- D. Linear Diophantine equations ----------
def solve_linear_diophantine(a, b, c):
    """One solution (x0, y0) of ax + by = c, or None if gcd(a, b) does not divide c."""
    g, x, y = ext_gcd(abs(a), abs(b))
    if c % g != 0:
        return None
    k = c // g
    return (x * k * (1 if a >= 0 else -1), y * k * (1 if b >= 0 else -1))

with capture("diophantine"):
    print("18x + 30y = 96  ->", solve_linear_diophantine(18, 30, 96))
    print("18x + 30y = 100 ->", solve_linear_diophantine(18, 30, 100))
    x0, y0 = solve_linear_diophantine(18, 30, 96)
    print("general solutions (t = -2..2):",
          [(x0 + (30 // 6) * t, y0 - (18 // 6) * t) for t in range(-2, 3)])

# ---------- E. Real data: daily earthquake counts, packed in blocks of 18 or 30 ----------
eq = pd.read_excel("../data/usgs_earthquakes_2025.xlsx", sheet_name="events")
req = (eq["unix_seconds"] // 86400).value_counts().sort_index().rename("target_rows").reset_index()
req["date"] = pd.to_datetime(req["unix_seconds"] * 86400, unit="s").dt.date
A, B = 18, 30
g = math.gcd(A, B)
req["solvable_int"] = req["target_rows"] % g == 0

def nonneg_solution(c):
    """Smallest-batch-count solution with x, y >= 0, or None."""
    best = None
    for x in range(c // A + 1):
        rem = c - A * x
        if rem % B == 0:
            y = rem // B
            if best is None or x + y < best[0] + best[1]:
                best = (x, y)
    return best

with capture("daily_counts"):
    print(req[["date", "target_rows"]].head(3).to_string(index=False))
    print("days:", len(req), "| fewest events:", req["target_rows"].min(), "| most:", req["target_rows"].max())

with capture("feasible"):
    req["nonneg"] = req["target_rows"].apply(nonneg_solution)
    req["feasible"] = req["nonneg"].notna()
    print("gcd(18, 30) =", g)
    print("days:", len(req), "| divisible by gcd:", int(req["solvable_int"].sum()),
          "| achievable with non-negative block counts:", int(req["feasible"].sum()))
    print(req.loc[req["feasible"], ["date", "target_rows", "nonneg"]].head(3).to_string(index=False))

with capture("unreach"):
    unreach = [c for c in range(6, 200, 6) if nonneg_solution(c) is None]
    print("multiples of 6 below 200 that cannot be formed:", unreach)
    print("days with fewer than 48 events:", int((req["target_rows"] < 48).sum()),
          "| of those, multiples of 6:", int(((req["target_rows"] < 48) & req["solvable_int"]).sum()))

with capture("ex17"):
    g2 = math.gcd(12, 20)
    def nonneg2(c):
        return any((c - 12 * x) % 20 == 0 for x in range(c // 12 + 1))
    ok = req["target_rows"].apply(nonneg2)
    print("gcd(12, 20) =", g2, "| achievable days:", int(ok.sum()), "of", len(req))
    print("multiples of 4 that cannot be formed:", [c for c in range(4, 100, 4) if not nonneg2(c)])

with capture("ex18"):
    sols = [(x, y) for x in range(300 // 18 + 1) for y in range(300 // 30 + 1) if 18 * x + 30 * y == 300]
    print(len(sols), "ways:", sols)

# ---------- F. Figure ----------
fig, ax = plt.subplots(1, 2, figsize=(10, 3.6))
xs = np.arange(-6, 7)
for c, col in [(96, "#4C78A8"), (90, "#F58518")]:
    x0, y0 = solve_linear_diophantine(18, 30, c)
    pts = [(x0 + 5*t, y0 - 3*t) for t in range(-12, 13)]
    pts = [p for p in pts if abs(p[0]) <= 40 and abs(p[1]) <= 40]
    ax[0].scatter(*zip(*pts), s=14, color=col, label=f"18x + 30y = {c}")
ax[0].axhline(0, color="gray", lw=.5); ax[0].axvline(0, color="gray", lw=.5)
ax[0].set(title="Integer solutions lie on a line", xlabel="x", ylabel="y"); ax[0].legend()
req["mod6"] = req["target_rows"] % 6
req["mod6"].value_counts().sort_index().plot.bar(ax=ax[1], color="#4C78A8")
ax[1].set(title="Daily event counts mod 6 (0 means solvable)", xlabel="remainder", ylabel="days")
plt.tight_layout(); plt.savefig("../figures/fig_1_4_diophantine.png", dpi=150)
