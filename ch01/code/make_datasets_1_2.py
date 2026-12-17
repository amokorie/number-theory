"""Generate the synthetic web-server log used in Lecture 1.1.

The data are SIMULATED (seed 317) so every student gets identical numbers.
Columns: request_id, user_id, timestamp (Unix seconds, UTC), bytes_sent
"""
import numpy as np
import pandas as pd

rng = np.random.default_rng(317)
n = 2000

# 14 days starting Monday 2024-01-01 00:00:00 UTC (Unix time 1704067200)
start = 1704067200
# busier during the day: sample hour with weights, then a uniform minute/second
hour_weights = np.array([1, 1, 1, 1, 1, 2, 3, 5, 8, 10, 10, 9,
                         9, 9, 10, 10, 9, 8, 6, 5, 4, 3, 2, 1], dtype=float)
hour_weights /= hour_weights.sum()
day = rng.integers(0, 14, n)
hour = rng.choice(24, size=n, p=hour_weights)
sec = rng.integers(0, 3600, n)
timestamp = start + day * 86400 + hour * 3600 + sec

df = pd.DataFrame({
    "request_id": np.arange(1, n + 1),
    "user_id": rng.integers(10000, 10400, n),
    "timestamp": timestamp,
    "bytes_sent": rng.integers(200, 50000, n),
}).sort_values("timestamp").reset_index(drop=True)
df["request_id"] = np.arange(1, n + 1)

df.to_csv("../data/server_log.csv", index=False)
print(df.head())
print(df.shape)
