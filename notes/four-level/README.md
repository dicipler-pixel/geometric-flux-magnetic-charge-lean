# What if every two-point probability is known?

 Take the input to be the oriented parameter sphere. A *band* denotes a rank-one spectral projector for a simple, labeled eigenvalue. Set $A=i u^*du$ in a unit local frame, $F=dA$, $C=\int F/(2\pi)$ and $g=\Re\langle du,(I-uu^*)du\rangle$. Every Hamiltonian below has constant, simple spectrum. No energy gap closes. The constructions address a geometric inverse problem. They supply no electromagnetic identification.

[Gisin and Popescu (1999), §V, Eq. (8)](https://arxiv.org/pdf/quant-ph/9901072) already identify the parallel and antiparallel spin ambiguity. Here the comparison tracks all four labeled bands and their oriented fluxes. The second spin can be changed from conjugate to orthogonal by a single fixed unitary. The lowest-band pair is their example up to that change of basis.

## Four levels defeat even all two-point transition tests

Write $P_0(n)=(I-n\cdot\sigma)/2$ and $P_1=I-P_0$. Their fluxes are $+1,-1$ respectively in the chosen convention. Use conjugation in a fixed basis. Define

$$
R_{ij}=P_i\otimes P_j,\qquad S_{ij}=P_i\otimes\overline{P_j},\qquad i,j\in\{0,1\}.
$$

Use eigenvalue $2i+j$ on each indexed band in both systems. The four projectors resolve the identity, so the spectral labels cannot be exchanged while preserving energy. For any two points $n,m$ and any bands,

$$
\operatorname{Tr} R_{ij}(n)R_{k\ell}(m)
=\operatorname{Tr}(P_i(n)P_k(m))\,\operatorname{Tr}(P_j(n)P_\ell(m))
=\operatorname{Tr} S_{ij}(n)S_{k\ell}(m).
$$

Each scalar factor is a real squared overlap. Thus even knowledge of all these probabilities, including cross-band data and arbitrarily separated points, fails to determine the absolute lowest-band flux. The construction conjugates the second projector on a restricted product family. It does not define a probability-preserving transformation of arbitrary entangled rays.

In a product frame, differentiation gives the sum of the two Berry connections. Conjugation reverses the second connection while preserving its metric. The horizontal derivatives in the two factors are mutually orthogonal, so the metrics add. Every band therefore has the same everywhere positive metric, one half the unit round metric. In increasing energy order,

$$
C(R)=(2,0,0,-2),\qquad C(S)=(0,2,-2,0).
$$

**One oriented triple breaks the ambiguity.** For the ordered unit axes $(e_x,e_y,e_z)$ the single lower-band triple trace is $T=(1-i)/4$ by Pauli multiplication. The two lowest-band triples are $T^2=-i/8$ and $|T|^2=1/8$. They have equal moduli and different phases. Reversing the order conjugates both. This is a separating test for this pair. One triangle need not determine arbitrary global fluxes.

## Replay and limits

Run `python Multi-check.py` with NumPy and SymPy. The companion log records the exact variance calculation, finite-difference checks of projector metrics, spectral and overlap checks at deterministic random points, and a mesh sum of minus the principal triple phases. Numerical agreement supports the displayed derivations. The finite sample gives no universal mesh guarantee. Neither example requires the original smooth equatorial flattening. These are derivations for review without a literature priority or Lean certification claim.

The replay also includes a separate three-level control whose lowest-band overlaps disagree. Its formulas are in [the three-level note](https://github.com/dicipler-pixel/geometric-flux-magnetic-charge-lean/tree/143d6b0fc2978af40d611741962b3d5f573092b0/notes/three-level). The three-level pair should be distinguished from this four-level example.

Copyright © 2026 Jeromie Beasley. [CC BY 4.0](../../LICENSE-CC-BY-4.0.md) for prose, [MIT](../../LICENSE) for code and generated outputs. See [licensing](../../LICENSING.md).
