"""Simulated sensor timestamps for Lecture 1.3 (seed 3173)."""
import numpy as np, pandas as pd
rng = np.random.default_rng(3173)
base = 1704067200                       # 2024-01-01 00:00:00 UTC
ticks = np.sort(rng.choice(5760, 600, replace=False))   # 5760 ticks of 15 s = 1 day
t = base + 15 * ticks
jit = t.copy()
idx = rng.choice(600, 30, replace=False)                # 5% of readings are off by 1 s
jit[idx] += rng.choice([-1, 1], 30)
pd.DataFrame({"reading_id": np.arange(1, 601), "timestamp": t,
              "timestamp_jittered": jit}).to_csv("../data/sensor_readings.csv", index=False)
print(len(t))
