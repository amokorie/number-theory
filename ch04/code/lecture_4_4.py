"""Lecture 4.4 Euler's theorem: every printed output in the e-text comes from this script.

Run from the code folder:  python lecture_4_4.py
Outputs are written to ../outputs/lecture_4_4/<key>.txt and injected into 04-eulers-theorem.md.
Data: ../data/lcg_parameters_in_use.xlsx (published generator parameters, from Wikipedia; facts, CC BY-SA 4.0 text).
"""
import io, os, contextlib
import math
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "outputs", "lecture_4_4")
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

# ---------- Real data: multipliers of published generators ----------
def factorize(n):
    f, d = {}, 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1; n //= d
        d += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f

def phi_f(n):
    out = 1
    for p, e in factorize(n).items():
        out *= p ** (e - 1) * (p - 1)
    return out

def fast_order(a, m):
    """Order of a mod m: start from phi(m) and remove prime factors while a^(k/q) = 1."""
    k = phi_f(m)
    for q in factorize(k):
        while k % q == 0 and pow(a, k // q, m) == 1:
            k //= q
    return k

gens = pd.read_excel("../data/lcg_parameters_in_use.xlsx", sheet_name="generators", dtype=str)
for col in ["modulus", "multiplier", "increment"]:
    gens[col] = gens[col].apply(int)
gen = gens.drop_duplicates(["modulus", "multiplier"]).copy()
with capture("gen_check"):
    small = [(a_, m_) for m_ in range(2, 200) for a_ in range(1, m_) if math.gcd(a_, m_) == 1]
    print("fast_order equals brute-force order on all", len(small), "pairs with m < 200:",
          all(fast_order(a_, m_) == order(a_, m_) for a_, m_ in small))

with capture("gen_orders"):
    gen["coprime"] = [math.gcd(a_, m_) == 1 for a_, m_ in zip(gen.multiplier, gen.modulus)]
    gen["phi"] = gen.modulus.apply(phi_f)
    gen["order"] = [fast_order(a_, m_) for a_, m_ in zip(gen.multiplier, gen.modulus)]
    gen["order_over_phi"] = gen.order / gen.phi
    print("distinct (modulus, multiplier) settings:", len(gen), "| all coprime:", bool(gen.coprime.all()),
          "| order divides phi in all:", bool((gen.phi % gen.order == 0).all()))
    show = gen[["source", "modulus_formula", "multiplier", "order_over_phi"]].copy()
    show["source"] = show.source.str.slice(0, 32)
    print(show.sort_values("order_over_phi", ascending=False).to_string(index=False))

with capture("pow2_rule"):
    p2 = gen[[m_ & (m_ - 1) == 0 for m_ in gen.modulus]]
    print("power-of-2 moduli:", len(p2), "| largest order/phi among them:", float(p2.order_over_phi.max()))
    for k in range(3, 13):
        m_ = 2 ** k
        print(f"m = 2^{k:<2}: largest order of any odd a = {max(order(a_, m_) for a_ in range(1, m_, 2)):5d} | phi = {m_ // 2}")

with capture("ex19"):
    low = gen.sort_values("order_over_phi").head(5)
    for _, r in low.iterrows():
        print(f"{r.source[:30]:30s} m = {r.modulus_formula:9s} a mod 8 = {r.multiplier % 8} | order/phi = {r.order_over_phi:.4f}")

fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
g2 = gen.sort_values("order_over_phi")
ax[0].barh(g2.source.str.slice(0, 26) + " (" + g2.modulus_formula + ")", g2.order_over_phi, color="#4C72B0")
ax[0].set_xlabel("order of multiplier / phi(modulus)"); ax[0].set_title("Published multipliers"); ax[0].tick_params(axis="y", labelsize=6)
ks = list(range(3, 13))
ax[1].plot(ks, [max(order(a_, 2**k) for a_ in range(1, 2**k, 2)) for k in ks], "o-", label="largest order")
ax[1].plot(ks, [2**(k - 1) for k in ks], "s--", label="phi(2^k)")
ax[1].set_yscale("log", base=2); ax[1].set_xlabel("k (modulus 2^k)"); ax[1].legend(); ax[1].set_title("No element of order phi mod 2^k, k >= 3")
plt.tight_layout(); plt.savefig("../figures/fig_4_4_orders.png", dpi=130)
