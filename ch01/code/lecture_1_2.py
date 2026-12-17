import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# ---------- A. The Division Algorithm for any nonzero b ----------
def division_algorithm(a, b):
    """Return (q, r) with a = q*b + r and 0 <= r < |b|  (b != 0)."""
    if b == 0:
        raise ValueError("b must be nonzero")
    r = a % abs(b)          # Python's % with a positive modulus gives 0 <= r < modulus
    q = (a - r) // b        # exact division
    return q, r

for a, b in [(95, 12), (-95, 12), (100, -7), (-41, -6), (0, 9)]:
    q, r = division_algorithm(a, b)
    print(f"{a:>5} = ({q})({b}) + {r}   valid: {q*b + r == a and 0 <= r < abs(b)}")

# Python's built-in divmod is different when b < 0
print("divmod(100, -7) =", divmod(100, -7), "  division_algorithm(100, -7) =", division_algorithm(100, -7))

# ---------- B. Exhaustive check: exactly one (q, r) ----------
count = 0
for a in range(-100, 101):
    for b in [x for x in range(-12, 13) if x != 0]:
        pairs = [(q, r) for q in range(-120, 121) for r in range(abs(b)) if q*b + r == a]
        assert len(pairs) == 1
        count += 1
print("pairs (a, b) checked:", count)

# ---------- C. Counterexample hunts ----------
# "q is a/b rounded to the nearest integer"
bad = [(a, b) for a in range(1, 50) for b in range(2, 10)
       if division_algorithm(a, b)[0] != round(a / b)]
print("rounding claim fails, e.g.:", bad[:3])
# "(a+b) mod n = (a mod n) + (b mod n)"
bad2 = [(a, b, 7) for a in range(0, 7) for b in range(0, 7) if (a + b) % 7 != (a % 7) + (b % 7)]
print("sum-of-remainders claim fails, e.g.:", bad2[:3])

# ---------- D. Squares ----------
print("squares mod 3:", sorted({(n*n) % 3 for n in range(-1000, 1001)}))
print("squares mod 4:", sorted({(n*n) % 4 for n in range(-1000, 1001)}))
print("3n^2 - 1 is a square for some n in 1..10^5?",
      any(int(round((3*n*n - 1) ** 0.5)) ** 2 == 3*n*n - 1 for n in range(1, 100001)))

# ---------- E. Server log: remainders as features ----------
log = pd.read_csv("../data/server_log.csv")
days, secs_in_day = np.divmod(log["timestamp"], 86400)
log["hour"] = secs_in_day // 3600
log["weekday"] = (days + 3) % 7            # Unix day 0 was a Thursday; Monday = 0
check = pd.to_datetime(log["timestamp"], unit="s")
print("hour matches pandas:   ", bool((log["hour"] == check.dt.hour).all()))
print("weekday matches pandas:", bool((log["weekday"] == check.dt.weekday).all()))

log["shard"] = log["user_id"] % 8
print("requests per shard:", log["shard"].value_counts().sort_index().tolist())
log["fold"] = np.arange(len(log)) % 5
print("rows per fold:", log["fold"].value_counts().sort_index().tolist())

# hash-bucket pitfall: only even ids
even = log[log["user_id"] % 2 == 0]
print("even-id requests per shard (mod 8):", np.bincount(even["user_id"] % 8, minlength=8).tolist())
print("even-id requests per shard (mod 7):", np.bincount(even["user_id"] % 7, minlength=7).tolist())

wd = log["weekday"].value_counts().sort_index()
print("requests per weekday (Mon=0):", wd.tolist())

# ---------- F. Figure ----------
fig, ax = plt.subplots(1, 2, figsize=(10, 3.6))
log["hour"].value_counts().sort_index().plot.bar(ax=ax[0], color="#4C78A8")
ax[0].set(title="Requests by hour of day", xlabel="hour", ylabel="requests")
log["shard"].value_counts().sort_index().plot.bar(ax=ax[1], color="#F58518")
ax[1].set(title="Requests per shard (user_id mod 8)", xlabel="shard", ylabel="requests")
plt.tight_layout(); plt.savefig("../figures/fig_1_2_hours_shards.png", dpi=150)
