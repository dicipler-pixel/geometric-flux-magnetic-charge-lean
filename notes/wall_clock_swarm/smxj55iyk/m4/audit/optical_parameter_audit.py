"""Parameter-domain test using the exact reflection/winding formulas in COLKNOT-A2/B."""
import numpy as np

lam = np.arange(380, 781, 1.0)
def film_r(N, dnm, nf):
    r01 = (1 - nf) / (1 + nf)
    r12 = (nf - N) / (nf + N)
    phase = np.exp(2j * (2 * np.pi * nf * dnm / lam))
    return (r01 + r12 * phase) / (1 + r01 * r12 * phase)

def W_closed(N, dnm, nf):
    r = film_r(np.full(lam.shape, N, complex), dnm, nf)
    ph = np.unwrap(np.angle(r))
    total = (-(ph[-1] - ph[0]) - np.angle(r[0] / r[-1])) / (2 * np.pi)
    return int(round(total)), total

print("Same constant substrate N; only film index nf and thickness d vary.")
print("N       nf    d(nm)  |r12|/|r01|  W_closed  unrounded-minus-integer")
for N in [1.8 + 0j, 3.0 + 0j]:
    for nf in [1.2, 1.5, 2.0]:
        r01 = abs((1 - nf) / (1 + nf))
        r12 = abs((nf - N) / (nf + N))
        for d in [250, 500, 1000]:
            w, raw = W_closed(N, d, nf)
            print(f"{N.real:.1f}+0j  {nf:.1f}  {d:5d}   {r12/r01:10.5f}  {w:5d}     {raw-w:+.3e}")
print("The output is not a function of an element label or (Z,A,spin,mass,charge,handedness);")
print("those data would first have to determine N, nf, d, and the spectral protocol.")
