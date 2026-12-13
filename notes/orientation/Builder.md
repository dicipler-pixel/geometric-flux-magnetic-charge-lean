# When an exact analytic metric determines the flux, but arbitrarily accurate metrics fail

**Analytic construction.** Use the lower Pauli projector $P=(I-n\cdot\sigma)/2$ on an oriented unit sphere. The gap is always 2. Write $g=\tfrac14 dn\cdot dn$ and $C=(2\pi)^{-1}\int\Omega=\deg n$, with the sign convention in the monopole note. All comparisons use the same coordinates on the input sphere.

## Result

For real-analytic maps to the unit two-sphere, $|C|$ is a well-defined function of the entire quantum metric. This function is **discontinuous at a fixed analytic metric**. The competing metrics can converge in every finite derivative norm simultaneously and even uniformly on a fixed complex neighborhood. This strengthens a failure of uniform stability involving moving target metrics.

Indeed $\Omega^2_{12}=4\det g$ in any oriented chart, by the Gram determinant for two tangent vectors. For equal metrics, divide both curvatures by the round area form to get analytic scalars $u,v$ with $(u-v)(u+v)=0$. If one scalar is nonzero somewhere, the sign relating them is fixed near that point and hence globally by analytic continuation. If one vanishes identically both do. This proves exact identification of $|C|$.

## A fixed reference and a competing sequence

Let $z=\cos\theta$, $t=z^2$, $e>0$ and $L=1+e$. Use the longitude-preserving map
$$
n_h(x,y,z)=(x\sqrt{S}, y\sqrt{S}, h(z)),\qquad S=\frac{1-h^2}{1-z^2}.
$$
Compare the **fixed** $A(z)=z^3$ with
$$
B_e(z)=\left(\frac{z^2+e}{1+e}\right)^{3/2}.
$$
For $B_e$ define
$$
D_e=L^2+L(t+e)+(t+e)^2,\qquad S_e=D_e/L^3.
$$
The formula for $S_e$ follows by factoring $L^3-(t+e)^3$. For $A$ use $S_0=1+t+t^2$. These positive polynomials in $t$ remove both pole singularities. The maps are real analytic on the entire sphere. Since $C(h)=(h(1)-h(-1))/2$, the fluxes are **1 and 0**, respectively.

Let $\gamma$ be the round metric. The global tensor formulas are
$$
4g_e=S_e\gamma+K_e\,dz\otimes dz,
\qquad R_e=\frac{9t(t+e)}{D_e},\qquad
K_e=\frac{R_e-S_e}{1-t}.
$$
Indeed $4g_e$ has polar and azimuthal entries $R_e=(B'_e)^2/S_e$ and $S_e$ in a round orthonormal frame. At $e=0$ the same formulas yield $g_A$, since $(A')^2=9t^2$. The function $B_0=|z|^3$ itself is only twice continuously differentiable. No analyticity of $B_0$ is needed.

**Control at the poles.** At $t=1$ both $R_e$ and $S_e$ equal $3/L$. In $K_e$ the numerator after clearing denominators is divisible by $1-t$ as a polynomial. Cancel this factor. The remaining denominators are powers of $L$ and $D_e$, bounded away from zero throughout $0\le e\le1$ and $0\le t\le1$. Thus the global tensor coefficients extend jointly analytically in the parameters across this compact set.

By the mean value bound in $e$, for each integer $k\ge0$,
$$
\|g_e-g_A\|_{C^k(S^2,\gamma)}\le M_k e.
$$
The pole already gives $\|g_e-g_A\|_\infty\ge 3e/[4(1+e)]$. The order is sharp. The same upper bound with another constant holds for the supremum of the holomorphic metric difference on a common small complex neighborhood. To see this, complexify $x^2+y^2+z^2=1$, extend $\gamma$ by the ambient complex bilinear form, and choose a relatively compact neighborhood of the real sphere where the canceled denominators stay nonzero uniformly in $e$. Use the ambient coefficient norm there. This argument controls the metric, **not the analytic norm of the Hamiltonian**.

Consequently no positive metric error tolerance at $g_A$ can certify even whether the flux vanishes. The counterexample has a rank-one metric along the equator despite the open energy gap. It does not imply instability near a positive-definite two-level metric. On that regular class the curvature sign cannot switch and $|C|=\pi^{-1}\int d\mathrm{vol}_g$.

## How much of the gap can be hidden?

