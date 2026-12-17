import matplotlib
matplotlib.use('Agg')
import math
import random
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

N = 1_000_000
sq = [i * i for i in range(1, math.isqrt(N) + 1)]
layers = {}
cur = np.zeros(N + 1, dtype=bool); cur[sq] = True       # exactly one positive square
layers[1] = cur.copy()
for k in range(2, 6):                                    # exactly k positive squares
    new = np.zeros(N + 1, dtype=bool)
    for s in sq:
        new[s:] |= cur[:N + 1 - s]
    cur = new; layers[k] = cur.copy()

ex5 = [n for n in range(1, N + 1) if not layers[5][n]]
print("n <= 10^6 that are NOT sums of five positive squares:", ex5)
fam = {1, 2, 3, 5, 6, 8, 9, 11, 14, 17, 29, 41}
for b in (2, 6, 14):
    m = b
    while m <= N: fam.add(m); m *= 4
ex4 = {n for n in range(1, N + 1) if not layers[4][n]}
print("n <= 10^6 not sums of four positive squares:", len(ex4), "| equals {1,2,3,5,6,8,9,11,14,17,29,41} + {2,6,14}*4^k:", ex4 == fam,
      "| largest:", max(ex4))
print("exceptions for 2, 3 positive squares up to 40: ",
      {k: [n for n in range(1, 41) if not layers[k][n]] for k in (2, 3)})

# the proof of Theorem 7.4.2(a) as an algorithm: one least-count representation of m, then pad with a decomposition of 169
def least_count_table(limit):
    count = np.zeros(limit + 1, dtype=np.int8); choice = np.zeros(limit + 1, dtype=np.int64)
    reached = np.zeros(limit + 1, dtype=bool); reached[0] = True
    cur = reached.copy(); sq_ = [i * i for i in range(1, math.isqrt(limit) + 1)]
    for k in range(1, 5):
        nxt = np.zeros(limit + 1, dtype=bool)
        for s in sq_:
            cand = np.zeros(limit + 1, dtype=bool); cand[s:] = cur[:limit + 1 - s]
            fresh = cand & ~reached & ~nxt
            choice[fresh] = s; nxt |= fresh
        count[nxt] = k; reached |= nxt; cur = nxt
    return count, choice

LIM = 100_000
cnt, ch = least_count_table(LIM)
print("least number of squares needed, n <= 10^5:", {k: int((cnt[1:] == k).sum()) for k in range(1, 5)})
PAD = {1: [10, 7, 4, 2], 2: [12, 4, 3], 3: [12, 5], 4: [13]}      # squares-roots of 169 into 5-k positive squares

def five_positive(n):
    m = n - 169; k = int(cnt[m]); parts = []
    while m > 0:
        s = int(ch[m]); parts.append(math.isqrt(s)); m -= s
    return parts + PAD[len(parts)]

fails = [n for n in range(170, LIM + 1) if (lambda r: len(r) != 5 or min(r) < 1 or sum(t * t for t in r) != n)(five_positive(n))]
print("n in [170, 10^5] where the algorithm fails:", len(fails), "| examples:", {n: five_positive(n) for n in (170, 174, 175, 200, 250)})

# part (b): 34..169 by exhaustive search (restated, to show it is a finite check)
low = [n for n in range(34, 170) if not layers[5][n]]
print("n in [34, 169] that are not sums of five positive squares:", low)
print("169 as 1, 2, 3, 4 positive squares:", [sum(t * t for t in v) for v in PAD.values()])

# (1) distribution of the least number of squares needed, n <= 10^5 (the table `cnt` from above)
dist = {k: int((cnt[1:] == k).sum()) for k in range(1, 5)}
share = {k: v / LIM for k, v in dist.items()}
print("least number of squares, n <= 10^5:", dist)
print("share needing exactly 4 (the numbers 4^a(8b+7)):", round(share[4], 4), "| 1/6 =", round(1 / 6, 4))
print("largest least-count over n <= 10^5:", int(cnt[1:].max()))

# (2) number of ORDERED representations n = x1^2 + ... + x5^2 with all xi >= 1, n <= 300
M = 300
c1 = np.zeros(M + 1, dtype=np.int64)
for t in range(1, math.isqrt(M) + 1): c1[t * t] = 1
c = c1.copy()
for _ in range(4):
    c = np.convolve(c, c1)[:M + 1]
five = c
print("smallest counts of ordered five-positive-square representations for 34 <= n <= 60:", {n: int(five[n]) for n in range(34, 61)})
print("n <= 300 with five[n] == 0:", [n for n in range(1, M + 1) if five[n] == 0])
lo = 34 + int(np.argmin(five[34:]))
print("smallest count among 34 <= n <= 300:", int(five[lo]), "at n =", lo)

fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
nn = np.arange(1, 201)
ax[0].plot(nn, cnt[1:201], ".", ms=5, color="#4C72B0")
ax[0].set_xlabel("total n"); ax[0].set_ylabel("least number of squares needed"); ax[0].set_yticks([1, 2, 3, 4])
ax[0].set_title("Square coins: never more than 4 (Lagrange)")
ax[1].semilogy(np.arange(1, M + 1), np.where(five[1:] > 0, five[1:], np.nan), ".", ms=4, color="#C44E52")
ax[1].axvline(33.5, color="gray", ls=":")
ax[1].set_xlabel("total n"); ax[1].set_ylabel("ordered representations as 5 positive squares")
ax[1].set_title("Zero before 34, positive after (gaps = no representation)")
plt.tight_layout(); plt.savefig("../figures/fig_7_4_coins.png", dpi=130)
