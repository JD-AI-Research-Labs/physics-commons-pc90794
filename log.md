# Working log for PC-90794

24 December 2026, UTC.

* 14:29–14:31. Read #5817 and the current catalog entry (PC-090794, expert verification, open), checked the issue search for 90794 and the current participation instructions. The issue search returned only the proposal. The main question requires the thermodynamic limit first, including its position inside the time average. A calculation for the nominal integral equations alone would leave the quench action and its relation to the dynamics unproved.
* 14:31–14:34. Reviewed the original BEC quench and the finite Bethe overlaps, including the odd particle number case. Searches for a rigorous solution of the saddle point and quench dynamics found the formal treatment and work on representative states. The starting aim was to prove the quench-action concentration in the actual initial state for all couplings and use Hellmann–Feynman to extract the pair contact without assuming a thermodynamic form-factor formula. This addresses two explicit gaps in the proposal. Also considered a dynamical argument from a virial relation or bilocal current representation, but the coherent near-resonant terms and the pointwise thermodynamic upper and lower limits require control beyond the diagonal expectation.
* 14:34–14:36. Derived a normalization identity for the saddle. The hypergeometric product at opposite arguments gives the required filling ratio. Zero-freeness follows from an energy identity with a Robin boundary term for a Bessel solution. Evaluating the Poisson extension at height one gives the integral equation. Its expansion high above the real axis yields the exact normalization and second moment. This motivates comparison of finite overlap probabilities with independent Bernoulli occupations evaluated at the inverse of the configuration's own counting function.
* 14:36–14:38. Checked Brockmann (41), Brockmann et al. (46), the vanishing statement following (46), the even formula restated by De Nardis et al. (7), the Bethe basis theorem of Dorlas as summarized by van Diejen §6, and the predicted contact in Kormos et al. The comparison works globally by compactness of the counting functions on bounded intervals, a relative bound near zero, and uniform log-odds control near infinity. A full occupation-measure large-deviation principle and energy-weighted upper bounds are accessible by the same method.
* 14:38–14:41. Wrote the proof of the large-deviation principle. The natural weak coordinate is the counting-function pushforward. The local upper bound follows by exponential tilting, and the lower bound follows by filling bins at exactly the finite particle count. Tightness survives multiplication by the energy density since the independent comparison has fourth-power tails. Derived the contact by differentiating each Bethe branch, including at energy crossings. It is a bounded weakly continuous functional after symmetrization. The energy-weighted estimate then gives a uniform all-time reduction, with the remaining interference term specified in (20).
* 14:41–14:44. Considered point-split momentum currents as a possible route to the interference term. The pressure-density identities leave additional local terms and a change of order of limits would require a separate justification. For weak coupling instead, wrote the defect from unit contact as the sum of a local quadratic term and a positive resolvent term. The imaginary part of the logarithmic derivative of the same hypergeometric function gives the source of the latter. The semicircle contributes to the first term. Its exterior tail contributes to the second. Positive coefficients give direct control through the edge.
* 14:44–14:46. Wrote weak.md and verified the coefficient integrals separately. Used the series for the overlap distribution to check the normalizations, the contact from the derivative equation, and the weak-coupling decomposition. A preliminary 400-node quadrature gave poor resolution for the smallest tested coupling. The code below uses 800 and 1,200 nodes. The results reproduce the values printed in #5817, including 0.5903752948 for the contact at unit coupling and 2.5643621 and 2.6560453 for the scaled contact at 100 and 1,000. At 0.001 the two values for the weak scaled defect were 0.9940833 and 0.9940766. This is a consistency check without certified error bounds.
* 14:46–14:48. Found a contour argument for convergence of the inverse-coupling expansion. Moving the contour a fixed distance upward leaves only one pole near the origin. Its residue defines a small bounded evaluation operator on an analytic strip. Computed the second coefficient from the cosine representation of the kernel and the local hypergeometric series. Wrote strong.md. Corrected the Granet–Essler section number for their concluding discussion.

### Numerical consistency check

Use Python with NumPy. In order, the output reports coupling, node count, contact, coupling times contact, scaled weak defect, its two parts in (W2), and the largest of the two relative sum-rule residuals and the unscaled decomposition residual.

```python
import numpy as np
from math import pi
def test(c, n):
    t = 1/c
    a = 2*np.sqrt(t) if t >= 1 else np.sqrt(t)
    v,w = np.polynomial.legendre.leggauss(n)
    x = a*np.tan(pi*v/2)
    w *= a*pi/2*(1+(x/a)**2)
    term = 16*t*t/((4*x*x)*(4*x*x+1))
    den = 1+term
    num = 2*term
    for k in range(2,700):
        term = term*(2*k)*(2*k-1)*4*t/((k+1)*(k-1)*(4*x*x+k*k))
        den += term
        num += (k+1)*term
        if np.max(term/den)<1e-18:
            break
    rho = w*num/(4*pi*den)
    dx = x[:,None]-x[None,:]
    K = 2/(1+dx**2)*rho
    B = np.diag(1+K.sum(axis=1))-K
    d = x-(K*dx).sum(axis=1)
    g = 2/t**2*np.dot(x*rho,np.linalg.solve(B,x-d))
    I1 = (K@np.ones(n))@rho/(4*t*t)
    I2 = (d*rho)@np.linalg.solve(B,d)/(2*t*t)
    print(c,n,round(g,10),round(c*g,7),round((1-g)*2/np.sqrt(c),7),
          round(I1*2/np.sqrt(c),6),round(I2*2/np.sqrt(c),6),
          'residual',f'{max(abs(1-rho.sum()/t),abs(1-rho@(x*x)/(t*t)),abs(1-g-I1-I2)):.2g}')
for c in [1,100,1000,1e-2,1e-3]:
    for n in [800,1200]:
        test(c,n)
```
* 14:48–14:49. Complete recheck after the reference correction. Confirmed the even and odd determinant normalizations, the analytic half-plane and boundary behavior, the two Poisson moments, the inverse counting map, both entropy bounds, and the energy-weighted tightness estimate. Recomputed the symmetrization, crossing argument, two strong coefficients and the weak edge estimates, including the exterior resolvent integral. Checked that (19) is uniform in time and that (20) retains the original order of limits. Repeated the displayed check at both mesh sizes and verified the cross-links. No remaining issue found in this pass. The original task remains open because the interference within the shrinking saddle region is not controlled in its required order.
* 14:50. Additional comparison with [Perfetto, Piroli and Gambassi](https://arxiv.org/pdf/1904.06259). They study large deviations of work via a quench-action functional integral. Equation (11) here concerns the full empirical rapidity measure with the weak topology. Equation (12) multiplies the mass of closed sets by a linear energy weight. It does not assert exponential suppression of upper deviations of the energy itself, which is an unbounded statistic discontinuous in this topology. This scope check leaves the proof unchanged.
