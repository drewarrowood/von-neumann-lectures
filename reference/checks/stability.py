"""Explicit scheme for u_t = u_xx on [0,1], u=0 at both ends.
u_j^{n+1} = u_j^n + r (u_{j+1}^n - 2 u_j^n + u_{j-1}^n),  r = k / h^2.
A Fourier mode e^{i j theta} is multiplied each step by g = 1 - 4 r sin^2(theta/2).
|g| <= 1 for every theta exactly when r <= 1/2."""
import math
J = 20                      # interior points 1..J-1, h = 1/J
h = 1.0 / J
for r in (0.40, 0.50, 0.55):
    u = [math.sin(math.pi * j * h) + 1e-12 * (-1) ** j for j in range(J + 1)]
    u[0] = u[J] = 0.0
    for n in range(200):
        u = [0.0] + [u[j] + r * (u[j+1] - 2*u[j] + u[j-1]) for j in range(1, J)] + [0.0]
    gmax = max(abs(1 - 4 * r * math.sin(m * math.pi * h / 2) ** 2) for m in range(1, J))
    print(f"r = {r:.2f}  max|g| = {gmax:.4f}  max|u| after 200 steps = {max(abs(x) for x in u):.3e}")
