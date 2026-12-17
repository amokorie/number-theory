import math, time
import numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

def is_prime(m):
    if m < 2: return False
    if m % 2 == 0: return m == 2
    d = 3
    while d * d <= m:
        if m % d == 0: return False
        d += 2
    return True
def spf(m):
    if m % 2 == 0: return 2
    d = 3
    while d * d <= m:
        if m % d == 0: return d
        d += 2
    return m

# Mersenne numbers M_n = 2^n - 1
print("n, 2^n-1, prime?, smallest factor, for n=2..14:")
for n in range(2, 15):
    M = 2**n - 1
    print(f"  {n:2d} {M:6d} {is_prime(M)!s:5} {spf(M)}")
print("n prime but 2^n-1 composite, n<=40 (first few):", [n for n in range(2, 40) if is_prime(n) and not is_prime(2**n - 1) and n < 20])

# Lucas-Lehmer test (stated, not proved)
def lucas_lehmer(p):
    if p == 2: return True
    M = 2**p - 1; s = 4
    for _ in range(p - 2):
        s = (s * s - 2) % M
    return s == 0
t0 = time.perf_counter()
ps = [p for p in range(2, 1300) if is_prime(p) and lucas_lehmer(p)]
print("Mersenne prime exponents p < 1300 by Lucas-Lehmer:", ps, "| time (s):", round(time.perf_counter() - t0, 2))
print("trial-division check agrees for p<=31:", all(lucas_lehmer(p) == is_prime(2**p - 1) for p in range(2, 32) if is_prime(p)))
print("digits of 2^1279 - 1:", len(str(2**1279 - 1)))
print("perfect number from p=19:", 2**18 * (2**19 - 1))

# Fermat numbers F_k = 2^(2^k)+1
F = [2**(2**k) + 1 for k in range(0, 7)]
print("Fermat numbers F0..F4:", F[:5], "| F5 =", F[5], "= 641 *", F[5] // 641, "| remainder:", F[5] % 641)
print("F0..F4 prime:", [is_prime(x) for x in F[:5]])
print("F6 =", F[6], "has factor 274177:", F[6] % 274177 == 0)
print("pairwise gcd of F0..F6 all 1:", all(math.gcd(F[i], F[j]) == 1 for i in range(7) for j in range(i)))
print("F_k - 2 = F_0*...*F_(k-1) for k=1..6:", all(F[k] - 2 == math.prod(F[:k]) for k in range(1, 7)))
# constructible polygons example: 2^(2^k)+1 prime for k<=4 -> 3,5,17,257,65537
print("last Fermat primes known to us here:", [x for x in F[:5] if is_prime(x)])
# data: random 'token ids' of the form 2^n-1 vs general (bit masks)
masks = [2**n - 1 for n in range(1, 33)]
print("32-bit masks 2^n-1 that are prime:", [n for n in range(1, 33) if is_prime(2**n - 1)])
# digits growth
exps = [2,3,5,7,13,17,19,31,61,89,107,127,521,607,1279]
digs = [len(str(2**p - 1)) for p in exps]
print("digits of the Mersenne primes:", dict(zip(exps, digs)))
fig, ax = plt.subplots(1, 2, figsize=(10, 3.6))
ax[0].plot(range(len(exps)), digs, "o-"); ax[0].set_yscale("log")
ax[0].set(title="Digits of the first 15 Mersenne primes", xlabel="index (0 = 2^2-1)", ylabel="digits (log scale)")
ks = list(range(0, 6)); ax[1].bar([f"F{k}" for k in ks], [len(str(2**(2**k)+1)) for k in ks], color="#F58518")
ax[1].set(title="Digits of Fermat numbers F0..F5", ylabel="digits")
plt.tight_layout(); plt.savefig("../figures/fig_3_4_mersenne_fermat.png", dpi=150)

# ---------- Euler's factor of F5 by congruences ----------
print("641 = 5*2^7+1 =", 5*2**7+1, "= 2^4+5^4 =", 2**4+5**4)
print("pow(2,32,641) =", pow(2, 32, 641), "(= 640 = -1 mod 641)")

# ---------- Mersenne modulus in a random number generator ----------
M31 = 2**31 - 1
print("2^31-1 prime (Lucas-Lehmer):", lucas_lehmer(31))
x = 1; out = []
for i in range(1, 10001):
    x = (16807 * x) % M31
    if i <= 5 or i == 10000: out.append((i, x))
print("Park-Miller (a=16807, m=2^31-1, seed 1):", out)
rng = np.random.default_rng(5)
big = rng.integers(0, 2**62, 100000, dtype=np.int64)
fast = (big & M31) + (big >> 31)
fast = np.where(fast >= M31, fast - M31, fast)
fast = np.where(fast >= M31, fast - M31, fast)
print("shift-and-add reduction equals % (2^31-1) on 100000 random 62-bit numbers:", bool((fast == big % M31).all()))
# ---------- Lucas-Lehmer cost ----------
ps_t = [521, 607, 1279, 2203, 2281]
ts = []
for p in ps_t:
    t0 = time.perf_counter(); r = lucas_lehmer(p); ts.append(time.perf_counter() - t0)
print("Lucas-Lehmer times (s):", dict(zip(ps_t, [round(t, 3) for t in ts])))
slope = np.polyfit(np.log(ps_t), np.log(ts), 1)[0]
print("log-log slope of time against p:", round(float(slope), 2))
