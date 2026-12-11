"""Audit the actual COLKNOT-B1 input and its Jones-only colour maps.

Run from audit/ with PYTHONPATH=.deps:. after installing database-knotinfo and
colour-science into .deps. This does not alter the extracted programme code.
"""
import collections
from importlib.metadata import version
import numpy as np
import database_knotinfo as dk
import cknot_common as C

print("database-knotinfo", version("database-knotinfo"),
      "colour-science", version("colour-science"),
      "numpy", np.__version__)
rows = []
for r in dk.link_list():
    try:
        cn = int(r["crossing_number"])
        vol = float(r["volume"])
        sig = int(r["signature"])
        det = int(r["determinant"])
    except (ValueError, TypeError):
        continue
    if cn > 12 or vol <= 0 or not r["jones_polynomial_vector"]:
        continue
    rows.append(r)

by_jones = collections.defaultdict(list)
for r in rows:
    by_jones[r["jones_polynomial_vector"]].append(r)
collisions = [v for v in by_jones.values() if len(v) > 1]
sig_collisions = [v for v in collisions if len({r["signature"] for r in v}) > 1]
print("B1 rows:", len(rows))
print("distinct Jones-vector strings:", len(by_jones))
print("Jones collision classes:", len(collisions))
print("rows in Jones collisions:", sum(map(len, collisions)))
print("collision classes having differing ordinary knot signatures:", len(sig_collisions))

included = {x["name"] for x in rows}
chosen = {r["name"]: r for r in rows if r["name"] in {"4_1", "11n_19", "5_2", "12n_475"}}
for name in ["4_1", "11n_19", "5_2", "12n_475"]:
    r = chosen[name]
    print(name, "CN", r["crossing_number"], "signature", r["signature"],
          "volume", r["volume"], "Jones", r["jones_polynomial_vector"])

th = 2 * np.pi * (C.LAM - 380) / 400.0
t = np.exp(1j * th)
def jones_string(r):
    v = eval(r["jones_polynomial_vector"])
    c = np.array(v[2:], float)
    return np.polyval(c[::-1], t) * t ** v[0]

def all_maps(V):
    den = V + 1
    den = np.where(np.abs(den) < 1e-9, 1e-9, den)
    G = (V - 1) / den
    aG = np.abs(G)
    return {
        "M1": np.minimum(aG**2, 1),
        "M2b": aG**2 / (1 + aG**2),
        "M3": np.abs(V) / np.max(np.abs(V), axis=1, keepdims=True),
        "M3b": np.abs(V) / (1 + np.abs(V)),
        "M4": 0.5 * (1 + G.imag / (1 + aG)),
        "M5": (np.angle(V) + np.pi) / (2 * np.pi),
        "M6": 0.5 * (1 + V.imag / (1 + np.abs(V))),
    }

for a, b in [("4_1", "11n_19"), ("5_2", "12n_475")]:
    V = np.stack([jones_string(chosen[a]), jones_string(chosen[b])])
    print("PAIR", a, b, "max |Jones(a)-Jones(b)| on 81 samples:", np.max(np.abs(V[0]-V[1])))
    for mirror, VV in [("forward", V), ("reversed", V[:, ::-1])]:
        for label, R in all_maps(VV).items():
            lab = C.Lab(R)
            print(" ", mirror, label, "max reflectance delta", np.max(np.abs(R[0]-R[1])),
                  "max Lab delta", np.max(np.abs(lab[0]-lab[1])))

for name in ["0_1", "3_1"]:
    hits = [r for r in dk.link_list() if r.get("name") == name]
    r = hits[0]
    print("FILTER CHECK", name, "volume", repr(r["volume"]),
          "signature", r["signature"], "included in B1", name in included)
