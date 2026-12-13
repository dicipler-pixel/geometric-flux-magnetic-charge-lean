# How much can the metric hide?

**Regularity review.** These are derived claims about two-level projectors on the unit sphere. All comparisons use the fixed input coordinates and the round reference metric. No priority claim is made. The statements below do not require a physical magnetic field.

Write $z=\cos\theta$ and $t=z^2$. A rotational height $h$ gives the unit vector

$$n_h=(Lx,Ly,h),\quad L^2=(1-h^2)/(1-z^2).$$

Set $P=(I-n_h\cdot\sigma)/2$. The Pauli Hamiltonian has gap 2. In the round orthonormal polar frame,

$$4g=\operatorname{diag}(D,F),\qquad F=L^2,\quad D=(h')^2/F,\quad C=(h(1)-h(-1))/2.$$

Here $C$ is the signed flux divided by $2\pi$ in the lower-band convention. The frame is used away from the poles. Tensor formulas below extend across them.

## 1. A specific old approach fails at fourth derivatives

For the original through height $A=z^3$ and folded height $\sqrt{(z^6+e)/(1+e)}$, $e>0$, the polar metric difference is

$$\frac{9ez^4}{4(1+z^2+z^4)(z^6+e)}.$$

Its fourth derivative with respect to $z$ at the equator equals **54 for every positive $e$**. The old uniform limit is valid. This family cannot prove convergence of the metrics in $C^4$.

## 2. Discontinuity at a fixed analytic metric, in every finite derivative norm

Use the same $A$ and replace the fold with

$$B_e=\left(\frac{z^2+e}{1+e}\right)^{3/2},\quad e>0.$$

Put $q=t+e$, $b=1+e$, $S=b^2+bq+q^2$. Then $F=S/b^3$ and $D=9tq/S$. Both functions specialize at $e=0$ to the coefficients of $g_A$. This substitution is made in the metric formulas only. The actual limit of $B_e$ is $|z|^3$, which is only $C^2$.

Every $B_e$ and its positive horizontal multiplier $\sqrt{S/b^3}$ is analytic on the sphere. Its degree is zero because the image lies in the northern hemisphere. The through-map has degree one. To check the poles, let $g_0$ be the round metric. Then

$$4g= Fg_0+\frac{D-F}{1-t}\,dz\otimes dz.$$

At $t=1$, $D=F=3/b$, so the numerator of the rational expression $D-F$ has the polynomial factor $1-t$. Cancel it. All remaining denominators are bounded away from zero on the compact real sphere for sufficiently small $e\ge0$. Consequently the resulting tensors are jointly analytic in $(x,y,z,e)$ near the sphere at $e=0$. For each finite $k$ the mean value theorem gives

$$\|g_{B_e}-g_A\|_{C^k}\le M_k e.$$

The rational formulas even give uniform convergence of the metric coefficients on a common small complex neighborhood of the real sphere in ambient coordinates, using the induced Euclidean quadratic form for $g_0$. This statement concerns the metric. No corresponding common bounded complex neighborhood for the projectors is implied.

Thus the function assigning **absolute** flux to a realizable analytic two-level metric is discontinuous at this fixed analytic metric, even under convergence of all finite derivative orders. Exact uniqueness still holds. Equal analytic metrics imply squared curvatures agree. Analytic continuation on a connected domain forces a single global sign when either curvature is nonzero.

For any odd integer $m\ge3$, use $A=z^m$, $B_e=(q/b)^{m/2}$, $S=\sum_{j=0}^{m-1} b^{m-1-j}q^j$. Then $F=S/b^m$, $D=m^2 t q^{m-2}/S$. The identical reasoning applies.

## 3. Additional regularity that repairs the inference

At the cubic target, even uniformly bounded $C^3$ projectors fail to guarantee stability. The third derivative of $(z^2+e)^{3/2}$ is $9z/\sqrt{z^2+e}-3z^3/(z^2+e)^{3/2}$, uniformly bounded. All lower derivatives and horizontal multipliers are bounded in the corresponding orders. Yet the fourth derivative of $B_e$ at zero is $9/(\sqrt{e}(1+e)^{3/2})$.

By contrast, fix any uniform $C^{3,\alpha}$ projector bound, $0<\alpha\le1$. If a sequence of such projectors has metrics converging uniformly to $g_A$, its absolute flux must eventually be one. Otherwise extract a subsequence with wrong absolute flux. Compactness on the sphere gives a further subsequence converging in $C^3$ to a projector with metric $g_A$. Its curvature divided by the round area form is a $C^2$ function $u$ with $|u|=3z^2/2$. A sign switch between hemispheres gives opposite one-sided second derivatives. Therefore the global sign is fixed. The limiting absolute flux is one. Flux is continuous under $C^1$ projector convergence and integer-valued, contradicting the subsequence choice.

The same argument at a nondegenerate metric is easier. A positive minimum metric eigenvalue persists under small uniform perturbations. Curvature has one sign, so its absolute integral follows by integrating its magnitude. No blanket instability claim applies there.

## 4. Defeating exact finite metric samples while staying close

Fix a finite set of sampled points and a highest metric derivative order $k$. Choose a polar axis whose equator avoids these points. Let $z_i$ be their heights, $p(z)=\prod_i(z-z_i)^{k+2}$, $a=e p(z)^2$ and $r=(z^2+a)/(1+a)$. Replace the fold by $B=r^{3/2}$. Since $p(0)\ne0$, $r>0$ everywhere for $e>0$. The horizontal multiplier is positive and analytic. The frame coefficients are

$$F=(1+r+r^2)/(1+a),\quad D=9r(r')^2/(4F).$$

At each sampled point $B$ agrees to order at least $k+1$ with either $A$ or $-A$, and its horizontal multiplier agrees with that of $A$ to the same order. The local reflection is an isometry, so every metric jet through order $k$ agrees exactly, including at the poles. Smooth metric convergence to $g_A$ again follows from joint analytic dependence and cancellation at the poles. The two degrees remain one and zero. Here the sample set is prescribed before choosing the axis.

## 5. Even adaptive finite projector queries can fail without prior bounds

Consider a deterministic method querying values or finite derivatives of a projector at selected points. Suppose it always halts after finitely many queries. Run it on the identity Bloch sphere map, of degree one. Select a target point missed by its finite list of sampled images. Stereographic projection from that point expresses the map near every query by two analytic scalar coordinates.

Match each scalar’s prescribed Taylor jets by a global polynomial restricted to the sphere. Explicitly, for the $i$th distinct input point $x_i$ form

$$w_i(x)=\prod_{j\ne i}\|x-x_j\|^{2K+2},$$

where $K$ bounds all derivative orders queried. This weight is nonzero at $x_i$ and vanishes to high order at every other sample. Choose orthonormal tangent coordinates at $x_i$ by linear projection. Taylor expand the desired local scalar divided by $w_i$ through degree $K$ in those coordinates. Multiply the polynomial by $w_i$ and sum over $i$. Repeat for the second scalar.

Compose the resulting polynomial pair with inverse stereographic projection. This is a global analytic sphere map missing the chosen target, hence of degree zero. Its projector jets agree at every queried point. Identical responses force the same adaptive query sequence and output, so one answer must be wrong. This construction gives no global metric closeness guarantee. Integral queries, known polynomial degree bounds and certified sampling density with derivative bounds fall outside the argument.

## Verification scope

Run `python critic_check.py` with SymPy. The script checks the rational metric formulas for four odd exponents, the pole cancellation, the cubic fourth derivative and the failed fourth-derivative limit of the old family. The general proofs, compactness argument and finite-query construction are given here in ordinary mathematics. They have not been formally checked in Lean.

Copyright © 2026 Jeromie Beasley. [CC BY 4.0](../../LICENSE-CC-BY-4.0.md) for prose, [MIT](../../LICENSE) for code and generated outputs. See [licensing](../../LICENSING.md).
