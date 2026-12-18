# 4.6 Public Key Cryptosystems

Until the 1970s, every secret message system shared one weakness: sender and receiver had to agree on a secret key first, which means meeting, or trusting a courier. A **public-key cryptosystem** removes that requirement. Each person publishes a *public* key that anyone can use to send them a message, and keeps a *private* key that is the only way to read it. The RSA system, published by Rivest, Shamir, and Adleman in 1978, builds this from the number theory of this module: Euler's theorem makes decryption work, fast exponentiation makes it practical, Miller–Rabin supplies the large primes, and the apparent difficulty of factoring $n = pq$ makes it (believed) secure. This lecture proves that RSA works, shows how recovering $\varphi(n)$ is equivalent to factoring $n$, and then uses a data-science example to show what goes wrong when the textbook version is used carelessly.

**Contents**

- 4.6.1 The idea of a public key
- 4.6.2 RSA and why it works
- 4.6.3 Signatures, and why factoring breaks RSA
- 4.6.4 Do it by hand
- 4.6.5 Counterexamples and flawed proofs
- 4.6.6 Now do it in Python
- 4.6.7 Data science connection
- 4.6.8 Exercises
- 4.6.9 Summary

```{admonition} Objectives for this lecture
**You will understand:**

- that a public-key system uses two different keys and relies on a function that is easy to compute but believed hard to invert without extra information;
- that RSA decryption works because $ed \equiv 1 \pmod{\varphi(n)}$, and why the proof must also cover messages divisible by $p$ or $q$;
- that knowing $\varphi(n)$ (or the private exponent $d$) lets an attacker factor $n$, so RSA is no harder than factoring;
- that a *signature* reverses the roles of the two keys;
- that "textbook" RSA is deterministic and malleable, so real systems add randomized padding.

**You will be able to:**

- generate RSA keys by hand for small primes, encrypt, decrypt, and sign;
- write a two-column proof that $(m^e)^d \equiv m \pmod{pq}$ for every integer $m$;
- recover $p$ and $q$ from $n$ and $\varphi(n)$;
- implement toy RSA in Python with exact integers, using the primality tools of Lecture 4.5;
- explain, with a demonstration, why deterministic encryption of a small set of possible values is insecure.
```

## 4.6.1 The idea of a public key

In a **symmetric** system, one secret key both locks and unlocks. In a **public-key** system there are two keys: anyone can lock with the *public* key, only the owner can unlock with the *private* key. The needed ingredient is a **trapdoor one-way function**: easy to compute, hard to invert, unless you know a secret (the trapdoor). The concept was introduced by Diffie and Hellman (1976); the first practical implementation was RSA.

For RSA the one-way function is $m \mapsto m^e \bmod n$ with $n = pq$. Computing it takes a few multiplications (square-and-multiply, Lecture 4.3). Inverting it means finding an $e$-th root modulo $n$, which is easy if you know the factorization of $n$ (the trapdoor) and believed to be hard otherwise.

## 4.6.2 RSA and why it works

**Key generation.**

1. Choose two distinct large primes $p$ and $q$ (Lecture 4.5) and let $n = pq$. Then $\varphi(n) = (p - 1)(q - 1)$.
2. Choose $e$ with $1 < e < \varphi(n)$ and $\gcd(e, \varphi(n)) = 1$.
3. Compute $d$ with $ed \equiv 1 \pmod{\varphi(n)}$ (Theorem 4.1.4; extended Euclid).
4. **Public key:** $(n, e)$. **Private key:** $d$ (and $p, q$ are destroyed or kept secret).

**Encryption:** for a message $0 \le m < n$, send $c = m^e \bmod n$. **Decryption:** $m = c^d \bmod n$.

```{admonition} Theorem 4.6.1 (RSA correctness)
Let $n = pq$ with $p \ne q$ primes, and let $ed \equiv 1 \pmod{(p-1)(q-1)}$. Then $(m^e)^d \equiv m \pmod n$ for **every** integer $m$.
```

Note that the theorem includes the case $\gcd(m, n) > 1$, where Euler's theorem does not apply directly. The proof goes prime by prime and then glues the results with the CRT.

*Two-column proof.*

