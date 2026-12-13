# Equal round quantum metrics with absolute fluxes zero and two

**Jeromie Beasley · Research note for review**  
Open Math supplied the three-component phase construction in its multiband investigation. GPT independently reduced the phase functions, derived the blind latitudes, and wrote the symbolic verifier. The result concerns an oriented parameter sphere.

**No vanishing direction of the quantum metric is required.** In complex dimension three the following two rank-one bands have the same positive-definite metric, one half of the round metric. One has a global analytic unit frame and flux zero. The other has normalized flux $-2$. The first maps both poles to the same ray. The second maps them to orthogonal rays. Consequently the first map is an immersion, not an embedding. No claim for two injective maps is made.

## The explicit frame

Let $(x,y,z)$ lie on the unit sphere, $z=\cos\theta$, $q=1-z^2$, $r=\sqrt3$. Set

$$
A=q+6-2r,\quad B=12-6q-q^2,\quad D=q+6+2r,\quad K=108+72q+5q^2.
$$

Take analytic primitives $\alpha,\beta$ vanishing at $z=0$, with derivatives

$$
\alpha'(z)=-\sqrt K\frac{2r-q}{AB},\qquad
\beta'(z)=-\sqrt K\frac{2r+q}{DB}.
$$

They extend across both endpoints since $A,D,K>0$ and $B\ge5$ throughout $0\le q\le1$. Define the global unit vector

$$
u=\left((x-iy)\sqrt{A/24}\,e^{i\alpha(z)},\quad
\sqrt{B/12},\quad (x+iy)\sqrt{D/24}\,e^{i\beta(z)}\right)^T.
$$

The probabilities $p=(qA/24,B/12,qD/24)$ sum to one. The factors $x\pm iy$ resolve the pole phases in Cartesian coordinates. Thus $P=uu^*$ is real analytic even at the poles. For a fixed gap one may take $H=I-2P$. To split the two upper energies as well, project the first coordinate vector onto the orthogonal complement of $u$ and normalize. This projection never vanishes because the middle entry of $u$ is positive. Use the resulting rank-one projector $E$ and take $H=E+2(I-P-E)$.

## Check every component

On the open cylinder let $w=(-1,0,1)$, $F=((2r-q)/(AB),0,(2r+q)/(DB))$. For a vector of amplitudes and phases the quantum metric is the sum of the amplitude derivative inner product and the probability-weighted covariance of phase derivatives, as one obtains by expanding $\Re\langle du,(I-P)du\rangle$. Here the longitude derivatives of the phases are $w$ and their polar derivatives are $\sin\theta\sqrt K F$. Use covariance with weights $p$.

$$
\mathbb E w = rq/6,\qquad
\operatorname{Var}(w)=q/2,\qquad \operatorname{Cov}(w,F)=0.
$$

The radial amplitude contribution is $v=q(1-q)\sum_j(\partial_q p_j)^2/p_j$. Its deficit from the target is exactly the phase contribution,

$$
\tfrac12-v=\frac{q^2K}{2ABD}=qK\operatorname{Var}(F).
$$

Thus $g_{\theta\theta}=1/2$, $g_{\theta\phi}=0$, and $g_{\phi\phi}=\sin^2\theta/2$. The tensor extends by continuity. The angular coefficient of the connection $i u^*du$ is $-rq/6$. The polar coefficient is independent of longitude. The curvature coefficient is $-r\sin\theta\cos\theta/3$. The two hemispheres cancel. Equivalently the global frame implies zero integrated curvature by Stokes.

## The comparison

Use the Veronese ray with homogeneous coordinates $[1:\sqrt2\,s:s^2]$ and $s=e^{i\phi}\tan(\theta/2)$. The south chart divides by $s^2$. Its normalized amplitudes squared are $((1+z)^2/4,q/2,(1-z)^2/4)$ with weights $(0,1,2)$. Their mean weight $1-z$ gives flux $-2$ using north minus south, and the same radial and angular calculations give $g=\tfrac12 g_{\rm round}$. The orthogonal projection of the middle coordinate vector gives a nonvanishing second line if a simple spectrum is wanted.

These claims refer to the **real** tensor. The complex tensors differ. For two levels one has $\Omega_{12}^2=4\det g$ so a positive metric on a connected oriented sphere fixes absolute flux. In three levels this equality need not hold. The construction also avoids the mismatch obtained by using the real unit vector as a ray, which produces the full round metric.

## Two latitudes where all same-circle observations fail

Let $T$ be the transition probability for two states on the same latitude at longitude separation $d$, and put $X=\sin^2(d/2)$. The radial phases cancel. For the global frame the overlap has real part $1-2(p_0+p_2)X$ and imaginary part $(p_2-p_0)\sin d$. The Veronese probability is $(1-qX)^2$. Subtraction yields

$$
T_{\rm global}-T_{\rm Veronese}
=\frac{q^2(q^2+12q-12)}{36}\sin^4(d/2).
$$

At $q=4\sqrt3-6$, corresponding to $z=\pm\sqrt{7-4\sqrt3}$, every pair on either individual circle agrees. The equatorial half turn instead gives $1/36$ versus zero. Comparing opposite poles gives 1 versus 0. The blind circles say nothing about comparisons between different latitudes.

## Replay and limitations

Run `python round_pair.py` with SymPy 1.14.0 and compare with [receipt.txt](receipt.txt). It uses rational identities over the field containing $\sqrt3$, including the mixed term, both radial contributions, the endpoint arithmetic and the all-longitude law. Three intentional changes are rejected. Analyticity and the topological interpretation are arguments in the note. These are not Lean declarations.

The preliminary numerical check in Open Math used a hard-coded true flag for the mixed covariance and sampled positivity. Those were inadequate proof checks. The present calculation verifies the identity directly and uses explicit positive factors. No claim of publication priority or electromagnetic charge is made. See [Mera and Ozawa](https://arxiv.org/abs/2103.11583) for background on metric and curvature, and [Brody and Graefe](https://arxiv.org/abs/1001.1754) for coherent states and rational surfaces.

Copyright © 2026 Jeromie Beasley. [CC BY 4.0](../../LICENSE-CC-BY-4.0.md) for text, [MIT](../../LICENSE) for code and generated test records. See [licensing](../../LICENSING.md).

## Earlier geometry and scope of the contribution

Claudio Gorodski, [*Constant curvature 2-spheres in CP²*](https://www.maths.tcd.ie/EMIS/journals/em/docs/boletim/vol303/v30-3-a2-1999.pdf), Bol. Soc. Bras. Mat. **30** (1999), 287–291, constructs isometric immersions for each radius strictly between zero and one, using a three-sphere in an affine chart (pp. 287–288, 290). At radius $1/\sqrt2$ this supplies a round example whose pulled-back line is trivial because the chart admits a global frame. His introduction also identifies the curvature-two complex conic. Thus the existence comparison at the smooth geometric level follows from earlier work. The flux reading is our application of that construction. We do not attribute this specific phase formula or measurement test to that paper, or assert that these are the first such formulas. The earlier article describes its injectivity estimate as numerical. This note makes no use of it.

An independent matrix check in `matrix_round.py` uses 80-point Gauss quadrature for the phases, fourth-order differences on 360 interior points, six triangle sums, both blind latitudes and the opposite poles. Compare with `matrix-receipt.txt`. The mixed entries are checked as complex numbers through both their real parts and the curvature. No discretization estimate is inferred from those six sums. Tested with Python 3.12.16, NumPy 2.3.5, SymPy 1.14.0 and SciPy 1.17.0.
