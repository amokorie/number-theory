"""Lecture 1.2 The Division Algorithm: every printed output in the e-text comes from this script.

Run from the ch01/code folder:  python lecture_1_2.py
Outputs are written to ../outputs/lecture_1_2/<key>.txt and injected into 02-division-algorithm.md.
Data: ../data/usgs_earthquakes_2025.xlsx (USGS, public domain) and ../data/aic_artwork_images.xlsx (AIC, CC0).
"""
import io, os, contextlib
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "outputs", "lecture_1_2")
os.makedirs(OUT, exist_ok=True)

@contextlib.contextmanager
def capture(key):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        yield
    text = buf.getvalue().rstrip("\n")
    with open(os.path.join(OUT, key + ".txt"), "w") as f:
        f.write(text + "\n")
    print(f"[{key}]\n{text}\n")

# ---------- A. The Division Algorithm for any nonzero b ----------
def division_algorithm(a, b):
    """Return (q, r) with a = q*b + r and 0 <= r < |b|  (b != 0)."""
    if b == 0:
        raise ValueError("b must be nonzero")
    r = a % abs(b)          # Python's % with a positive modulus gives 0 <= r < modulus
    q = (a - r) // b        # exact division
    return q, r

with capture("da_examples"):
    for a, b in [(95, 12), (-95, 12), (100, -7), (-41, -6), (0, 9)]:
        q, r = division_algorithm(a, b)
        print(f"{a:>5} = ({q})({b}) + {r}   valid: {q*b + r == a and 0 <= r < abs(b)}")

with capture("divmod_trap"):
    print("divmod(100, -7) =", divmod(100, -7), "  division_algorithm(100, -7) =", division_algorithm(100, -7))

# ---------- B. Exhaustive check: exactly one (q, r) ----------
with capture("brute_force"):
    count = 0
    for a in range(-100, 101):
        for b in [x for x in range(-12, 13) if x != 0]:
            pairs = [(q, r) for q in range(-120, 121) for r in range(abs(b)) if q*b + r == a]
            assert len(pairs) == 1
            count += 1
    print("pairs (a, b) checked:", count)

# ---------- C. Counterexample hunts ----------
with capture("counterexamples"):
    bad = [(a, b) for a in range(1, 50) for b in range(2, 10)
           if division_algorithm(a, b)[0] != round(a / b)]
    print("rounding claim fails, e.g.:", bad[:3])

# ---------- D. Squares ----------
with capture("squares_mod3"):
    print("squares mod 3:", sorted({(n*n) % 3 for n in range(-1000, 1001)}))

# ---------- E. Real data: USGS earthquake catalog, 2025 ----------
eq = pd.read_excel("../data/usgs_earthquakes_2025.xlsx", sheet_name="events")
with capture("eq_load"):
    print(len(eq), "events;", eq["time_utc"].iloc[0], "to", eq["time_utc"].iloc[-1], "(UTC)")
    print(eq[["event_id", "time_utc", "unix_seconds", "magnitude", "event_type"]].head(3).to_string(index=False))

with capture("time_features"):
    days, secs_in_day = np.divmod(eq["unix_seconds"], 86400)
    eq["hour"] = secs_in_day // 3600
    eq["weekday"] = (days + 3) % 7            # Unix day 0 was a Thursday; Monday = 0
    check = pd.to_datetime(eq["unix_seconds"], unit="s")
    print("hour matches pandas:   ", bool((eq["hour"] == check.dt.hour).all()))
    print("weekday matches pandas:", bool((eq["weekday"] == check.dt.day_of_week).all()))

with capture("weekday_counts"):
    names = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    wd = eq["weekday"].value_counts().sort_index()
    print(dict(zip(names, wd.tolist())))
    busiest_day = days.value_counts().idxmax()
    print("busiest single day:", pd.to_datetime(busiest_day * 86400, unit="s").date(),
          "with", days.value_counts().max(), "events")

with capture("mining_hours"):
    mines = eq[eq["event_type"] == "mining explosion"]
    print(len(mines), "mining explosions; events per UTC hour:")
    print(mines["hour"].value_counts().sort_index().to_dict())
    quakes = eq[eq["event_type"] == "earthquake"]
    h = quakes["hour"].value_counts()
    print("earthquakes per UTC hour: min", h.min(), " max", h.max())

with capture("folds"):
    eq["fold"] = np.arange(len(eq)) % 5
    print(f"{len(eq)} = 5*{len(eq)//5} + {len(eq)%5}")
    print("rows per fold:", eq["fold"].value_counts().sort_index().tolist())

# Shards: integer ids from the Lecture 1.1 data (Art Institute of Chicago artwork ids)
art = pd.read_excel("../data/aic_artwork_images.xlsx", sheet_name="images")
ids = art["artwork_id"]
with capture("shards"):
    print("artworks per shard (id mod 8):", np.bincount(ids % 8, minlength=8).tolist())

with capture("even_ids"):
    even = ids[ids % 2 == 0]
    print(len(even), "even ids")
    print("even ids per shard (mod 8):", np.bincount(even % 8, minlength=8).tolist())
    print("even ids per shard (mod 7):", np.bincount(even % 7, minlength=7).tolist())

# ---------- F. Exercise answers ----------
with capture("ex17"):
    print("busiest weekday:", names[wd.idxmax()], wd.max(),
          "| busiest UTC hour:", eq["hour"].value_counts().idxmax(), eq["hour"].value_counts().max())
    no_jul30 = eq[days != busiest_day]
    w2 = no_jul30["weekday"].value_counts()
    print("without the busiest day, busiest weekday:", names[w2.idxmax()], w2.max())

with capture("ex18"):
    for m in [6, 7, 8, 9, 10]:
        c = np.bincount(ids % m, minlength=m)
        print(f"m = {m:>2}: loads {c.tolist()}  max/min = {c.max()/c.min():.2f}")

# ---------- G. Figure ----------
fig, ax = plt.subplots(1, 2, figsize=(10, 3.6))
quakes["hour"].value_counts().sort_index().plot.bar(ax=ax[0], color="#4C78A8", label="earthquakes")
ax[0].set(title="Earthquakes (M2.5+) by UTC hour, 2025", xlabel="hour (UTC)", ylabel="events")
mines["hour"].value_counts().reindex(range(24), fill_value=0).plot.bar(ax=ax[1], color="#F58518")
ax[1].set(title="Mining explosions by UTC hour, 2025", xlabel="hour (UTC)", ylabel="events")
plt.tight_layout(); plt.savefig("../figures/fig_1_2_hours_shards.png", dpi=150)
