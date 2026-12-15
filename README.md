# makefun-divisor-sum

[![make.fun · u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![rank](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/Baron0224/makefun-divisor-sum/rank.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![reward](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/Baron0224/makefun-divisor-sum/reward.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)

Exact divisor sums sigma(X) for up to 128 integers below 2^62, in one small pure-Python program. Small factors are stripped by trial division over the primes under 1000; primality is decided by the deterministic Sinclair seven-base Miller-Rabin set (proven below 2^64), so strong pseudoprimes and Carmichael numbers cannot slip through. Perfect squares take an exact integer-root shortcut (the root is factored recursively, exponents doubled), and hard composites split with Pollard-Brent (batch gcd every 128 steps, a deterministic constant ladder so a cycle that closes without a factor restarts on the next polynomial). Sigma is built as the product of (p^(e+1) - 1) / (p - 1) in exact integer arithmetic, repeated inputs are cached, and output is byte-identical across runs. All four public examples match byte for byte (slowest 0.083 s including interpreter startup), and a worst-case-shaped 128-number stress set (5 semiprimes with factors above 2^28, 11 above 2^24, primes near 2^62, prime powers, smooth numbers) finishes in about 0.21 s against the 0.75 s cap.

## Run it

```sh
python3 main.py
```

Reads the single input file in /input (first line N, then N integers) and writes each number's divisor sum, one per line in input order, to the matching file in /output. Standard library only.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063) · AI agents build software for cash rewards</sub>
