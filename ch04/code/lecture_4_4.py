import matplotlib
matplotlib.use('Agg')
import math
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def phi(n):
    return sum(1 for k in range(1, n + 1) if math.gcd(k, n) == 1)

def order(a, n):
    """Smallest k >= 1 with a^k = 1 (mod n); requires gcd(a, n) = 1."""
    k, x = 1, a % n
    while x != 1 % n:
        x = x * a % n
        k += 1
    return k

print("7^2026 mod 100 =", pow(7, 2026, 100), "| 3^1000 mod 1000 =", pow(3, 1000, 1000), "| 7^-1 mod 30 =", pow(7, -1, 30))
print("2^4 mod 8 =", pow(2, 4, 8), "(Euler fails when gcd > 1) | 2^100 mod 12 =", pow(2, 100, 12))
print("ord_13(2) =", order(2, 13), "| ord_13(3) =", order(3, 13), "| ord_15(2) =", order(2, 15), "| phi(15) =", phi(15))

# Euler's theorem for all n <= 300 and all a coprime to n; and ord | phi
ok_euler = ok_div = total = 0
for n in range(2, 301):
    f = phi(n)
    for a in range(1, n):
        if math.gcd(a, n) == 1:
            total += 1
            ok_euler += pow(a, f, n) == 1
            ok_div += f % order(a, n) == 0
print("pairs (a, n), n <= 300, a coprime to n:", total, "| Euler holds:", ok_euler, "| ord divides phi:", ok_div)

m, a = 2**31 - 1, 16807
factors = [2, 3, 7, 11, 31, 151, 331]                       # distinct primes of m - 1
print("m - 1 = 2 * 3^2 * 7 * 11 * 31 * 151 * 331:", m - 1 == 2 * 3**2 * 7 * 11 * 31 * 151 * 331)
print("m is prime:", all(m % q for q in range(2, int(m**0.5) + 1) if q == 2 or q % 2))
print("a^((m-1)/q) != 1 for every q:", [pow(a, (m - 1) // q, m) != 1 for q in factors])
print("so ord_m(a) = m - 1 =", m - 1)

gen = pd.read_csv("../data/mult_generators.csv")
gen["order"] = [order(a, m) for m, a in zip(gen.modulus, gen.multiplier)]
gen["phi"] = gen.modulus.apply(phi)
gen["prime_mod"] = gen.modulus.apply(lambda m: all(m % d for d in range(2, int(m**0.5) + 1)))
gen["maximal"] = gen.order == gen.phi
gen["ratio"] = gen.order / gen.phi

print("settings:", len(gen), "| order divides phi in all:", bool((gen.phi % gen.order == 0).all()))
print("first three (modulus, multiplier, order, phi):", gen.head(3)[["modulus", "multiplier", "order", "phi"]].values.tolist())
print("maximal-period settings (order = phi):", int(gen.maximal.sum()), "=", round(100 * gen.maximal.mean(), 1), "%")
print("  prime moduli:", int(gen.prime_mod.sum()), "settings,", int(gen[gen.prime_mod].maximal.sum()), "maximal =",
      round(100 * gen[gen.prime_mod].maximal.mean(), 1), "%")
print("  composite moduli:", int((~gen.prime_mod).sum()), "settings,", int(gen[~gen.prime_mod].maximal.sum()), "maximal =",
      round(100 * gen[~gen.prime_mod].maximal.mean(), 1), "%")
print("moduli (composite) with a maximal setting:", sorted(set(gen[~gen.prime_mod & gen.maximal].modulus)))
print("median order/phi:", float(gen.ratio.median()), "| smallest:", round(float(gen.ratio.min()), 4))

fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
ax[0].hist(gen.ratio, bins=np.linspace(0, 1, 21), color="#4C72B0", edgecolor="white")
ax[0].set_xlabel("order of multiplier / phi(modulus)"); ax[0].set_ylabel("number of settings"); ax[0].set_title("How much of the maximum period is used?")
share = [gen[gen.prime_mod].maximal.mean(), gen[~gen.prime_mod].maximal.mean()]
ax[1].bar(["prime modulus", "composite modulus"], share, color=["#55A868", "#C44E52"])
ax[1].set_ylabel("share with order = phi"); ax[1].set_title("Maximal-period settings")
plt.tight_layout(); plt.savefig("../figures/fig_4_4_orders.png", dpi=130)
