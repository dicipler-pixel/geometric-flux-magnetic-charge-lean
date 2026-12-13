# Which triangle gives the most room for error?

**Jeromie Beasley · Follow-up calculation for review · 13 December 2026**

On the [two blind circles](../circles), place the three vertices at longitudes $0,d,2d$ on each. A step of 60 degrees gives an absolute imaginary trace of 0.0452183, compared with 0.0178567 at 90 degrees. The maximum over all triples of longitudes on either circle is approximately **0.04576565**, reached at a step of **63.47893 degrees**. This increases the additive margin per imaginary reading by a factor of about 2.56. The triangle orders must remain consistent across circles. Exact placement is assumed.

## Why equal steps suffice

On the north Veronese circle write $a=2-\sqrt3$, $q=1-a^2$, $b=(1+a)/2$, $c=(1-a)/2$. Each overlap at phase increment $u$ is $(b+cu)^2$ for $|u|=1$. The three increments $u,v,w$ obey $uvw=1$. With $s=u+v+w=X+iY$, the triple trace is

$$
T=(b^3+c^3+b^2c\,s+bc^2\,\bar s)^2
=\left[(1+3a^2+qX+i a qY)/4\right]^2.
$$

The other cases use $T$ or its conjugate by the circle identities. Thus $|\Im T|=a q |(1+3a^2+qX)Y|/8$. At a nonzero maximum its derivative with respect to $X$ cannot vanish. The map from the two independent increment angles to $(X,Y)$ must therefore be singular. In complex coordinates $(s,\bar s)$ its Jacobian is, up to a nonzero constant, $(u-v)(u-w)(v-w)$, obtained by differentiating with $w=1/(uv)$. Hence two increments agree. Cyclic permutation and reversal reduce the computation to $u=v=e^{id}$ with $0\le d\le\pi$.

## One-variable check

Set $x=\cos d$ and $A=1+3a^2+q(2x+2x^2-1)$. Then $Y=2\sin d(1-x)$ and the objective squared is

$$
M^2=(aq/4)^2(1-x^2)(1-x)^2 A^2.
$$

Endpoints and zeros of $A$ give zero. At other maxima the factor

$$
(1-x^2)A'-(1+2x)A
=(48-32\sqrt3)(x+1/2)(x^2+x/2-1+\sqrt3/3)
$$

vanishes. The three candidates give magnitudes in $(0.014,0.015)$, $(0.045,0.046)$ and $(0.007,0.008)$ for $x=-1/2$, $-1/4+\sqrt{153-48\sqrt3}/12$ and $-1/4-\sqrt{153-48\sqrt3}/12$, respectively. The positive root wins. This optimizes this particular imaginary-part test at fixed heights. It does not optimize statistical inference or a physical detector.

Run `python spacing.py` with SymPy and NumPy. The script checks the Jacobian, stationary polynomial and bounds, then evaluates the original overlaps on 518,400 pairs of spacings as a diagnostic. See [receipt](receipt.txt). This is an ordinary derivation for review. The existing Lean build covers other results.

Research direction by Jeromie Beasley. GPT derived the optimization from the Open Math round example and implemented the checks. See [background and attribution](../round-three).

Copyright © 2026 Jeromie Beasley. [CC BY 4.0](../../LICENSE-CC-BY-4.0.md) for text, [MIT](../../LICENSE) for scripts and generated checks under the [repository policy](../../LICENSING.md).
