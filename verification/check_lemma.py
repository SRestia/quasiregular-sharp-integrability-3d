"""Checks for the pointwise lemma (section 3). Python 3.9+, NumPy, SymPy.
Part 1 verifies the algebraic identities symbolically. Part 2 searches numerically for a
violation of (3): N(Z,A) is affine in each free unit row, so the maximum over admissible Z is
approached by exact row-by-row maximisation. Part 2 is a sanity check, not a proof.
"""
import itertools
import numpy as np
import sympy as sp

# --- Part 1: identities -------------------------------------------------------
t, a, r, s = sp.symbols('t a r s')
z1, z2 = sp.symbols('z1 z2')
zero = lambda e: sp.simplify(sp.expand(e)) == 0
Q = 3 + z1*z2*t - (z1 + z2)*(1 + t)
u1, u2, u3 = 1 - z1, 1 - z2, 1 - t
con = z1**2 + z2**2 + t**2 - 3                      # constraint = 0
assert zero(Q - ((u1**2 + u2**2 + u3**2)/2 + t*u1*u2) + con/2)
v = z1 + z2
assert zero(2*t*Q - ((t*v - 1 - t)**2 + (t - 1)**2*(t**2 + 2*t - 1)) + t**2*con)
mu1, mu2, mu3 = s + r*a, r + s*a, a + s*r
B, J = 2*s - 2 + r*a/s, s*r*a
assert zero(mu3**2 - mu2**2 - (s**2 - 1)*(r**2 - a**2))
T = 2*s**2 + 4*s*r*a + r**2*a**2 + r**2 + a**2 - 1
assert zero(mu1**2 + mu2**2 + (s**2 - 1)*(1 - a**2) - T)
G = 2*(2*s - 1 + r*a/s)**2 - T
assert zero(G.subs(r, 1) - 2*((2*s - 1 + a/s)**2 - (s + a)**2))
assert zero(G.subs(r, s) - (1 - a)*(s - 1)*((5 + a)*s - 3 + a))
H = 3 - a - (1 + a)*r
assert zero(2*B + 1 - J - mu3 - ((r - 1)*H + (s - r)*(H + 1 + a - 2*a/s)))
assert zero(2*B + 1 - J - mu1 - (s - 1)*(3 - r*a*(1 + 2/s)))
assert zero(B + 1 - mu1 - (s - 1)*(1 - r*a/s))
d, p = sp.symbols('d p')
assert zero((2 + d)/(p - 1) - 2/p - d/(p - 3) + 2*(p*d - (p - 3))/(p*(p - 1)*(p - 3)))
print('identities OK')

# --- Part 2: numerical search -------------------------------------------------
rng = np.random.default_rng(20261222)


def cof(Z):
    return np.stack([np.cross(Z[1], Z[2]), np.cross(Z[2], Z[0]), np.cross(Z[0], Z[1])])


def N(Z, A):
    return .5*(np.sum((cof(Z) + Z)*A) - np.sum(Z*Z) - np.linalg.det(Z))


def unit(x):
    return x/np.linalg.norm(x)


def L(A, starts=3, sweeps=40):
    best, length = -9., np.linalg.norm(A, axis=1)
    for F in itertools.product((0, 1), repeat=3):
        if any(F[i] and length[i] > 1 for i in range(3)):
            continue
        for _ in range(1 if sum(F) >= 2 else starts):
            Z = np.array([A[i] if F[i] else unit(rng.normal(size=3)) for i in range(3)])
            for _ in range(sweeps):
                for i in range(3):
                    if not F[i]:
                        j, k = (i + 1) % 3, (i + 2) % 3
                        g = A[i] + np.cross(Z[j], A[k]) + np.cross(A[j], Z[k]) - np.cross(Z[j], Z[k])
                        if np.linalg.norm(g) > 1e-12:
                            Z[i] = unit(g)
            best = max(best, N(Z, A))
    return best


worst, count = 9., 1600
for n in range(count):
    U = np.linalg.qr(rng.normal(size=(3, 3)))[0]
    V = np.linalg.qr(rng.normal(size=(3, 3)))[0]
    if np.linalg.det(U)*np.linalg.det(V) < 0:
        U[:, 0] *= -1
    sv = np.sort(np.abs([rng.uniform(0, 1.2, 3), rng.uniform(0, 3, 3), np.exp(.8*rng.normal(size=3)),
                         1 + .05*rng.normal(size=3)][n % 4]))[::-1]
    A = U @ np.diag(sv) @ V.T
    det, top = np.prod(sv), sv[0]
    worst = min(worst, (det if top <= 1 else 2*top - 2 + det/top**2) - L(A))
print('matrices', count, 'smallest margin in (3): %.1e' % worst)
assert worst > -1e-9
