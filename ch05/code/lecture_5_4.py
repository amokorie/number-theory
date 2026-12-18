"""Lecture 5.4 Quadratic reciprocity: every printed output in the e-text comes from this script.

Run from the code folder:  python lecture_5_4.py
Outputs are written to ../outputs/lecture_5_4/<key>.txt and injected into 04-quadratic-reciprocity.md.
Data: ../../ch01/data/usgs_earthquakes_2025.xlsx (USGS, public domain) and ../../ch04/data/oeis_A001567_pseudoprimes_base2.xlsx (OEIS A001567, CC BY-SA 4.0).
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
OUT = os.path.join(HERE, "..", "outputs", "lecture_5_4")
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

def is_prime(n):
    return n > 1 and all(n % q for q in range(2, int(n**0.5) + 1))

def legendre(a, p):
    a %= p
    if a == 0: return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1

def jacobi(a, n):
    """Jacobi symbol (a/n) for odd n > 0, by reduce / remove 2s / flip."""
    assert n > 0 and n % 2 == 1
    a %= n; result = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5): result = -result
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3: result = -result
        a %= n
    return result if n == 1 else 0

print("(7/19) =", jacobi(7, 19), "| (219/383) =", jacobi(219, 383), "| (105/317) =", jacobi(105, 317), "| (5/21) =", jacobi(5, 21), "| (2/15) =", jacobi(2, 15))
print("squares mod 15:", sorted({x * x % 15 for x in range(15)}), "| squares mod 21:", sorted({x * x % 21 for x in range(21)}))

# reciprocity for all pairs of odd primes below 200
ps = [p for p in range(3, 200) if is_prime(p)]
viol = sum(legendre(p, q) * legendre(q, p) != (-1) ** (((p - 1) // 2) * ((q - 1) // 2)) for p in ps for q in ps if p != q)
print("odd prime pairs checked:", len(ps) * (len(ps) - 1), "| violations of reciprocity:", viol)
print("2 is a residue iff p = +-1 mod 8 (primes < 2000):", all((legendre(2, p) == 1) == (p % 8 in (1, 7)) for p in range(3, 2000) if is_prime(p)))
print("3 is a residue iff p = +-1 mod 12 (primes 5..2000):", all((legendre(3, p) == 1) == (p % 12 in (1, 11)) for p in range(5, 2000) if is_prime(p)))
print("Jacobi = Legendre for prime n:", all(jacobi(a, p) == legendre(a, p) for p in ps for a in range(0, 3 * p)))
print("Jacobi multiplicative in a and in n (random tests):",
      all(jacobi(a * b, n) == jacobi(a, n) * jacobi(b, n) for n in range(1, 400, 2) for a in range(1, 30) for b in range(1, 30))
      and all(jacobi(a, m * n) == jacobi(a, m) * jacobi(a, n) for m in range(1, 40, 2) for n in range(1, 40, 2) for a in range(1, 40)))
rr = [(m, n) for m in range(1, 200, 2) for n in range(1, 200, 2) if math.gcd(m, n) == 1 and m > 1 and n > 1]
print("Jacobi reciprocity holds for", len(rr), "coprime odd pairs:", all(jacobi(m, n) * jacobi(n, m) == (-1) ** (((m - 1) // 2) * ((n - 1) // 2)) for m, n in rr))

def fermat_ok(n, a): return pow(a, n - 1, n) == 1
def euler_ok(n, a):
    j = jacobi(a, n)
    return j != 0 and pow(a, (n - 1) // 2, n) == j % n
def strong_ok(n, a):
    d, s = n - 1, 0
    while d % 2 == 0: d //= 2; s += 1
    x = pow(a, d, n)
    if x in (1, n - 1): return True
    for _ in range(s - 1):
        x = x * x % n
        if x == n - 1: return True
    return False

with capture("euler"):
    rows = []
    nested = True
    for N in [10**3, 10**4, 10**5]:
        comp = [n for n in range(3, N, 2) if not is_prime(n)]
        F = {n for n in comp if fermat_ok(n, 2)}
        E = {n for n in comp if euler_ok(n, 2)}
        S = {n for n in comp if strong_ok(n, 2)}
        nested &= (S <= E <= F)
        rows += [(N, "Fermat", len(F)), (N, "Euler", len(E)), (N, "strong (Miller-Rabin)", len(S))]
    cnt = pd.DataFrame(rows, columns=["bound", "test", "composites_passing_base_2"])
    print(cnt.pivot(index="bound", columns="test", values="composites_passing_base_2"))
    print("strong pseudoprimes subset of Euler pseudoprimes subset of Fermat pseudoprimes (n < 10^5, base 2):", nested)

    # share of Euler liars among a = 1..n-1 for every odd composite n < 3000
    liar_share = []
    for n in range(9, 3000, 2):
        if is_prime(n): continue
        liars = sum(euler_ok(n, a) for a in range(1, n))
        liar_share.append((n, liars / (n - 1)))
    ls = pd.DataFrame(liar_share, columns=["n", "share"])
    print("odd composites n < 3000:", len(ls), "| maximum share of Euler liars:", round(float(ls.share.max()), 3), "| at n =", int(ls.n[ls.share.idxmax()]), "| never above 1/2:", bool((ls.share <= 0.5).all()))

    eq = pd.read_excel("../../ch01/data/usgs_earthquakes_2025.xlsx", sheet_name="events")
    primes_c = [n for n in sorted(set(int(t) for t in eq.unix_seconds if t % 2 == 1)) if is_prime(n)]
    psp = pd.read_excel("../../ch04/data/oeis_A001567_pseudoprimes_base2.xlsx", sheet_name="pseudoprimes")
    comp_c = [int(n) for n in psp.n]
    print("prime timestamps:", len(primes_c), "| OEIS base-2 pseudoprimes:", len(comp_c), "| any of them prime?", any(is_prime(n) for n in comp_c))
    print("pseudoprimes passing Fermat base 2:", sum(fermat_ok(n, 2) for n in comp_c),
          "| Euler base 2:", sum(euler_ok(n, 2) for n in comp_c),
          "| strong base 2:", sum(strong_ok(n, 2) for n in comp_c))
    print("prime timestamps failing Euler base 2 (should be 0):", sum(not euler_ok(n, 2) for n in primes_c))
    rg = random.Random(5404)
    fooled = sum(all(euler_ok(n, rg.randrange(2, n - 1)) for _ in range(10)) for n in comp_c)
    print("pseudoprimes accepted by 10 random Euler bases:", fooled)

fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
x = np.arange(3); w = 0.26
for i, (t, c) in enumerate([("Fermat", "#999999"), ("Euler", "#4C72B0"), ("strong (Miller-Rabin)", "#C44E52")]):
    ax[0].bar(x + (i - 1) * w, cnt[cnt.test == t].composites_passing_base_2.values, w, label=t, color=c)
ax[0].set_xticks(x); ax[0].set_xticklabels(["< 10^3", "< 10^4", "< 10^5"])
ax[0].set_ylabel("composites passing the base 2 test"); ax[0].legend(); ax[0].set_title("Strong < Euler < Fermat")
ax[1].scatter(ls.n, ls.share, s=5, color="#4C72B0")
ax[1].axhline(0.5, color="k", ls="--", lw=1, label="theorem: at most 1/2")
ax[1].set_xlabel("odd composite n"); ax[1].set_ylabel("share of bases that are Euler liars"); ax[1].legend()
ax[1].set_title("Euler liars never exceed half")
plt.tight_layout(); plt.savefig("../figures/fig_5_4_euler.png", dpi=130)
