import matplotlib
matplotlib.use('Agg')
import math
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def is_prime(n):
    if n < 2: return False
    i = 2
    while i * i <= n:
        if n % i == 0: return False
        i += 1
    return True

print("3^200 mod 7 =", pow(3, 200, 7), "| 5^-1 mod 13 =", pow(5, 11, 13), "| last digit of 7^2026 =", pow(7, 2026, 10))
print("2^70 + 3^70 mod 13 =", (pow(2, 70, 13) + pow(3, 70, 13)) % 13)

# Fermat's Little Theorem for all primes p < 200 and all a coprime to p
ok = all(pow(a, p - 1, p) == 1 for p in range(2, 200) if is_prime(p) for a in range(1, p))
print("a^(p-1) = 1 (mod p) for all primes p < 200 and 1 <= a < p:", ok)

# The converse fails: base-2 pseudoprimes and Carmichael numbers below 10000
pseudo = [n for n in range(3, 10000, 2) if not is_prime(n) and pow(2, n - 1, n) == 1]
carm = [n for n in range(3, 10000, 2)
        if not is_prime(n) and all(pow(a, n - 1, n) == 1 for a in range(2, n) if math.gcd(a, n) == 1)]
print("odd composites below 10000 passing the base-2 test:", len(pseudo), "| first ten:", pseudo[:10])
print("Carmichael numbers below 10000:", carm)
print("3^340 mod 341 =", pow(3, 340, 341), "| 341 =", 11, "*", 31)

# Wilson's theorem for n < 200
wilson = [n for n in range(2, 200) if math.factorial(n - 1) % n == n - 1]
print("n < 200 with (n-1)! = -1 (mod n) are exactly the primes:", wilson == [n for n in range(2, 200) if is_prime(n)])

def factor(n):
    f, d = [], 2
    while d * d <= n:
        while n % d == 0:
            f.append(d); n //= d
        d += 1
    if n > 1: f.append(n)
    return f

for p in [11, 23, 29, 37]:
    fs = factor(2**p - 1)
    print(f"2^{p} - 1 = {' * '.join(map(str, fs))};  q mod 2p:", [q % (2 * p) for q in fs])
for k in [2, 3, 4]:
    print(f"F_{k} =", 2**(2**k) + 1, "prime:", is_prime(2**(2**k) + 1))
f5 = [641, 6700417]
print("F_5 =", 2**32 + 1, "| 641 * 6700417 =", 641 * 6700417, "| factors mod 64:", [q % 64 for q in f5], "| mod 128:", [q % 128 for q in f5])

def modpow_count(a, e, n):
    """Square-and-multiply. Returns (a^e mod n, number of modular multiplications)."""
    result, base, mults = 1, a % n, 0
    while e:
        if e & 1:
            result = result * base % n; mults += 1
        base = base * base % n; mults += 1
        e >>= 1
    return result, mults

n = 1_000_003
tests = [(2, 10), (3, 1000), (5, 10**6), (7, 10**9), (11, 10**12)]
for a, e in tests:
    r, m = modpow_count(a, e, n)
    print(f"a={a}, e={e}: result {r}, matches pow: {r == pow(a, e, n)}, multiplications {m} (naive: {e - 1})")

cand = pd.read_csv("../data/candidates.csv")
cand["prime"] = cand.n.apply(is_prime)
cand["pass2"] = [pow(2, n - 1, n) == 1 for n in cand.n]
cand["pass_both"] = [pow(2, n - 1, n) == 1 and pow(3, n - 1, n) == 1 for n in cand.n]
print("candidates:", len(cand), "| primes:", int(cand.prime.sum()), "| composites:", int((~cand.prime).sum()))
print("first five candidates (n, prime?, passes base 2):", cand.head(5)[["n", "prime", "pass2"]].values.tolist())
print("primes failing the test:", int((cand.prime & ~cand.pass2).sum()))
print("composites passing base 2:", int((~cand.prime & cand.pass2).sum()), "->", sorted(set(cand[~cand.prime & cand.pass2].n)))
print("composites passing bases 2 and 3:", int((~cand.prime & cand.pass_both).sum()))
print("composites passing every base 2..59 coprime to n:",
      int(sum(1 for n in cand[~cand.prime].n if all(pow(a, n - 1, n) == 1 for a in range(2, 60) if math.gcd(a, n) == 1))))

fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
cats = ["primes pass", "composites fail", "composites pass"]
vals = [int((cand.prime & cand.pass2).sum()), int((~cand.prime & ~cand.pass2).sum()), int((~cand.prime & cand.pass2).sum())]
ax[0].bar(cats, vals, color=["#4C72B0", "#55A868", "#C44E52"])
ax[0].set_ylabel("number of candidates"); ax[0].set_title("Fermat test, base 2")
es = np.array([10**k for k in range(1, 19)], dtype=object)
mults = [modpow_count(3, int(e), n)[1] for e in es]
ax[1].loglog([int(e) for e in es], [int(e) - 1 for e in es], "--", color="gray", label="naive: e - 1")
ax[1].loglog([int(e) for e in es], mults, "o-", color="#4C72B0", label="square-and-multiply")
ax[1].set_xlabel("exponent e"); ax[1].set_ylabel("multiplications"); ax[1].legend(); ax[1].set_title("Cost of computing $3^e$ mod $n$")
plt.tight_layout(); plt.savefig("../figures/fig_4_3_fermat.png", dpi=130)