| Step | Statement | Reason |
|---|---|---|
| 1 | $ed = 1 + k(p-1)(q-1)$ for some integer $k \ge 0$ | $ed \equiv 1 \pmod{(p-1)(q-1)}$, and $ed \ge 1$ |
| 2 | **Case A:** $p \mid m$. Then $m^{ed} \equiv 0 \equiv m \pmod p$ | Both sides are multiples of $p$ |
| 3 | **Case B:** $p \nmid m$. Then $m^{p-1} \equiv 1 \pmod p$ | Fermat's Little Theorem |
| 4 | $m^{ed} = m\cdot\big(m^{p-1}\big)^{k(q-1)} \equiv m\cdot 1^{k(q-1)} = m \pmod p$ | Step 1, Step 3, rules for powers of congruences |
| 5 | In both cases $m^{ed} \equiv m \pmod p$ | Steps 2 and 4 |
| 6 | By the same argument with the roles of $p$ and $q$ swapped, $m^{ed} \equiv m \pmod q$ | Same steps, using $ed = 1 + k(q-1)(p-1)$ |
| 7 | $p \mid m^{ed} - m$ and $q \mid m^{ed} - m$ | Steps 5 and 6 |
| 8 | $pq \mid m^{ed} - m$ | $\gcd(p, q) = 1$ (Lecture 4.2, proof of uniqueness in the CRT) |
| 9 | $(m^e)^d = m^{ed} \equiv m \pmod n$ | Step 8 and $n = pq$ |

Since $0 \le m < n$, this shows that decryption returns exactly the original message $m$.

## 4.6.3 Signatures, and why factoring breaks RSA

**Signatures.** Because the keys $e$ and $d$ are symmetric, $(m^d)^e \equiv m$ as well. So the owner of the private key can compute $s = m^d \bmod n$ (the **signature** of $m$), and anyone can check $s^e \equiv m \pmod n$ with the public key. Only the holder of $d$ could have produced such an $s$. (In practice one signs a hash of the document, not the document.)

```{admonition} Theorem 4.6.2 (Knowing $\varphi(n)$ is equivalent to factoring $n$)
If $n = pq$ with $p \ne q$ primes and $\varphi(n)$ is known, then $p$ and $q$ are the two roots of $x^2 - (n - \varphi(n) + 1)x + n = 0$.
```

*Two-column proof.*

| Step | Statement | Reason |
|---|---|---|
| 1 | $\varphi(n) = (p-1)(q-1) = pq - p - q + 1$ | Multiplicativity, Lecture 3.5 |
| 2 | So $p + q = n - \varphi(n) + 1$ | Rearrange Step 1, $n = pq$ |
| 3 | $(x - p)(x - q) = x^2 - (p + q)x + pq$ | Expand |
| 4 | $x^2 - (n - \varphi(n) + 1)x + n = (x - p)(x - q)$ | Steps 2 and 3 with $pq = n$ |
| 5 | The roots are $p$ and $q$ | Zero-product property |

Consequently an attacker who learns $\varphi(n)$ (or the private exponent $d$, from which $\varphi(n)$ can be recovered with a little extra work) learns the factorization. RSA cannot be harder to break than factoring $n$. Whether it is *exactly* as hard as factoring is a different, open question. The best known attacks on the "hard" part are factoring algorithms.

```{admonition} Common Mistakes
:class: warning
**Choosing $e$ not coprime to $\varphi(n)$.** Then $d$ does not exist (Theorem 4.1.4).

**Using the modulus $n$ instead of $\varphi(n)$ to find $d$.** $d$ is the inverse of $e$ modulo $\varphi(n) = (p-1)(q-1)$, not modulo $n$.

**Encrypting a message $m \ge n$.** Messages must be smaller than $n$; longer data is split into blocks (or, in practice, RSA encrypts a short symmetric key).

**Thinking the proof needs $\gcd(m, n) = 1$.** The result holds for all $m$; see the cases in the proof.

**Choosing $p$ and $q$ too close together or too small.** Close primes are found by Fermat's factorization method; small primes by trial division (Section 4.6.7).
```

**Quick Check 1.** If $p = 7$ and $q = 11$, what are $n$ and $\varphi(n)$?

**Quick Check 2.** Why can the public exponent $e$ not be 2 when $n = pq$ with $p$, $q$ odd?

```{admonition} Answers to Quick Checks
:class: dropdown
**1.** $n = 77$ and $\varphi(n) = 6\cdot 10 = 60$.

**2.** $\varphi(n) = (p-1)(q-1)$ is even, so $\gcd(2, \varphi(n)) = 2 \ne 1$, and $2$ has no inverse modulo $\varphi(n)$.
```

