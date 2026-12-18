"""Lecture 4.2 The Chinese Remainder Theorem: every printed output in the e-text comes from this script.

Run from the code folder:  python lecture_4_2.py
Outputs are written to ../outputs/lecture_4_2/<key>.txt and injected into 02-chinese-remainder-theorem.md.
Data: ../data/periodical_cicada_broods.xlsx (brood table from Wikipedia; facts, CC BY-SA 4.0 text).
"""
import io, os, contextlib
import math
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "outputs", "lecture_4_2")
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

def crt2(a, m, b, n):
    """Solve x = a (mod m), x = b (mod n). Return (x, lcm) or None if inconsistent."""
    g = math.gcd(m, n)
    if (b - a) % g:
        return None
    l = m // g * n
    k = (((b - a) // g) * pow(m // g, -1, n // g)) % (n // g)
    return (a + m * k) % l, l

def crt(residues, moduli):
    """Solve x = a_i (mod m_i) for all i by combining two at a time."""
    x, m = residues[0] % moduli[0], moduli[0]
    for a, n in zip(residues[1:], moduli[1:]):
        r = crt2(x, m, a, n)
        if r is None:
            return None
        x, m = r
    return x, m

print("Example 4.2.1:", crt2(3, 7, 1, 10))
print("Sun Tzu (Example 4.2.3):", crt([2, 3, 2], [3, 5, 7]))
print("Example 4.2.4:", crt([1, 2, 3], [4, 5, 7]))
print("Example 4.2.5 (job and report):", crt2(5, 12, 11, 18))
print("x=1 (4), x=2 (6):", crt2(1, 4, 2, 6), "| x=1 (4), x=3 (6):", crt2(1, 4, 3, 6))

# Consequence 1: count the solutions of x^2 = 1 (mod n) for several n
for n in [15, 21, 105, 8, 16, 60]:
    print(f"x^2 = 1 (mod {n}):", sum(1 for x in range(n) if x * x % n == 1), "solutions")

def bijection(m, n):
    pairs = {(x % m, x % n) for x in range(m * n)}
    return len(pairs) == m * n

coprime = [(m, n) for m in range(1, 31) for n in range(1, 31) if math.gcd(m, n) == 1]
other = [(m, n) for m in range(2, 31) for n in range(2, 31) if math.gcd(m, n) > 1]
print("coprime pairs with m, n <= 30:", len(coprime), "| all bijections:", all(bijection(m, n) for m, n in coprime))
print("non-coprime pairs:", len(other), "| any bijection:", any(bijection(m, n) for m, n in other))

# ---------- Real data: periodical cicada broods ----------
br = pd.read_excel("../data/periodical_cicada_broods.xlsx", sheet_name="broods")
br = br[br.status == "extant"].reset_index(drop=True)
with capture("broods"):
    print(len(br), "extant broods:", br.cycle_years.value_counts().to_dict())
    print(br[["brood", "cycle_years", "last_emergence"]].head(3).to_string(index=False))

from itertools import combinations
pairs = []
for i, j in combinations(range(len(br)), 2):
    A, B = br.loc[i], br.loc[j]
    r = crt2(int(A.last_emergence), int(A.cycle_years), int(B.last_emergence), int(B.cycle_years))
    pairs.append(dict(a=A.brood, b=B.brood, pa=int(A.cycle_years), pb=int(B.cycle_years),
                      ya=int(A.last_emergence), yb=int(B.last_emergence),
                      g=math.gcd(int(A.cycle_years), int(B.cycle_years)), together=r is not None,
                      x=None if r is None else r[0], period=math.lcm(int(A.cycle_years), int(B.cycle_years))))
pairs = pd.DataFrame(pairs)

def next_year(x, l, after=2026):
    """Smallest year > after with year = x (mod l)."""
    return after + 1 + (x - after - 1) % l

with capture("brood_pairs"):
    pairs["next_joint"] = [next_year(r.x, r.period) if r.together else np.nan for r in pairs.itertuples()]
    print("pairs of broods:", len(pairs))
    print(pairs.groupby(["pa", "pb"]).together.agg(["count", "sum"]).rename(columns={"sum": "ever_together"}).to_string())

def brute(r, start=1700, stop=2300):         # search actual years
    return any((y - r.ya) % r.pa == 0 and (y - r.yb) % r.pb == 0 for y in range(start, stop))
with capture("brood_check"):
    print("CRT agrees with a year-by-year search 1700-2299 on all pairs:",
          all(brute(r) == r.together for r in pairs.itertuples()))
    xiii_xix = pairs[(pairs.a == "XIII") & (pairs.b == "XIX")].iloc[0]
    x, l = int(xiii_xix.x), int(xiii_xix.period)
    print(f"XIII and XIX: years = {x} (mod {l}); in 1700-2300:", [y for y in range(1700, 2301) if y % l == x])

with capture("brood_next"):
    soon = pairs[pairs.together].sort_values("next_joint").head(5)
    print(soon[["a", "b", "next_joint"]].astype({"next_joint": int}).to_string(index=False))

with capture("ex19"):
    far = pairs[pairs.together].sort_values("next_joint").tail(1)
    print(far[["a", "b", "pa", "pb", "ya", "yb", "next_joint"]].astype({"next_joint": int}).to_string(index=False))

fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
lab = pairs.groupby(["pa", "pb"]).together.mean()
ax[0].bar([f"{a}-yr & {b}-yr" for a, b in lab.index], lab.values, color="#4C72B0")
ax[0].set_ylabel("share of brood pairs that ever emerge together"); ax[0].set_title("Agreement mod gcd decides")
c = pairs[pairs.together]
ax[1].hist(c.next_joint, bins=range(2027, 2027 + 222, 10), color="#C44E52")
ax[1].set_xlabel("next joint emergence year"); ax[1].set_ylabel("pairs"); ax[1].set_title("13- and 17-year broods: next meeting")
plt.tight_layout(); plt.savefig("../figures/fig_4_2_crt.png", dpi=130)
