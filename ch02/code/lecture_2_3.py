import math
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def sieve(N):
    """Boolean array is_prime[0..N] by the Sieve of Eratosthenes."""
    is_p = np.ones(N + 1, dtype=bool); is_p[:2] = False
    for p in range(2, int(N ** 0.5) + 1):
        if is_p[p]:
            is_p[p * p::p] = False
    return is_p

def spf_trial(n):
    d = 2
    while d * d <= n:
        if n % d == 0: return d
        d += 1
    return n

# ---------- A. Euclid's construction ----------
primes_so_far = [2]
for k in range(1, 8):
    N = math.prod(primes_so_far) + 1
    p = spf_trial(N)
    print(f"{' * '.join(map(str, primes_so_far))} + 1 = {N:<8} smallest prime factor: {p:<6} prime itself: {p == N}")
    if p not in primes_so_far: primes_so_far.append(p)
    primes_so_far = sorted(primes_so_far)
# the 'new primes' are not in the list built so far:
chain = [2]
while len(chain) < 8:
    chain.append(spf_trial(math.prod(chain) + 1))
print("Euclid-Mullin sequence start:", chain)

# ---------- B. Primes of the form 4k + 3 ----------
is_p = sieve(1_000_000)
primes = np.flatnonzero(is_p)
print("primes up to 10^6 with remainder 1 and 3 mod 4:",
      int((primes % 4 == 1).sum()), int((primes % 4 == 3).sum()))

# ---------- C. Prime gaps can be arbitrarily large ----------
n = 10
run = list(range(math.factorial(n) + 2, math.factorial(n) + n + 1))
print(f"{n}!+2 .. {n}!+{n}: {len(run)} consecutive integers, all composite:",
      all(spf_trial(v) < v for v in run[:3]), "(checked first 3; each k divides n!+k)")
gaps = np.diff(primes)
print("largest gap between primes below 10^6:", int(gaps.max()), "after the prime", int(primes[gaps.argmax()]))
print("twin prime pairs below 10^6:", int((gaps == 2).sum()))

# ---------- D. Counting primes: pi(x) versus x / ln x ----------
rows = []
cum = np.cumsum(is_p)
big = sieve(10_000_000); cumb = np.cumsum(big)
for k in range(2, 8):
    x = 10 ** k
    pi = int(cumb[x])
    rows.append((x, pi, x / math.log(x), pi / (x / math.log(x))))
pi_df = pd.DataFrame(rows, columns=["x", "pi(x)", "x/ln x", "ratio"])
print(pi_df.round(3).to_string(index=False))

# ---------- E. Goldbach: evidence, not proof ----------
ev = np.arange(4, 100001, 2)
def has_goldbach(n):
    ps = np.flatnonzero(is_p[:n // 2 + 1])
    return bool(is_p[n - ps].any())
print("every even number 4..100000 is a sum of two primes:", all(has_goldbach(int(n)) for n in ev))

# ---------- F. Data: how likely is a random 9-digit id to be prime? ----------
rng = np.random.default_rng(23)
sample = rng.integers(10 ** 8, 10 ** 9, 20000)
small_primes = np.flatnonzero(sieve(31623))
composite = np.zeros(len(sample), dtype=bool)
for p in small_primes:
    composite |= (sample % p == 0) & (sample != p)
print("share of random 9-digit numbers that are prime:", round(float((~composite).mean()), 4),
      "| prediction 1/ln(5.5e8):", round(1 / math.log(5.5e8), 4))

def next_prime(n):
    while True:
        if spf_trial(n) == n: return n
        n += 1
print("hash-table sizes: next prime at or above 1000, 5000, 100000:",
      [next_prime(v) for v in (1000, 5000, 100000)])

# ---------- G. Figure ----------
fig, ax = plt.subplots(1, 2, figsize=(10, 3.6))
xs = np.arange(2, 200001)
ax[0].plot(xs / 1000, cum[2:200001], label="π(x)")
ax[0].plot(xs / 1000, xs / np.log(xs), "--", label="x / ln x")
ax[0].set(title="Counting primes", xlabel="x (thousands)", ylabel="count"); ax[0].legend()
cnt = np.bincount(gaps)[:61]
ax[1].bar(np.arange(len(cnt)), cnt, color="#4C78A8")
ax[1].set(title="Gaps between consecutive primes below 10^6", xlabel="gap size", ylabel="number of gaps")
plt.tight_layout(); plt.savefig("../figures/fig_2_3_primes.png", dpi=150)