## 4.6.4 Do it by hand

**Example 4.6.1.** Let $p = 5$, $q = 11$, so $n = 55$ and $\varphi(n) = 40$. Take $e = 3$ ($\gcd(3, 40) = 1$). Then $d$ satisfies $3d \equiv 1 \pmod{40}$: $3\cdot 27 = 81 = 2\cdot 40 + 1$, so $d = 27$. Public key $(55, 3)$; private key $27$.

*Encrypt* $m = 8$: $c = 8^3 = 512 = 9\cdot 55 + 17$, so $c = 17$.

*Decrypt:* $17^{27} \bmod 55$. By repeated squaring: $17^2 = 289 \equiv 14$, $17^4 \equiv 196 \equiv 31$, $17^8 \equiv 961 \equiv 26$, $17^{16} \equiv 676 \equiv 16$. Since $27 = 16 + 8 + 2 + 1$: $17^{27} \equiv 16\cdot 26\cdot 14\cdot 17 \pmod{55}$. $16\cdot 26 = 416 \equiv 31$; $31\cdot 14 = 434 \equiv 49$; $49\cdot 17 = 833 = 15\cdot 55 + 8$. We recover $m = 8$. ✓

**Example 4.6.2 (a message not coprime to $n$).** With the same key, encrypt $m = 11$ (divisible by $q = 11$): $11^3 = 1331 = 24\cdot 55 + 11$, so $c = 11$. Decryption gives $11^{27} \equiv 11 \pmod{55}$ (modulo 5, $11 \equiv 1$; modulo 11 it is 0), as Theorem 4.6.1 promises even though $\gcd(11, 55) \ne 1$.

**Example 4.6.3 (a signature).** Sign $m = 9$: $s = 9^{27} \bmod 55$. Modulo 5: $9 \equiv 4 \equiv -1$, so $(-1)^{27} = -1 \equiv 4$. Modulo 11: $9^{10} \equiv 1$, so $9^{27} = 9^{20}\cdot 9^7 \equiv 9^7$; $9^2 = 81 \equiv 4$, $9^4 \equiv 16 \equiv 5$, $9^6 \equiv 20 \equiv 9$, $9^7 \equiv 81 \equiv 4$. So $s \equiv 4 \pmod 5$ and $s \equiv 4 \pmod{11}$, giving $s = 4$. Verify with the public key: $4^3 = 64 \equiv 9 \pmod{55}$. ✓

**Example 4.6.4 (breaking a tiny key).** An attacker sees $n = 143$ and finds $\varphi(143) = 120$ (somehow). Then $p + q = 143 - 120 + 1 = 24$ and $pq = 143$: the roots of $x^2 - 24x + 143 = (x - 11)(x - 13)$ are 11 and 13.

## 4.6.5 Counterexamples and flawed proofs

```{admonition} Where is the error?
A student argues: *"RSA decryption works because $m^{\varphi(n)} \equiv 1 \pmod n$ by Euler's theorem, so $m^{ed} = m^{1 + k\varphi(n)} = m\cdot 1 = m$."*

**What is wrong?** The argument is correct only when $\gcd(m, n) = 1$, since Euler's theorem needs that hypothesis. For $m$ divisible by $p$ or $q$ (for example $m = 11$ with $n = 55$) $m^{\varphi(n)} \equiv 1$ is *false*: $11^{40} \equiv 0 \pmod{11}$. The complete proof (Theorem 4.6.1) treats the case $p \mid m$ separately and glues the two primes with the CRT.
```

**Is it true?** "Encrypting the same message twice with the same public key gives different ciphertexts." False for textbook RSA: $c = m^e \bmod n$ is a function of $m$ alone. This determinism is a weakness (Section 4.6.7).

**Is it true?** "If $e = 3$, then every message can be recovered from its ciphertext by taking a cube root in the integers." False in general, true when $m^3 < n$ so that no reduction mod $n$ takes place: that is a famous attack on unpadded small messages, demonstrated below.

## 4.6.6 Now do it in Python

