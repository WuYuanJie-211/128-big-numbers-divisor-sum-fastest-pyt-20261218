import os
import sys
from math import gcd, isqrt

P = []
_a = [1] * 1000
for _i in range(2, 1000):
    if _a[_i]:
        P.append(_i)
        for _j in range(_i * _i, 1000, _i):
            _a[_j] = 0


def prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho(n):
    if n % 2 == 0:
        return 2
    if n % 3 == 0:
        return 3
    _gcd = gcd
    c = 1
    while True:
        y = 2
        r = 1
        q = 1
        g = 1
        m = 128
        x = y
        ys = y
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                lim = r - k
                if lim > m:
                    lim = m
                for _ in range(lim):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = _gcd(q, n)
                k += m
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = _gcd(x - ys, n)
        if g != n:
            return g
        c += 1


def sigma(n):
    r = 1
    for p in P:
        if p * p > n:
            break
        if n % p == 0:
            e = 0
            while n % p == 0:
                n //= p
                e += 1
            r *= (pow(p, e + 1) - 1) // (p - 1)
            if n == 1:
                return r
    if n == 1:
        return r
    if prime(n):
        return r * (n + 1)
    counts = {}
    stack = [n]
    while stack:
        v = stack.pop()
        if v == 1:
            continue
        s = isqrt(v)
        if s * s == v:
            stack.append(s)
            stack.append(s)
            continue
        if prime(v):
            counts[v] = counts.get(v, 0) + 1
            continue
        d = rho(v)
        stack.append(d)
        stack.append(v // d)
    for p, e in counts.items():
        r *= (pow(p, e + 1) - 1) // (p - 1)
    return r


_cache = {}


def sigma_cached(n):
    v = _cache.get(n)
    if v is None:
        v = sigma(n)
        _cache[n] = v
    return v


def main():
    out = None
    try:
        names = [f for f in os.listdir("/input") if f.endswith(".in")]
    except OSError:
        names = []
    if names:
        name = sorted(names)[0]
        with open("/input/" + name, "rb") as f:
            data = f.read()
        out = "/output/" + name[:-3] + ".out"
    else:
        data = sys.stdin.buffer.read()
    a = data.split()
    if not a:
        return
    n = int(a[0])
    vals = [int(x) for x in a[1:1 + n]]
    txt = "\n".join(str(sigma_cached(v)) for v in vals)
    if txt:
        txt += "\n"
    if out:
        os.makedirs("/output", exist_ok=True)
        with open(out, "w") as f:
            f.write(txt)
        try:
            os.chmod(out, 0o644)
        except OSError:
            pass
    else:
        sys.stdout.write(txt)


main()
