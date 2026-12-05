"""Check the failure of distributivity in the lattice of subspaces of C^2 (spin-1/2),
using spin along z and x.  Subspaces are represented by orthonormal basis matrices
(columns); projections P = Q Q^dagger.

a = P_{x+} = span{(|up_z> + |down_z>)/sqrt2}
b = P_{z+} = span{|up_z>}
c = P_{z-} = span{|down_z>}
"""
import itertools
import numpy as np
from scipy.linalg import orth, null_space

TOL = 1e-10

def span(*vecs):
    M = np.column_stack(vecs) if vecs else np.zeros((2, 0))
    return orth(M, rcond=TOL) if M.size else np.zeros((2, 0), complex)

def proj(Q):
    return Q @ Q.conj().T if Q.shape[1] else np.zeros((2, 2), complex)

def join(A, B):          # closed linear span (finite dim: just the span)
    M = np.hstack([A, B])
    return orth(M, rcond=TOL) if M.shape[1] else M

def perp(A):             # orthogonal complement
    return null_space(A.conj().T, rcond=TOL) if A.shape[1] else np.eye(2, dtype=complex)

def meet(A, B):          # intersection = (A^perp v B^perp)^perp
    return perp(join(perp(A), perp(B)))

def dim(A): return A.shape[1]
def same(A, B): return np.allclose(proj(A), proj(B), atol=1e-9)

up = np.array([1, 0], complex); dn = np.array([0, 1], complex)
a = span((up + dn) / np.sqrt(2))   # x+
b = span(up)                       # z+
c = span(dn)                       # z-
ZERO = np.zeros((2, 0), complex)

lhs = meet(a, join(b, c))
rhs = join(meet(a, b), meet(a, c))
print("dims a,b,c:", dim(a), dim(b), dim(c))
print("b v c = C^2?            ", dim(join(b, c)) == 2)
print("LHS a ^ (b v c): dim", dim(lhs), "| equals a?", same(lhs, a))
print("a ^ b: dim", dim(meet(a, b)), "| a ^ c: dim", dim(meet(a, c)))
print("RHS (a^b) v (a^c): dim", dim(rhs), "| equals 0?", dim(rhs) == 0)
print("DISTRIBUTIVE LAW FAILS:", not same(lhs, rhs))
dual_l = join(a, meet(b, c)); dual_r = meet(join(a, b), join(a, c))
print("dual form: a v (b^c) dim", dim(dual_l), " vs (a v b)^(a v c) dim", dim(dual_r))

# Modular law L5 (if x <= z then x v (y ^ z) = (x v y) ^ z) and orthomodular law
# (if x <= y then y = x v (x' ^ y)) over a sample of subspaces of C^2.
rng = np.random.default_rng(0)
rays = [a, b, c, span(np.array([1, 1j]) / np.sqrt(2))] + \
       [span(rng.normal(size=2) + 1j * rng.normal(size=2)) for _ in range(6)]
els = [ZERO, np.eye(2, dtype=complex)] + rays
def leq(x, y): return same(meet(x, y), x)
mod_ok = all(same(join(x, meet(y, z)), meet(join(x, y), z))
             for x, y, z in itertools.product(els, repeat=3) if leq(x, z))
om_ok = all(same(y, join(x, meet(perp(x), y)))
            for x, y in itertools.product(els, repeat=2) if leq(x, y))
print("modular law holds on sample (%d elements):" % len(els), mod_ok)
print("orthomodular law holds on sample:", om_ok)

# Dimension function vs. a state's probabilities (cf. BvN 1936 sec. 11, D1-D2)
d_ok = dim(a) + dim(b) == dim(meet(a, b)) + dim(join(a, b))
print("dimension fn: d(a)+d(b) = d(a^b)+d(a v b)?", d_ok, "(1+1 = 0+2)")
psi = up
p = lambda X: float(np.real(psi.conj() @ proj(X) @ psi))
print("state |z+>: p(a)=%.2f p(b)=%.2f p(a^b)=%.2f p(a v b)=%.2f" % (p(a), p(b), p(meet(a, b)), p(join(a, b))))
print("  p(a)+p(b) = %.2f  vs  p(a^b)+p(a v b) = %.2f  -> a state is not a valuation on non-commuting pairs"
      % (p(a) + p(b), p(meet(a, b)) + p(join(a, b))))
print("|<z+|x+>|^2 =", round(abs(up.conj() @ ((up + dn) / np.sqrt(2)))**2, 6))
print("P_x+ and P_z+ commute?", np.allclose(proj(a) @ proj(b), proj(b) @ proj(a)))