```python
import math
import random
import hashlib
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def strong_probable_prime(n, a):
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2; s += 1
    x = pow(a, d, n)
    if x in (1, n - 1):
        return True
    for _ in range(s - 1):
        x = x * x % n
        if x == n - 1:
            return True
    return False

def probably_prime(n, k, rng):
    if n < 4: return n in (2, 3)
    if n % 2 == 0: return False
    return all(strong_probable_prime(n, rng.randrange(2, n - 1)) for _ in range(k))

def random_prime(bits, rng):
    while True:
        n = rng.getrandbits(bits) | (1 << (bits - 1)) | 1
        if probably_prime(n, 20, rng):
            return n

def make_key(bits, rng, e=65537):
    while True:
        p, q = random_prime(bits, rng), random_prime(bits, rng)
        phi = (p - 1) * (q - 1)
        if p != q and math.gcd(e, phi) == 1:
            return {"n": p * q, "e": e, "d": pow(e, -1, phi), "p": p, "q": q, "phi": phi}

# By hand (Example 4.6.1): p = 5, q = 11, e = 3
n, e, d = 55, 3, 27
print("hand key: 3*27 mod 40 =", 3 * 27 % 40, "| encrypt 8:", pow(8, e, n), "| decrypt 17:", pow(17, d, n))
print("m = 11 (not coprime to n): c =", pow(11, e, n), "-> back to", pow(pow(11, e, n), d, n))
print("signature of 9:", pow(9, d, n), "| verify:", pow(pow(9, d, n), e, n))

# Theorem 4.6.1 for every message and several small keys
good = total = 0
for p, q in [(5, 11), (11, 13), (7, 11), (17, 19), (23, 29)]:
    n, phi = p * q, (p - 1) * (q - 1)
    e = next(x for x in range(3, phi) if math.gcd(x, phi) == 1)
    d = pow(e, -1, phi)
    for m in range(n):
        total += 1; good += pow(pow(m, e, n), d, n) == m
print("RSA round trip holds for", good, "of", total, "messages (all m with 0 <= m < n, five keys)")

# Theorem 4.6.2: recover p and q from n and phi(n)
n, phi = 143, 120
s = n - phi + 1; disc = s * s - 4 * n; r = math.isqrt(disc)
print("recovered factors of 143:", (s - r) // 2, (s + r) // 2)
```

The hand computations agree: encrypting 8 gives 17 and decrypting returns 8; the message 11 (not coprime to 55) survives the round trip; the signature of 9 is 4 and verifies. Across five different small keys, every message $0 \le m < n$ makes the round trip (that is, all 55 + 143 + 77 + 323 + 667 = 1,265 messages), which is exactly what Theorem 4.6.1 proves for all $m$. And $p, q = 11, 13$ are recovered from $n = 143$ and $\varphi(n) = 120$.

**A toy RSA with 64-bit modulus.**

```python
rng = random.Random(4601)
key = make_key(32, rng)
n, e, d = key["n"], key["e"], key["d"]
print("modulus bits:", n.bit_length(), "| e =", e, "| d has", d.bit_length(), "bits")

def to_blocks(text, size=7):
    b = text.encode()
    return [int.from_bytes(b[i:i + size], "big") for i in range(0, len(b), size)]
def from_blocks(blocks, size=7):
    return b"".join(x.to_bytes(size, "big") for x in blocks).rstrip(b"\x00").decode()

msg = "Number theory!"
blocks = to_blocks(msg)
cipher = [pow(m, e, n) for m in blocks]
plain = [pow(c, d, n) for c in cipher]
print("blocks < n:", all(m < n for m in blocks), "| decrypted:", repr(from_blocks(plain)))

# Signature of a hash (toy: SHA-256 reduced mod n)
digest = int.from_bytes(hashlib.sha256(msg.encode()).digest(), "big") % n
sig = pow(digest, d, n)
print("signature verifies:", pow(sig, e, n) == digest,
      "| verifies after changing the message:",
      pow(sig, e, n) == int.from_bytes(hashlib.sha256((msg + '.').encode()).digest(), "big") % n)
```

A 14-character message splits into two 7-byte blocks, each smaller than the 64-bit modulus; encryption and decryption return the original text. The signature of the hash verifies, and it stops verifying if the message changes by even one character. (This toy uses a 64-bit modulus, which any laptop can factor in a fraction of a second; real keys use 2048 bits or more. It must **never** be used to protect real data.)

## 4.6.7 Data science connection

**Pseudonymizing identifiers.** A data team wants to share a table with a partner without revealing the raw record IDs, so it replaces each ID by its RSA encryption under a public key whose private key is kept by the data owner. Because the encryption is deterministic, the same ID always maps to the same token, so tables can still be *joined*. But is it safe?

