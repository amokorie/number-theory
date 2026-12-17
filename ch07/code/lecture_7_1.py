import matplotlib
matplotlib.use('Agg')
import math
import random
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def primitive_triples(N):
    """All primitive triples with hypotenuse <= N, as (a, b, c, m, n) with a < b."""
    out = []
    m = 2
    while m * m + 1 <= N:
        for n in range(1, m):
            if (m - n) % 2 == 1 and math.gcd(m, n) == 1:
                c = m * m + n * n
                if c <= N:
                    a, b = m * m - n * n, 2 * m * n
                    out.append((min(a, b), max(a, b), c, m, n))
        m += 1
    return out

def brute_primitive(N):
    return sorted((a, b, math.isqrt(a * a + b * b))
                  for a in range(1, N) for b in range(a + 1, N)
                  if math.gcd(a, b) == 1 and math.isqrt(a * a + b * b) ** 2 == a * a + b * b
                  and math.isqrt(a * a + b * b) <= N)

# Theorem 7.1.4: compare with brute force for hypotenuse <= 300
formula = sorted((a, b, c) for a, b, c, m, n in primitive_triples(300))
brute = brute_primitive(300)
print("primitive triples with c <= 300:", len(formula), "| formula == brute force:", formula == brute)
print("distinct (m, n) -> distinct triples:", len({(m, n) for *_, m, n in primitive_triples(300)}) == len(formula))
print("first ten:", formula[:10])

# Example 7.1.3: all triples (not necessarily primitive) with a leg equal to 12
legs12 = sorted({(min(12, b), max(12, b), math.isqrt(144 + b * b)) for b in range(1, 2000)
                 if math.isqrt(144 + b * b) ** 2 == 144 + b * b})
print("triples with a leg equal to 12:", legs12)

# Is it true? 60 | abc for every triple with c <= 1000 (all triples = multiples of primitive ones)
bad = [(a, b, c) for a, b, c, *_ in primitive_triples(1000)
       for k in range(1, 1000 // c + 1) if (k**3 * a * b * c) % 60]
print("triples with c <= 1000 where 60 does not divide abc:", len(bad))
print("parity facts: hypotenuse always odd:", all(c % 2 == 1 for a, b, c, *_ in primitive_triples(2000)),
      "| even leg multiple of 4:", all(max(a, b) % 4 == 0 or min(a, b) % 4 == 0 for a, b, *_ in primitive_triples(2000)))

# Theorem 7.1.5: no x^4 + y^4 = z^2 for 1 <= x <= y <= 3000 (a search supports it up to that bound; the theorem proves all sizes)
xs = np.arange(1, 3001, dtype=np.int64)
found = 0
for x in range(1, 3001):
    s = x**4 + xs[x - 1:]**4
    r = np.rint(np.sqrt(s.astype(np.float64))).astype(np.int64)
    found += int(np.sum(r * r == s))
print("solutions of x^4 + y^4 = z^2 with x <= y <= 3000:", found)

rg = np.random.default_rng(7101)
pts = rg.integers(-1000, 1001, size=(5000, 2))
rows = []
for (a, b, c) in [(3, 4, 5), (5, 12, 13), (8, 15, 17), (20, 21, 29), (119, 120, 169), (4059, 4060, 5741)]:
    assert a * a + b * b == c * c
    th = math.atan2(b, a)
    R = np.array([[math.cos(th), -math.sin(th)], [math.sin(th), math.cos(th)]])
    fwd = pts @ R.T
    back = fwd @ R                                              # rotate by -theta
    float_exact_return = float(np.mean(np.all(back == pts, axis=1)))
    max_err = float(np.max(np.abs(back - pts)))
    M = np.array([[a, -b], [b, a]], dtype=np.int64)
    scaled = pts @ M.T                                          # c times the rotated point
    exact_back = scaled @ M                                     # c^2 times the original point
    ok_exact = bool(np.all(exact_back == c * c * pts))
    on_lattice = float(np.mean(np.all(scaled % c == 0, axis=1)))
    rows.append((c, float_exact_return, max_err, ok_exact, on_lattice, 1 / c))
rot = pd.DataFrame(rows, columns=["c", "float_return_exact", "float_max_error", "int_exact", "share_on_lattice", "1/c"])
print(rot.to_string(index=False, float_format=lambda v: f"{v:.3g}"))

# repeated rotation: exact integer power of (3 + 4i) against a float complex product
ks = [10, 100, 1000, 10_000, 100_000, 1_000_000]
w = complex(0.6, 0.8)
z = complex(1.0, 0.0)
float_norm_err = {}
step = 0
for k in range(1, ks[-1] + 1):
    z *= w
    if k in ks: float_norm_err[k] = abs(abs(z) - 1.0)
exact = {}
for k in [10, 100, 1000]:
    re, im = 1, 0
    for _ in range(k):
        re, im = 3 * re - 4 * im, 4 * re + 3 * im
    exact[k] = re * re + im * im == 25 ** k                     # |(3+4i)^k|^2 = 5^(2k), exactly
print("float |z_k| - 1 after k rotations:", {k: f"{v:.2e}" for k, v in float_norm_err.items()})
print("exact integer check |(3+4i)^k|^2 == 25^k:", exact)

# how many rational angles are available? primitive triples with hypotenuse <= N against N / (2 pi)
Ns = [10**2, 10**3, 10**4, 10**5, 10**6]
cnt = [len(primitive_triples(N)) for N in Ns]
print({N: (c_, round(c_ / (N / (2 * math.pi)), 3)) for N, c_ in zip(Ns, cnt)})

fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
kk = sorted(float_norm_err)
ax[0].loglog(kk, [max(float_norm_err[k], 1e-17) for k in kk], "o-", color="#C44E52", label="float rotation by (0.6 + 0.8i)")
ax[0].axhline(1e-17, color="#4C72B0", ls="--", label="exact integer rotation: error 0 (drawn at 1e-17)")
ax[0].set_xlabel("number of repeated rotations k"); ax[0].set_ylabel("| |z_k| - 1 |"); ax[0].legend(fontsize=8)
ax[0].set_title("Float drift versus exact rotation")
ax[1].semilogx(Ns, [c_ / (N / (2 * math.pi)) for c_, N in zip(cnt, Ns)], "o-", color="#4C72B0")
ax[1].axhline(1, color="gray", ls=":")
ax[1].set_xlabel("N (largest hypotenuse)"); ax[1].set_ylabel("primitive triples / (N / 2 pi)")
ax[1].set_title("How many exact rotation angles are there?")
plt.tight_layout(); plt.savefig("../figures/fig_7_1_rotation.png", dpi=130)