For any fixed positive integer $m$, precompose both maps with the same degree-$m$ rational sphere map given in stereographic coordinates by $w\mapsto w^m$. The metric difference pulls back, preserving convergence for fixed $m$. The fluxes become $m$ and 0 by degree multiplication. Constants in derivative bounds may depend on $m$.

## Where the counterexample breaks

If the allowed **projectors themselves** have bounded holomorphic extensions to a common fixed neighborhood, then distinct absolute flux classes have a positive metric separation in the real supremum norm. Otherwise take paired sequences of distinct absolute flux whose metrics converge to each other. By normal families, applied entrywise on finitely many coordinate charts and passing to subsequences, both projector sequences converge in $C^1$ on the real sphere to analytic rank-one projectors. The projector identities and trace pass to the limits. The limiting metrics agree. Exact identification makes their absolute fluxes equal. Flux is continuous under $C^1$ convergence by the curvature integral and integer-valued, hence eventually constant in each sequence. This is a contradiction. The separation argument gives no numerical tolerance.

In the example $B_e$ develops complex branch points at $z=\pm i\sqrt e$ approaching the real equator. The metric cancels those singularities. This is why control of analytic metric data alone cannot substitute for a prior bound on the underlying state family.

## Verification boundary

The accompanying symbolic check verifies the displayed rational identities, divisibility and several pole and equator controls. The global proof above uses calculus, analytic continuation and compactness. The separate Lean file checks the final rational discrepancy only. No priority claim or electromagnetic identification is asserted here. The prior note's $\sqrt{(z^6+e)/(1+e)}$ choice is a different regularization with a weaker estimate.

## Independent obstruction to finite sampling

**No finite deterministic sampling scheme using exact local projector derivatives can recover the absolute flux for the entire real-analytic two-level class.** This is a separate construction. It makes no small-error assertion away from the sampled points.

Run the procedure on the identity sphere map of degree 1. Assume it terminates, querying points $p_j$ to finite derivative orders $k_j$. Include every point in every queried pair or triangle. Choose the same stereographic chart on both spheres with its omitted point away from this finite list. Denote the source coordinate by $w$ and the sample coordinates by $w_j$. Let $2m_j>k_j$ with positive integer $m_j$ and set
$$
F(w)=w\left[1-\prod_j\left(\frac{|w-w_j|^2}{1+|w-w_j|^2}\right)^{m_j}\right].
$$
Near each $w_j$ the difference $F(w)-w$ vanishes to order at least $2m_j$. The inverse stereographic chart and the Pauli projector preserve this jet agreement. At the omitted source point use $v=1/w$. Each factor before exponentiation becomes
$$
\frac{|1-w_jv|^2}{|1-w_jv|^2+|v|^2}.
$$
It is real analytic near $v=0$ and differs from 1 by $|v|^2$ times an analytic function. The bracket is therefore divisible by $|v|^2$. Multiplication by $1/v$ leaves $\bar v$ times an analytic function. Thus $F$ extends analytically with value 0 there. The image misses the omitted **target** point everywhere, so its degree is zero. The projector family still has gap 2.

All answers agree at the sampled points, including any algebraic functions of the sampled jets. A deterministic adaptive procedure follows exactly the same finite transcript and returns the same answer for both maps. To include derivatives of the tensor of order $r$, request projector derivatives through $r+1$. A finite triangulation built from those states can compute an invariant of the chosen interpolation, but a continuum guarantee needs added control between samples. Convergence under refinement for each fixed smooth map is compatible with this obstruction.

## Sharp real supremum distance

In fact the worst discrepancy occurs right at the poles. Let $p=(t+e)/L$ and $J(p)=p/(1+p+p^2)$. Then $p\in[t,1]$, $0\le J'\le1$, $S_e=(1+p+p^2)/L$ and $R_e=9tJ(p)/L$. Differentiating gives $\partial_e S_e=-3p^2/L^2$, so $0\le S_0-S_e\le 3e/L$. Since $J$ is increasing, $R_0-R_e\le e R_0/L\le 3e/L$. In the opposite direction,
$$
R_e-R_0\le \frac{9t}{L}(p-t)=\frac{9et(1-t)}{L^2}\le\frac{9e}{4L^2}\le\frac{3e}{L}.
$$
The pole attains the bound. Thus the round operator norm distance is exactly $3e/[4(1+e)]$ for every $e>0$.

Copyright © 2026 Jeromie Beasley. [CC BY 4.0](../../LICENSE-CC-BY-4.0.md) for prose, [MIT](../../LICENSE) for code and generated outputs. See [licensing](../../LICENSING.md).
