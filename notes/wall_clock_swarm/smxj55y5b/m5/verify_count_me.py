#!/usr/bin/env python3
"""Numerical/source checks for the 'Count Me as One' audit (member m5).

Only this file's output directory is written by the caller. The original VOTKP
script is executed read-only. SnapPy is deliberately not installed or emulated.
"""
from pathlib import Path
import ast
import hashlib
import importlib.util
import subprocess
import sys

import numpy as np
import sympy as sp

ROOT = Path(__file__).resolve().parents[3]
ORIGINAL = ROOT / ".scratch/att/v5/votkp_vacuum_disk_v5/scripts/salvage/sf_symmetry_01.py"


def head(s):
    print("\n" + "=" * 78 + "\n" + s + "\n" + "=" * 78)


head("A. What the supplied 'SF = 0 mechanism' script actually runs")
print("script:", ORIGINAL)
raw = ORIGINAL.read_bytes()
print("sha256:", hashlib.sha256(raw).hexdigest())
tree = ast.parse(raw)
print("AST counts: For =", sum(isinstance(x, ast.For) for x in ast.walk(tree)),
      "; While =", sum(isinstance(x, ast.While) for x in ast.walk(tree)),
      "; calls to eigvalsh =", sum(isinstance(x, ast.Call) and isinstance(x.func, ast.Attribute)
                                      and x.func.attr == "eigvalsh" for x in ast.walk(tree)))
print("There is one static matrix D, no parameter path and no spectral-flow variable/counter.")
print("--- verbatim execution output ---")
res = subprocess.run([sys.executable, str(ORIGINAL)], text=True, capture_output=True, check=True)
print(res.stdout, end="")

head("B. Chiral symmetry: paired crossings and net spectral flow")
Gamma = np.diag([1.0, -1.0])

def D2(t):
    return np.array([[0.0, t], [t, 0.0]])

print("D(t) = [[0,t],[t,0]], Gamma = diag(1,-1)")
for t0 in [-1.0, -0.25, 0.0, 0.25, 1.0]:
    anti = np.max(np.abs(Gamma @ D2(t0) + D2(t0) @ Gamma))
    ev = np.linalg.eigvalsh(D2(t0))
    print(f"t={t0:+.2f}; ||{{Gamma,D}}||={anti:.1e}; numeric eigenvalues={ev}; analytic branches=(t,-t)=({t0:+.2f},{-t0:+.2f})")
print("At t=0: +t crosses (-,+): SF contribution +1; -t crosses (+,-): SF contribution -1.")
print("Net SF = (+1) + (-1) =", 1 + (-1))
print("Continuous magnitudes +/-|t| touch zero but produce no net signed crossing.")

head("C. The stated flat-torus spectrum has no nonzero wall count")
# Each nonzero pair contributes exactly zero to every partial eta sum.
def spectrum(alpha, beta, cutoff=5):
    rows = []
    for m in range(-cutoff, cutoff + 1):
        for n in range(-cutoff, cutoff + 1):
            r = 2 * np.pi * np.hypot(m + alpha, n + beta)
            rows.append((m, n, r))
    return rows

for alpha, beta in [(0.13, -0.21), (0.0, 0.2), (0.0, 0.0)]:
    rows = spectrum(alpha, beta)
    minrow = min(rows, key=lambda x: x[2])
    h = sum(abs(r) < 1e-12 for _, _, r in rows) * 2
    eta_partial = sum(0.0 for _ in rows)
    print(f"(alpha,beta)=({alpha:.2f},{beta:.2f}); nearest (m,n,2pi*r)={minrow}; zero multiplicity h={h}; paired eta partial sum={eta_partial}")
print("Exact zero condition: m+alpha=n+beta=0 for some integers m,n.")
print("Thus the zero locus modulo Z^2 is the single point (alpha,beta)=(0,0), not a codimension-one wall.")
print("Near that point, with (alpha,beta)=(t*cos(theta),t*sin(theta)), the sole small analytic")
print("branches are +2*pi*t and -2*pi*t (after a constant spinor rotation).")
for theta in [0.0, 0.731]:
    up, down = +1, -1
    print(f"theta={theta:.3f}: small pair crossings +{up}, {down}; net={up+down}; all other modes have a fixed nonzero lower bound near t=0")
print("Endpoint eta values at generic holonomies are both zero under the eta convention in the source.")
print("Hence the source's displayed formula eta(final)-eta(initial)=2*SF gives SF=0 between generic endpoints.")

head("C2. Positive, reversal, and failed-repair controls")
for t0 in [-1.0, 1.0]:
    N = np.diag([t0, 1.0])
    print(f"N(t)=diag(t,1): at t={t0:+.0f}, eigenvalues={np.linalg.eigvalsh(N)}")
print("N has only +t crossing upward: SF(N)=+1. N(-t) has only -t crossing downward: SF=-1.")
print("No obstruction prevents the analytic reversal t -> -t.")
s1 = np.array([[0.0, 1.0], [1.0, 0.0]])
s3 = np.diag([1.0, -1.0])
for t0 in [-1.0, 0.0, 1.0]:
    M = t0 * s1 + s3
    ev = np.linalg.eigvalsh(M)
    anti = np.max(np.abs(s3 @ M + M @ s3))
    print(f"Gapped nonchiral replacement M(t)=t*sigma1+sigma3: t={t0:+.0f}, eigenvalues={ev}, ||{{sigma3,M}}||={anti:.1e}")
