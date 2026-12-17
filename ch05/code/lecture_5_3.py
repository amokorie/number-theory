import matplotlib
matplotlib.use('Agg')
import math
import random
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def is_prime(n):
    return n > 1 and all(n % q for q in range(2, int(n**0.5) + 1))

def legendre(a, p):
    a %= p
    if a == 0: return 0
    t = pow(a, (p - 1) // 2, p)
    return 1 if t == 1 else -1

print("residues mod 11:", sorted({x * x % 11 for x in range(1, 11)}), "| mod 13:", sorted({x * x % 13 for x in range(1, 13)}))
print("(5/29) =", legendre(5, 29), "| sqrt of 2 mod 23:", pow(2, 6, 23), "| roots of x^2+3x+1 mod 11:", [x for x in range(11) if (x * x + 3 * x + 1) % 11 == 0])

# Euler's criterion against brute force for all odd primes < 300
bad = 0; checked = 0
for p in [q for q in range(3, 300) if is_prime(q)]:
    squares = {x * x % p for x in range(1, p)}
    for a in range(1, p):
        checked += 1
        bad += (legendre(a, p) == 1) != (a in squares)
    assert len(squares) == (p - 1) // 2
print("Euler's criterion checked on", checked, "pairs (a, p) | disagreements with brute force:", bad)

# multiplicativity, and the -1 criterion
mult_bad = sum(legendre(a * b, p) != legendre(a, p) * legendre(b, p)
               for p in [11, 13, 101, 1009] for a in range(1, 60) for b in range(1, 60))
print("multiplicativity violations:", mult_bad)
primes = [q for q in range(3, 400) if is_prime(q)]
print("-1 is a residue exactly when p = 1 mod 4 (primes < 400):", all((legendre(-1, p) == 1) == (p % 4 == 1) for p in primes))

# square roots for p = 3 mod 4
rt_ok = 0; rt_n = 0
for p in [q for q in primes if q % 4 == 3]:
    for a in range(1, p):
        if legendre(a, p) == 1:
            rt_n += 1; rt_ok += pow(pow(a, (p + 1) // 4, p), 2, p) == a
print("square-root formula a^((p+1)/4) correct for", rt_ok, "of", rt_n, "residues")

# number of roots of a x^2 + b x + c equals 1 + (D/p)
mism = 0; tot = 0
rng = random.Random(5303)
for _ in range(3000):
    p = rng.choice([5, 7, 11, 13, 101, 103])
    a, b, c = rng.randrange(1, p), rng.randrange(p), rng.randrange(p)
    roots = sum((a * x * x + b * x + c) % p == 0 for x in range(p))
    D = (b * b - 4 * a * c) % p
    tot += 1; mism += roots != 1 + legendre(D, p)
print("quadratics tested:", tot, "| root count differs from 1 + (D/p):", mism)

def distinct_offsets(m):
    return len({i * i % m for i in range(m)})

for m in [1009, 1013, 1021, 1000, 1001, 1024]:
    d = distinct_offsets(m)
    print(f"m={m:5d} prime={is_prime(m)!s:5} distinct offsets: {d:4d}  -> blocking set fills {d/m:.3f} of the table")

def simulate(m, load, trials, seed):
    rg = np.random.default_rng(seed)
    n = int(round(load * m))
    sq = (np.arange(m, dtype=np.int64) ** 2) % m
    failed_tables = 0; failed_keys = 0; probes = 0; placed = 0
    for _ in range(trials):
        table = np.zeros(m, dtype=bool); f = 0
        for h in rg.integers(0, m, n):
            idx = (h + sq) % m
            free = np.flatnonzero(~table[idx])
            if free.size:
                table[idx[free[0]]] = True; probes += free[0] + 1; placed += 1
            else:
                f += 1
        failed_tables += f > 0; failed_keys += f
    return failed_tables / trials, failed_keys / (trials * n), probes / placed

loads = [0.5, 0.7, 0.9, 0.95, 0.98, 1.0]
rows = []
for m in [1009, 1024]:
    for a in loads:
        ft, fk, mp = simulate(m, a, 100, seed=m + int(100 * a))
        rows.append((m, a, ft, fk, mp))
res = pd.DataFrame(rows, columns=["m", "load", "tables_with_failure", "keys_failed", "mean_probes"])
print(res.pivot(index="load", columns="m", values="tables_with_failure").round(2))
print(res.pivot(index="load", columns="m", values="mean_probes").round(2))

fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
ms = np.arange(3, 400)
d = np.array([distinct_offsets(int(m)) / m for m in ms])
pr = np.array([is_prime(int(m)) for m in ms])
ax[0].scatter(ms[~pr], d[~pr], s=7, color="#999999", label="composite m")
ax[0].scatter(ms[pr], d[pr], s=9, color="#C44E52", label="prime m: (m+1)/(2m)")
ax[0].set_xlabel("table size m"); ax[0].set_ylabel("share of slots reachable by i^2 mod m"); ax[0].legend(fontsize=8)
ax[0].set_title("Squares reach about half the slots at best")
for m, c in [(1009, "#C44E52"), (1024, "#4C72B0")]:
    sub = res[res.m == m]
    ax[1].plot(sub.load, sub.tables_with_failure, "o-", color=c, label=f"m = {m}")
ax[1].set_xlabel("load factor"); ax[1].set_ylabel("share of random tables with a failed insertion"); ax[1].legend()
ax[1].set_title("Random fill: failures only near a full table")
plt.tight_layout(); plt.savefig("../figures/fig_5_3_probing.png", dpi=130)
