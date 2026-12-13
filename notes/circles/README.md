# Two circles hide the pair data. Only one hides every ordered trace.

**Jeromie Beasley · Research note for review · 13 December 2026**

This is a further test for the [two round families](../round-three) with fluxes zero (global frame G) and $-2$ (Veronese V). Longitude increases in the same sense on both circles. Keep the latitude and longitude labels fixed.

Set $a=2-\sqrt3$. At $z=\pm a$ every transition probability between points on the same circle agrees between G and V. What happens if a measurement includes orientation?

## All word lengths

Subtract one from each Veronese weight by a local overall phase. Both weight lists are now $(-1,0,1)$. On each individual circle the radial phases are constant, so a fixed diagonal unitary removes them from the calculation. The G probabilities on both circles are

$$ p=(1-\sqrt3/2,\ -3+2\sqrt3,\ 3-3\sqrt3/2). $$

At the southern circle V has exactly this vector. At the northern one V has the reversed vector. For a longitude increment $d$, write $K_p(d)=p_0e^{-id}+p_1+p_2e^{id}$. Reversal of $p$ conjugates $K_p$. The trace of a cyclic product of rank-one projectors is the product of these inner products around the cycle, since all local frame phases cancel.

Thus **every** ordered trace agrees on the southern circle and is complex conjugated on the northern circle, for every finite list of points confined to that circle. The statement includes traces that vanish. It needs no choice of argument for a zero. There is no assertion here about words mixing circles. Conjugating just one family swaps the roles of north and south.

## A test insensitive to common reversal

Use the same ordered longitudes $(0,\pi/2,\pi)$ on both circles. The trace $T=K_p(\pi/2)^2K_p(-\pi)$ equals

$$
T=112\sqrt3-194+i(336-194\sqrt3).
$$

Both components are negative and their ratio is $\sqrt3$, so the phase is $-2\pi/3$. The imaginary part is approximately $-0.01785666836$.

| Family | North | South | Sign of the product of imaginary parts |
|---|---|---|---|
| G | $T$ | $T$ | positive |
| V | $\overline T$ | $T$ | negative |

A common reversal of both triangle orders or global complex conjugation flips both imaginary parts. The product sign survives. An independent reversal on only one circle defeats the test. With exact points, additive errors strictly smaller than $194\sqrt3-336$ in each imaginary part preserve the decision. This is a deterministic margin for these two families. It supplies no universal charge estimator. A cross-circle pair or the two poles can already distinguish these models if such comparisons are available.

## Checks and credit

Run `python circles.py` with SymPy and NumPy. The exact calculation checks the two probability vectors, triangle and signs. Matrix tests independently randomize component phases and local gauges for 360 words of lengths two through ten. See [receipt](receipt.txt). The all-length argument uses the product identity above.

Research direction by Jeromie Beasley. GPT derived the circle test and wrote the checks from the Open Math round frame. See [earlier geometry](../round-three) and [Avdoshkin and Popov on three-point geometry](https://arxiv.org/abs/2205.15353). No priority or formal verification claim.

Copyright © 2026 Jeromie Beasley. [CC BY 4.0](../../LICENSE-CC-BY-4.0.md) for text, [MIT](../../LICENSE) for code and generated checks. See [licensing](../../LICENSING.md).
