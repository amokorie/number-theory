import numpy as np, pandas as pd
rng = np.random.default_rng(6101)
# 6.1: 5,000 simulated transaction prices in cents (typical retail endings)
dollars = rng.integers(1, 200, 5000)
endings = rng.choice([0, 25, 49, 50, 75, 95, 99], 5000, p=[.1, .08, .12, .1, .08, .22, .30])
pd.DataFrame({"txn_id": range(1, 5001), "price_cents": dollars * 100 + endings}).to_csv("../data/prices.csv", index=False)
# 6.2: 300 simulated (successes, trials) pairs with trials <= 60, reported as proportions rounded to 3 decimals
n = rng.integers(5, 61, 300)
k = np.array([rng.integers(0, t + 1) for t in n])
pd.DataFrame({"site_id": range(1, 301), "successes": k, "trials": n,
              "reported_rate": np.round(k / n, 3)}).to_csv("../data/reported_rates.csv", index=False)
