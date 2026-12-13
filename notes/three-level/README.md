# Same local quantum metric, orthogonal versus identical rays

**Jeromie Beasley** · Research note for review · 13 December 2026  
GPT assisted with the construction, calculations and drafting. The companion [flux project](../../README.md) credits Beasley, GPT and Claude. This note concerns geometric information on an oriented parameter sphere. The comparison gives no physical field identification.

Take a point just south of the equator and turn through 90 degrees, keeping latitude fixed. For one system the final state is orthogonal to the initial state. For the other it is the same ray. **Both lowest bands have the same local quantum metric at every point.** Their signed normalized Berry fluxes are $-2$ and $0$. Both Hamiltonians have constant simple spectrum $0,1,2$.

## A pair of three-level systems

Write $z=\cos\theta$ and let $\phi$ be longitude. Orient by $d\theta\wedge d\phi$, and take the connection $A=i u^*du$ on a unit local frame. Put

$$
a=(1+z)^4,\quad b=(1-z)^4,\quad D=4a+3b,\quad c=ab/D,\quad
(p_0,p_1,p_2)=\frac{(a,c,b)}{a+b+c}.
$$

Use the same amplitudes with two different lists of integer weights,

$$
u_j=\sqrt{p_j}\exp(i w_j\phi),\qquad W=(0,0,2),\qquad V=(0,4,0).
$$

Let $P=uu^*$. In the open cylinder the real part of the tensor $\langle\partial_i u,(I-P)\partial_j u\rangle$ has entries

$$
g_{\theta\theta}=\tfrac14\sum_j(\partial_\theta p_j)^2/p_j,\quad
g_{\theta\phi}=0,\quad
g_{\phi\phi}=\sum_{i<j}p_ip_j(w_i-w_j)^2.
$$

The first entry follows by differentiating the real amplitudes and using $\sum_j\partial_\theta p_j=0$. The cross term before taking its real part is purely imaginary. The angular entry is the weight variance. Its difference between W and V vanishes because

$$
4p_0p_2-16p_0p_1-12p_1p_2=0.
$$

The connection is $-\sum_j p_jw_j\,d\phi$. Integrating its derivative on truncated cylinders and passing to the poles gives north mean weight minus south mean weight. Component 0 is occupied at the north pole and component 2 at the south. Hence $C_W=-2$ and $C_V=0$ with $C=\int dA/(2\pi)$ understood using the local curvature. Conjugating both families reverses the signs.

## Check the poles and the energy gap

Write $q=x+iy=\sin\theta\,e^{i\phi}$. The common normalization divisor is $\sqrt{a+b+c}$. The three unnormalized amplitudes are $(1+z)^2$, $(1-z^2)^2/\sqrt D$, and $(1-z)^2$. For V the middle component including its phase is $q^4/\sqrt D$ globally. For W use $q^2(1-z)/(1+z)$ in the last component near the north pole. Near the south pole multiply the W frame by $e^{-2i\phi}$. Its first two components become $\bar q^2(1+z)/(1-z)$ and $\bar q^2(1-z^2)/\sqrt D$. The last is real. These formulas give real-analytic projectors everywhere. Equality of their metrics extends by continuity. The common tensor vanishes at both poles.

Let $y=(I-P)(0,1,0)^T$, $E=yy^*/(y^*y)$ and $H=E+2(I-P-E)$. Since $p_1<1$ everywhere, $y$ never vanishes. This completes each lowest band to a real-analytic Hamiltonian. The middle band has a global frame. The flux vectors are $(-2,0,2)$ and $(0,0,0)$. Only the lowest-band metric equality is asserted.

## What the first two derivatives miss

With both samples on the same latitude, let $d$ denote their longitude separation. Write $T$ for the squared inner product, equivalently $\operatorname{Tr}(P_1P_2)$ for the two sampled lowest-band projectors. Directly,

$$
T_W=1-4p_2(1-p_2)\sin^2 d,\qquad
T_V=1-4p_1(1-p_1)\sin^2(2d).
$$

Equal angular variances say $p_2(1-p_2)=4p_1(1-p_1)$. Thus at **every** latitude

$$
T_V-T_W=4p_2(1-p_2)\sin^4 d.
$$

The difference begins at fourth order away from the poles. For $z=0$ the probabilities are $(7,1,7)/15$. The equator gives the prefactor $224/225$. A half turn misses the separation. At a quarter turn V returns to its initial ray, while W flips the sign of its last component.

| Location and turn | W | V |
|---|---:|---:|
| Equator, eighth | 113/225 | 169/225 |
| Equator, quarter | 1/225 | 1 |
| Equator, half | 1 | 1 |
| Optimal latitude, quarter | 0 | 1 |

The maximum possible contrast of one requires $p_2=1/2$ and $d=\pi/2$ modulo $\pi$. For an interior latitude set $r=b/a$. The equation $b=a+c$ becomes $r=1+r/(4+3r)$, or $3r^2=4$. The positive solution is $r=2/\sqrt3$. Thus the unique maximizing height is

$$
z_* = \frac{1-(2/\sqrt3)^{1/4}}{1+(2/\sqrt3)^{1/4}}.
$$

This is about 1.030130034 degrees south of the equator. It determines a separating measurement for this particular pair. The two values alone cannot determine arbitrary fluxes. The local metric here means the real part of the tensor. Keeping the full imaginary part retains the curvature.

## Why dimension matters

For a rank-one two-level system, the Gram determinant of two tangent vectors on the Bloch sphere gives $\Omega_{12}^2=4\det g$. For two real-analytic families with equal metrics on the connected sphere, divide both curvature forms by the round area form. The analytic scalars $u,v$ satisfy $(u-v)(u+v)=0$. If they differ anywhere then $u+v$ vanishes on an open set and thus everywhere. Otherwise they coincide. Their absolute flux agrees. In one dimension the projector is constant. Three levels therefore suffice and are minimal for this **analytic lowest-band local metric** question, allowing degeneracies of the metric. The claim concerns rank-one bands on a fixed oriented sphere.

## Verification and credits

Tested with Python 3.12.16, NumPy 2.3.5 and SymPy 1.14.0. Run `python verify.py` in this directory. The script runs the exact checks and an independent matrix replay, checks the saved output, and challenges a wrong weight and a wrong latitude. See [receipt](receipt.txt). Exact symbolic identities and finite numerical tests have different scopes. No manifold formalization, Lean result, physical monopole or priority claim follows.

The question and research direction are Jeromie Beasley's. The equatorial comparison came from the parallel Atlas review. The all-latitude identity and optimal location were derived during this follow-up. Background on the two-band relation appears in [Mera and Ozawa](https://arxiv.org/abs/2103.11583). For additional geometry in state overlaps see [Avdoshkin and Popov](https://arxiv.org/abs/2205.15353).

Copyright © 2026 Jeromie Beasley. [CC BY 4.0](../../LICENSE-CC-BY-4.0.md) for prose and figures, [MIT](../../LICENSE) for scripts and generated test records. See [licensing](../../LICENSING.md).
