"""Independent checks for the physical-clock/spectral-flow verdict.

Run: python3 verify_clock_and_paths.py
Only numpy is used. Matrix sizes are 2 or 4; no experimental data are fitted.
"""
import numpy as np

I2 = np.eye(2, dtype=complex)
sx = np.array([[0, 1], [1, 0]], dtype=complex)
sz = np.diag([1, -1]).astype(complex)


def neg_count(a):
    return int(np.sum(np.linalg.eigvalsh(a) < -1e-10))


def endpoint_sf(a0, a1):
    """Finite, invertible endpoints: SF = n_-(A0)-n_-(A1)."""
    assert min(abs(np.linalg.eigvalsh(a0))) > 1e-8
    assert min(abs(np.linalg.eigvalsh(a1))) > 1e-8
    return neg_count(a0) - neg_count(a1)


print("=== NET SPECTRAL FLOW, REVERSAL, REPARAMETRIZATION ===")
A0, A1 = np.diag([-1.0, 2.0]), np.diag([1.0, 2.0])
print("A: eigenvalues at start/end:", np.linalg.eigvalsh(A0), np.linalg.eigvalsh(A1))
print("SF(A) =", endpoint_sf(A0, A1), "; SF(reverse A) =", endpoint_sf(A1, A0),
      "; SF(A then reverse A) =", endpoint_sf(A0, A1) + endpoint_sf(A1, A0))
for name, ts in [("linear", np.linspace(-1, 1, 401)),
                 ("cubic", (np.linspace(0, 1, 401)*2-1)**3),
                 ("cosine", -np.cos(np.linspace(0, np.pi, 401)))]:
    vals = np.array([np.linalg.eigvalsh(np.diag([t, 2.0])) for t in ts])
    crossings = int(np.sum((vals[:-1, 0] < 0) & (vals[1:, 0] >= 0)))
    print(f"A with {name:6s} parametrization: upward crossings={crossings}, endpoint SF={endpoint_sf(A0,A1)}")
assert endpoint_sf(A0, A1) == 1 and endpoint_sf(A1, A0) == -1

print("\n=== A SYMMETRIC SPECTRUM DOES NOT COUNT UNSIGNED CROSSINGS ===")
B0, B1 = -sx, sx
anti = max(np.max(np.abs(sz @ (t*sx) + (t*sx) @ sz)) for t in np.linspace(-1,1,101))
sym = max(np.max(np.abs(np.sort(np.linalg.eigvalsh(t*sx)) -
                          np.array([-abs(t),abs(t)]))) for t in np.linspace(-1,1,101))
print("max |Gamma B+B Gamma| =", anti)
print("max deviation from +/-|t| =", sym)
print("B'(0) eigenvalues (crossing form) =", np.linalg.eigvalsh(sx), "; signature = 0")
print("Analytic branches +t and -t cross in opposite directions: net SF(B) =", endpoint_sf(B0,B1))
print("Raw number of analytic branches through zero = 2; unsigned count is not |SF|.")
assert endpoint_sf(B0, B1) == 0

print("\n=== HOLONOMY IS PARITY MEMORY, NOT AN IRREVERSIBLE COUNTER ===")
for linking in [1, 3, -1]:
    sign = int((-1)**linking)
    print(f"w=0, Lk={linking:2d}: transport sign {sign:+d}; after two loops {sign**2:+d}")
print("Lk=1 and Lk=3 have the same transported sign; two traversals erase the sign.")

print("\n=== REST DIRAC OPERATOR: STATE-DEPENDENT ZITTERBEWEGUNG ===")
Z2 = np.zeros((2,2), dtype=complex)
beta = np.block([[I2,Z2],[Z2,-I2]])
alpha = np.block([[Z2,sx],[sx,Z2]])
H = beta.copy()  # p=0, E=hbar=1
Pplus = (np.eye(4)+beta)/2
print("eigenvalues(alpha) =", np.linalg.eigvalsh(alpha))
print("max |[H,alpha]-2H alpha| =", np.max(np.abs(H@alpha-alpha@H-2*H@alpha)),
      "; max |[H,alpha]| =", np.max(np.abs(H@alpha-alpha@H)))
print("max |P+ alpha P+| =", np.max(np.abs(Pplus@alpha@Pplus)),
      "(positive-rest-sector oscillatory velocity expectation is absent)")
evals, U = np.linalg.eigh(H)
def evolve(op,t):
    phase = np.exp(1j*evals*t)
    Ut = (U*phase)@U.conj().T  # exp(+i H t)
    return Ut@op@Ut.conj().T

def alpha_closed(t):
    return np.cos(2*t)*alpha + 1j*np.sin(2*t)*H@alpha

errs = [np.max(np.abs(evolve(alpha,t)-alpha_closed(t))) for t in np.linspace(0,2*np.pi,81)]
pp_err = max(np.max(np.abs(Pplus@evolve(alpha,t)@Pplus)) for t in np.linspace(0,2*np.pi,81))
print("max |alpha(t)-[cos(2t)alpha+i sin(2t)H alpha]| =", max(errs))
print("max |P+ alpha(t) P+| over a full cycle =", pp_err)
up = np.array([1,0,0,0], dtype=complex)
down = np.array([0,0,0,1], dtype=complex)  # alpha^1 couples components 0 <-> 3
mixed = (up+down)/np.sqrt(2)
ts = np.linspace(0,2*np.pi,81)
obs = np.array([np.real(mixed.conj()@evolve(alpha,t)@mixed) for t in ts])
print("mixed +/- state: max |<alpha(t)>-cos(2t)| =", np.max(np.abs(obs-np.cos(2*ts))))
print("alpha(t) period = pi in E=hbar=1 units, angular frequency 2E/hbar; existence depends on +/- overlap.")
assert max(errs) < 1e-12 and pp_err < 1e-12
assert np.max(np.abs(obs-np.cos(2*ts))) < 1e-12

print("\n=== NUMERICAL SCALE ONLY (NOT A MEASURED ELECTRON TICK) ===")
mass = 9.1093837015e-31       # kg, CODATA-2018 input
c = 299792458.0              # m/s, exact SI
h = 6.62607015e-34           # J s, exact SI
hbar = h/(2*np.pi)
E = mass*c*c
omega = 2*E/hbar
print("input electron mass [kg] =", mass)
print("m c^2 [J] = %.12e" % E)
print("2 m c^2/hbar [radian/s] = %.12e" % omega)
print("(2 m c^2/hbar)/(2 pi) [cycles/s] = %.12e" % (omega/(2*np.pi)))
print("2 pi/omega [s] = %.12e" % (2*np.pi/omega))
print("These constants imply only a characteristic scale. No knot-to-alpha(t) dynamics or tick observable is defined.")
