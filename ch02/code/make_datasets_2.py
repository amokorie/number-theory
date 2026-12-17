"""Simulated datasets for Unit 2 (seeds 3201, 3202). All values are SIMULATED."""
import numpy as np, pandas as pd
rng = np.random.default_rng(3201)
pd.DataFrame({"order_id": np.arange(1, 1001),
              "quantity": rng.integers(2, 5001, 1000)}).to_csv("../data/order_quantities.csv", index=False)
rng = np.random.default_rng(3202)
rows = rng.integers(1000, 10001, 300)
rows[:8] = [1024, 1200, 2520, 5040, 7200, 5000, 4096, 7919]   # a few 'designed' sizes
pd.DataFrame({"dataset_id": np.arange(1, 301), "n_rows": rows}).to_csv("../data/row_counts.csv", index=False)
print("ok")
