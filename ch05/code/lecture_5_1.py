"""Lecture 5.1 Polynomial congruences: every printed output in the e-text comes from this script.

Run from the code folder:  python lecture_5_1.py
Outputs are written to ../outputs/lecture_5_1/<key>.txt and injected into 01-polynomial-congruences.md.
Data: ../data/wikipedia_misspellings_equal_length.xlsx (Wikipedia, CC BY-SA 4.0). Random polynomials use fixed seeds.
"""
import io, os, contextlib
import math
import random
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "outputs", "lecture_5_1")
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

def roots_mod(coeffs, m):
    """Roots in 0..m-1 of c0 + c1 x + c2 x^2 + ... modulo m."""
    return [r for r in range(m)
            if sum(c * pow(r, i, m) for i, c in enumerate(coeffs)) % m == 0]

print("x^2+1 mod 5:", roots_mod([1, 0, 1], 5), "| mod 7:", roots_mod([1, 0, 1], 7), "| mod 65:", roots_mod([1, 0, 1], 65))
print("x^3+x+1 mod 5:", roots_mod([1, 1, 0, 1], 5), "| x^3-x mod 7:", roots_mod([0, -1, 0, 1], 7))
print("x^2+x+2 mod 15:", roots_mod([2, 1, 1], 15), "| x^2-1 mod 8:", roots_mod([-1, 0, 1], 8), "| x^2-1 mod 21:", roots_mod([-1, 0, 1], 21))
print("x^2+1 mod 1009:", roots_mod([1, 0, 1], 1009))

# Lagrange's theorem on 20,000 random polynomials with p not dividing the leading coefficient
rng = random.Random(5101)
viol = 0; tested = 0; maxratio = 0
for _ in range(20000):
    p = rng.choice([5, 7, 11, 13, 101])
    n = rng.randint(1, 6)
    coeffs = [rng.randrange(p) for _ in range(n)] + [rng.randrange(1, p)]
    r = len(roots_mod(coeffs, p))
    tested += 1; viol += r > n
print("random polynomials tested:", tested, "| with more roots than degree:", viol)

# Composite moduli: the number of roots of a random polynomial can exceed the degree
over = 0
for _ in range(2000):
    m = rng.choice([8, 15, 21, 35, 60, 105])
    n = rng.randint(1, 3)
    coeffs = [rng.randrange(m) for _ in range(n)] + [1]
    over += len(roots_mod(coeffs, m)) > n
print("monic random polynomials mod composite m with more roots than degree (2000 tried):", over)

# Wilson's theorem from x^(p-1) - 1 = prod (x - a): compare coefficients mod p for p = 7, 11
def poly_mul(a, b, p):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] = (out[i + j] + x * y) % p
    return out
for p in [7, 11]:
    prod = [1]
    for a in range(1, p):
        prod = poly_mul(prod, [-a % p, 1], p)
    print(f"p={p}: prod (x-a) coefficients mod p:", prod, "| equals x^(p-1) - 1:", prod == [p - 1] + [0] * (p - 2) + [1])

pairs = pd.read_excel("../data/wikipedia_misspellings_equal_length.xlsx", sheet_name="pairs")
P = 1009
bases = np.arange(P)

def poly_hash(s, b, p=P):
    return sum((ord(c) - 96) * pow(b, i, p) for i, c in enumerate(s)) % p

def colliding_bases(s, t, p=P):
    """All bases b in 0..p-1 with H_b(s) = H_b(t), found as the roots of D(x) = sum (s_i - t_i) x^i mod p."""
    d = [ord(x) - ord(y) for x, y in zip(s, t)]
    v = np.zeros(p, dtype=np.int64)
    for c in reversed(d):
        v = (v * bases + c) % p
    return np.flatnonzero(v == 0), max(i for i, c in enumerate(d) if c != 0)

with capture("hash"):
    records = []
    for r in pairs.itertuples():
        bad, deg = colliding_bases(r.misspelling, r.correct)
        records.append((r.misspelling, r.correct, len(r.correct), deg, len(bad), 0 in bad, 1 in bad,
                        sorted(r.misspelling) == sorted(r.correct)))
    res = pd.DataFrame(records, columns=["misspelling", "correct", "length", "degree", "colliding_bases",
                                         "b0_bad", "b1_bad", "same_letters"])
    res["share"] = res.colliding_bases / P
    res["bound"] = res.degree / P
    print("pairs:", len(res), "| every pair has colliding bases <= degree of D:", bool((res.colliding_bases <= res.degree).all()))
    print("'teh' vs 'the': degree", res.degree[res.misspelling == "teh"].item(), "| colliding bases",
          [b for b in range(P) if poly_hash("teh", b) == poly_hash("the", b)])
    print("mean colliding bases:", round(float(res.colliding_bases.mean()), 3), "| max:", int(res.colliding_bases.max()),
          "| pairs with no colliding base:", int((res.colliding_bases == 0).sum()))
    print("mean collision share:", round(100 * float(res.share.mean()), 3), "% | mean Lagrange bound:", round(100 * float(res.bound.mean()), 3), "%")
    print("pairs where the bound is attained:", int((res.colliding_bases == res.degree).sum()))
    print("base 0 collides:", int(res.b0_bad.sum()), "pairs | base 1 collides:", int(res.b1_bad.sum()),
          "pairs | pairs using the same letters (swaps):", int(res.same_letters.sum()))
    print("worst pairs:")
    print(res.sort_values("colliding_bases", ascending=False).head(3)[["misspelling", "correct", "degree", "colliding_bases"]].to_string(index=False))


fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
jit = np.random.default_rng(0).uniform(-0.15, 0.15, len(res))
ax[0].scatter(res.degree + jit, res.colliding_bases + jit[::-1], s=8, alpha=0.4, color="#4C72B0")
ax[0].plot([0, res.degree.max()], [0, res.degree.max()], "k--", lw=1, label="Lagrange bound")
ax[0].set_xlabel("degree of the difference polynomial D"); ax[0].set_ylabel("bases b with a collision (out of 1009)")
ax[0].set_title("No pair exceeds the bound"); ax[0].legend()
ax[1].bar(*np.unique(res.colliding_bases, return_counts=True), color="#C44E52")
ax[1].set_xlabel("number of colliding bases"); ax[1].set_ylabel("number of word pairs"); ax[1].set_title("Most pairs collide for one or two bases")
plt.tight_layout(); plt.savefig("../figures/fig_5_1_hash.png", dpi=130)
