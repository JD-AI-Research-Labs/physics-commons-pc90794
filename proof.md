# Concentration of the quench action and a formula for the dephased contact

This is a partial result on [PC-90794](https://github.com/OpenRSI-Foundation/physics-commons/issues/5817), the Lieb–Liniger quench from the constant state. We prove a large-deviation principle for the exact squared overlaps, obtain the proposed rapidity distribution as its unique zero, and derive the proposed contact formula from the quadratic form. In particular, for every $c=\gamma>0$,
$$
 \lim_{N\to\infty}\lim_{T\to\infty}
 \frac1T\int_0^T g_2^{(N,c)}(t)\,dt
 =g_2^{\rm QA}(c),\qquad
 \lim_{c\to\infty} c\,g_2^{\rm QA}(c)=\frac83.                    \tag{1}
$$
The [strong-coupling supplement](strong.md) proves convergence of the series near inverse coupling zero and gives its second coefficient. The [weak-coupling supplement](weak.md) proves the predicted square-root correction in the same order of limits.

This takes the time average **first**. The question puts thermodynamic upper and lower limits **inside** that average. For the latter order we prove a reduction uniform over all real times, with exponentially small error for each fixed neighborhood of the saddle. The remaining term in §6 involves interference within that neighborhood. We do not prove its long-time cancellation in the order required for $G^\pm$.

The target distribution and contact are from [De Nardis, Wouters, Brockmann and Caux, (28)–(30)](https://arxiv.org/pdf/1308.4310v4) and [Kormos, Chou and Imambekov, (6)](https://arxiv.org/pdf/1108.0145). The strong-coupling prediction appears also in [Kormos et al., p. 4](https://arxiv.org/pdf/1305.7202v1). Our inputs from Bethe ansatz are finite-volume results. We give the limiting argument since a formal saddle-point calculation, even with exact finite overlaps, would leave open the entropy, the logarithmic singularity at the origin, the unbounded rapidity tails and the passage to the contact. In particular no representative-state assumption is used. See also [Granet and Essler, §§1–2 and 7](https://arxiv.org/pdf/2102.09987) on the issue of typicality for time-dependent observables.

## 1. Finite spectrum and overlap law

Use the Hamiltonian and form of the question on a circle of length $L=N$, with contact form $C_N=L^{-1}\partial_c H_{N,c}$. Write
$$
 A=cL,\quad \tau=1/c=N/A,\quad
 x_j=\lambda_j/c,\quad
 \rho_N=\frac1A\sum_{j=1}^N\delta_{x_j},\qquad
 \theta(x)=2\arctan x,\quad K(x)=\theta'(x)=\frac2{1+x^2}.
$$
Here $\lambda_j$ are the real rapidities. For a finite positive measure $\rho$ of mass $\tau$, set
$$
 q_\rho(x)=x+\int\theta(x-y)\,\rho(dy),\qquad
 r_\rho=q_\rho'=1+K*\rho .
$$
Thus $1\le r_\rho\le1+2\tau$ and $|q_\rho(x)-x|\le\pi\tau$. The Bethe equations are
$$
 q_{\rho_N}(x_j)=2\pi I_j/A,\qquad
 E=\sum_j\lambda_j^2.                                              \tag{2}
$$
The $I_j$ are distinct integers for odd $N$, half-odd-integers for even $N$, in increasing order.

We use the periodic repulsive Bethe basis theorem of [Dorlas](https://doi.org/10.1007/BF02097001), see also [van Diejen, §6](https://arxiv.org/pdf/math-ph/0604029) for the corresponding description on removal of the center-of-mass motion. The normalized waves give an orthonormal eigenbasis. The logarithmic equations have a unique solution for each ordered set. Indeed their Jacobian after multiplication by $A$ is
$$
 \mathcal G_{ij}
 =\delta_{ij} A r_{\rho_N}(x_i)-K(x_i-x_j).
$$
It is $AI$ plus a nonnegative weighted graph Laplacian. This gives existence and uniqueness by minimizing a coercive strictly convex primitive, and real analyticity in $c>0$ by the implicit function theorem. The coordinate waves, finite plane-wave sums on each ordering chamber with smooth scattering coefficients at distinct real roots, can locally be normalized differentiably in $H^1$.

Let $\mathbb P_N$ give each eigenvector the squared modulus of its overlap with the constant normalized wave. Use [Brockmann (41)](https://arxiv.org/pdf/1402.1471) and [Brockmann et al. (46) and the text immediately after it](https://arxiv.org/pdf/1403.7469). Only reflection-symmetric sets of rapidities occur. They are exactly the symmetric index sets by (2). For $D(x)=x^2(x^2+1/4)$ the formula is
$$
 \mathbb P_N(I)=\frac{N!}{A^N}\,
 \frac{\det\mathcal G_+}{\det\mathcal G_-}\,
 \prod_{x_j>0}\frac1{D(x_j)},                                      \tag{3}
$$
where the subscripts denote restrictions to the even and odd subspaces under index reflection. In odd size there is one zero rapidity. In the orthonormal even basis of symmetric pairs and the zero coordinate, rescaling the last basis vector by $1/\sqrt2$ on both sides gives the matrix of (46b), hence its determinant is $\det\mathcal G_+/2$. This accounts for the factor two in (46a).

Uniformly over these sets,
$$
 \left|\log\frac{\det\mathcal G_+}{\det\mathcal G_-}
       -\mathbf1_{\{N\ {\rm odd}\}}\log A\right|\le C_\tau .          \tag{4}
$$
Indeed $R=\operatorname{diag}(Ar_{\rho_N}(x_i))$ commutes with reflection and its two restrictions have identical diagonal factors except possibly the zero site. The matrix $B=R^{-1/2}(K(x_i-x_j))_{ij}R^{-1/2}$ is positive semidefinite by the Fourier transform of $K$. Its trace is at most $2\tau$ and $I-B\ge(1+2\tau)^{-1} I$ by the graph Laplacian bound. Thus both logarithmic determinants of $I-B$ are bounded in modulus by $C_\tau\operatorname{tr} B$.

## 2. Analytic identity for the saddle

Set $y=4\tau$ and
$$
 F(z)={}_0F_1(;z;y)=\sum_{n\ge0}\frac{y^n}{n!(z)_n},
 \qquad
 a(x)=\frac{\tau^2}{D(x)}|F(2-2\mathrm i x)|^2,\quad
 f=\frac{a}{1+a},\quad \ell=\log(1+a).
$$
The rising factorial is $(z)_n$. Set $f(0)=1$. By the power series for $I_\nu$ and $|\Gamma(1+\mathrm i t)|^2=\pi t/\sinh(\pi t)$, this is precisely the Bessel expression in the question. We prove
$$
 \log a(x)=2\log\tau-\log D(x)+\frac{K*\ell(x)}{2\pi},
 \qquad
 \int_{\mathbb R}\ell(x)\,dx=4\pi\tau,\qquad
 \int_{\mathbb R} x^2\ell(x)\,dx=2\pi\tau^2.                       \tag{5}
$$
Lebesgue measure is understood in convolutions of functions. The first equation is for $x\ne0$.

First, $|F(-2\mathrm i x)|^2=1+a(x)$. Indeed the coefficient of $y^n$ in $F(z)F(w)$ is
$$
 \frac{(z+w+n-1)_n}{n!(z)_n(w)_n}
$$
by the finite Vandermonde identity. Setting $w=-z$ kills the linear term. For $n\ge2$ use $(n-1)_n/n!=(n+1)_{n-2}/(n-2)!$ to factor out $y^2/[-z^2(1-z^2)]$ and obtain the product $F(z+2)F(2-z)$ for the remaining series.

Second, $F$ has no zeros on $\operatorname{Re}z>0$. If it vanished there, $I_{z-1}(b)=0$ at $b=2\sqrt y$. For $w(t)=I_z(t)$ the power series gives $b w'(b)+z w(b)=0$. Integrate the modified Bessel equation $(tw')'=(t+z^2/t)w$ against $\bar w$ from zero to $b$. The zero-end term vanishes by $w(t)=O(t^{\operatorname{Re}z})$ and the differentiated expansion. We get
$$
 \int_0^b t(|w'|^2+|w|^2)\,dt
 +z|w(b)|^2+z^2\int_0^b |w|^2\,\frac{dt}t=0.
$$
After division by $z$ the real part is positive, a contradiction.

Consequently the Poisson formula gives, for $Y>0$,
$$
 \log|F(2Y-2\mathrm i x)|^2
 =\int_{\mathbb R}\frac{Y\ell(v)}{\pi(Y^2+(x-v)^2)}\,dv .        \tag{6}
$$
Indeed apply the bounded harmonic formula first above a line $Y=\delta>0$ and let $\delta\downarrow0$. At infinity $F(z)=1+O_\tau(1/|z|)$ uniformly on the closed right half-plane by the series. Near zero there is a simple pole, and the rest of the boundary is zero-free by the product identity. This gives an integrable logarithmic majorant near zero for the passage to the boundary. Taking $Y=1$ gives the first identity in (5).

For large positive real $z$ the series gives $\log F(z)=y/z-y^2/(2z^3)+O_\tau(z^{-4})$. Apply (6) at $x=0$ and let $Y\to\infty$. Since $\ell(v)=O_\tau(|v|^{-4})$ at infinity, the coefficients of $1/Y$ and $1/Y^3$ on the right are $\int\ell/\pi$ and $-\int v^2\ell/\pi$ by dominated convergence. This gives both integrals in (5).

Write $\mathcal K\phi=K*\phi/(2\pi)$. The operator $\mathcal K(f\,\cdot)$ is a strict contraction on bounded functions. Indeed $\mathcal K f$ is continuous, tends to zero at infinity, and is strictly below one at every point since $f<1$ almost everywhere. Therefore
$$
 r=1+\mathcal K(fr),\qquad
 \rho_*(dx)=\frac{f(x)r(x)}{2\pi}\,dx                              \tag{7}
$$
define a unique bounded $r$ with $r\ge1$. Differentiating (5) gives $r=(\tau/2)\partial_\tau\log a$ and $fr=(\tau/2)\partial_\tau\ell$. The differentiated quantities in these equations are bounded near zero, since $F(2-2\mathrm i x)$ does not vanish. The series gives $\partial_\tau\ell=O(|x|^{-4})$ at infinity, locally uniformly in $\tau>0$. These bounds justify the differentiations and yield
$$
 \int \rho_*=\tau,\qquad \int x^2\,\rho_*(dx)=\tau^2 .              \tag{8}
$$

## 3. A comparison with independent occupations

For an odd counting function $q=q_\rho$ as above with $\rho$ even, let $T_q=q^{-1}$. On the positive lattice
$$
 u_j=\frac{2\pi}A(j-\delta),\quad j=1,2,\ldots,\qquad
 \delta=\begin{cases}0&N\text{ odd},\\1/2&N\text{ even},\end{cases}
$$
use independent occupations $n_j\in\{0,1\}$ with success probabilities $b_q(u_j)=f(T_q(u_j))$. Denote this product law by $\Pi_q$. Since $b_q(u)\le C_\tau(1+u)^{-4}$ it has finitely many occupied sites almost surely. Each pattern with $m=\lfloor N/2\rfloor$ positive sites specifies one symmetric Bethe set by adding the reflected sites and, for odd $N$, zero.

The useful comparison uses a different product law for each pattern. Uniformly in all patterns of size $m$,
$$
 \log\mathbb P_N(I)=\log\Pi_{q_{\rho_N}}(I)+O_\tau(\log(2+A)).       \tag{9}
$$
Here the product on the right is evaluated at that one configuration. To prove (9), write $q=q_{\rho_N}$ and use
$$
 \log\Pi_q(I)=\sum_{x_i>0}\log a(x_i)-\sum_{j\ge1}\ell(T_q(u_j)).
$$
The second sum is
$$
 \frac A{4\pi}\int_{\mathbb R}\ell(x)r_{\rho_N}(x)\,dx
       +O_\tau(\log(2+A)).
$$
Indeed $u/(1+2\tau)\le T_q(u)\le u$, and $|(\log a)'(x)|\le C_\tau/x$ for $x>0$ by the series and nonvanishing in §2. For large $x$ one can differentiate the series termwise using $|2+k-2\mathrm i x|\ge2+k$ and $\ge 2x$. Thus $\ell(T_q(u))$ has derivative bounded by $C_\tau/[u(1+u)^4]$. Bound the mesh error by variation beyond the first interval and use the logarithmic bound on the first interval. By (5) the convolution term in the first sum cancels the portion containing $K*\rho_N$ in the second sum up to the bounded contribution of the possible zero root. The remaining terms are
$$
 2m\log\tau-\sum_{x_i>0}\log D(x_i)-N+O_\tau(\log(2+A)).
$$
This proves (9) by (3), (4) and Stirling's formula.

We record the uniformity needed to sum (9). Give the counting functions the distance
$$
 d(q,\tilde q)=\sup_{u>0}
       |\log a(T_q(u))-\log a(T_{\tilde q}(u))|
$$
(a pseudometric suffices). They are totally bounded for this distance. Indeed they have uniformly bounded first and second derivatives and vanish at zero. From every sequence extract a $C^1$ convergent subsequence on every compact interval. The corresponding inverses converge in $C^1$ there and have derivative at least $(1+2\tau)^{-1}$. Hence their ratios converge to one uniformly down to zero. At large $u$ the ratios are uniformly $1+O_\tau(1/u)$ by $|T_q(u)-u|\le\pi\tau$. The derivative estimate on $\log a$ proves the assertion. Weak convergence of measures of fixed mass implies local $C^1$ convergence of their counting functions, hence convergence for $d$.

If $d(q,\tilde q)\le\eta\le1$, then for patterns of size $m$
$$
 |\log\Pi_q(I)-\log\Pi_{\tilde q}(I)|\le C_\tau A\eta .              \tag{10}
$$
Each occupied log-odds term changes by at most $\eta$. For the sum over all sites use that the derivative of $\log(1+e^z)$ with respect to the log odds $z$ is the success probability, bounded along the segment by $C_\tau(1+u_j)^{-4}$. This proves (10) for large $A$.

## 4. Large deviations of the actual rapidities

Use weak convergence of measures of mass $\tau$, meaning testing against bounded continuous functions. Write $H(v\mid b)=v\log(v/b)+(1-v)\log((1-v)/(1-b))$ with the usual conventions at $0,1$.

**Theorem.** Under $\mathbb P_N$, the random measures $\rho_N$ obey a large-deviation principle with speed $A$ and good rate
$$
 \mathcal I(\rho)=\int_0^\infty \frac{r_\rho(x)}{2\pi}
     H\left(\frac{2\pi\,d\rho/dx}{r_\rho(x)}\,\middle|\, f(x)\right)\,dx .
                                                                         \tag{11}
$$
The rate is infinite unless $\rho$ is even, absolutely continuous and $0\le 2\pi\,d\rho/dx\le r_\rho$. It has the unique zero $\rho_*$ of (7). Moreover, for every closed set $F_0$,
$$
 \limsup_{N\to\infty}\frac1A\log
 \mathbb E_N\left[\left(1+\int x^2\rho_N(dx)\right)
                     \mathbf1_{\{\rho_N\in F_0\}}\right]
 \le-\inf_{F_0}\mathcal I .                                         \tag{12}
$$
The energy weight is useful because the contact is a quadratic form and the state need not have finite energy variance.

**Change of coordinates.** The map $\rho\mapsto\nu=(q_\rho)_\#\rho$ is a homeomorphism on the even positive measures of mass $\tau$. Continuity follows from local uniform convergence of the counting functions and tightness. For injectivity, the inverse positions $T(u)=T_{q_\rho}(u)$ solve
$$
 T(u)+\int\theta(T(u)-T(v))\,\nu(dv)=u .
$$
For two solutions their difference is bounded. Subtract, multiply by that difference and integrate against $\nu$. The double integral is nonnegative by symmetrization and monotonicity of $\theta$, forcing equality $\nu$-almost everywhere. For existence at finite support solve the finite weighted equations by strictly convex minimization, with weights the positive atom masses. Explicitly minimize $\tfrac12\int(T(u)-u)^2d\nu(u)+\tfrac12\iint \Theta(T(u)-T(v))d\nu(u)d\nu(v)$ with $\Theta'=\theta$, $\Theta(0)=0$. Symmetry follows by uniqueness. For general $\nu$ use approximation by even finite-support measures. The bound $|T(u)-u|\le\pi\tau$ gives tightness of preimages, proving existence and continuity of the inverse.

Let $\sigma$ be half the pushforward of $\nu$ under absolute value, on $[0,\infty)$. This is an equivalent coordinate of mass $\tau/2$. For the finite configurations it is
$$
 \sigma_N=\frac1A\sum_{j\ge1}n_j\delta_{u_j}
              +\frac{\mathbf1_{\{N\ {\rm odd}\}}}{2A}\delta_0 .
$$
For a proposed limit $\rho$ freeze $q=q_\rho$. With $d\lambda=du/(2\pi)$ on the positive half-line, the rate in (11) has the equivalent form
$$
 I_q(\sigma)=\int_0^\infty H(p(u)\mid b_q(u))\,d\lambda(u),
 \qquad p=d\sigma/d\lambda,\quad 0\le p\le1.                       \tag{13}
$$
Use $+\infty$ when the density condition fails. Equivalence follows by $u=q_\rho(x)$.

**Upper bound.** For any continuous compactly supported real $h$ on $[0,\infty)$, under the fixed product law,
$$
 \lim_{A\to\infty}\frac1A\log \mathbb E_{\Pi_q}e^{A\int h\,d\sigma_N}
 =\Lambda_q(h):=\int\log(1+b_q(e^h-1))\,d\lambda .                  \tag{14}
$$
This is a Riemann sum. Inserting the factor $1+A^{-1}\sum_j u_j^2 n_j$ leaves (14) unchanged, because under the exponential tilt each success probability is at most $C_h b_q(u_j)$ and $A^{-1}\sum u_j^2 b_q(u_j)$ is bounded. For admissible patterns this factor dominates the one in (12) up to a constant by $T_q(u)\le u$ for all such $q$, including $q_{\rho_N}$.

The supremum of $\int h\,d\sigma-\Lambda_q(h)$ over these tests equals (13). If $\sigma\not\le\lambda$, use arbitrarily large positive multiples of a nonnegative test witnessing this failure. Otherwise use the scalar Bernoulli variational identity on bounded intervals, truncating the optimizing log odds difference to $[-M,M]$ first. Bounded measurable tests can be approximated in $L^1(\lambda+\sigma)$ on compact intervals by continuous compactly supported ones, with a negligible enlargement of the interval. The log integrand is 1-Lipschitz in $h$. Then increase $M$ and the intervals by monotone convergence of the optimized values. This representation also proves lower semicontinuity when $q$ varies with $\rho$, by continuity in the change of coordinates.

In a sufficiently small weak neighborhood of $\rho$, (9)–(10) compare the actual weights with $\Pi_q$ up to a factor $\exp(C_\tau\eta A+o(A))$ for any prescribed $\eta>0$. Apply exponential Markov with (14) there and shrink the neighborhood to approximate $\int h\,d\sigma$. Taking the supremum and $\eta\downarrow0$ yields the local upper bound, including the weight in (12).

For exponential tightness use a finite $d$-net in (9)–(10) and $h(u)=\tfrac12\log(1+u)$ in the product bounds. For each net point the exponential moment with the extra weight is bounded by $C e^{CA}$, since $\sum_j(1+u_j^2)b_q(u_j)e^{h(u_j)}\le CA$. Thus the weighted mass of $\{\int h\,d\sigma_N>M\}$ is at most $e^{(C'-M)A}$ for large $A$. The complementary moment sublevels are compact at fixed mass. The same test, by compact truncations in the dual formula, gives $\mathcal I\ge\int h\,d\sigma-C$, hence compact rate sublevels. A finite cover on compact sets gives (12), in particular the ordinary closed-set bound.

**Lower bound.** First suppose $p$ in (13) has compact support. Choose $M$ beyond that support with $\lambda([0,M])>\tau/2$. Partition $[0,M]$ into finitely many intervals $B$ of small mesh, using a fixed endpoint convention. Require $k_B$ occupied sites in each interval and none outside, with
$$
 k_B=A\int_B p\,d\lambda+O(1),\qquad \sum_B k_B=m .
$$
This is possible since each interval contains $A\lambda(B)+O(1)$ sites. Round, clip to the available numbers and redistribute the bounded rounding discrepancy, using the positive total mass and spare capacity. The $O(1)$ bounds here may depend on the partition. All these patterns are in any given weak neighborhood of the target for sufficiently small mesh followed by sufficiently large $A$, by the continuous inverse map. Also (10) holds with any prescribed $\eta$.

Under $\Pi_q$ their log probability divided by $A$ has lower limit, as mesh tends to zero after $A\to\infty$, at least
$$
 \int_0^\infty [-p\log p-(1-p)\log(1-p)
       +p\log b_q+(1-p)\log(1-b_q)]\,d\lambda .
$$
Indeed the product of the binomial counts gives the first two terms by Stirling's formula and convergence of interval averages. On compact sets away from zero use uniform continuity for the log probabilities, and beyond $M$ use the integrable $O(u^{-4})$ tail of $\log(1-b_q)$. In $[0,\delta]$ the sum of absolute log probabilities divided by $A$ is at most $C\delta(1+|\log\delta|)+o(1)$ since each site costs at most $C+2|\log u_j|$ there. Thus the logarithmic endpoint causes no loss. Now (9)–(10) give the lower bound $-I_q(\sigma)$ on taking $\eta\downarrow0$.

For arbitrary finite rate, truncate $p$ beyond a growing cutoff and return the missing mass on a fixed bounded interval of spare capacity by adding a vanishing multiple of $1-p$. These densities converge in $L^1$ and their rates with the original $q$ converge by dominated convergence on the fixed interval and integrability of both the original entropy and the vacant tail. Replacing $q$ by the new counting functions costs $o(1)$ by the continuous version of (10), integrating the log-odds change against a fixed total mass and the change of the normalizing logs against $\lambda$. This proves the open-set lower bound.

Finally, zero rate forces $d\rho=f r_\rho\,dx/(2\pi)$ by (11), and conversely. The unique solution follows from (7)–(8). This proves the theorem.

## 5. The contact from rapidities

For a Bethe vector let $u_i=\partial_c\lambda_i$ at fixed $N,L,I$ and define
$$
 (\mathcal L_\rho w)(x)=\int K(x-y)(w(x)-w(y))\,\rho(dy).
$$
Differentiating (2) gives $(I+\mathcal L_{\rho_N})u=\mathcal L_{\rho_N}x$ on the roots, where $x$ on the right denotes the identity function. More generally, for any measure of mass $\tau$, let $u_\rho$ solve this equation on the real line. The right-hand side has supremum at most $\tau$ since $|zK(z)|\le1$. Divide by $r_\rho$ to obtain a contraction with norm at most $2\tau/(1+2\tau)$ on bounded functions. Positivity of the inverse and $(I+\mathcal L_\rho)1=1$ give $\|u_\rho\|_\infty\le\tau$.

Hellmann–Feynman on the common form domain yields the diagonal contact
$$
 C_N(I,I)=L^{-1}\partial_c E=2c^2\int x u_{\rho_N}(x)\,\rho_N(dx)
             =\mathcal C(\rho_N),
$$
where, by $u_\rho=\mathcal L_\rho(x-u_\rho)$ and symmetrization,
$$
 \mathcal C(\rho)=c^2\iint K(x-y)(x-y)
       \big[x-y-u_\rho(x)+u_\rho(y)\big]\,\rho(dx)\rho(dy).          \tag{15}
$$
This formula is bounded and weakly continuous at fixed mass. Indeed the solutions $u_\rho$ are uniformly bounded and equicontinuous, by their equations and the bounded derivatives of $K(z)$ and $zK(z)$. Along a weakly convergent sequence any locally uniform subsequential limit solves the limit equation by tightness, and uniqueness identifies it. The integrands in (15) are uniformly bounded and converge locally uniformly, proving continuity. For finite second moments, positivity and self-adjointness of $\mathcal L_\rho$ on $L^2(\rho)$ give the sharper bounds
$$
 0\le \frac{c^2}{1+2\tau}\iint F_2(x-y)\,\rho(dx)\rho(dy)
 \le\mathcal C(\rho)
 \le c^2\iint F_2(x-y)\,\rho(dx)\rho(dy)\le 2,
 \qquad F_2(z)=z^2K(z).                                            \tag{16}
$$
In fact the quadratic form of $\mathcal L_\rho$ is half the integral of $K(x-y)|w(x)-w(y)|^2$ against $\rho\otimes\rho$. Since $K\le2$, it is at most $2\tau\|w\|_2^2$. Apply the spectral theorem to $2c^2\langle x,(I+\mathcal L_\rho)^{-1}\mathcal L_\rho x\rangle$.

For fixed $N$ there is no need to assume simple energy levels. Differentiating the weak eigenvalue equation of a differentiable normalized wave $\phi_I(c)$ against any other basis vector at the same energy gives $C_N(J,I)=0$ for $J\ne I$. This applies also at accidental crossings. For finite spectral sums the infinite Cesàro average therefore keeps just the diagonal. The statement passes to the constant state by approximation in the form norm, since the nonnegative contact form satisfies $C_N\le H_{N,c}/(cL)$ and the approximation error in that norm is conserved. We conclude
$$
 \lim_{T\to\infty}\frac1T\int_0^T g_2^{(N,c)}(t)\,dt
   = \mathbb E_N\mathcal C(\rho_N)
   \longrightarrow \mathcal C(\rho_*).                             \tag{17}
$$

To identify this limit, let $h_1=r(x)(x-u_{\rho_*}(x))$. The equation for $u_{\rho_*}$ gives $h_1=x+\mathcal K(f h_1)$. This equation has a unique solution with $h_1-x$ bounded, since $\mathcal K(f x)$ is bounded and $\mathcal K(f\,\cdot)$ is a contraction. Our $h_1-x$ is indeed bounded by the equation and the finite first moment in (8). Then
$$
 \mathcal C(\rho_*)=\frac{c^2}{\pi}
 \int f(x)\big(r(x)x^2-h_1(x)x\big)\,dx=g_2^{\rm QA}(c).
$$
Thus the contact formula at the saddle follows from the actual finite-volume derivative.

**Strong coupling.** For $\tau\downarrow0$, $1\le r\le1+2\tau$ and the series gives $|F(2-2\mathrm i x)|^2=1+O(\tau)$ uniformly in $x$. Consequently
$$
 \int F_2(x)\,\rho_*(dx)
   =\frac{\tau^2}{2\pi}\int_{\mathbb R}
        \frac{8\,dx}{(1+x^2)(1+4x^2)}+O(\tau^3)
   =\frac43\tau^2+O(\tau^3).                                      \tag{18}
$$
Indeed $F_2 a/(2\pi)$ gives the displayed leading integrand. Replacing $a$ by $f$ costs $O(\tau^3)$ since $a-f=af$, $F_2 a\le C\tau^2$ and $\int f\le 2\pi\tau$. Next, by evenness of $\rho_*$ and boundedness of the fourth derivative of $F_2$,
$$
 \left|\frac{F_2(x-y)+F_2(x+y)}2-F_2(x)-F_2(y)\right|
 \le C x^2 y^2 .
$$
The difference and its first normal derivative vanish on either axis. Integrate its bounded mixed derivative of order $(2,2)$. By (8) the double integral in (16) thus equals $2\tau\int F_2\,d\rho_*+O(\tau^4)$. This proves $g_2^{\rm QA}(c)=8/(3c)+O(c^{-2})$ and completes (1).

## 6. A uniform reduction for the order in PC-90794

Fix $c>0$ and **any** weak neighborhood $\mathcal U$ of $\rho_*$. Let $P_{\mathcal U}$ be the orthogonal projection onto the Bethe vectors with $\rho_N\in\mathcal U$ and set $\chi_t=P_{\mathcal U}\psi_t$ without renormalizing. For a constant $a_{\mathcal U,c}>0$ and all large $N$,
$$
 \sup_{t\in\mathbb R}
 \left(\|\psi_t-\chi_t\|^2+
 \frac{\mathcal E_{N,c}(\psi_t-\chi_t)}{cL}\right)
 \le e^{-a_{\mathcal U,c}N}.                                       \tag{19}
$$
In fact the two terms are expectations over the excluded sets with weights $1$ and $c^2\int x^2\rho_N(dx)$ respectively. Apply (12), using uniqueness of the zero and compactness of rate sublevels. Since $C_N\le H_{N,c}/(cL)$, the full contact changes by at most $2e^{-a_{\mathcal U,c}N/2}$ uniformly in time. Moreover the diagonal part retained in this subspace tends to $g_2^{\rm QA}(c)$ by (16) and (17).

In particular define $R_N^{\mathcal U}(t)$ as the contact of $\chi_t$ minus its diagonal contribution, or equivalently
$$
 \sum_{\substack{I,J\ {\rm retained}\\E_I\ne E_J}}
 \overline{\langle\phi_I,\psi_0\rangle}\langle\phi_J,\psi_0\rangle
 e^{\mathrm i(E_I-E_J)t}C_N(I,J).
$$
Use common finite energy cutoffs and then their uniform-in-time limit as in §5. For the upper limits of the question we have the exact reduction
$$
 G^+(c)-g_2^{\rm QA}(c)=
 \limsup_{T\to\infty}\frac1T\int_0^T
          \limsup_{N\to\infty}R_N^{\mathcal U}(t)\,dt,               \tag{20}
$$
and likewise with both lower limits for $G^-$. One can also choose a sequence of neighborhoods shrinking sufficiently slowly to the saddle by a diagonal argument in (19).

The fact that every term with equal energies already vanishes off the diagonal does not settle (20). The fixed-volume Cesàro calculation gives no uniform control of close frequencies or of the pointwise thermodynamic limits. In fact $R_N^{\mathcal U}(0)\to1-g_2^{\rm QA}(c)$ even for arbitrarily small fixed neighborhoods. The initial coherence therefore survives concentration. What remains for the main question is to show that both right-hand sides in (20) are $o(1/c)$ at strong coupling, or to demonstrate failure of this claim.
