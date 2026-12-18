"""Lecture 4.5 Primality testing: every printed output in the e-text comes from this script.

Run from the code folder:  python lecture_4_5.py
Outputs are written to ../outputs/lecture_4_5/<key>.txt and injected into 05-primality.md.
Data: ../../ch01/data/usgs_earthquakes_2025.xlsx (USGS, public domain) and ../data/oeis_A001567_pseudoprimes_base2.xlsx (OEIS A001567, CC BY-SA 4.0).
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
OUT = os.path.join(HERE, "..", "outputs", "lecture_4_5")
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

def is_prime_trial(n):
    if n < 2: return False
    i = 2
    while i * i <= n:
        if n % i == 0: return False
        i += 1
    return True

def strong_probable_prime(n, a):
    """True if odd n passes the strong test to base a (1 < a < n - 1)."""
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2; s += 1
    x = pow(a, d, n)
    if x in (1, n - 1):
        return True
    for _ in range(s - 1):
        x = x * x % n
        if x == n - 1:
            return True
    return False

def chain(n, a):
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2; s += 1
    return [pow(a, d * 2**r, n) for r in range(s + 1)]

print("561, base 2: chain a^d, ..., a^(n-1):", chain(561, 2), "-> strong test passes:", strong_probable_prime(561, 2))
print("2047: base 2 passes:", strong_probable_prime(2047, 2), "| base 3 passes:", strong_probable_prime(2047, 3))
print("13, base 2 chain:", chain(13, 2))

# Primes always pass (Theorem 4.5.3): every odd prime below 3000 and every base 2 <= a <= p - 2
ok = all(strong_probable_prime(p, a) for p in range(5, 3000, 2) if is_prime_trial(p) for a in range(2, p - 1))
print("all odd primes 5 <= p < 3000 pass for every base:", ok)

# Strong pseudoprimes to base 2 versus Fermat pseudoprimes to base 2
for N in [10**3, 10**4, 10**5]:
    comp = [n for n in range(3, N, 2) if not is_prime_trial(n)]
    fermat = [n for n in comp if pow(2, n - 1, n) == 1]
    strong = [n for n in comp if strong_probable_prime(n, 2)]
    print(f"below {N}: Fermat pseudoprimes base 2 = {len(fermat)}, strong pseudoprimes base 2 = {len(strong)}")
print("strong pseudoprimes to base 2 below 10^4:", [n for n in range(3, 10**4, 2) if not is_prime_trial(n) and strong_probable_prime(n, 2)])
print("bases (1 <= a <= 560) for which 561 passes the strong test:", sum(strong_probable_prime(561, a) for a in range(2, 560)) + 2,
      "of 560 (the quarter bound allows up to", 560 // 4, ")")

both = [n for n in range(3, 2_000_000, 2)
        if strong_probable_prime(n, 2) and strong_probable_prime(n, 3) and not is_prime_trial(n)]
print("composites below 2,000,000 passing both base 2 and base 3:", both)

# ---------- Real data: the timestamps and the OEIS pseudoprimes of Lecture 4.3 ----------
eq = pd.read_excel("../../ch01/data/usgs_earthquakes_2025.xlsx", sheet_name="events")
ts = pd.DataFrame({"n": sorted(set(int(t) for t in eq.unix_seconds if t % 2 == 1))})
psp = pd.read_excel("../data/oeis_A001567_pseudoprimes_base2.xlsx", sheet_name="pseudoprimes")
def screen(df):
    df = df.copy()
    df["prime"] = df.n.apply(is_prime_trial)
    df["fermat2"] = [pow(2, n - 1, n) == 1 for n in df.n]
    df["strong2"] = [strong_probable_prime(n, 2) for n in df.n]
    df["strong3"] = [strong_probable_prime(n, 3) for n in df.n]
    return df
with capture("screen"):
    for name, df in [("odd 2025 timestamps", ts), ("OEIS base-2 pseudoprimes < 10^7", psp)]:
        d = screen(df); comp = d[~d.prime]
        print(f"{name}: {len(d)} numbers, {len(comp)} composite")
        print("   composites passing  Fermat base 2:", int(comp.fermat2.sum()), "| strong base 2:", int(comp.strong2.sum()),
              "| strong base 3:", int(comp.strong3.sum()), "| strong 2 and 3:", int((comp.strong2 & comp.strong3).sum()))
        print("   primes rejected by the strong test (base 2):", int((d.prime & ~d.strong2).sum()))
    d = screen(psp)
    print("pass strong bases 2 and 3:", d[d.strong2 & d.strong3].n.tolist())

def probably_prime(n, k=20, rng=random):
    if n < 4: return n in (2, 3)
    if n % 2 == 0: return False
    return all(strong_probable_prime(n, rng.randrange(2, n - 1)) for _ in range(k))

def random_prime(bits, rng):
    tries = 0
    while True:
        tries += 1
        n = rng.getrandbits(bits) | (1 << (bits - 1)) | 1       # top bit set, odd
        if probably_prime(n, 20, rng):
            return n, tries

rng = random.Random(4501)
rows = []
for bits in [16, 32, 64, 128, 256, 512]:
    tries = [random_prime(bits, rng)[1] for _ in range(100)]
    rows.append((bits, float(np.mean(tries)), 0.5 * bits * math.log(2)))
tab = pd.DataFrame(rows, columns=["bits", "mean_tries", "heuristic"])
print(tab.round(1).to_string(index=False))
p512, t512 = random_prime(512, rng)
print("a 512-bit probable prime has", len(str(p512)), "decimal digits; found after", t512, "candidates")
print("check against 100 more bases:", all(strong_probable_prime(p512, rng.randrange(2, p512 - 1)) for _ in range(100)))

fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
Ns = [10**3, 10**4, 10**5]
fer = [sum(1 for n in range(3, N, 2) if not is_prime_trial(n) and pow(2, n - 1, n) == 1) for N in Ns]
stg = [sum(1 for n in range(3, N, 2) if not is_prime_trial(n) and strong_probable_prime(n, 2)) for N in Ns]
w = 0.35; xs = np.arange(len(Ns))
ax[0].bar(xs - w / 2, fer, w, label="Fermat pseudoprimes (base 2)", color="#C44E52")
ax[0].bar(xs + w / 2, stg, w, label="strong pseudoprimes (base 2)", color="#4C72B0")
ax[0].set_xticks(xs); ax[0].set_xticklabels([f"< {N:,}" for N in Ns]); ax[0].set_ylabel("odd composites that pass"); ax[0].legend()
ax[0].set_title("The strong test lets fewer composites through")
ax[1].plot(tab.bits, tab.mean_tries, "o-", color="#4C72B0", label="simulation (mean of 100)")
ax[1].plot(tab.bits, tab.heuristic, "--", color="gray", label=r"heuristic $\frac{1}{2}\, b \ln 2$")
ax[1].set_xlabel("bit length b"); ax[1].set_ylabel("candidates tested per prime"); ax[1].legend(); ax[1].set_title("Cost of finding a random prime")
plt.tight_layout(); plt.savefig("../figures/fig_4_5_primality.png", dpi=130)
