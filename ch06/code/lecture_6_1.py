"""Lecture 6.1 Rational and irrational numbers: every printed output in the e-text comes from this script.

Run from the code folder:  python lecture_6_1.py
Outputs are written to ../outputs/lecture_6_1/<key>.txt and injected into 01-rational-and-irrational-numbers.md.
Data: ../data/open_prices_us_store_prices.xlsx (Open Prices / Open Food Facts, ODbL).
"""
import io, os, contextlib
import math
import random
from fractions import Fraction
from decimal import Decimal
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "outputs", "lecture_6_1")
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

print("Fraction(0.1) =", Fraction(0.1))
print("0.1 + 0.2 == 0.3:", 0.1 + 0.2 == 0.3, "| 0.1 + 0.2 =", repr(0.1 + 0.2), "| exact Decimal(0.1) =", Decimal(0.1))
print("denominator of Fraction(0.1) is a power of two:", Fraction(0.1).denominator == 2**55)

# Which k/100 are exactly representable as binary floats? (Theorem: iff reduced denominator is a power of 2)
def power_of_two(n): return n > 0 and n & (n - 1) == 0
exact = [c for c in range(100) if Fraction(c / 100) == Fraction(c, 100)]
pred = [c for c in range(100) if power_of_two(Fraction(c, 100).denominator)]
print("k/100 exactly representable for k =", exact, "| theorem predicts the same set:", exact == pred)

# Rational Root Theorem: all rational roots of random integer polynomials lie among the candidates
def divisors(n):
    n = abs(n); return [d for d in range(1, n + 1) if n % d == 0]
def candidates(coeffs):                      # coeffs = [c0, c1, ..., cn]
    c0, cn = coeffs[0], coeffs[-1]
    return {Fraction(s * a, b) for a in divisors(c0) for b in divisors(cn) for s in (1, -1)}
def f_at(coeffs, x): return sum(c * x**i for i, c in enumerate(coeffs))
rng = random.Random(6101)
tested = missed = withroots = 0
for _ in range(3000):
    deg = rng.randint(2, 4)
    coeffs = [rng.randint(-8, 8) for _ in range(deg)] + [rng.choice([1, 2, 3, 4, -1, -2])]
    if coeffs[0] == 0: continue
    found = {Fraction(p, q) for p in range(-30, 31) for q in range(1, 31) if f_at(coeffs, Fraction(p, q)) == 0}
    tested += 1; withroots += bool(found)
    missed += not found <= candidates(coeffs)
print("polynomials tested:", tested, "| with a rational root:", withroots, "| roots outside the candidate list:", missed)

# sqrt(n) rational only for squares: search fractions p/q with q <= 400 for n <= 60
hits = [n for n in range(1, 61) if any(p * p == n * q * q for q in range(1, 401) for p in range(q * math.isqrt(n), q * math.isqrt(n) + q + 1))]
print("n <= 60 with a rational square root found:", hits, "| perfect squares:", [k * k for k in range(1, 8)])

with capture("money"):
    prices = pd.read_excel("../data/open_prices_us_store_prices.xlsx", sheet_name="prices")
    cents = prices.price_cents.to_numpy()
    exact_total = Fraction(int(cents.sum()), 100)
    float_total = sum(c / 100 for c in cents)             # naive left-to-right float sum
    fsum_total = math.fsum(c / 100 for c in cents)        # correctly rounded sum of the stored floats
    print("prices:", len(cents), "| exact total (cents/100):", float(exact_total))
    print("naive float sum error:", float(Fraction(float_total) - exact_total))
    print("math.fsum error:      ", float(Fraction(fsum_total) - exact_total))
    safe = (cents % 25 == 0)
    print("prices exactly representable (cents multiple of 25):", int(safe.sum()), f"({100 * safe.mean():.1f}%)")
    print("max |stored price - true price|:", max(abs(float(Fraction(c / 100) - Fraction(int(c), 100))) for c in cents))

    # running error of the naive sum against the exact running total
    run = 0.0; errs = []
    for i, c in enumerate(cents, 1):
        run += c / 100
        errs.append(float(Fraction(run) - Fraction(int(cents[:i].sum()), 100)))
    errs = np.array(errs)

    # equality test: does c1/100 + c2/100 == (c1 + c2)/100 hold for random pairs?
    idx = np.random.default_rng(1).integers(0, len(cents), (20000, 2))
    eq = np.mean([(cents[i] / 100 + cents[j] / 100) == ((int(cents[i]) + int(cents[j])) / 100) for i, j in idx])
    print("share of random price pairs where float(a)+float(b) == float(a+b):", round(float(eq), 4))

fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
ax[0].plot(np.arange(1, len(errs) + 1), errs, color="#C44E52", lw=0.8)
ax[0].axhline(0, color="k", lw=0.8)
ax[0].set_xlabel("number of prices summed"); ax[0].set_ylabel("naive float sum minus exact total (dollars)")
ax[0].set_title("Error of a running float sum")
endings = pd.Series(cents % 100).value_counts().sort_index()
colors = ["#4C72B0" if e in (0, 25, 50, 75) else "#999999" for e in endings.index]
ax[1].bar(endings.index, endings.values, color=colors, width=0.9); ax[1].set_xticks(range(0, 100, 10))
ax[1].set_xlabel("cents part of the price"); ax[1].set_ylabel("number of prices")
ax[1].set_title("Blue: stored exactly; grey: stored approximately")
plt.tight_layout(); plt.savefig("../figures/fig_6_1_float.png", dpi=130)
