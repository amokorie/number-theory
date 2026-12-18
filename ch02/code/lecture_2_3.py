"""Lecture 2.3 The infinitude of primes: every printed output in the e-text comes from this script.

Run from the code folder:  python lecture_2_3.py
Outputs are written to ../outputs/lecture_2_3/<key>.txt and injected into 03-infinitude-of-primes.md.
Data: ../../ch01/data/usgs_earthquakes_2025.xlsx (USGS, public domain; the Module 1 data folder).
"""
import io, os, contextlib
import math
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "outputs", "lecture_2_3")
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
eq = pd.read_excel("../../ch01/data/usgs_earthquakes_2025.xlsx", sheet_name="events")
ts = eq["unix_seconds"].to_numpy()
with capture("ts_primes"):
    small_primes = np.flatnonzero(sieve(int(ts.max() ** 0.5) + 1))
    composite = np.zeros(len(ts), dtype=bool)
    for p in small_primes:
        composite |= (ts % p == 0) & (ts != p)
    print(len(ts), "timestamps from", ts.min(), "to", ts.max())
    print("share that are prime:", round(float((~composite).mean()), 4),
          "| prime count:", int((~composite).sum()))
    print("prediction 1/ln(x) averaged over the timestamps:", round(float(np.mean(1 / np.log(ts))), 4))
    print("first three prime timestamps:")
    print(eq.loc[~composite, ["time_utc", "unix_seconds"]].head(3).to_string(index=False))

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
