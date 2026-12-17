"""Synthetic datasets for Lecture 1.1 (seed 3171). All values are SIMULATED."""
import numpy as np, pandas as pd
rng = np.random.default_rng(3171)

# --- image metadata: common resolutions plus a few odd crops
res = [(1920,1080),(1280,720),(3840,2160),(1024,768),(800,600),(640,480),
       (1600,1200),(2560,1440),(1080,1080),(1080,1350),(3000,2000),(4032,3024)]
p = np.array([22,14,8,9,6,5,5,8,7,5,6,5], float); p /= p.sum()
idx = rng.choice(len(res), 480, p=p)
rows = [res[i] for i in idx]
rows += [(1919,1080),(1366,768),(1000,750),(2048,1152),(1500,1000),(1111,625)]*3  # odd sizes
rows = [rows[i] for i in rng.permutation(len(rows))]
img = pd.DataFrame(rows, columns=["width","height"])
img.insert(0,"image_id",np.arange(1,len(img)+1))
img.to_csv("../data/image_metadata.csv", index=False)

# --- pipeline jobs with run periods in minutes
jobs = pd.DataFrame({"job":["ingest","clean","features","report"],
                     "period_min":[6,8,9,10]})
jobs.to_csv("../data/job_schedule.csv", index=False)
print(img.shape, jobs)
