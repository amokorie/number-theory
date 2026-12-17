"""Simulated batch-size targets for Lecture 1.4 (seed 3174)."""
import numpy as np, pandas as pd
rng = np.random.default_rng(3174)
n = 200
pd.DataFrame({"request_id": np.arange(1, n + 1),
              "target_rows": rng.integers(100, 2001, n)}).to_csv("../data/batch_targets.csv", index=False)
