"""Lecture 6.2 Finite continued fractions: every printed output in the e-text comes from this script.

Run from the code folder:  python lecture_6_2.py
Outputs are written to ../outputs/lecture_6_2/<key>.txt and injected into 02-finite-continued-fractions.md.
Data: ../../ch01/data/usgs_earthquakes_2025.xlsx (USGS, public domain).
"""
import io, os, contextlib
import math
import random
from fractions import Fraction
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "outputs", "lecture_6_2")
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

def cf_terms(x):
    """Continued fraction terms of a Fraction x (Euclidean algorithm)."""
    x = Fraction(x); terms = []
    a, b = x.numerator, x.denominator
    while b:
        q, r = divmod(a, b)           # floor division handles negative a
        terms.append(q); a, b = b, r
    return terms

def convergents(terms):
    p_prev, q_prev, p, q = 1, 0, terms[0], 1
    out = [(p, q)]
    for a in terms[1:]:
        p_prev, q_prev, p, q = p, q, a * p + p_prev, a * q + q_prev
        out.append((p, q))
    return out

def from_terms(terms):
    v = Fraction(terms[-1])
    for a in reversed(terms[:-1]):
        v = a + 1 / v
    return v

print("62/23:", cf_terms(Fraction(62, 23)), convergents(cf_terms(Fraction(62, 23))))
print("415/93:", cf_terms(Fraction(415, 93)), convergents(cf_terms(Fraction(415, 93))))
print("-17/5:", cf_terms(Fraction(-17, 5)), "| [1;2,3] =", from_terms([1, 2, 3]), "| [2;1,2,3,1,1] =", from_terms([2, 1, 2, 3, 1, 1]))

rng = random.Random(6202)
bad = dict(value=0, det=0, lowest=0, alt=0, bound=0, inv=0)
N = 3000
for _ in range(N):
    b = rng.randint(1, 5000); a = rng.randint(-5000, 5000)
    x = Fraction(a, b)
    t = cf_terms(x); cv = convergents(t)
    bad["value"] += from_terms(t) != x
    bad["det"] += any(cv[k][0] * (cv[k - 1][1] if k else 0) - (cv[k - 1][0] if k else 1) * cv[k][1] != (-1) ** (k - 1) for k in range(len(cv)))
    bad["lowest"] += any(math.gcd(p, q) != 1 for p, q in cv)
    bad["alt"] += any((Fraction(p, q) < x) != (k % 2 == 0) for k, (p, q) in enumerate(cv[:-1]))
    bad["bound"] += any(abs(x - Fraction(cv[k][0], cv[k][1])) > Fraction(1, cv[k][1] * cv[k + 1][1]) for k in range(len(cv) - 1))
    if x.denominator > 1:                       # Bezout / modular inverse from the last two convergents
        pn, qn = cv[-1]; pm, qm = cv[-2]
        bad["inv"] += (pn * qm - pm * qn) not in (1, -1)
print("random fractions tested:", N, "| failures by property:", bad)

# inverse of 23 mod 62 and of 93 mod 415 from convergents
def inv_via_cf(a, m):
    """Inverse of a mod m (gcd = 1, a > 1) from the convergents of m/a: p_n q_{n-1} - p_{n-1} q_n = (-1)^(n-1)
    with p_n = m, q_n = a gives a * p_{n-1} = (-1)^n (mod m)."""
    cv = convergents(cf_terms(Fraction(m, a)))
    n = len(cv) - 1
    return ((-1) ** n * cv[-2][0]) % m
print("inverse of 23 mod 62 via convergents:", inv_via_cf(23, 62), "| check pow:", pow(23, -1, 62))
print("inverse of 93 mod 415 via convergents:", inv_via_cf(93, 415), "| check pow:", pow(93, -1, 415))

