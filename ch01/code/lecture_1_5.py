"""Lecture 1.5 Congruences: every printed output in the e-text comes from this script.

Run from the ch01/code folder:  python lecture_1_5.py
Outputs are written to ../outputs/lecture_1_2/<key>.txt and injected into 05-congruences.md.
Data: ../data/openlibrary_number_theory_isbns.xlsx (Open Library, public domain) and ../data/aic_artwork_images.xlsx (AIC, CC0).
"""
import io, os, contextlib, math
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "outputs", "lecture_1_5")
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

# ---------- A. Congruence from the definition ----------
def congruent(a, b, n):
    """a ≡ b (mod n) means n divides a - b."""
    return (a - b) % n == 0

with capture("congruent"):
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
with capture("powers"):
    print("7^100 mod 13 =", pow(7, 100, 13), "| last digit of 3^2025 =", pow(3, 2025, 10))
    print("6*2 ≡ 6*5 (mod 18):", congruent(6*2, 6*5, 18), "| but 2 ≡ 5 (mod 18):", congruent(2, 5, 18))

with capture("cancellation"):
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

def solve_linear_congruence(a, b, n):
    """All x in 0..n-1 with a*x ≡ b (mod n)."""
    return [x for x in range(n) if (a * x - b) % n == 0]

with capture("inverses"):
    print("inverse of 7 mod 26:", inverse_mod(7, 26), "| built-in:", pow(7, -1, 26))
    print("inverse of 4 mod 10:", inverse_mod(4, 10))
    print("residues mod 12 with an inverse:", [a for a in range(12) if inverse_mod(a, 12) is not None])
    print("6x ≡ 4 (mod 10):", solve_linear_congruence(6, 4, 10), "| 6x ≡ 3 (mod 10):",
          solve_linear_congruence(6, 3, 10))

# ---------- D. Real data: ISBN-13 check digits (Open Library) ----------
books = pd.read_excel("../data/openlibrary_number_theory_isbns.xlsx", sheet_name="isbns", dtype={"isbn13": str})

def is_valid(code, w=(1, 3)):
    s = sum(int(d) * w[i % 2] for i, d in enumerate(code))
    return s % 10 == 0          # sum of weighted digits ≡ 0 (mod 10)

with capture("isbn_load"):
    print(len(books), "ISBN-13 codes from", books["work_id"].nunique(), "books")
    print(books[["title", "isbn13"]].head(3).to_string(index=False))
    print("all real codes pass the check:", bool(books["isbn13"].apply(is_valid).all()))

# SIMULATED typos made from the real codes (fixed seed)
rng = np.random.default_rng(3175)
def one_digit_error(code):
    i = int(rng.integers(0, 13)); new = (int(code[i]) + int(rng.integers(1, 10))) % 10
    return code[:i] + str(new) + code[i + 1:]
def adjacent_swap(code):
    while True:
        j = int(rng.integers(0, 12))
        if code[j] != code[j + 1]:
            return code[:j] + code[j + 1] + code[j] + code[j + 2:]
books["one_digit_error"] = books["isbn13"].apply(one_digit_error)
books["swap_error"] = books["isbn13"].apply(adjacent_swap)

with capture("typos"):
    for col in ["isbn13", "one_digit_error", "swap_error"]:
        valid = books[col].apply(is_valid)
        print(f"{col:16s} passes the check: {int(valid.sum()):4d} of {len(books)}")

with capture("swap_diffs"):
    undetected = books[books["swap_error"].apply(is_valid)]
    def swapped_pair_diff(row):
        a, b = row["isbn13"], row["swap_error"]
        i = next(k for k in range(13) if a[k] != b[k])
        return abs(int(a[i]) - int(a[i + 1]))
    print("digit differences for undetected swaps:",
          sorted(set(undetected.apply(swapped_pair_diff, axis=1))))
    print("undetected:", len(undetected), "| observed fraction:", round(len(undetected) / len(books), 3),
          "| theory for uniformly random digits: 10/90 =", round(10 / 90, 3))

with capture("prefix"):
    print("codes starting 978:", int(books["isbn13"].str.startswith("978").sum()),
          "| 979:", int(books["isbn13"].str.startswith("979").sum()))

# ---------- E. Data: hashing with multipliers (AIC artwork ids, Lecture 1.1) ----------
art = pd.read_excel("../data/aic_artwork_images.xlsx", sheet_name="images")
ids = art["artwork_id"].to_numpy()
with capture("hashing"):
    for a, m in [(3, 10), (4, 10), (7, 12), (8, 12)]:
        buckets = (a * ids) % m
        counts = np.bincount(buckets, minlength=m)
        print(f"h(k) = {a}k mod {m}: gcd = {math.gcd(a, m)}, buckets used = {(counts > 0).sum()} of {m}, max load = {counts.max()}")

# ---------- F. Cyclic distance between hours ----------
def circ_dist(h1, h2, n=24):
    d = (h1 - h2) % n
    return min(d, n - d)
with capture("circ"):
    print("distance 23:00 to 01:00 =", circ_dist(23, 1), "| plain difference =", abs(23 - 1))

# ---------- G. Exercise answers ----------
with capture("ex17"):
    def check_digit(body12, w):
        s = sum(int(d) * w[i % 2] for i, d in enumerate(body12))
        return (10 - s % 10) % 10
    w2 = (1, 2)
    recoded = books["isbn13"].str[:12].apply(lambda b: b + str(check_digit(b, w2)))
    rng17 = np.random.default_rng(17)
    def err17(code):
        i = int(rng17.integers(0, 13)); new = (int(code[i]) + int(rng17.integers(1, 10))) % 10
        return code[:i] + str(new) + code[i + 1:]
    errs = recoded.apply(err17)
    caught = ~errs.apply(lambda c: is_valid(c, w2))
    print("weights (1, 2): one-digit errors detected:", int(caught.sum()), "of", len(errs),
          f"({caught.mean():.1%})")

# ---------- H. Figure ----------
fig, ax = plt.subplots(1, 2, figsize=(10, 3.6))
for k, (a, m, col) in enumerate([(3, 10, "#4C78A8"), (4, 10, "#F58518")]):
    counts = np.bincount((a * ids) % m, minlength=m)
    ax[0].bar(np.arange(m) + (k - .5) * .4, counts, width=.4, color=col, label=f"h(k) = {a}k mod {m}")
ax[0].set(title=f"Hash bucket loads for {len(ids)} artwork ids", xlabel="bucket", ylabel="ids", ylim=(0, 85))
ax[0].set_xticks(range(10)); ax[0].legend(loc="upper center", ncol=2)
res = [books[c].apply(is_valid).mean() for c in ["isbn13", "one_digit_error", "swap_error"]]
ax[1].bar(["real\nISBNs", "one-digit\nerror", "adjacent\nswap"], [100 * r for r in res],
          color=["#54A24B", "#E45756", "#E45756"])
ax[1].set(title="Share of codes that pass the check", ylabel="% passing")
plt.tight_layout(); plt.savefig("../figures/fig_1_5_checkdigits_hash.png", dpi=150)
