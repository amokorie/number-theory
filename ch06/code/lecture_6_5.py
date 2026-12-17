import matplotlib
matplotlib.use('Agg')
import math
import random
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def is_prime(n):
    return n > 1 and all(n % q for q in range(2, int(n**0.5) + 1))

def phi(n):
    r, m, q = n, n, 2
    while q * q <= m:
        if m % q == 0:
            while m % q == 0: m //= q
            r -= r // q
        q += 1
    if m > 1: r -= r // m
    return r

def mult_order(a, n):
    k, x = 1, a % n
    while x != 1:
        x = x * a % n; k += 1
    return k

def prime_factors(n):
    f, q = [], 2
    while q * q <= n:
        if n % q == 0:
            f.append(q)
            while n % q == 0: n //= q
        q += 1
    if n > 1: f.append(n)
    return f

def is_primitive_root(g, n):
    if math.gcd(g, n) != 1: return False
    N = phi(n)
    return all(pow(g, N // q, n) != 1 for q in prime_factors(N))

# Theorem 6.5.2: for primes p < 500, the number of elements of order d equals phi(d) for every d | p-1
bad = 0; checked = 0
for p in [q for q in range(2, 500) if is_prime(q)]:
    counts = {}
    for a in range(1, p):
        d = mult_order(a, p); counts[d] = counts.get(d, 0) + 1
    for d in [d for d in range(1, p) if (p - 1) % d == 0]:
        checked += 1; bad += counts.get(d, 0) != phi(d)
print("(prime, divisor) pairs checked:", checked, "| mismatches with phi(d):", bad)
print("orders mod 7:", {a: mult_order(a, 7) for a in range(1, 7)}, "| primitive roots mod 13:", [g for g in range(1, 13) if is_primitive_root(g, 13)])
print("primitive roots mod 25 among 1..24:", [g for g in range(1, 25) if is_primitive_root(g, 25)])
print("7 mod 25: 7^4 mod 25 =", pow(7, 4, 25), "| 12 is primitive mod 25:", is_primitive_root(12, 25), "| ord_49(2) =", mult_order(2, 49))

# Number of primitive roots = phi(p-1), and the theorem 6.5.4 (a): g or g+p is a primitive root mod p^2; (b): then mod p^k
ps = [q for q in range(3, 200) if is_prime(q)]
cnt_ok = all(sum(is_primitive_root(g, p) for g in range(1, p)) == phi(p - 1) for p in ps)
lift_a = all(any(is_primitive_root(h, p * p) for h in (g, g + p)) for p in ps for g in range(1, p) if is_primitive_root(g, p))
fail_g = sum(not is_primitive_root(g, p * p) for p in ps for g in range(1, p) if is_primitive_root(g, p))
lift_b = all(is_primitive_root(g, p**k) for p in [3, 5, 7, 11, 13] for g in range(1, p * p) if is_primitive_root(g, p * p) for k in (3, 4))
print("primitive roots mod p counted = phi(p-1) for odd primes < 200:", cnt_ok, "| (a) holds:", lift_a, "| primitive roots mod p that fail mod p^2:", fail_g, "| (b) holds (k=3,4):", lift_b)

# Theorem 6.5.5: brute-force classification for n <= 400
def has_pr(n):
    return n == 1 or any(is_primitive_root(g, n) for g in range(1, n))
def predicted(n):
    if n in (1, 2, 4): return True
    m = n // 2 if n % 2 == 0 and (n // 2) % 2 == 1 else n
    if m % 2 == 0: return False
    ps_ = prime_factors(m)
    return len(ps_) == 1
mismatch = [n for n in range(1, 401) if has_pr(n) != predicted(n)]
print("moduli n <= 400 with a primitive root:", sum(has_pr(n) for n in range(1, 401)), "| mismatches with the classification:", mismatch)
print("n <= 30 with a primitive root:", [n for n in range(1, 31) if has_pr(n)])

# Theorem 6.5.6: number of solutions of x^k = 1 mod p^2 is gcd(k, phi(p^2)); x^(p-1) = 1 mod p^2 has p-1 solutions
bad = 0; tot = 0
for n in [9, 25, 27, 49, 121, 169, 14, 18]:
    for k in range(1, 40):
        sols = sum(pow(x, k, n) == 1 for x in range(n) if math.gcd(x, n) == 1)
        tot += 1; bad += sols != math.gcd(k, phi(n))
print("x^k = 1 counts checked:", tot, "| mismatches with gcd(k, phi(n)):", bad)
print("solutions of x^(p-1) = 1 mod p^2 for p = 3,5,7,11,13:", [sum(pow(x, p - 1, p * p) == 1 for x in range(p * p)) for p in (3, 5, 7, 11, 13)])

def is_prime_mr(n):
    if n < 2: return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % q == 0: return n == q
    d, s = n - 1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):      # deterministic for n < 3.3e24
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True

def safe_prime(bits, rg):
    while True:
        q = rg.getrandbits(bits - 1) | (1 << (bits - 2)) | 1
        if is_prime_mr(q) and is_prime_mr(2 * q + 1): return 2 * q + 1, q

def generator(p, q, rg):                       # safe prime: order test needs only g^2 and g^q
    while True:
        g = rg.randrange(2, p - 1)
        if pow(g, 2, p) != 1 and pow(g, q, p) != 1: return g

# (1) orders modulo the safe prime 1019 (q = 509)
p0, q0 = 1019, 509
print("1019 and 509 prime:", is_prime(1019), is_prime(509))
orders = pd.Series([mult_order(a, p0) for a in range(1, p0)]).value_counts().sort_index()
print("elements of each order mod 1019:", orders.to_dict(), "| phi(d):", {d: phi(d) for d in orders.index})

# (2) key exchange with a primitive root and with a generator of small order
rg = random.Random(6505)
p, q = safe_prime(24, rg)
g = generator(p, q, rg)
a, b = rg.randrange(2, p - 1), rg.randrange(2, p - 1)
A, B = pow(g, a, p), pow(g, b, p)
print("p =", p, "| g =", g, "| shared secrets agree:", pow(B, a, p) == pow(A, b, p))
bad_g = p - 1                                    # order 2
print("public values reachable with a primitive root g:", len({pow(g, x, p) for x in range(1, p)}), "of", p - 1,
      "| with g = p - 1 (order 2):", len({pow(bad_g, x, p) for x in range(1, p)}))

# (3) cost of discrete logs: brute force vs baby-step giant-step on safe primes of b bits
def dlog_brute(g, h, p):
    x, steps = 1, 0
    while x != h:
        x = x * g % p; steps += 1
    return steps, steps
def dlog_bsgs(g, h, p):
    m = math.isqrt(p) + 1
    table = {}; x = 1
    for j in range(m):
        table.setdefault(x, j); x = x * g % p
    factor = pow(g, -m, p); y = h; steps = m
    for i in range(m):
        steps += 1
        if y in table: return i * m + table[y], steps
        y = y * factor % p
    return None, steps

rows = []
for bits in range(12, 41, 4):
    p, q = safe_prime(bits, rg); g = generator(p, q, rg)
    bf = []; bs = []
    for _ in range(5):
        x = rg.randrange(2, p - 1); h = pow(g, x, p)
        xx, s = dlog_bsgs(g, h, p); assert pow(g, xx, p) == h; bs.append(s)
        if bits <= 20: bf.append(dlog_brute(g, h, p)[0])
    rows.append((bits, p, np.mean(bf) if bf else np.nan, np.mean(bs)))
cost = pd.DataFrame(rows, columns=["bits", "p", "brute_steps", "bsgs_steps"])
print(cost.to_string(index=False, float_format=lambda v: f"{v:,.0f}"))

# share of primitive roots equals phi(p-1)/(p-1)
pp = [q for q in range(3, 2000) if is_prime(q)]
share = [sum(is_primitive_root(g, p) for g in range(1, p)) / (p - 1) for p in pp]
theory = [phi(p - 1) / (p - 1) for p in pp]
print("share of primitive roots equals phi(p-1)/(p-1) for all", len(pp), "primes < 2000:", np.allclose(share, theory))

fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
ax[0].plot(pp, share, ".", ms=4, color="#4C72B0", label="measured share of primitive roots")
ax[0].plot(pp, theory, "x", ms=3, color="#C44E52", label="phi(p-1)/(p-1)")
ax[0].set_xlabel("prime p"); ax[0].set_ylabel("share of residues that are primitive roots"); ax[0].legend(fontsize=8)
ax[0].set_title("Exactly phi(p-1) primitive roots")
ax[1].loglog(cost.bits, cost.bsgs_steps, "o-", color="#4C72B0", label="baby-step giant-step (about sqrt p)")
okb = cost.brute_steps.notna()
ax[1].loglog(cost.bits[okb], cost.brute_steps[okb], "s-", color="#C44E52", label="brute force (about p/2)")
ax[1].set_xlabel("bits of the safe prime"); ax[1].set_ylabel("steps to find the discrete log (mean of 5)"); ax[1].legend(fontsize=8)
ax[1].set_title("Cost of the discrete logarithm")
plt.tight_layout(); plt.savefig("../figures/fig_6_5_dh.png", dpi=130)
