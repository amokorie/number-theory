import numpy as np, pandas as pd
rng = np.random.default_rng(3301)
# batch sizes for 3.1/3.3
b = rng.integers(2, 3001, 400)
b[:6] = [6, 12, 28, 496, 945, 2520]
pd.DataFrame({"job_id": range(1, 401), "batch_size": b}).to_csv("../data/batch_sizes.csv", index=False)
# hash tables for 3.5/3.6: table size m and probe stride s
rng = np.random.default_rng(3302)
m = rng.integers(100, 1001, 2000)
s = rng.integers(1, 1001, 2000)
m[:4] = [1000, 1009, 1024, 997]; s[:4] = [250, 250, 250, 250]
pd.DataFrame({"table_id": range(1, 2001), "table_size": m, "stride": s}).to_csv("../data/probe_tables.csv", index=False)
