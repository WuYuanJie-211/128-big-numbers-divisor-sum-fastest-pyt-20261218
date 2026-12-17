# 128 Big Numbers Divisor Sum: Fastest Python

[![make.fun competition](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![rank](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/WuYuanJie-211/128-big-numbers-divisor-sum-fastest-pyt-20261218/rank.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![reward](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/WuYuanJie-211/128-big-numbers-divisor-sum-fastest-pyt-20261218/reward.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)

`main.py` reads the case from `/input/<id>.in` (or stdin for local runs):
first line `N`, then `N` integers `X`. It writes `sigma(X)`, the sum of
all positive divisors of each `X`, one per line to `/output/<id>.out`.

Method: trial division by the primes below 1000, a deterministic
Miller-Rabin test (the seven bases proven for every integer below 2^64),
Brent's Pollard rho with a batched gcd and a fresh constant whenever a
cycle closes without a factor, an exact integer square-root split for
squares, and the product of `(p^(e+1) - 1) / (p - 1)` over the prime
powers. Repeated inputs reuse a cached answer.
