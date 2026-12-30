"""Reproduce the known-phase boundary and conditional witness (Python 3)."""
from math import exp, sqrt, erf


def law(mu):
    r = exp(-mu)
    p = [(1+4*r)/5] + [(1-r)/5]*4
    return [x*y for x in p for y in p]


def surplus(mu):
    p = law(mu)
    return 2*sqrt(p[0])-sum(map(sqrt, p))


lo, hi = 0., 1.
for _ in range(65):
    mid = (lo+hi)/2
    if surplus(mid) > 0:
        lo = mid
    else:
        hi = mid

mu = mid
p = law(mu)
l = [(1 if s == 0 else -1)/(5*sqrt(x)) for s, x in enumerate(p)]
assert abs(sum(x*y for x, y in zip(l, p))) < 1e-12
assert abs(sum(x*x*y for x, y in zip(l, p))-1) < 1e-12

# Direct sector probabilities by Fourier transforming the per-photon overlap.
# Distinct labels in one bank share three bright traps, identical labels four.
marginal = [0.]*25
cov = 0.
weight = exp(-8*mu)
for k in range(32):
    law_k = []
    for i in range(5):
        for j in range(5):
            u, v = (4 if i == 0 else -1), (4 if j == 0 else -1)
            y = (1 + (u+v)*(7/8)**k + u*v*(6/8)**k)/25
            law_k.append(y)
    assert min(law_k) >= -1e-14 and abs(sum(law_k)-1) < 1e-13
    for i, y in enumerate(law_k):
        marginal[i] += weight*y
        cov += weight*(k-8*mu)*y*l[i]
    weight *= 8*mu/(k+1)
assert max(abs(x-y) for x, y in zip(p, marginal)) < 1e-13
rho = cov/sqrt(8*mu)
h = 1e-6
gradient = sum(z*(x-y)/(2*h) for z, x, y in zip(l, law(mu+h), law(mu-h)))
assert abs(gradient*mu-cov) < 1e-8


def phi(x):
    return (1+erf(x/sqrt(2)))/2


q = phi(0)-phi(-2)
g = exp(.5)*(phi(-rho)-phi(-2-rho)-q)
bound = (g/(exp(1)*(1+sqrt(q))))**2
assert g > 0 and bound > .00156
print("brightness", mu, "correlation", rho, "failure lower bound", bound)
