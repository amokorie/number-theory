import math
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# ---------- A. Congruence from the definition ----------
def congruent(a, b, n):
    """a ≡ b (mod n) means n divides a - b."""
    return (a - b) % n == 0

print("17 ≡ 5 (mod 6):", congruent(17, 5, 6), "| -3 ≡ 11 (mod 7):", congruent(-3, 11, 7),
      "| 20 ≡ 7 (mod 6):", congruent(20, 7, 6))

# Theorem: a ≡ b (mod n)  <=>  a and b leave the same remainder when divided by n
assert all(congruent(a, b, n) == (a % n == b % n)
           for n in range(1, 15) for a in range(-40, 41) for b in range(-40, 41))
print("same-remainder criterion verified on", 14 * 81 * 81, "cases")

# ---------- B. Arithmetic with congruences ----------
n = 9
ok_add = all(congruent(a + b, (a % n) + (b % n), n) for a in range(-30, 31) for b in range(-30, 31))
ok_mul = all(congruent(a * b, (a % n) * (b % n), n) for a in range(-30, 31) for b in range(-30, 31))
print("sums and products respect mod 9:", ok_add, ok_mul)
print("7^100 mod 13 =", pow(7, 100, 13), "| last digit of 3^2025 =", pow(3, 2025, 10))

# cancellation fails
print("6*2 ≡ 6*5 (mod 18):", congruent(6*2, 6*5, 18), "| but 2 ≡ 5 (mod 18):", congruent(2, 5, 18))
bad = [(a, b, c, 12) for a in range(12) for b in range(12) for c in range(1, 12)
       if congruent(a*c, b*c, 12) and not congruent(a, b, 12)]
print("cancellation failures mod 12, e.g.:", bad[:3])
ok_cancel = all(congruent(a, b, 12) for a in range(12) for b in range(12) for c in range(1, 12)
                if math.gcd(c, 12) == 1 and congruent(a*c, b*c, 12))
print("cancellation always works when gcd(c, 12) = 1:", ok_cancel)

# ---------- C. Inverses and linear congruences ----------
def ext_gcd(a, b):
    x0, y0, x1, y1 = 1, 0, 0, 1
    while b != 0:
        q, r = divmod(a, b)
        a, b = b, r
        x0, x1 = x1, x0 - q * x1
        y0, y1 = y1, y0 - q * y1
    return a, x0, y0

def inverse_mod(a, n):
    g, x, _ = ext_gcd(a % n, n)
    return None if g != 1 else x % n

print("inverse of 7 mod 26:", inverse_mod(7, 26), "| built-in:", pow(7, -1, 26))
print("inverse of 4 mod 10:", inverse_mod(4, 10))
print("residues mod 12 with an inverse:", [a for a in range(12) if inverse_mod(a, 12) is not None])

def solve_linear_congruence(a, b, n):
    """All x in 0..n-1 with a*x ≡ b (mod n)."""
    return [x for x in range(n) if (a * x - b) % n == 0]

print("6x ≡ 4 (mod 10):", solve_linear_congruence(6, 4, 10), "| 6x ≡ 3 (mod 10):",
      solve_linear_congruence(6, 3, 10))

# ---------- D. Data: check digits in product codes ----------
codes = pd.read_csv("../data/product_codes.csv", dtype=str)

def is_valid(code):
    s = sum(int(d) * (1 if i % 2 == 0 else 3) for i, d in enumerate(code))
    return s % 10 == 0          # sum of weighted digits ≡ 0 (mod 10)

for col in ["code", "code_one_digit_error", "code_swap_error"]:
    valid = codes[col].apply(is_valid)
    print(f"{col:22s} passes the check: {int(valid.sum()):4d} of {len(codes)}")

undetected = codes[codes["code_swap_error"].apply(is_valid)]
def swapped_pair_diff(row):
    a, b = row["code"], row["code_swap_error"]
    i = next(k for k in range(13) if a[k] != b[k])
    return abs(int(a[i]) - int(a[i + 1]))
print("digit differences for undetected swaps:",
      sorted(set(undetected.apply(swapped_pair_diff, axis=1))))
# exact theory: among ordered pairs of different digits, a fraction 10/90 differ by 5
print("theoretical undetected fraction:", round(10 / 90, 3),
      "| observed:", round(len(undetected) / len(codes), 3))

# ---------- E. Data: hashing with multipliers ----------
log = pd.read_csv("../data/server_log.csv")
ids = log["user_id"].unique()
for a, m in [(3, 10), (4, 10), (7, 12), (8, 12)]:
    buckets = (a * ids) % m
    counts = np.bincount(buckets, minlength=m)
    print(f"h(k) = {a}k mod {m}: gcd = {math.gcd(a, m)}, buckets used = {(counts > 0).sum()} of {m}, max load = {counts.max()}")

# ---------- F. Data: cyclic distance between hours ----------
def circ_dist(h1, h2, n=24):
    d = (h1 - h2) % n
    return min(d, n - d)
print("distance 23:00 to 01:00 =", circ_dist(23, 1), "| plain difference =", abs(23 - 1))

# ---------- G. Figure ----------
fig, ax = plt.subplots(1, 2, figsize=(10, 3.6))
for k, (a, m, col) in enumerate([(3, 10, "#4C78A8"), (4, 10, "#F58518")]):
    counts = np.bincount((a * ids) % m, minlength=m)
    ax[0].bar(np.arange(m) + (k - .5) * .4, counts, width=.4, color=col, label=f"h(k) = {a}k mod {m}")
ax[0].set(title="Hash bucket loads for 400 user ids", xlabel="bucket", ylabel="ids", ylim=(0, 105))
ax[0].set_xticks(range(10)); ax[0].legend(loc="upper center", ncol=2)
res = [codes[c].apply(is_valid).mean() for c in ["code", "code_one_digit_error", "code_swap_error"]]
ax[1].bar(["valid\ncodes", "one-digit\nerror", "adjacent\nswap"], [100 * r for r in res],
          color=["#54A24B", "#E45756", "#E45756"])
ax[1].set(title="Share of codes that pass the check", ylabel="% passing")
plt.tight_layout(); plt.savefig("../figures/fig_1_5_checkdigits_hash.png", dpi=150)
