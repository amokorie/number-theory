"""Simulated 13-digit product codes (EAN-13 check-digit rule) for Lecture 1.5 (seed 3175).
All codes are random and do not correspond to real products."""
import numpy as np, pandas as pd
rng = np.random.default_rng(3175)

def check_digit(body12):
    s = sum(int(d) * (1 if i % 2 == 0 else 3) for i, d in enumerate(body12))
    return (10 - s % 10) % 10

n = 1000
codes, single, swap = [], [], []
for _ in range(n):
    body = "".join(map(str, rng.integers(0, 10, 12)))
    code = body + str(check_digit(body))
    codes.append(code)
    # (a) change one digit to a different digit
    i = int(rng.integers(0, 13)); new = (int(code[i]) + int(rng.integers(1, 10))) % 10
    single.append(code[:i] + str(new) + code[i + 1:])
    # (b) swap two adjacent digits that differ
    while True:
        j = int(rng.integers(0, 12))
        if code[j] != code[j + 1]:
            break
    swap.append(code[:j] + code[j + 1] + code[j] + code[j + 2:])
pd.DataFrame({"code": codes, "code_one_digit_error": single, "code_swap_error": swap}
             ).to_csv("../data/product_codes.csv", index=False)
print(pd.read_csv("../data/product_codes.csv", dtype=str).head(3).to_string(index=False))
