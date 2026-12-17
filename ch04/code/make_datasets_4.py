import numpy as np, pandas as pd
rng = np.random.default_rng(4101)
rows = []
for i in range(300):
    m = int(rng.choice([16, 32, 64, 100, 128, 210, 256, 360, 500, 512, 1000, 1024]))
    a = int(rng.integers(1, m)); c = int(rng.integers(0, m))
    rows.append((m, a, c))
rows[:4] = [(16, 5, 3), (64, 21, 1), (100, 21, 7), (1024, 1025, 1)]
pd.DataFrame(rows, columns=["modulus", "multiplier", "increment"]).insert(0, "config_id", range(1, 301)) if False else None
df = pd.DataFrame(rows, columns=["modulus", "multiplier", "increment"]); df.insert(0, "config_id", range(1, 301))
df.to_csv("../data/lcg_configs.csv", index=False)
# 4.2: pairs of periodic jobs (period, first-run offset)
rng = np.random.default_rng(4201)
p1 = rng.integers(2, 61, 400); p2 = rng.integers(2, 61, 400)
o1 = np.array([rng.integers(0, p) for p in p1]); o2 = np.array([rng.integers(0, p) for p in p2])
p1[:3], o1[:3], p2[:3], o2[:3] = [3, 12, 4], [2, 5, 1], [5, 18, 6], [3, 11, 3]
pd.DataFrame({"pair_id": range(1, 401), "period_a": p1, "offset_a": o1, "period_b": p2, "offset_b": o2}).to_csv("../data/job_pairs.csv", index=False)
# 4.4: multiplicative generators x -> a*x mod m with gcd(a, m) = 1
import math
rng = np.random.default_rng(4401)
rows = []
while len(rows) < 400:
    m = int(rng.integers(20, 501)); a = int(rng.integers(2, m))
    if math.gcd(a, m) == 1: rows.append((m, a))
rows[:3] = [(101, 2), (101, 10), (100, 7)]
pd.DataFrame(rows, columns=["modulus", "multiplier"]).assign(gen_id=range(1, 401))[["gen_id", "modulus", "multiplier"]].to_csv("../data/mult_generators.csv", index=False)
# 4.6: customer ids (6-digit) to be pseudonymized
rng = np.random.default_rng(4601)
ids = rng.choice(np.arange(100000, 1000000), 300, replace=False)
pd.DataFrame({"row": range(1, 301), "customer_id": ids}).to_csv("../data/customer_ids.csv", index=False)
