import matplotlib
matplotlib.use('Agg')
import math
import random
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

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

pairs = pd.read_csv("../data/string_pairs.csv")
P = 1009
def poly_hash(s, b, p=P):
    return sum((ord(c) - 96) * pow(b, i, p) for i, c in enumerate(s)) % p

records = []
for r in pairs.itertuples():
    diff = [ord(x) - ord(y) for x, y in zip(r.text_a, r.text_b)]
    deg = max(i for i, c in enumerate(diff) if c != 0)
    bad = [b for b in range(P) if poly_hash(r.text_a, b) == poly_hash(r.text_b, b)]
    records.append((len(r.text_a), deg, len(bad)))
res = pd.DataFrame(records, columns=["length", "degree", "colliding_bases"])
res["share"] = res.colliding_bases / P
res["bound"] = res.degree / P
print("pairs:", len(res), "| every pair has colliding bases <= degree of D:", bool((res.colliding_bases <= res.degree).all()))
print("first pair ('bab', 'aaa'): degree", res.degree[0], "colliding bases", res.colliding_bases[0], "->",
      [b for b in range(P) if poly_hash('bab', b) == poly_hash('aaa', b)])
print("mean colliding bases:", round(float(res.colliding_bases.mean()), 3), "| max:", int(res.colliding_bases.max()),
      "| pairs with no colliding base:", int((res.colliding_bases == 0).sum()))
print("mean collision share:", round(100 * float(res.share.mean()), 3), "% | mean Lagrange bound:", round(100 * float(res.bound.mean()), 3), "%")
print("pairs where the bound is attained:", int((res.colliding_bases == res.degree).sum()))

fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
jit = np.random.default_rng(0).uniform(-0.15, 0.15, len(res))
ax[0].scatter(res.degree + jit, res.colliding_bases, s=12, color="#4C72B0")
ax[0].plot([0, res.degree.max()], [0, res.degree.max()], "k--", lw=1, label="Lagrange bound")
ax[0].set_xlabel("degree of the difference polynomial D"); ax[0].set_ylabel("bases b with a collision (out of 1009)")
ax[0].set_title("No pair exceeds the bound"); ax[0].legend()
ax[1].bar(*np.unique(res.colliding_bases, return_counts=True), color="#C44E52")
ax[1].set_xlabel("number of colliding bases"); ax[1].set_ylabel("number of string pairs"); ax[1].set_title("Most pairs collide for very few bases")
plt.tight_layout(); plt.savefig("../figures/fig_5_1_hash.png", dpi=130)
