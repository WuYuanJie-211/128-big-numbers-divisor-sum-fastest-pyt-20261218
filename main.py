import os
import sys
from math import gcd, isqrt
P = []
_a = [1] * 1000
for i in range(2, 1000):
    if _a[i]:
        P.append(i)
        for j in range(i * i, 1000, i): _a[j] = 0
def pr(n):
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        a %= n
        if a == 0: continue
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1: break
        else:
            return False
    return True
def rh(n):
    c = 1
    while True:
        y = 2; r = 1; g = 1; ys = y; x = y
        while g == 1:
            x = y
            for _ in range(r): y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y; q = 1
                lim = min(256, r - k)
                for _ in range(lim // 8):
                    y = (y * y + c) % n; q *= x - y
                    y = (y * y + c) % n; q *= x - y
                    y = (y * y + c) % n; q *= x - y
                    y = (y * y + c) % n; q *= x - y
                    y = (y * y + c) % n; q *= x - y
                    y = (y * y + c) % n; q *= x - y
                    y = (y * y + c) % n; q *= x - y
                    y = (y * y + c) % n; q *= x - y
                    q %= n
                for _ in range(lim % 8):
                    y = (y * y + c) % n; q *= x - y
                g = gcd(q, n); k += 256
            r <<= 1
        if g == n:
            g = 1
            while g == 1: ys = (ys * ys + c) % n; g = gcd(x - ys, n)
            if g == n: c += 1; continue
        return g
def sg(x):
    if x <= 1: return 1
    fac = {}; n = x
    for p in P:
        if p * p > n: break
        if n % p == 0:
            e = 0
            while n % p == 0: n //= p; e += 1
            fac[p] = e
            if n == 1: break
    if n > 1:
        stack = [n]
        while stack:
            v = stack.pop()
            if v == 1: continue
            if v <= 10 ** 6:
                fac[v] = fac.get(v, 0) + 1
                continue
            s = isqrt(v)
            if s * s == v:
                stack += [s] * 2
                continue
            if pr(v):
                fac[v] = fac.get(v, 0) + 1
                continue
            r = round(v ** (1 / 3))
            while r * r * r > v: r -= 1
            while (r + 1) ** 3 <= v: r += 1
            if r * r * r == v:
                stack += [r] * 3
                continue
            d = rh(v)
            stack.append(d); stack.append(v // d)
    r = 1
    for p, e in fac.items(): r *= (pow(p, e + 1) - 1) // (p - 1)
    return r
_c = {}
def main():
    try: ns = [f for f in os.listdir("/input") if f.endswith(".in")]
    except OSError: ns = []
    if ns:
        nm = sorted(ns)[0]
        data = open("/input/" + nm, "rb").read()
        out = "/output/" + nm[:-3] + ".out"
    else:
        data = sys.stdin.buffer.read(); out = None
    a = data.split()
    if not a: return
    o = []
    for v in map(int, a[1:1 + int(a[0])]):
        r = _c.get(v)
        if r is None: r = sg(v); _c[v] = r
        o.append(str(r))
    t = "\n".join(o) + "\n"
    if out:
        os.makedirs("/output", exist_ok=True)
        open(out, "w").write(t)
        os.chmod(out, 0o644)
    else: sys.stdout.write(t)
main()
