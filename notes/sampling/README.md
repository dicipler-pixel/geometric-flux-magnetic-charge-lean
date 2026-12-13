# A sufficient mesh bound for recovering the flux

The obstruction for finite samples needs a positive control. Suppose a two-level Bloch map $n$ is globally $L$-Lipschitz in round angular distance. A certified upper bound on the metric gives $L=2\sqrt{\sup \lambda_{\max}(g)}$ using the round frame and the Pauli normalization. An observed maximum over isolated samples does not certify this supremum.

Let a triangulation have a known bound $h$ on the intrinsic distance from each point of each face to every vertex of that face. Suppose each observed oriented Bloch vector is within angle $\delta$ of the true vector. If

$$Lh+\delta<\pi/2,$$

the normalized barycentric interpolation of the observed vectors has **exactly the true degree**. At a point $x$ of a face every observed vertex lies in the open hemisphere centered on $n(x)$. Their convex average has positive dot product with $n(x)$ and cannot vanish. Normalizing gives a continuous interpolation agreeing across edges. Straight-line interpolation with the true map followed by normalization gives a homotopy. Thus its degree, computed by summing oriented spherical triangle areas divided by $4\pi$, equals the lower-band flux. This requires oriented state data. A metric bound alone cannot choose a sign.

For uniqueness alone, a sample net of covering radius $r$ suffices when $Lr+\delta<\pi/2$. Two admissible maps fitting the same observations have pointwise distance at most $2Lr+2\delta<\pi$, so they cannot be antipodal and the same homotopy works. Equality is unsafe. The identity and reflection across the equator agree on every equatorial sample and have opposite degree. An antipodal pair of equatorial samples already has covering radius $\pi/2$ and both maps have $L=1$. For absolute degree the identity and the Lipschitz fold $(x,y,|z|)$ give the same boundary failure in the Lipschitz class.

[Sampling.py](Sampling.py) checks through and folded cubic controls, using the safe bound $L=3$ and $h\le2\pi/n$ from the latitude and longitude increments. The cubic absolute-value fold here is only twice continuously differentiable. Two coarse meshes happen to give correct answers without satisfying this bound. Count them as uncertified. The analytic adaptive obstruction and this certificate have compatible hypotheses.
 
Run `python Sampling.py` with NumPy. At twelve divisions the conservative bound is exactly the excluded endpoint. The [finite-query construction](../orientation/Builder.md) explains why an unknown Lipschitz constant cannot be replaced by any finite set of exact local derivatives.

Copyright © 2026 Jeromie Beasley. [CC BY 4.0](../../LICENSE-CC-BY-4.0.md) for prose, [MIT](../../LICENSE) for code and generated outputs. See [licensing](../../LICENSING.md).
