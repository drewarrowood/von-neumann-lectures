"""Mean ergodic theorem in its smallest case: rotation x -> x + alpha (mod 1), alpha irrational.
For f(x) = exp(2 pi i k x), k != 0, the time average over N steps is
  exp(2 pi i k x) * (1/N) * (1 - w^N) / (1 - w),  w = exp(2 pi i k alpha),
so its size is at most 2 / (N |1 - w|) -> 0 = the space average of f."""
import cmath, math
alpha = math.sqrt(2) - 1
x = 0.3
for k in (1, 5):
    w = cmath.exp(2j * math.pi * k * alpha)
    for N in (10, 100, 1000, 10000):
        avg = sum(cmath.exp(2j * math.pi * k * (x + n * alpha)) for n in range(N)) / N
        print(f"k={k}  N={N:>5}  |time average| = {abs(avg):.2e}   bound 2/(N|1-w|) = {2/(N*abs(1-w)):.2e}")
