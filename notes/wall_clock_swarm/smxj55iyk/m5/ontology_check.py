#!/usr/bin/env python3
"""Cross-source type/consistency checks for the peel--periodic-table thread.

Run from this member directory with: python3 ontology_check.py
Only reads the supplied repository. The numerical knot-signature convention is
(1-w)V + (1-conjugate(w))V^T, as stated by KnotInfo.
"""
from pathlib import Path
from collections import Counter
import re
import sympy as sp
from bs4 import BeautifulSoup

HERE = Path(__file__).resolve()
REPO = HERE.parents[3]
ATT = REPO / "attachments" / "our-chat-we-are-yjfr"
V1 = REPO / ".scratch" / "att" / "v1" / "votkp_vacuum_disk_v1"


def regular_signature(V, theta):
    """Signature away from walls; singular values are deliberately rejected."""
    V = sp.Matrix(V)
    w = sp.exp(sp.I * theta)
    H = sp.simplify((1 - w) * V + (1 - sp.conjugate(w)) * V.T)
    det = sp.simplify(H.det())
    tr = sp.simplify(H.trace())
    detf = complex(det.evalf(30))
    assert abs(detf.imag) < 1e-20 and abs(detf.real) > 1e-12, (theta, H, det)
    if detf.real < 0:
        return 0
    trf = complex(tr.evalf(30))
    assert abs(trf.imag) < 1e-20 and abs(trf.real) > 1e-12
    return 2 if trf.real > 0 else -2


def parsed_film_rows():
    text = (V1 / "outputs" / "colknot_a2.txt").read_text()
    rows = []
    pat = re.compile(
        r"^\s*([A-Z][a-z]?)\s+[-+0-9.]+\s+[-+0-9.]+i\s+"
        r"(?:True|False)\s+(\d+)\s+(\d+)\s+(\d+)\s+"
    )
    for line in text.splitlines():
        m = pat.match(line)
        if m:
            rows.append((m.group(1), *map(int, m.groups()[1:])))
    return rows


def html_statements():
    soup = BeautifulSoup((ATT / "votkp_vacuum_disk_v1 (3).html").read_text(), "html.parser")
    out = []
    for tag in soup.find_all(["p", "li"]):
        text = " ".join(tag.get_text(" ", strip=True).split())
        if ("The knots that assemble themselves" in text or
                "Result. Five of the six" in text or
                "The film winding is an integer" in text or
                "What is not yet joined" in text):
            out.append((tag.sourceline, text))
    return out


def main():
    print("CHECK 1: two incompatible electron/CN statements in the same source")
    lines = (ATT / "The_Dirac_Origin_v1.md").read_text().splitlines()
    for number in (219, 227, 244):
        print(f"  line {number}: {lines[number-1]}")
    assert "right-handed trefoil" in lines[218]
    assert "hydrogen, the electron, and the positron" in lines[243]
    print("  Standard knot fact: CN(right trefoil)=3; the only CN=0 knot is the unknot.")
    print("  No reconciliation mapping appears between these source lines.")

    print("\nCHECK 2: exact Levine--Tristram signature is not the claimed unit Dirac n")
    right_trefoil = sp.Matrix([[-1, 1], [0, -1]])
    t = sp.symbols("t")
    alexander = sp.factor((right_trefoil - t * right_trefoil.T).det())
    print(f"  Seifert matrix V={right_trefoil.tolist()}, det(V-t V^T)={alexander}")
    print("  Alexander unit-circle wall phases: theta=pi/3 and theta=5*pi/3.")
    for degrees in (30, 45, 60, 90, 180, 300):
        theta = sp.pi * sp.Rational(degrees, 180)
        if degrees == 60 or degrees == 300:
            print(f"  theta={degrees:3d} deg: wall (singular form; no regular signature)")
            continue
        sr = regular_signature(right_trefoil, theta)
        sl = regular_signature(-right_trefoil, theta)
        print(f"  theta={degrees:3d} deg: sigma(right)={sr:+d}, sigma(mirror)={sl:+d}")
    before = regular_signature(right_trefoil, sp.pi / 4)
    after = regular_signature(right_trefoil, sp.pi / 2)
    print(f"  Jump across simple wall pi/3: {before:+d} -> {after:+d}; Delta sigma={after-before:+d}.")
    print("  Thus a factor 1/2 is already needed to compare this with |Delta n|=1.")
    print("  Under the literal CN=0 assignment, all three knots are unknots:")
    print("    species       H     e-     e+")
    print("    sigma(-1)     0     0      0")
    print("    Lk(mu,K)     +1    +1     +1   (oriented meridian, for every knot)")
    print("  Optional NEW mirror-trefoil repair for e+, not present in the CN=0 assignment:")
    print("    sigma(-1): H=0, e-(right trefoil)=-2, e+(left trefoil)=+2")
    print("    This separates them only after externally assigning knot handedness.")

    print("\nCHECK 3: supplied optical integer does not rank the periodic table")
    rows = parsed_film_rows()
    assert len(rows) == 41, len(rows)
    names = [r[0] for r in rows]
    for column, thickness in ((1, 250), (2, 500), (3, 1000)):
        counts = Counter(r[column] for r in rows)
        print(f"  d={thickness:4d} nm: winding multiplicities {dict(sorted(counts.items()))}")
    print(f"  Contains H: {'H' in names}; electron: False; positron: False.")
    print("  At every printed thickness 40/41 materials tie; only Se has the other value.")
    script = (V1 / "scripts" / "colknot_a2_film_winding.py").read_text().splitlines()
    print(f"  Code inputs: {script[1]}")
    print(f"  Fixed film choice: {next(x.strip() for x in script if x.startswith('dd='))}")

    print("\nCHECK 4: the code's 'ladder' is not an element ladder")
    ladder = (V1 / "scripts" / "roots_ladder_01.py").read_text().splitlines()
    for i in (2, 3, 4, 5):
        print(f"  roots_ladder_01.py:{i+1}: {ladder[i]}")
    assert "WITHIN each knot" in ladder[2]
    assert "S = sum |G_j|^2" in ladder[3]
    print("  S and V are continuous geometric scores; there is no element input or SF output.")

    print("\nCHECK 5: chemistry claim versus its own counterexample")
    for line, text in html_statements():
        print(f"  HTML line {line}: {text}")


if __name__ == "__main__":
    main()