with capture("recover"):
    eq = pd.read_excel("../../ch01/data/usgs_earthquakes_2025.xlsx", sheet_name="events")
    eq = eq[eq.event_type == "earthquake"].copy()
    eq["region"] = eq.place.fillna("").astype(str).str.split(", ").str[-1].str.strip()
    eq["month"] = pd.to_datetime(eq.time_utc).dt.month
    rates = (eq.groupby(["region", "month"])
               .agg(trials=("depth_km", "size"), successes=("depth_km", lambda d: int((d >= 70).sum())))
               .reset_index())
    rates = rates[(rates.trials >= 5) & (rates.trials <= 60)].reset_index(drop=True)
    rates["reported_rate"] = (rates.successes / rates.trials).round(3)     # what a dashboard would publish
    print(rates.head(3).to_string(index=False))
    EPS = Fraction(5, 10000)

    def recover(r, N):
        """All fractions with denominator <= N within EPS of the reported rate r (found from convergents / best approximation)."""
        r = Fraction(r).limit_denominator(1000)       # exact 3-decimal value
        cands = set()
        for n in range(1, N + 1):
            k = round(r * n)
            if abs(Fraction(k, n) - r) <= EPS: cands.add(Fraction(k, n))
        return sorted(cands)

    def best_by_convergents(r, N):
        """Last convergent of r with denominator <= N (a convergent-based recovery)."""
        cv = convergents(cf_terms(Fraction(r).limit_denominator(1000)))
        ok = [(p, q) for p, q in cv if q <= N]
        return Fraction(*ok[-1])

    rates["true"] = [Fraction(int(k), int(n)) for k, n in zip(rates.successes, rates.trials)]
    rates["n_cands"] = [len(recover(r, 60)) for r in rates.reported_rate]
    rates["cv_ok"] = [best_by_convergents(r, 60) == t for r, t in zip(rates.reported_rate, rates["true"])]
    small = rates.trials <= 31
    print("region-months:", len(rates), "| trials <= 31:", int(small.sum()), "| trials 32..60:", int((~small).sum()))
    print("every true fraction is among the candidates:", all(t in recover(r, 60) for r, t in zip(rates.reported_rate, rates["true"])))
    print("region-months with a unique candidate (N = 60):", int((rates.n_cands == 1).sum()), "| with >= 2 candidates:", int((rates.n_cands >= 2).sum()))
    print("trials <= 31: share with unique candidate (N = 31):", np.mean([len(recover(r, 31)) == 1 for r in rates.reported_rate[small]]))
    uniq31 = [recover(r, 31) for r in rates.reported_rate[small]]
    print("trials <= 31: the unique candidate equals the true fraction for", sum(c == [t] for c, t in zip(uniq31, rates["true"][small])), "of", int(small.sum()), "region-months")
    print("shortcut 'last convergent with q <= N': correct for trials <= 31:", round(float(rates.cv_ok[small].mean()), 3), "| trials 32..60:", round(float(rates.cv_ok[~small].mean()), 3))

    # bound |x - c_k| < 1/(q_k q_{k+1}) on all the reported rates
    pts = []
    for r in rates.reported_rate:
        x = Fraction(r).limit_denominator(1000); cv = convergents(cf_terms(x))
        for k in range(len(cv) - 1):
            pts.append((float(abs(x - Fraction(*cv[k]))), 1 / (cv[k][1] * cv[k + 1][1])))
    pts = np.array([p for p in pts if p[0] > 0])
    print("convergent approximations checked:", len(pts), "| all within the bound:", bool((pts[:, 0] <= pts[:, 1] * (1 + 1e-12)).all()))

fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
bins = [(5, 15), (16, 31), (32, 45), (46, 60)]
share = [rates[(rates.trials >= lo) & (rates.trials <= hi)].cv_ok.mean() for lo, hi in bins]
uniq = [(rates[(rates.trials >= lo) & (rates.trials <= hi)].n_cands == 1).mean() for lo, hi in bins]
xx = np.arange(4)
ax[0].bar(xx - 0.2, share, 0.4, label="last convergent (q <= 60) is correct", color="#4C72B0")
ax[0].bar(xx + 0.2, uniq, 0.4, label="unique candidate (N = 60)", color="#C44E52")
ax[0].set_xticks(xx); ax[0].set_xticklabels([f"{lo}-{hi}" for lo, hi in bins]); ax[0].set_xlabel("number of trials n"); ax[0].set_ylim(0, 1.05); ax[0].legend(fontsize=8)
ax[0].set_title("Recovery gets harder as n grows")
ax[1].loglog(pts[:, 1], pts[:, 0], ".", ms=4, color="#4C72B0")
lim = [pts.min() * 0.8, pts[:, 1].max() * 1.2]
ax[1].loglog(lim, lim, "k--", lw=1, label="error = 1/(q_k q_{k+1})")
ax[1].set_xlabel("1/(q_k q_{k+1})"); ax[1].set_ylabel("|x - p_k/q_k|"); ax[1].legend(); ax[1].set_title("Convergent errors stay below the bound")
plt.tight_layout(); plt.savefig("../figures/fig_6_2_recover.png", dpi=130)
