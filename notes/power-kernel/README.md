# What every pair overlap leaves undecided

Research note for review. GPT contributed this derivation. This is a candidate theorem with a proof for review. No historical priority or Lean verification is claimed.

## Prior art and the failed shortcut

[Gisin and Popescu, 1999, §V, Eq. (8)](https://arxiv.org/pdf/quant-ph/9901072) explicitly identify identical pairwise transition probabilities for parallel and antiparallel spins. They also identify the distinct state-span dimensions three and four. The same example written with a conjugated second factor differs by a fixed unitary on that factor, since the antisymmetric real two-by-two spinor matrix takes the conjugate of a spinor into its orthogonal ray. [Avdoshkin and Popov](https://arxiv.org/abs/2205.15353) study the additional geometric information in triple products. [Product-state preserver results](https://doi.org/10.1080/03081087.2021.1873227) concern independently variable product inputs. The diagonal family of repeated spins below has fewer input parameters. No exhaustive search for the classification below has been made.

Two popular shortcuts fail. The unit real vector $n$ as a ray in $\mathbb C^3$ gives the unit round metric by direct differentiation. A spin-one coherent ray is a symmetric square of a qubit, hence has half the round metric. This is a factor-of-two mismatch. Also, Wigner's theorem about a transition-preserving map defined on the full ray space does not constrain a comparison restricted to two embedded spheres of rays in a larger space.

## Classification with a specified kernel

Let $N\ge1$ be an integer and let $Q(x)$ be any family of orthogonal rank-one projectors in a fixed finite-dimensional complex Hilbert space, indexed by the ordinary unit sphere. Assume exactly

$$
\mathrm{Tr}(Q(x)Q(y))=p(x,y)^N,\qquad p(x,y)=(1+x\cdot y)/2
$$

for every pair. No continuity, group covariance or product decomposition is assumed. Set $d=\dim_{\mathbb C}\operatorname{span}\{\operatorname{ran}Q(x)\}$, counting occupied rays together, rather than the dimension of the surrounding laboratory Hilbert space.

**Claim.** Up to a fixed complex-linear isometry on the state span, the family consists of $k$ copies of the qubit ray $(1,z)$ and $N-k$ copies of its conjugate, for one integer $0\le k\le N$. Here $z=e^{i\phi}\tan(\theta/2)$. With connection $i u^*du$ and the orientation $d\theta\wedge d\phi$, the normalized flux and state-span dimension obey

$$
C=N-2k,\quad d=(k+1)(N-k+1),\quad C^2=(N+2)^2-4d.
$$

For these kernels the entire pair data and the active span dimension determine the absolute flux. The ambient dimension alone supplies only an upper bound on $d$.

### Proof

**1. A polynomial lift.** On the finite stereographic chart put $M(z)=(1+|z|^2)^N Q(z)$. Then

$$
\mathrm{Tr}(M(z)M(u))=(1+\bar z u)^N(1+z\bar u)^N.
$$

Choose a real basis of the real span of all $M(z)$ among finitely many of its values. The Hilbert–Schmidt Gram matrix on this basis is invertible. The coefficients of $M(z)$ are obtained by multiplying its vector of inner products against the basis by the constant inverse Gram matrix. Every entry of $M$ is therefore polynomial in $z,\bar z$, of degree at most $N$ in each.

Pick a unit vector $v_0$ in the range at zero. Then $v(z)=M(z)v_0$ satisfies $v(z)v(z)^*=M(z)Q(0)M(z)=M(z)$ by rank one and $\mathrm{Tr}(M(z)Q(0))=1$. This fixes a consistent phase on the chart.

**2. A scalar factorization.** Put $K(z,u)=v(z)^*v(u)$. This polynomial satisfies

$$
K\overline K=(1+\bar z u)^N(1+z\bar u)^N.
$$

The equality holds as a polynomial identity in four independent variables. Indeed, substitution of real and imaginary parts is an invertible complex-linear change of variables and the identity holds on all real inputs. The two factors are distinct irreducibles in that polynomial ring, each primitive and linear in one variable over the other three. Conjugation swaps them. Unique factorization forces

$$
K=(1+\bar z u)^k(1+z\bar u)^{N-k}
$$

since $K(0,0)=1$ fixes the scalar.

**3. State vectors and flux.** This is precisely the complex Gram kernel of the unnormalized indicated tensor products. A map taking the vectors to their counterparts preserves all complex Gram matrices, hence extends to a fixed linear isometry of their spans. The binomial expansion gives $(k+1)(N-k+1)$ linearly independent monomials $z^a\bar z^b$ with positive weights, proving the state-span formula. The missing south pole follows by continuity, already forced by $\|Q(x)-Q(y)\|_{HS}^2=2(1-p(x,y)^N)$. For the normalized $(1,z)$ spinor the local connection is $-\sin^2(\theta/2)d\phi$. Its curvature integrates to $-2\pi$. Conjugation reverses the sign, and the product connection adds the factors. This proves the claim.

## What can a third reading settle?

Take $x,y$ on the equator at longitudes $0$ and $\alpha$ with the north pole first. The ordered trace $\operatorname{Tr}(Q_{\rm north}Q_x Q_y)$ equals

$$
\left(\frac{\cos(\alpha/2)}{2}\right)^N \exp(-i C\alpha/2),\qquad 0<\alpha<\pi.
$$

Choose $\alpha=\pi/(2N)$ to put all possible phases inside $[-\pi/4,\pi/4]$. Then a single exact imaginary part distinguishes every candidate because sine is strictly increasing there. The signal size shrinks exponentially with $N$. This is an identifiability statement without a noise guarantee. A fixed right-angle triangle aliases some charges for larger $N$.

| $N$ | Allowed absolute flux | Corresponding state span dimensions |
|---:|---|---|
| 1 | 1 | 2 |
| 2 | 2, 0 | 3, 4 |
| 3 | 3, 1 | 4, 6 |
| 4 | 4, 2, 0 | 5, 8, 9 |

Dimension four is necessary and sufficient for ambiguous absolute flux **within this kernel class**. For $N=2$ the pair has round metric scaled by one half, and both realizations admit the flat gapped Hamiltonian $I-2Q$. The upper energy can be degenerate. No minimality claim for arbitrary kernels, arbitrary three-level families with equal local metrics, or multirank projectors follows. The physical magnetic-field identification remains an independent assumption.

## Extra check with finitely many points

Take $2N+1$ distinct strictly positive stereographic radii and $4N+1$ equally spaced longitudes per radius. A polynomial of bidegree at most $(2N,2N)$ in $z,\bar z$ vanishing on this grid vanishes identically. The angular Fourier modes from $-2N$ to $2N$ separate exactly. After dividing by $r^{|m|}$ each coefficient is a polynomial of degree at most $2N$ in $r^2$.

Given rank-one projectors on this grid satisfying the exact pair rule, define $M$ at arbitrary finite points by Gram interpolation against a maximal independent set of sampled $M$ values. The sampled feature vectors with entries $\sqrt{\binom Na\binom Nb}z^a\bar z^b$ for $0\le a,b\le N$ span the entire feature space by the grid argument. Their Gram matrix is precisely the scaled pair kernel. Thus Gram interpolation agrees with every sample and gives the same kernel everywhere. It is Hermitian because all interpolation coefficients are real on actual points. Every two-by-two minor of $M$ and the trace difference $\mathrm{Tr}(M)-(1+|z|^2)^N$ vanish identically by the grid argument. Rank one and positive trace give the required family after normalization. The south pole follows by the Hilbert–Schmidt distance formula. This certifies existence of a unique extension obeying the exact pair rule. Arbitrary unknown behavior between samples is unconstrained without that model assumption.

### Repairing the exponentially small reading

Move both off-axis vertices toward the north pole as $N$ grows. Choose stereographic coordinates $z=r$, $u=ir$ with $r^2=\tan\beta$ and $\beta=\pi/(4N)$. The triple at $0,z,u$ is

$$
T=\left[\frac{\sqrt{1+r^4}}{(1+r^2)^2}\right]^N e^{-i C\beta}.
$$

The same phase separation now comes with a uniform amplitude bound. Convexity of tangent on $[0,\pi/4]$ gives $r^2\le1/N$. Thus $|T|\ge (1+1/N)^{-2N}\ge e^{-2}$. Adjacent allowed charges differ by 2. Taking the smallest cosine in the phase range gives an imaginary-part separation of at least $\pi e^{-2}/(2\sqrt 2 N)$. An absolute error strictly less than half this value suffices for nearest-level decoding, conditional on the exact kernel and exact vertex placement. Measuring the real part alone still fails to distinguish opposite signs. Any single bounded scalar reading in $[-1,1]$ separating $N+1$ outcomes has a pair at distance at most $2/N$. This design attains the best possible order in that bounded-scalar sense.

## Checks and limits

Run `python MultiCriticCheck.py` with SymPy. The examples test the product family, a finite-grid control, a phase alias and the moving triangle. The converse relies on the polynomial proof above. Adding a zero coordinate to every state preserves all probabilities and changes only the ambient dimension. Substitution of that dimension for the active span changes the proposed right hand side by minus four per extra coordinate. The angular argument works for any distinct phases in the stated number by the Vandermonde determinant after shifting frequencies. Independent model review initially questioned polynomiality. Gram inversion resolves that step without assuming a covariant parametrization.

Copyright © 2026 Jeromie Beasley. [CC BY 4.0](../../LICENSE-CC-BY-4.0.md) for prose, [MIT](../../LICENSE) for code and generated outputs. See [licensing](../../LICENSING.md).
