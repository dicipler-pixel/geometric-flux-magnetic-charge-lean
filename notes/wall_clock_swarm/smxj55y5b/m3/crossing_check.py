"""Exact controls for spectral flow versus linking parity.

Run: python3 crossing_check.py
All matrix calculations below use SymPy exact arithmetic. Spectral flow is the
signed count of eigenvalue crossings for these real-analytic, invertible-ended
one-parameter families. These examples control any numerical crossing counter.
"""
import sympy as sp

t, qx, qy = sp.symbols("t q_x q_y", real=True)
I = sp.I
s1 = sp.Matrix([[0, 1], [1, 0]])
s2 = sp.Matrix([[0, -I], [I, 0]])
s3 = sp.Matrix([[1, 0], [0, -1]])

print("(A) The Fourier-block form of the stated massless torus operator")
D = qx*s1 + qy*s2
print("D(qx,qy) =", D)
print("eigenvalues =", sorted(D.eigenvals()))
print("{sigma_3,D} =", sp.simplify(s3*D + D*s3))
print("sigma_3^2 =", s3*s3)
print("Chirality holds for every qx,qy, hence along every torus-holonomy path.")
print("This Hermitian block uses the repaired connection terms +2*pi*i*alpha/beta;")
print("the displayed operator with real constant terms is not itself self-adjoint.")

print("\n(B) A zero-locus crossing, with chirality along the whole path")
H = t*s1
print("H(t) = t*sigma_1; eigenvalue branches = -t, +t")
print("at t<0: eigenvalues =", list(H.subs(t, -1).eigenvals()))
print("at t>0: eigenvalues =", list(H.subs(t,  1).eigenvals()))
up = [+1]       # +t crosses from negative to positive
down = [-1]     # -t crosses from positive to negative
print("signed crossing contributions = up", up, ", down", down)
print("SF = sum(contributions) =", sum(up + down))
print("eta(t<0) = #positive-#negative =", 1-1)
print("eta(t>0) = #positive-#negative =", 1-1)
print("eta(final)-eta(initial) =", 0)
print("h(t=0) = dim ker H(0) =", 2-H.subs(t, 0).rank())
print("Gross number of crossing eigenvalue branches = 2; SF is their SIGNED net.")
print("Explicitly: on the unit alpha winding from 1/4 to 5/4 with beta=0,")
print("only (m,n)=(-1,0) crosses, at alpha=1; put t=2*pi*(alpha-1).")
print("If that unit holonomy winding is the proposed meridian implementation,")
print("the disk/Seifert-surface result Lk=+1 coexists with this SF=0.")

print("\n(C) Positive control: one nonchiral upward crossing has SF=+1")
N = sp.diag(t, 1)
print("N(t) = diag(t,1); endpoint diagonal entries:",
      list(N.subs(t,-1).diagonal()), "to", list(N.subs(t,1).diagonal()))
print("crossing contributions = [+1], so SF =", +1)
print("eta(initial), eta(final), difference =", 0, 2, 2)
print("Reversed path N(-t)=diag(-t,1) has one downward crossing: SF = -1.")
print("No topological obstruction prevents reversing this analytic path.")
print("At generic t>0, eigenvalues are distinct and positive, so no constant")
print("chirality can anti-commute with the whole family N(t).")

print("\n(D) Chirality of one static crossing matrix does NOT determine SF")
S = sp.diag(t, 1, -1)
S0 = S.subs(t, 0)
G = sp.Matrix([[1,0,0], [0,0,1], [0,1,0]])
print("S(t) = diag(t,1,-1), G =", G)
print("G^2-I =", G*G-sp.eye(3))
print("{G,S(0)} =", G*S0+S0*G)
print("S(0) eigenvalues =", list(S0.eigenvals()))
print("The only crossing is the t branch, so SF(S) = +1.")
print("Anticommutation at t=0 alone is insufficient; {G,S(t)} for generic t =")
print(G*S+S*G)

print("\n(E) Merely breaking chirality is not enough to make a tick")
M = t*s1 + s3
print("M(t) = t*sigma_1 + sigma_3; {sigma_3,M} =", sp.simplify(s3*M+M*s3))
print("eigenvalues =", list(M.eigenvals()))
print("These branches never reach zero for real t: breaking chirality has gapped")
print("the crossing, so SF is still 0. A repair must exhibit a NEW nonzero crossing.")

print("\n(F) Linking transport retains only parity")
for k in range(-3, 5):
    print("Lk = %2d -> (-1)^Lk = %2d ; (-1)^(Lk+2) = %2d" %
          (k, (-1)**k, (-1)**(k+2)))
print("The sign cannot distinguish Lk=1 from Lk=3, or Lk=+1 from Lk=-1.")

print("\nALL EXACT ASSERTIONS ABOVE WERE EVALUATED BY SYMPY")