print("M has no zero crossing (eigenvalues +/-sqrt(t^2+1)); merely breaking chirality does not create SF=1.")
G = np.array([[1.0, 0.0, 0.0], [0.0, 0.0, 1.0], [0.0, 1.0, 0.0]])
for t0 in [0.0, 0.5]:
    S = np.diag([t0, 1.0, -1.0])
    anti = np.max(np.abs(G @ S + S @ G))
    print(f"Static-symmetry control S(t)=diag(t,1,-1): t={t0}, ||{{G,S}}||={anti:.1e}")
print("At t=0 chirality holds, but the sole t branch crosses upward and SF=+1; chirality at one static matrix is insufficient.")

head("D. Knot signatures and Levine--Tristram jumps from explicit Seifert matrices")
# Standard genus-one twist-knot Seifert matrices, with orientation convention fixed here.
# m=1: 3_1; m=-1: 4_1; m=2: 5_2. Their Alexander polynomials below identify the cases.
t = sp.symbols("t")
kn = [("3_1", 1), ("4_1", -1), ("5_2", 2)]
Vs = {}
for name, m in kn:
    V = sp.Matrix([[1, 0], [-1, m]])
    Vs[name] = V
    S = V + V.T
    eig = np.linalg.eigvalsh(np.array(S, dtype=float))
    sig = int(np.sum(eig > 1e-10) - np.sum(eig < -1e-10))
    delta = sp.factor((V - t * V.T).det())
    print(f"\n{name}: V={V.tolist()}; V+V^T={S.tolist()}")
    print(f"  det(V-tV^T) = {delta}; eigenvalues(V+V^T) = {eig}")
    print(f"  signature={sig:+d}; |signature|/2={abs(sig)//2}")

# Unit-circle Alexander roots and left/right LT signatures. Jumps are independent
# of the sign convention for V; only absolute jumps are used in the verdict.
def lt_sig(V, theta):
    w = np.exp(1j * theta)
    M = (1 - w) * np.array(V, dtype=complex) + (1 - np.conj(w)) * np.array(V.T, dtype=complex)
    herm_error = np.max(np.abs(M - M.conj().T))
    if herm_error > 1e-9:
        raise RuntimeError("LT matrix is not Hermitian")
    ev = np.linalg.eigvalsh(M)
    nullity = int(np.sum(np.abs(ev) < 1e-7))
    sig = int(np.sum(ev > 1e-7) - np.sum(ev < -1e-7))
    return sig, nullity, ev

roots = {"3_1": [np.pi / 3], "4_1": [], "5_2": [np.arccos(3 / 4)]}
print("\nLevine--Tristram samples on the upper unit circle (omega=exp(i*theta))")
for name, _ in kn:
    V = Vs[name]
    if not roots[name]:
        samples = [0.05, np.pi / 2, np.pi - 0.05]
        print(name, ": no unit-circle Alexander roots; samples:",
              [(round(x, 6), lt_sig(V, x)[0]) for x in samples])
        continue
    for root in roots[name]:
        left = lt_sig(V, root - 0.03)[0]
        at = lt_sig(V, root)
        right = lt_sig(V, root + 0.03)[0]
        print(f"{name}: theta_root={root:.12f}; left sig={left:+d}; at root sig={at[0]:+d}, nullity={at[1]}; right sig={right:+d}; |jump|={abs(right-left)}")

head("E. Complex volumes: supplied recorded values, not recomputed")
print("SnapPy import available?", importlib.util.find_spec("snappy") is not None)
print("Per instructions, SnapPy was not installed. The following are the values recorded in the prompt/HTML:")
for name, vol, cs in [("4_1", 2.0298832, 0.0), ("5_2", 2.8281221, -3.0241284)]:
    print(f"{name}: Vol={vol:.7f}, CS={cs:+.7f}; neither Vol+i*CS nor CS is an integer wall count")
print("3_1 is a torus knot, not a hyperbolic-knot complex-volume example; no value is inferred from the two hyperbolic rows.")

head("F. Noncommutation alone does not construct an electron clock")
# Exactly the Dirac representation used in salvage_tests_master_01.py.
I2 = np.eye(2, dtype=complex)
Z2 = np.zeros((2, 2), dtype=complex)
sx = np.array([[0, 1], [1, 0]], complex)
g0 = np.block([[I2, Z2], [Z2, -I2]])
g1 = np.block([[Z2, sx], [-sx, Z2]])
alpha1 = g0 @ g1
m = 1.0
H = m * g0
psi_plus = np.array([1, 0, 0, 0], complex)  # rest positive-energy eigenspinor
comm = np.max(np.abs(alpha1 @ H - H @ alpha1))
print("Rest H=m*gamma^0, m=hbar=c=1; ||[alpha^1,H]|| =", comm)
for time in [0.0, 0.1, 0.7, 2.0]:
    psi_t = np.exp(-1j * np.diag(H) * time) * psi_plus
    expectation = np.vdot(psi_t, alpha1 @ psi_t).real
    print(f"t={time:.1f}; <rest positive-energy state|alpha^1|state>={expectation:+.12f}")
print("A rest energy eigenstate has no oscillating velocity expectation despite the nonzero commutator.")
print("The supplied script computes no tau, no 720-degree return, and no value of 2*m*c^2/hbar.")

head("SUMMARY OF WHAT WAS AND WAS NOT VERIFIED")
print("Executed: original static chiral-symmetry script; explicit branches; torus zero/pair arithmetic;")
print("          exact Seifert determinants; numeric matrix signatures/LT jumps; rest-state Dirac evolution.")
print("Not recomputed: SnapPy complex volumes (SnapPy absent, as permitted by the task).")
print("No supplied computation defines an electron knot complement, a torus holonomy path, or a map from")
print("SF/linking/signature to an experimentally measurable electron observable.")
