# What the Metric Loses at the Equator

**Follow-up to From Geometric Flux to Magnetic Charge, v6**  
Research direction by Jeromie Beasley. GPT developed this example and the checks. The earlier work credits Beasley, GPT and Claude. No priority claim.

The recovered question was whether two systems can agree on everything we kept and give different answers later. For the monopole example we can ask a sharper question without evolving anything. Give the observer the entire local quantum metric on the parameter sphere. Can the observer decide whether the lower band has unit or zero normalized flux?

**For smooth two-level systems the answer is no.** Two systems can even agree on their full projector over the northern hemisphere, including every derivative at the equator. For real-analytic families the exact metric fixes the absolute flux, but the inference has no uniform tolerance across all such families.

Run Fold.py to generate the height, signed curvature and cumulative flux figure.

## From the checked projector to the question

The [v6 repository](https://github.com/dicipler-pixel/geometric-flux-magnetic-charge-lean) separates 99 core theorem declarations from adjacent spectral work. This note uses the convention of [Monopole.lean](https://github.com/dicipler-pixel/geometric-flux-magnetic-charge-lean/blob/main/FluxCharge/Monopole.lean), with the [two-chart calculation](https://github.com/dicipler-pixel/geometric-flux-magnetic-charge-lean/blob/main/FluxCharge/Bundle.lean) as reference. The extensions below are mathematical arguments and computer algebra checks.

Take $H=n\cdot\sigma$, $|n|=1$, $P=(I-H)/2$. Both eigenvalues stay at $\pm1$. For oriented coordinates $a,b$ the projector tensor is

$$
Q_{ab}=\operatorname{Tr}(P\partial_aP\partial_bP)
=\tfrac14\left(\partial_a n\cdot\partial_b n-i n\cdot(\partial_a n\times\partial_b n)\right).
$$

Thus $g=\Re Q$ and $\Omega_{ab}=-2\Im Q_{ab}$. The two tangent vectors are perpendicular to $n$, so the Gram determinant gives $\Omega_{ab}^2=4\det g$. The metric determines unsigned area. The full complex tensor retains the missing sign. This two-band identity is established background, see [Mera and Ozawa](https://arxiv.org/abs/2103.11583). The ordinary round Pauli example on the sphere has a connected regular set. Its metric leaves a single global sign choice. The vanishing polar-coordinate coefficient at a pole does not signify a degenerate metric there.

## A pair with exactly the same metric

Write $z=\cos\theta$ on the input sphere. For a height function $h$, keep the longitude and set

$$
n_h=(\sqrt{1-h^2}\cos\phi,\sqrt{1-h^2}\sin\phi,h).
$$

Use $h(z)=z\exp(1-1/z^2)$ away from zero, $h(0)=0$. The second map uses $f=|h|$. All derivatives of $h$ vanish at zero, so both maps are smooth across the equator. Near either pole the horizontal coordinates equal the input $(x,y)$ times $\sqrt{(1-h^2)/(1-z^2)}$. The quotient extends smoothly to 3 by cancellation of simple zeros. The folded map has the same quotient. This establishes smoothness in actual sphere charts.

For either height, direct differentiation gives

$$
4g=\frac{(h')^2}{1-h^2}\,dz^2+(1-h^2)\,d\phi^2,
\qquad \Omega=\tfrac12 h'(\cos\theta)\sin\theta\,d\theta\wedge d\phi .
$$

Changing $h$ to $f$ preserves the metric everywhere. At the equator it genuinely drops to rank one. The **energy gap stays 2** there. On the southern hemisphere reflection reverses the sign of the curvature. The normalized flux down to latitude $z$ is $[h(1)-h(z)]/2$ by integration. This is the earlier latitude-cut calculation applied to the image height.

| Map | Northern contribution | Southern contribution | Sum | Unsigned normalized flux |
|---|---:|---:|---:|---:|
| Through | 1/2 | 1/2 | 1 | 1 |
| Folded | 1/2 | −1/2 | 0 | 1 |

One sphere covers the target once. The other covers its northern half twice in opposite directions. There is no smooth gapped interpolation connecting different degrees. These are separate Hamiltonian families. In the folded case a single north gauge on the target suffices because the image misses the south pole. The original pole obstruction is consistent with this result.

## Which measurements suffice?

On each connected region with nonzero curvature the sign is constant relative to a chosen orientation. The metric plus one sign reading per such region therefore suffices. Matching conditions can reduce the number needed. Any number of measurements restricted to the common northern region fails for the pair.

The simplest discriminator here is $\operatorname{Tr}(P_NP_S)=(1+n_N\cdot n_S)/2$. It gives **0 versus 1**. The comparison is nonlocal on the parameter sphere. It does not determine orientation for arbitrary maps. A global reflection preserves every pair overlap while reversing flux. For an ordered triangle the phase-sensitive alternative is

$$
\Im\operatorname{Tr}(P_aP_bP_c)=-n_a\cdot(n_b\times n_c)/4 .
$$

Choose equatorial longitudes 0 and $\pi/2$, then the input south pole. The readings are $+1/4$ and $-1/4$. Reversing the order reverses the sign. For general projector families see [Avdoshkin and Popov](https://arxiv.org/abs/2205.15353). The factor and sign here follow from the lower-band convention.

## Exact uniqueness, unstable inference

On a connected oriented real-analytic surface, divide both analytic curvatures by a common analytic area form, or work in overlapping oriented charts. Equal metrics imply $u^2=v^2$. If $u$ is nonzero somewhere, one of $u-v$ and $u+v$ vanishes on an open neighborhood. Analytic continuation extends that equality everywhere. If $u$ vanishes identically, so does $v$. Thus the absolute integrated flux agrees on a closed surface. The flat equator in the smooth construction evades this argument.

**Even within the analytic class, finite accuracy can hide an entire unit.** Fix $A=z^3$ and $B=\sqrt{(z^6+e)/(1+e)}$ for $0<e\le1$. These heights give analytic sphere maps since their horizontal scale factors are $\sqrt{1+z^2+z^4}$ and the same quantity divided by $\sqrt{1+e}$. Their normalized fluxes are 1 and 0 for every $e$. Write $S=1+z^2+z^4$. In the round orthonormal polar frame the metric difference is diagonal with entries

$$
\Delta_\theta=\frac{9e z^4}{4S(e+z^6)},\qquad
\Delta_\phi=\frac{e S}{4(1+e)} .
$$

Both entries have matching limits at each pole. Put $t=z^2/e^{1/3}$. Since $t^2/(1+t^3)\le1$ for $t\ge0$, the uniform operator norm of the difference is at most $9e^{2/3}/4$. This proves failure of uniform stability in the sup norm. The limiting folded height is $|z|^3$, only twice continuously differentiable. The earlier smooth pair has its own separate construction.

## Checks and remaining work

Run `python Fold.py` with NumPy, SymPy, SciPy and Matplotlib. See `checks.txt`. Symbolic expansion checks the tensor, pair and triangle formulas and both analytic differences. Finite differences at 396 points compare projector matrices. Four oriented triangulations independently sum minus the principal arguments of triple traces divided by $2\pi$. These are diagnostics, with no universal mesh guarantee. The sampled exponential regularization in the log is an additional numerical test, distinct from the algebraic bound.

Copyright © 2026 Jeromie Beasley. [CC BY 4.0](../../LICENSE-CC-BY-4.0.md) for prose, [MIT](../../LICENSE) for code and generated outputs. See [licensing](../../LICENSING.md).
