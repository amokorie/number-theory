import numpy as np, pandas as pd, string
rng = np.random.default_rng(5101)
rows = []
for i in range(200):
    L = int(rng.integers(8, 33))
    s = list(rng.choice(list(string.ascii_lowercase), L))
    t = s.copy()
    for pos in rng.choice(L, int(rng.integers(1, 5)), replace=False):
        t[pos] = str(rng.choice([c for c in string.ascii_lowercase if c != s[pos]]))
    rows.append(("".join(s), "".join(t)))
rows[0] = ("bab", "aaa")        # difference polynomial x^2 - 1 ... see lecture
pd.DataFrame({"pair_id": range(1, 201), "text_a": [r[0] for r in rows], "text_b": [r[1] for r in rows]}).to_csv("../data/string_pairs.csv", index=False)
