"""Lecture 4.6 Public-key cryptosystems: every printed output in the e-text comes from this script.

Run from the code folder:  python lecture_4_6.py
Outputs are written to ../outputs/lecture_4_6/<key>.txt and injected into 06-public-key-cryptosystems.md.
Data: ../../ch01/data/aic_artwork_images.xlsx (Art Institute of Chicago, CC0).
"""
import io, os, contextlib
import math
import random
import hashlib
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "outputs", "lecture_4_6")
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

def strong_probable_prime(n, a):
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

def probably_prime(n, k, rng):
    if n < 4: return n in (2, 3)
    if n % 2 == 0: return False
    return all(strong_probable_prime(n, rng.randrange(2, n - 1)) for _ in range(k))

def random_prime(bits, rng):
    while True:
        n = rng.getrandbits(bits) | (1 << (bits - 1)) | 1
        if probably_prime(n, 20, rng):
            return n

def make_key(bits, rng, e=65537):
    while True:
        p, q = random_prime(bits, rng), random_prime(bits, rng)
        phi = (p - 1) * (q - 1)
        if p != q and math.gcd(e, phi) == 1:
            return {"n": p * q, "e": e, "d": pow(e, -1, phi), "p": p, "q": q, "phi": phi}

# By hand (Example 4.6.1): p = 5, q = 11, e = 3
n, e, d = 55, 3, 27
print("hand key: 3*27 mod 40 =", 3 * 27 % 40, "| encrypt 8:", pow(8, e, n), "| decrypt 17:", pow(17, d, n))
print("m = 11 (not coprime to n): c =", pow(11, e, n), "-> back to", pow(pow(11, e, n), d, n))
print("signature of 9:", pow(9, d, n), "| verify:", pow(pow(9, d, n), e, n))

# Theorem 4.6.1 for every message and several small keys
good = total = 0
for p, q in [(5, 11), (11, 13), (7, 11), (17, 19), (23, 29)]:
    n, phi = p * q, (p - 1) * (q - 1)
    e = next(x for x in range(3, phi) if math.gcd(x, phi) == 1)
    d = pow(e, -1, phi)
    for m in range(n):
        total += 1; good += pow(pow(m, e, n), d, n) == m
print("RSA round trip holds for", good, "of", total, "messages (all m with 0 <= m < n, five keys)")

# Theorem 4.6.2: recover p and q from n and phi(n)
n, phi = 143, 120
s = n - phi + 1; disc = s * s - 4 * n; r = math.isqrt(disc)
print("recovered factors of 143:", (s - r) // 2, (s + r) // 2)

rng = random.Random(4601)
key = make_key(32, rng)
n, e, d = key["n"], key["e"], key["d"]
print("modulus bits:", n.bit_length(), "| e =", e, "| d has", d.bit_length(), "bits")

def to_blocks(text, size=7):
    b = text.encode()
    return [int.from_bytes(b[i:i + size], "big") for i in range(0, len(b), size)]
def from_blocks(blocks, size=7):
    return b"".join(x.to_bytes(size, "big") for x in blocks).rstrip(b"\x00").decode()

msg = "Number theory!"
blocks = to_blocks(msg)
cipher = [pow(m, e, n) for m in blocks]
plain = [pow(c, d, n) for c in cipher]
print("blocks < n:", all(m < n for m in blocks), "| decrypted:", repr(from_blocks(plain)))

# Signature of a hash (toy: SHA-256 reduced mod n)
digest = int.from_bytes(hashlib.sha256(msg.encode()).digest(), "big") % n
sig = pow(digest, d, n)
print("signature verifies:", pow(sig, e, n) == digest,
      "| verifies after changing the message:",
      pow(sig, e, n) == int.from_bytes(hashlib.sha256((msg + '.').encode()).digest(), "big") % n)

art = pd.read_excel("../../ch01/data/aic_artwork_images.xlsx", sheet_name="images")
ids = art[["artwork_id"]].rename(columns={"artwork_id": "record_id"})
with capture("tokens"):
    ids["token"] = pd.Series([pow(int(x), e, n) for x in ids.record_id], dtype=object)   # tokens exceed 2^63
    print("first rows (id, token):", list(zip(ids.record_id[:2], ids.token[:2])))
    print("same ID gives same token:", pow(int(ids.record_id[0]), e, n) == ids.token[0],
          "| distinct tokens:", ids.token.nunique(), "of", len(ids))

with capture("attack"):
    lookup = {pow(x, e, n): x for x in range(1, 250001)}          # attacker's table, public key only
    recovered = ids.token.map(lookup)
    print("IDs recovered by the dictionary attack:", int((recovered == ids.record_id).sum()), "of", len(ids))
    print("size of the attacker's table:", len(lookup), "entries")

def icbrt(x):
    lo, hi = 0, 1 << ((x.bit_length() + 2) // 3 + 1)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if mid**3 <= x: lo = mid
        else: hi = mid - 1
    return lo

key3 = make_key(64, random.Random(3), e=3)                  # a 128-bit modulus with public exponent 3
m_small = int.from_bytes(b"YES", "big")
c3 = pow(m_small, 3, key3["n"])
print("modulus bits:", key3["n"].bit_length(), "| m^3 < n:", m_small**3 < key3["n"],
      "| recovered by an integer cube root:", icbrt(c3).to_bytes(3, "big"))

rng2 = random.Random(46)
rows = []
for bits in range(8, 27, 2):
    counts = []
    for _ in range(20):
        p, q = sorted([random_prime(bits, rng2), random_prime(bits, rng2)])
        N, trials, f = p * q, 0, 3
        while N % f:
            f += 2; trials += 1
        counts.append(trials)
    rows.append((bits, float(np.median(counts))))
fac = pd.DataFrame(rows, columns=["bits_per_prime", "median_trial_divisions"])
print(fac.to_string(index=False))

fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
ax[0].semilogy(fac.bits_per_prime, fac.median_trial_divisions, "o-", color="#C44E52", label="median trial divisions")
ax[0].semilogy(fac.bits_per_prime, 2.0**(fac.bits_per_prime - 2), "--", color="gray", label=r"$2^{b-2}$")
ax[0].set_xlabel("bits per prime"); ax[0].set_ylabel("trial divisions to factor n = pq"); ax[0].legend()
ax[0].set_title("Trial division: work doubles per bit")
ax[1].bar(["IDs recovered", "IDs not recovered"], [int((recovered == ids.record_id).sum()), int((recovered != ids.record_id).sum())],
          color=["#C44E52", "#55A868"])
ax[1].set_ylabel("number of artwork IDs"); ax[1].set_title("Dictionary attack on deterministic tokens")
plt.tight_layout(); plt.savefig("../figures/fig_4_6_rsa.png", dpi=130)
