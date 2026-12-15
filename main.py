import os
import sys
from math import gcd, isqrt


def _primes_below(limit):
    sieve = bytearray(b"\x01") * limit
    sieve[0:2] = b"\x00\x00"
    for i in range(2, isqrt(limit) + 1):
        if sieve[i]:
            sieve[i * i:limit:i] = b"\x00" * ((limit - 1 - i * i) // i + 1)
    return [i for i in range(limit) if sieve[i]]


_SMALL = _primes_below(1000)
_BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


_PRIME_MEMO = {}


def _is_prime(n):
    # Memoised: the same large prime can recur as a factor of
    # several inputs, and Miller-Rabin is the priciest test here.
    hit = _PRIME_MEMO.get(n)
    if hit is not None:
        return hit
    result = _is_prime_uncached(n)
    _PRIME_MEMO[n] = result
    return result


def _is_prime_uncached(n):
    if n < 2:
        return False
    for p in _SMALL:
        if p * p > n:
            return True
        if n % p == 0:
            return n == p
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    nm1 = n - 1
    for a in _BASES:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == nm1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == nm1:
                break
        else:
            return False
    return True


def _brent(n, c):
    # Local bindings keep the hot loop fast; the batch gcd every
    # 128 steps is what makes Brent cheap on hard semiprimes.
    _gcd = gcd
    y = 2
    r = 1
    q = 1
    g = 1
    x = ys = 0
    m = 128
    while g == 1:
        x = y
        for _ in range(r):
            y = (y * y + c) % n
        k = 0
        while k < r and g == 1:
            ys = y
            for _ in range(min(m, r - k)):
                y = (y * y + c) % n
                q = q * (x - y) % n
            g = _gcd(q, n)
            k += m
        r <<= 1
    if g == n:
        while True:
            ys = (ys * ys + c) % n
            g = gcd(x - ys, n)
            if g > 1:
                break
    return g


def _split(n):
    c = 1
    while True:
        d = _brent(n, c)
        if 1 < d < n:
            return d
        c += 1


def _factor(n, out):
    if n == 1:
        return
    if _is_prime(n):
        out[n] = out.get(n, 0) + 1
        return
    r = isqrt(n)
    if r * r == n:
        sub = {}
        _factor(r, sub)
        for p, e in sub.items():
            out[p] = out.get(p, 0) + 2 * e
        return
    d = _split(n)
    _factor(d, out)
    _factor(n // d, out)


def _sigma(x, cache):
    hit = cache.get(x)
    if hit is not None:
        return hit
    n = x
    fac = {}
    for p in _SMALL:
        if p * p > n:
            break
        while n % p == 0:
            fac[p] = fac.get(p, 0) + 1
            n //= p
    if n > 1:
        _factor(n, fac)
    total = 1
    for p, e in fac.items():
        total *= (pow(p, e + 1) - 1) // (p - 1)
    cache[x] = total
    return total


def _solve(data):
    nums = [int(t) for t in data.split()]
    if not nums:
        return ""
    count = nums[0]
    xs = nums[1:1 + count]
    cache = {}
    return "".join(str(_sigma(x, cache)) + "\n" for x in xs)


def main():
    if len(sys.argv) >= 3:
        with open(sys.argv[1], "rb") as fh:
            data = fh.read()
        out = _solve(data)
        with open(sys.argv[2], "w") as fh:
            fh.write(out)
        return
    names = []
    if os.path.isdir("/input"):
        names = [n for n in os.listdir("/input") if n.endswith(".in")]
    if names:
        name = sorted(names)[0]
        with open(os.path.join("/input", name), "rb") as fh:
            data = fh.read()
        out = _solve(data)
        path = os.path.join("/output", name[:-3] + ".out")
        with open(path, "w") as fh:
            fh.write(out)
        try:
            os.chmod(path, 0o644)
        except OSError:
            pass
    else:
        sys.stdout.write(_solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
