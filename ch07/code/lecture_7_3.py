"""Lecture 7.3 Sums of four squares: every printed output in the e-text comes from this script.

Run from the code folder:  python lecture_7_3.py
Outputs are written to ../outputs/lecture_7_3/<key>.txt and injected into 03-sums-of-four-squares.md.
Data: ../data/aic_bedroom_grayscale_256.xlsx (Art Institute of Chicago, CC0).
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
OUT = os.path.join(HERE, "..", "outputs", "lecture_7_3")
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

def euler_product(q1, q2):
    """Lemma 7.3.1 with (x, y, z, w) = q2: returns (A, B, C, D)."""
    a, b, c, d = q1; x, y, z, w = q2
    return (a*x - b*y - c*z - d*w, a*y + b*x + c*w - d*z, a*z - b*w + c*x + d*y, a*w + b*z + d*x - c*y)

random.seed(7301)
ok = True
for _ in range(2000):
    q1 = [random.randint(-10**6, 10**6) for _ in range(4)]
    q2 = [random.randint(-10**6, 10**6) for _ in range(4)]
    ok &= sum(t * t for t in euler_product(q1, q2)) == sum(t * t for t in q1) * sum(t * t for t in q2)
print("Euler's identity holds on 2000 random integer 8-tuples:", ok)

def lemma_start(p):
    """Lemma 7.3.2: x, y in [0, (p-1)/2] with x^2 + y^2 + 1 = 0 (mod p)."""
    h = (p - 1) // 2
    seen = {}
    for x in range(h + 1): seen.setdefault(x * x % p, x)
    for y in range(h + 1):
        if (-1 - y * y) % p in seen: return seen[(-1 - y * y) % p], y

def four_squares_prime(p, trace=False):
    """The proof of Lagrange's theorem as an algorithm (Lemmas 7.3.2 and 7.3.3)."""
    if p == 2: return ((1, 1, 0, 0), [(1, (1, 1, 0, 0))]) if trace else (1, 1, 0, 0)
    x, y = lemma_start(p)
    q = [x, y, 1, 0]
    m = sum(t * t for t in q) // p
    steps = [(m, tuple(q))]
    while m > 1:
        if m % 2 == 0:                                   # even case: halve
            odd = [t for t in q if t % 2]; even = [t for t in q if t % 2 == 0]
            a, b, c, d = odd + even
            q = [(a + b) // 2, (a - b) // 2, (c + d) // 2, (c - d) // 2]; m //= 2
        else:                                            # odd case: absolutely least residues, then Euler
            h = (m - 1) // 2
            red = lambda t: ((t + h) % m) - h
            a, b, c, d = q
            r = [red(a), red(-b), red(-c), red(-d)]
            k = sum(t * t for t in r) // m
            q = [t // m for t in euler_product(q, r)]; m = k
        assert sum(t * t for t in q) == m * p
        steps.append((m, tuple(q)))
    return (tuple(q), steps) if trace else tuple(q)

def is_prime(n):
    return n > 1 and all(n % q for q in range(2, math.isqrt(n) + 1))

primes = [p for p in range(2, 10_000) if is_prime(p)]
bad = [p for p in primes if sum(t * t for t in four_squares_prime(p)) != p]
print("primes below 10^4:", len(primes), "| failures of the descent algorithm:", len(bad))
print("trace for p = 23:", four_squares_prime(23, trace=True)[1])
print("trace for p = 79:", four_squares_prime(79, trace=True)[1])
longest = max(len(four_squares_prime(p, trace=True)[1]) for p in primes)
print("most descent steps (including the start) needed for a prime below 10^4:", longest)

# Lagrange's theorem and Legendre's theorem by direct search, n <= 10^5
N = 100_000
def two_square_values(N):
    f = np.zeros(N + 1, dtype=bool)
    for x in range(math.isqrt(N) + 1):
        ys = np.arange(0, math.isqrt(N - x * x) + 1); f[x * x + ys * ys] = True
    return f
f2 = two_square_values(N)
S = np.flatnonzero(f2)
has3 = np.zeros(N + 1, dtype=bool)
for z in range(math.isqrt(N) + 1):
    has3[z * z + S[S <= N - z * z]] = True
has4 = np.zeros(N + 1, dtype=bool)
for s in S:
    has4[s + S[S <= N - s]] = True
exceptions = [n for n in range(1, N + 1) if not has3[n]]
def legendre_form(n):
    while n % 4 == 0: n //= 4
    return n % 8 == 7
print("n <= 10^5: every n is a sum of four squares:", bool(has4[1:].all()),
      "| numbers that are not sums of three squares:", len(exceptions),
      "| they are exactly 4^a(8b+7):", exceptions == [n for n in range(1, N + 1) if legendre_form(n)])
print("first exceptions:", exceptions[:12])

# Jacobi's formula r4(n) = 8 * sum of divisors d of n with 4 not dividing d, checked by direct count, n <= 1000
R = 40
rng = np.arange(-R, R + 1)
sq = rng ** 2
s2 = (sq[:, None] + sq[None, :]).ravel()
cnt2 = np.bincount(s2, minlength=2 * R * R + 1)
M = 1000
r4_direct = np.array([int(np.sum(cnt2[:n + 1] * cnt2[n::-1])) for n in range(M + 1)])
r4_formula = np.array([0] + [8 * sum(d for d in range(1, n + 1) if n % d == 0 and d % 4 != 0) for n in range(1, M + 1)])
print("Jacobi's formula matches the count for 1 <= n <= 1000:", bool(np.all(r4_direct[1:] == r4_formula[1:])),
      "| r4(7), r4(8), r4(28) =", [int(r4_direct[n]) for n in (7, 8, 28)])

def occupancy(dim, half):
    r = np.arange(-half, half + 1)
    n = np.zeros([1] * dim, dtype=np.int64)
    for axis in range(dim):
        shape = [1] * dim; shape[axis] = -1
        n = n + (r ** 2).reshape(shape)
    cnt = np.bincount(n.ravel(), minlength=half * half + 1)[:half * half + 1]
    return cnt[1:]                                         # bins 1..half^2 (complete)

with capture("bins"):
    occ = {d: occupancy(d, h) for d, h in [(1, 127), (2, 127), (3, 63), (4, 15)]}
    for d, c in occ.items():
        print(f"dimension {d}: bins 1..{len(c)}, empty bins: {int((c == 0).sum())}, share empty: {(c == 0).mean():.4f}")
    leg3 = np.array([legendre_form(n) for n in range(1, len(occ[3]) + 1)])
    print("3-D empty bins are exactly the integers 4^a(8b+7):", bool(np.all((occ[3] == 0) == leg3)))
    print("expected share of 4^a(8b+7) among integers (1/8 + 1/32 + ...): ", round(1 / 6, 4))

    # radially averaged power spectrum of a real image: exact bins versus floor(r) bins
    pix = pd.read_excel("../data/aic_bedroom_grayscale_256.xlsx", sheet_name="pixels").to_numpy(dtype=float)
    size = pix.shape[0]                                   # 256 x 256 grayscale crop of Van Gogh's The Bedroom (AIC, CC0)
    img = pix - pix.mean()
    P = np.abs(np.fft.fftshift(np.fft.fft2(img))) ** 2
    cx = np.arange(size) - size // 2
    X, Y = np.meshgrid(cx, cx)
    n2 = (X ** 2 + Y ** 2).ravel()
    inside = n2 <= 127 ** 2
    sums = np.bincount(n2[inside], weights=P.ravel()[inside], minlength=127 ** 2 + 1)
    cnts = np.bincount(n2[inside], minlength=127 ** 2 + 1)
    exact_n = np.flatnonzero(cnts > 0)
    exact_mean = sums[exact_n] / cnts[exact_n]
    rr = np.floor(np.sqrt(n2[inside])).astype(int)
    flo_mean = np.bincount(rr, weights=P.ravel()[inside]) / np.bincount(rr)
    print("exact squared-radius bins 1..16129 that are empty:", int((cnts[1:] == 0).sum()), "of", 127 ** 2,
          "| floor(r) bins empty:", int((np.bincount(rr)[1:] == 0).sum()), "of", 127)

fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
ax[0].bar([f"{d}-D" for d in occ], [(c == 0).mean() for c in occ.values()], color=["#8c8c8c", "#C44E52", "#DD8452", "#4C72B0"])
ax[0].axhline(1 / 6, color="gray", ls=":"); ax[0].set_ylabel("share of empty integer-radius bins")
ax[0].set_title("Empty bins by dimension (dotted: 1/6)")
sel = exact_n[exact_n <= 300]
ax[1].loglog(np.sqrt(sel), exact_mean[:len(sel)], ".", ms=5, color="#C44E52", label="exact bins n = x^2 + y^2 (gaps)")
ax[1].loglog(np.arange(1, 18) + 0.5, flo_mean[1:18], "-", color="#4C72B0", label="bins floor(r) (no gaps)")
ax[1].set_xlabel("radius r"); ax[1].set_ylabel("mean power"); ax[1].legend(fontsize=8); ax[1].set_title("Radial power spectrum of a painting")
plt.tight_layout(); plt.savefig("../figures/fig_7_3_bins.png", dpi=130)