We try it on **real** identifiers: the 300 artwork IDs of the Art Institute of Chicago data from Lecture 1.1 (file `ch01/data/aic_artwork_images.xlsx`). Imagine a museum sharing visitor statistics per artwork while hiding which artwork is which.

```python
art = pd.read_excel("../../ch01/data/aic_artwork_images.xlsx", sheet_name="images")
ids = art[["artwork_id"]].rename(columns={"artwork_id": "record_id"})
ids["token"] = pd.Series([pow(int(x), e, n) for x in ids.record_id], dtype=object)   # tokens exceed 2^63
print("first rows (id, token):", list(zip(ids.record_id[:2], ids.token[:2])))
print("same ID gives same token:", pow(int(ids.record_id[0]), e, n) == ids.token[0],
      "| distinct tokens:", ids.token.nunique(), "of", len(ids))
```

<!-- output: tokens -->
```text
first rows (id, token): [(28560, 4962534153084116254), (21023, 5454261246827989211)]
same ID gives same token: True | distinct tokens: 300 of 300
```

An attacker holding only the public key knows that the IDs are positive integers below 250,000 (the museum's IDs are public and all smaller than that). So the attacker can encrypt *every possible ID*, build a lookup table from token to ID, and invert the whole file without ever touching the private key:

```python
lookup = {pow(x, e, n): x for x in range(1, 250001)}          # attacker's table, public key only
recovered = ids.token.map(lookup)
print("IDs recovered by the dictionary attack:", int((recovered == ids.record_id).sum()), "of", len(ids))
print("size of the attacker's table:", len(lookup), "entries")
```

<!-- output: attack -->
```text
IDs recovered by the dictionary attack: 300 of 300
size of the attacker's table: 250000 entries
```

All 300 IDs are recovered, using only the public key and a table of 250,000 entries that takes seconds to build. The weakness is not in the number theory of RSA (Theorem 4.6.1 is correct) but in its *deterministic* use on a small space of possible messages. Real systems add random padding, so that the same message encrypts to a different ciphertext each time, which would also remove the joinability that the data team wanted. That is a genuine design trade-off, and it shows why "encrypting the ID" is not a substitute for a privacy design.

**Small messages and small exponents.** If $m^e < n$, no reduction takes place and the ciphertext is just the integer $m^e$:

```python
def icbrt(x):
    lo, hi = 0, 1 << ((x.bit_length() + 2) // 3 + 1)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if mid**3 <= x: lo = mid
        else: hi = mid - 1
    return lo

key3 = make_key(64, random.Random(3), e=3)                  # a 128-bit modulus with public exponent 3
m_small = int.from_bytes(b"YES", "big")
c3 = pow(m_small, 3, key3["n"])
print("modulus bits:", key3["n"].bit_length(), "| m^3 < n:", m_small**3 < key3["n"],
      "| recovered by an integer cube root:", icbrt(c3).to_bytes(3, "big"))
```

With $e = 3$ and a 128-bit modulus, the three-byte message $\texttt{YES}$ has $m^3 < n$ (no reduction mod $n$ happens), so an integer cube root recovers it immediately, with no private key. (With the 64-bit modulus above, $m^3$ would exceed $n$ and this particular attack would not apply.) (This is why unpadded RSA with small $e$ is unsafe for short messages.)

**How hard is factoring?** For a modulus $n = pq$, trial division finds the smaller prime after about $p/2$ trials of odd divisors, so the work doubles with every extra bit. We count the trial divisions needed for random primes of $b$ bits.

```python
rng2 = random.Random(46)
rows = []
for bits in range(8, 27, 2):
    counts = []
    for _ in range(20):
        p, q = sorted([random_prime(bits, rng2), random_prime(bits, rng2)])
        N, trials, f = p * q, 0, 3
        while N % f:
            f += 2; trials += 1
        counts.append(trials)
    rows.append((bits, float(np.median(counts))))
fac = pd.DataFrame(rows, columns=["bits_per_prime", "median_trial_divisions"])
print(fac.to_string(index=False))

fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
ax[0].semilogy(fac.bits_per_prime, fac.median_trial_divisions, "o-", color="#C44E52", label="median trial divisions")
ax[0].semilogy(fac.bits_per_prime, 2.0**(fac.bits_per_prime - 2), "--", color="gray", label=r"$2^{b-2}$")
ax[0].set_xlabel("bits per prime"); ax[0].set_ylabel("trial divisions to factor n = pq"); ax[0].legend()
ax[0].set_title("Trial division: work doubles per bit")
ax[1].bar(["IDs recovered", "IDs not recovered"], [int((recovered == ids.record_id).sum()), int((recovered != ids.record_id).sum())],
          color=["#C44E52", "#55A868"])
ax[1].set_ylabel("number of artwork IDs"); ax[1].set_title("Dictionary attack on deterministic tokens")
plt.tight_layout(); plt.savefig("../figures/fig_4_6_rsa.png", dpi=130)
```

![Figure 4.6](figures/fig_4_6_rsa.png)

*Figure 4.6. Left: the number of trial divisions needed to factor $n = pq$ grows by a factor of about 2 for each extra bit of the smaller prime (log scale). Right: results of the dictionary attack on the deterministic tokens.*

**Reading the result.** Trial division becomes infeasible quickly, which supports the intuition behind RSA, but note two cautions. First, the best factoring algorithms are far faster than trial division, so key sizes are chosen against those algorithms, not against this one. Second, the dictionary attack needed *no* factoring at all: the real risk is often in how a cipher is used, not in the mathematics of the cipher. (The keys and the primes in the factoring experiment come from a seeded random generator, so the counts are reproducible; the identifiers are real.)

**Looking ahead.** In Module 5 we turn from linear to polynomial congruences, which will lead us to quadratic residues and to the law of quadratic reciprocity.

## 4.6.8 Exercises

### Quick Check

1. Which key is published in RSA, and which is kept secret?
2. For $p = 3$ and $q = 11$ find $n$ and $\varphi(n)$.
3. Is $e = 5$ a valid public exponent when $\varphi(n) = 40$?
4. True or false: RSA encryption of the same message with the same key always produces the same ciphertext.

### Basic Practice

5. For $p = 11$, $q = 13$, $e = 7$: find $n$, $\varphi(n)$, and $d$ (note $7\cdot 103 = 721 = 6\cdot 120 + 1$). Encrypt $m = 9$ and decrypt your answer.
6. For $p = 7$, $q = 11$, $e = 7$: find $d$ and encrypt $m = 2$.
7. A public key is $(n, e) = (91, 5)$. Factor $n$, find $\varphi(n)$ and the private key $d$.
8. For the key of Example 4.6.1 sign $m = 4$ and verify the signature.

### Intermediate Practice

9. Prove, as a two-column proof, that if $n = pq$ with distinct primes $p, q$ and $ed \equiv 1 \pmod{\operatorname{lcm}(p-1, q-1)}$, then $m^{ed} \equiv m \pmod n$ for all $m$. (So the smaller modulus $\operatorname{lcm}(p-1, q-1)$ also works.)
10. Prove that $\gcd(e, \varphi(n)) = 1$ is necessary: if $\gcd(e, \varphi(n)) > 1$, show that encryption is not one-to-one on units modulo $n$ (there are two units with the same $e$-th power).
11. Prove that the signature scheme cannot be forged by multiplication of signatures in the following sense: if $s_1, s_2$ are signatures of $m_1, m_2$, then $s_1s_2 \bmod n$ is a signature of $m_1m_2 \bmod n$. (This property is a weakness; explain why hashing helps.)
12. Prove that if $n = pq$ and an attacker finds an $m \not\equiv 0$ with $m^2 \equiv 1 \pmod n$ and $m \not\equiv \pm 1 \pmod n$, then $\gcd(m - 1, n)$ is a nontrivial factor of $n$.

### Conceptual Understanding

13. **Valid or invalid?** "RSA is secure because $n$ is large." Evaluate the claim using the dictionary attack.
14. **Counterexample or proof?** "If $p = q$ then RSA with $n = p^2$ still works for every message $m$." Test $p = 3$, $e = 5$ with a suitable $d$, and decide.
15. **Is it true?** "Anyone who can compute $d$ from $(n, e)$ can factor $n$." Argue using Theorem 4.6.2 and the relation $ed \equiv 1 \pmod{\varphi(n)}$.
16. **Is it true?** "If the same message is sent to three different people with pairwise coprime moduli $n_1, n_2, n_3$ and the same $e = 3$, nothing leaks." Think about the CRT.

### Python Practice

17. Generate a toy 64-bit RSA key with `make_key(32, random.Random(5))` and encrypt/decrypt the text "Hello, number theory". How many 7-byte blocks are needed?
18. Verify Theorem 4.6.1 exhaustively for all keys with $p, q$ odd primes below 30, $p < q$, using the smallest valid $e > 1$. Count the keys and the messages tested.
19. Factor $n = 8051$ and $n = 10403$ by Fermat's method (look for $a \ge \lceil\sqrt n\rceil$ with $a^2 - n$ a perfect square), and compare the number of steps with trial division. When is Fermat's method fast?
20. Rebuild the dictionary attack for IDs of 4 digits and for 8 digits (only for a random sample of 1,000 candidates in the 8-digit case, extrapolating the time) and report how the attack cost grows.

### Visualization Practice

21. Plot the ciphertexts $c = m^3 \bmod 55$ for $m = 0, \dots, 54$ and describe the pattern. Is the map one-to-one?

### Challenge

22. Prove that if $n = pq$ with $q = p + 2$ (twin primes), then Fermat's method factors $n$ in the very first step. (Write $n = a^2 - b^2$ with $a = (p+q)/2$ and $b = (q-p)/2$.)
23. Prove that for $n = pq$ the number of messages $m$ with $0 \le m < n$ and $m^e \equiv m \pmod n$ (the "unconcealed" messages) is $(1 + \gcd(e - 1, p - 1))(1 + \gcd(e - 1, q - 1))$.

### Hints and Solutions

```{admonition} Solutions to Quick Check
:class: dropdown
1. The public key $(n, e)$ is published; the private key $d$ is secret.
2. $n = 33$, $\varphi(n) = 2\cdot 10 = 20$.
3. No: $\gcd(5, 40) = 5$.
4. True (textbook RSA is deterministic).
```

```{admonition} Solutions to Basic Practice
:class: dropdown
5. $n = 143$, $\varphi = 120$, $d = 103$. $9^7 \bmod 143$: $9^2 = 81$, $9^4 = 6561 \equiv 6561 - 45\cdot 143 = 6561 - 6435 = 126$, $9^6 = 126\cdot 81 = 10206 \equiv 10206 - 71\cdot 143 = 10206 - 10153 = 53$, $9^7 \equiv 53\cdot 9 = 477 \equiv 477 - 3\cdot 143 = 48$. So $c = 48$. Decrypting $48^{103} \bmod 143$ returns 9 (check by computer).
6. $\varphi(77) = 60$ and $\gcd(7, 60) = 1$; $7\cdot 43 = 301 = 5\cdot 60 + 1$, so $d = 43$. $2^7 = 128 \equiv 51 \pmod{77}$.
7. $91 = 7\cdot 13$, $\varphi = 72$; $5d \equiv 1 \pmod{72}$: $5\cdot 29 = 145 = 2\cdot 72 + 1$, so $d = 29$.
8. $s = 4^{27} \bmod 55$. Modulo 5: $4 \equiv -1$, $s \equiv -1 = 4$. Modulo 11: $4^{5} = 1024 \equiv 1$, so $4^{27} = 4^{25}\cdot 4^2 \equiv 16 \equiv 5$. So $s \equiv 4 \pmod 5$, $s \equiv 5 \pmod{11}$, giving $s = 49$. Verify $49^3 \bmod 55$: $49 \equiv -6$, $(-6)^3 = -216 \equiv -216 + 220 = 4$. ✓
```

```{admonition} Solutions to Intermediate Practice
:class: dropdown
9. Same proof as Theorem 4.6.1: $ed = 1 + k\cdot\operatorname{lcm}(p-1, q-1)$, and $p - 1$ divides $\operatorname{lcm}$, so $m^{p-1} \equiv 1$ still gives $m^{ed} \equiv m \pmod p$; likewise for $q$.
10. If $g = \gcd(e, \varphi(n)) > 1$, the units modulo $p$ have an element $u$ of order $g'$ dividing $g$ with $g' > 1$ (Lecture 6.5 for existence); then $u^e = 1 = 1^e$ with $u \ne 1$.
11. $(m_1^d)(m_2^d) = (m_1m_2)^d$. Hashing breaks the multiplicative structure: $H(m_1)H(m_2) \ne H(m_1m_2)$ in general.
12. $n \mid (m - 1)(m + 1)$ but $n \nmid m - 1$ and $n \nmid m + 1$, so $\gcd(m - 1, n)$ is a divisor of $n$ other than $1$ and $n$.
```

```{admonition} Solutions to Conceptual Understanding
:class: dropdown
13. Invalid. The dictionary attack recovered all IDs with a large modulus: security depends on the use (padding, size of the message space), not on $n$ alone.
14. False. Take $p = 3$, $n = 9$, $\varphi(9) = 6$, $e = 5$, so $d = 5$ ($5\cdot 5 = 25 \equiv 1 \pmod 6$). For $m = 3$: $3^5 = 243 \equiv 0 \pmod 9$, and then $0^5 = 0 \ne 3$. The proof of Theorem 4.6.1 needs *distinct* primes: for $n = p^2$ messages divisible by $p$ are not recovered.
15. True. If $d$ is known then $ed - 1$ is a multiple of $\varphi(n)$, and there is a standard randomized method that turns such a multiple into a factorization of $n$ (it finds a non-trivial square root of 1, as in Exercise 12); I do not prove that method here. If $\varphi(n)$ itself is known, Theorem 4.6.2 factors $n$ at once.
16. False. The three ciphertexts $c_i \equiv m^3 \pmod{n_i}$ determine $m^3$ modulo $n_1n_2n_3$ by the CRT, and since $m < n_i$ we have $m^3 < n_1n_2n_3$, so $m^3$ is recovered exactly and $m$ is its integer cube root. (This is known as Håstad's broadcast attack; I have only sketched it here.)
```

```{admonition} Hints for Python, Visualization, and Challenge problems
:class: dropdown
**17.** The text has 20 bytes, so $\lceil 20/7 \rceil = 3$ blocks of 7 bytes.

**18.** Loop over prime pairs, find the smallest $e > 1$ with `math.gcd(e, phi) == 1`, and test every $m$; report both counts.

**19.** Start from $a = \lceil\sqrt n\rceil$ and increase until $a^2 - n$ is a perfect square. Fast when $p$ and $q$ are close together.

**20.** The table has $9\times 10^{d-1}$ entries for $d$-digit IDs, so the attack cost is multiplied by 10 for each extra digit.

**21.** The map is one-to-one on all of $0, \dots, 54$ (Theorem 4.6.1: $m \mapsto m^3$ has inverse $m \mapsto m^{27}$).

**22.** $n = pq = a^2 - b^2$ with $a = (p+q)/2$ and $b = (q-p)/2$. If $q - p = 2$, then $b = 1$ and $a = \lceil\sqrt n\rceil$ (since $a^2 = n + 1$).

**23.** $m^e \equiv m \pmod p$ has $1 + \gcd(e - 1, p - 1)$ solutions modulo $p$ (the solution $0$ plus the $\gcd$-many solutions of $m^{e-1} \equiv 1$, using a primitive root, Lecture 6.5); combine with the CRT.
```

## 4.6.9 Summary

A public-key cryptosystem lets anyone encrypt with a published key while only the owner can decrypt. In **RSA**, $n = pq$, $e$ is coprime to $\varphi(n)$, and $d$ is the inverse of $e$ modulo $\varphi(n)$; encryption is $c = m^e \bmod n$ and decryption is $m = c^d \bmod n$. The proof that $(m^e)^d \equiv m$ for **every** $m$ uses Fermat's Little Theorem modulo each prime and the CRT, so it also covers messages divisible by $p$ or $q$. Signatures reverse the roles of the keys, and knowing $\varphi(n)$ is equivalent to knowing the factors of $n$. On 300 real museum artwork IDs, a deterministic encryption was undone completely (300 of 300 recovered) by an attacker who used only the public key, which shows that the mathematical correctness of RSA is not the same as the security of a system built with it.

```{admonition} Say it out loud
:class: note
In 60 seconds, explain to a classmate why RSA decryption returns the original message even when the message shares a factor with $n$. Use the phrase "modulo each prime" and the Chinese Remainder Theorem.
```

*Parallel reading:* Burton, *Elementary Number Theory*, Chapter 10 (Introduction to Cryptography), especially the section "From Caesar Cipher to Public Key Cryptography"; Rosen, *Elementary Number Theory and Its Applications*, Section 7.3 (Exponentiation Ciphers) and Section 7.4 (Public-Key Cryptography). Original sources: R. Rivest, A. Shamir, and L. Adleman, "A Method for Obtaining Digital Signatures and Public-Key Cryptosystems," *Communications of the ACM* 21(2), 1978, pp. 120–126; W. Diffie and M. Hellman, "New Directions in Cryptography," *IEEE Transactions on Information Theory*, 1976.
