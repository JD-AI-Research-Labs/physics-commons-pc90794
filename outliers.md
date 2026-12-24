# Upper energy deviations at fixed density

This supplement to [the quench-action proof](proof.md) treats the actual spectral measure of the condensate at every fixed $c>0$, with $L=N\to\infty$. Write $E$ for the measured energy after the quench. We prove that, for every fixed $w>0$,
$$
 \boxed{\displaystyle
 \mathbb P_N(E/L>c+w)\sim
        \frac{\sqrt2\,c^2}{3\pi\sqrt L\,w^{3/2}} .}                \tag{O1}
$$
In particular an exponential concentration result in a weak neighborhood of the saddle cannot be applied directly to excess energy. The asymptotic in (O1) is for cumulative probabilities. The finite-volume law is atomic. Equivalently, on compact subintervals of $(0,\infty)$ the rescaled measures $\sqrt L\,\mathbb P_N(E/L-c\in dw)$ converge vaguely to $\frac{c^2}{\sqrt2\pi}w^{-5/2}\,dw$.

[Perfetto, Piroli and Gambassi, §VI, especially (114) and its following discussion](https://arxiv.org/pdf/1904.06259) obtained an exponent $5/2$ for the work density in a limit of vanishing particle density, keeping the number of particles fixed. Here the particle density is one. We use energy per length measured relative to $c$, the limiting mean. A deterministic shift in the zero of work cancels when centering at the mean.

Use the notation of [the main proof](proof.md), in particular $A=cL$, $\tau=1/c$, $\rho_N=A^{-1}\sum\delta_{x_j}$ of mass $\tau$, positive Bethe index coordinates $u_i$, their occupations $n_i$, and $D(u)=u^2(u^2+1/4)$. Put
$$
 M_N=\int x^2\rho_N(dx)=\frac{E}{c^3L},\qquad
 d_N=W_2(\rho_N,\rho_*).
$$
Here $W_2^2$ is the infimum of $\int |x-y|^2\,d\pi$ over couplings of the two measures of mass $\tau$, with no normalization by $\tau$. For either $Y_N=M_N-\tau^2$ or $Y_N=d_N^2$, at any fixed $a>0$, we prove
$$
 \begin{aligned}
 \sqrt A\,\mathbb P_N(Y_N>a)&\longrightarrow k a^{-3/2},
     \qquad k=\frac{\sqrt2\,\tau^2}{3\pi},\\
 \sqrt A\,\mathbb E_N[(1+M_N)\mathbf1_{\{Y_N>a\}}]
       &\longrightarrow (1+\tau^2+3a) k a^{-3/2}.
 \end{aligned}                                                    \tag{O2}
$$
This gives (O1) by $a=w/c^3$. For example, in (19) of the main proof one may project onto a fixed closed $W_2$ ball of positive radius about $\rho_*$, replacing the exponential bound on the excluded squared norm plus scaled form by $O(N^{-1/2})$. The uniform error in contact is then $O(N^{-1/4})$ by form Cauchy–Schwarz. This does not control interference inside the ball.

## 1. Exchanging one pair of indices

If pattern $I$ has $i$ occupied and $j$ vacant, write $I'$ for the result of interchanging these two occupations. Both patterns have the required size. Constants below may depend on $c$. Uniformly for all sufficiently large $N$,
$$
 \frac{\mathbb P_N(I)}{\mathbb P_N(I')}
 \asymp\frac{D(u_j)}{D(u_i)} .                                     \tag{O3}
$$
More precisely, if both $u_i,u_j\ge U$ for large $U$, the ratio in (O3) divided by the displayed $D$-ratio is
$$
                         1+O(U^{-1}+A^{-1/2}).                     \tag{O4}
$$
We compare the positions of all common roots, including their reflections and a possible zero. Denote them by $z_k,z'_k$ in the two patterns and the replaced positive roots by $s,s'$. Subtracting (2) at common indices gives
$$
 \delta_k+\frac1A\sum_l h_{kl}(\delta_k-\delta_l)=b_k,\qquad
 \delta_k=z_k-z'_k,\qquad
 b_k=\frac{\theta(z'_k-s')+\theta(z'_k+s')-
                   \theta(z_k-s)-\theta(z_k+s)}{A},
$$
where $h_{kl}$ is the average of $K$ on the segment from $z_k-z_l$ to $z'_k-z'_l$. Thus $0\le h_{kl}\le2$. At either extreme of the differences one obtains $\max_k|\delta_k|\le4\pi/A$. The difference of the two counting function derivatives is bounded by $C/A$ everywhere, using this estimate, bounded $K'$ and the two changed roots. Both counting functions vanish at zero and have slope at least one, so $|\delta_k|\le C|z_k|/A$ as well. Since $|(\log D)'(u)|\le4/u$ on $u>0$, the total change of the common positive log factors is $O(1)$. The positions $s,s'$ are comparable to $u_i,u_j$ respectively as in §3 of the main proof. Together with (3)–(4) there this proves (O3).

For the refinement, $s,s'\ge U-\pi\tau$. We have
$$
       |b_k|\le\frac{C(1+|z_k|)}{AU}.
$$
For $|z_k|\ge U/4$ this follows from boundedness of $\theta$. Otherwise the sum $\theta(z-s)+\theta(z+s)$ vanishes at zero and has derivative $O(U^{-2})$ up to $z_k$ and likewise for the primed pair. Furthermore $h_{kl}|z_k-z_l|\le C$ by the first displacement estimate and the decay of $K$. With $B$ a sufficiently large constant, application of the left-hand matrix to $g_k=B+|z_k|$ gives at least $g_k-C\tau\ge g_k/2$. By comparison at a negative minimum,
$$
                     |\delta_k|\le C g_k/(AU).
$$
On $|x|\le1$ the counting function derivatives differ by at most $C/(AU)$, since $|K'(x-z)|\le C/(1+|z|)$ there, and the changed terms are $O(U^{-2}/A)$. This again gives a relative displacement bound, now $C/(AU)$ for $0<|z_k|\le1$. For larger roots this bound already follows from the estimate with $g_k$. The common log factors thus change by $O(1/U)$. Replacing $s,s'$ by $u_i,u_j$ in the other two log factors costs only $O(1/U)$.

Finally match root labels by reflection pairs. In (4) of the main proof the diagonal determinant factors cancel, except for the possible zero entry whose logarithm changes by $O(1/A)$. The two normalized matrices $B$ used there differ by $O(A^{-2})$ per common entry and $O(A^{-1})$ in the two changed rows and columns, by the uniform displacement and derivative bounds. On the common block the Frobenius norm is $O(A^{-1})$, giving trace norm $O(A^{-1/2})$. The rest has bounded rank and Frobenius norm $O(A^{-1/2})$. The same trace bound applies to each compression. Since $I-B\ge(1+2\tau)^{-1}I$, integrating the log-determinant derivative along the line segment gives a change $O(A^{-1/2})$ on each subspace. This proves (O4).

## 2. Rare occupations

Choose a bounded positive interval $J$ containing more than $m+\epsilon A$ sites for all large $A$ and some fixed $\epsilon>0$, where $m=\lfloor N/2\rfloor$. For $u_i>U_0>\sup J$ we have
$$
        \mathbb P_N(n_i=1\mid\text{any fixed occupations at other sites above }U_0)
                    \le C u_i^{-4}.                               \tag{O5}
$$
Here we may prescribe any finite list with positive conditioning probability. From each pattern with $i$ occupied there are at least $\epsilon A$ choices of vacant site in $J$. Make the exchange into $J$, preserving the conditioning. Each result can arise from at most $C A$ choices. Summing (O3) proves (O5) with $C$ independent of $U_0$. Increase $U_0$ so that the right side is below $1/2$. In particular the entire sequence above $U_0$ is stochastically dominated by independent Bernoulli variables $\xi_i$ of parameters $C u_i^{-4}$. Generate the sequence in order, at each step using the same uniform random number for the conditional occupation and the dominating variable.

In fact, along every sequence with $A\to\infty$ and $u_i\to\infty$,
$$
                 D(u_i)\,\mathbb P_N(n_i=1)\longrightarrow \tau^2. \tag{O6}
$$
Fix large $U>U_0$ and compare with each $u_j\in[U,2U]$, taking $u_i>2U$. Summing (O4) over the exchange bijection gives
$$
 D(u_i)\mathbb P_N(n_i=1,n_j=0)
   =\big(1+O(U^{-1}+A^{-1/2})\big)
        D(u_j)\mathbb P_N(n_i=0,n_j=1).
$$
By (O5) the extra vacancy conditions on both sides change the marginal probabilities by relative errors $O(U^{-4})$. Average over $j$. For fixed $U$, the average of $D(u_j)\mathbb P_N(n_j=1)$ tends as $A\to\infty$ to
$$
 \frac1U\int_U^{2U}D(u) f(T_{q_{\rho_*}}(u))\,du
$$
by the concentration and coordinate change in §4 of the main proof. The summands correspond to a bounded test on this fixed interval with no limiting mass at its endpoints. As $U\to\infty$ the average tends to $\tau^2$ by the series of §2 and $T_q(u)=u+O(1)$. This proves (O6).

Let $Z_N$ be the largest $2u_i^2/A$ among occupied positive sites. For fixed $b>0$, (O6) is uniform above $\sqrt{Ab/2}$ by the sequential formulation. Hence the expected number of occupied sites above this threshold is asymptotic to
$$
      \frac{A\tau^2}{2\pi}\int_{\sqrt{Ab/2}}^\infty u^{-4}\,du
                         = \frac{k}{\sqrt A\, b^{3/2}} .
$$
The integral comparison uses the mesh $2\pi/A$. By (O5) the probability of two or more, as well as the expected number of pairs there, is $O_b(A^{-1})$. Thus $\sqrt A\,\mathbb P_N(Z_N>b)\to k b^{-3/2}$.

## 3. From one extreme pair to total energy

Fix small $\eta>0$. Choose $U>U_0$ large enough, fixed independently of $A$. The contribution to $M_N$ from sites with $u_i\le U$ lies within $\eta$ of $\tau^2$ except on an event of exponentially small probability. Indeed it is $2\int_{[0,U]} T_{q_{\rho_N}}(u)^2\,d\sigma_N$, continuous at the saddle since the limit has no atom at $U$. Its limiting value approaches $\tau^2$ by (8). This uses only weak concentration.

For fixed $\delta>0$ the contribution from $U<u_i\le\delta\sqrt A$ is dominated by
$$
    T=\frac2A\sum_{U<u_i\le\delta\sqrt A} u_i^2 \xi_i,\qquad
    \mathbb E T\le C/U,\qquad
    \operatorname{Var} T\le C\delta/\sqrt A
$$
by (O5) and $x_i\le u_i$ for positive roots. Increase $U$ so that $\mathbb E T\le\eta/2$. The probability that this contribution exceeds $\eta$ is at most $C\delta/(\eta^2\sqrt A)$ by Chebyshev. Above $\delta\sqrt A$ there is at most one occupied site except with probability $O_\delta(A^{-1})$. Its contribution, if present, is between $(1-\pi\tau/(\delta\sqrt A))^2 Z_N$ and $Z_N$.

For $0<3\eta<a$ and $2\delta^2<a-3\eta$, these estimates squeeze $\mathbb P_N(M_N>\tau^2+a)$ between the probabilities for $Z_N>a+3\eta$ and $Z_N>a-3\eta$, up to errors bounded by $C\delta/(\eta^2\sqrt A)+o_\delta(A^{-1/2})$ at fixed $\eta$. Multiply by $\sqrt A$, let $A\to\infty$, then $\delta\downarrow0$, then $\eta\downarrow0$. This gives the first line of (O2) for the energy.

For uniform integrability at this scale, for large $t$ one has
$$
                   \mathbb P_N(M_N>t)\le C A^{-1/2}t^{-3/2}.
$$
Indeed the sites up to $U_0$ contribute at most $\tau U_0^2$. The probability of any occupied site above $\sqrt{At}$ is at most $C A^{-1/2}t^{-3/2}$ by (O5). In between, the dominating sum as above has bounded mean and variance at most $C\sqrt t/\sqrt A$, so Chebyshev gives the same bound. The second energy limit in (O2) now follows by integrating the tail above $\tau^2+a$. In detail, the indicator times $1+M_N$ has expectation $(1+\tau^2+a)\mathbb P_N(M_N>\tau^2+a)+\int_a^\infty\mathbb P_N(M_N>\tau^2+b)\,db$. On bounded intervals starting at $a$ use monotonicity and the first limit.

Finally for measures $\rho$ converging weakly to $\rho_*$ with $\int x^2\,d\rho\le H$ fixed,
$$
 W_2(\rho,\rho_*)^2-\left(\int x^2\,d\rho-\tau^2\right)\to0 .
$$
Indeed the maximal coupling integral of $xy$ tends to $\tau^2$. For the lower bound take the increasing quantile coupling after division by mass, restoring the factor $\tau$ at the end. Quantiles converge almost everywhere to those of the limit under weak convergence, by testing distribution functions on either side of continuity points of the limit quantile. For the upper bound take a weakly convergent subsequence of near-maximizing couplings using tightness. Integrals of $xy$ pass to the limit in both cases. The tail on $|y|>R$ is at most $\sqrt{H\int_{|y|>R} y^2\,d\rho_*}$ by Cauchy–Schwarz, and on $|y|\le R, |x|>S$ it is at most $RH/S$. For the limiting identical marginals the maximal value is $\tau^2$ by Cauchy–Schwarz.

Consequently on $M_N\le H$ the two candidate statistics in (O2) differ by less than any fixed tolerance except on an exponentially small event by weak concentration. The removed event $M_N>H$ has scaled weighted mass $O(H^{-1/2})$ by the uniform tail estimate. Squeeze between the two energy asymptotics at neighboring thresholds, send $H\to\infty$ and then the tolerance to zero. This completes (O2).


## Audit note

On 24 December 2026 at 14:55–14:58 UTC, after checking the main proof, I used the mean sum rule to see that energy-weighted concentration survives in the second-moment topology. Exchanging a large index with a vacant bounded one then suggested stochastic domination of the energetic outliers. At 14:58–14:59 I checked §VI of Perfetto, Piroli and Gambassi, and refined the exchange estimate using a linear-growth comparison function. This makes the prefactor accessible through a fixed high interval followed by a second limit. The calculation was written at 14:59–15:00 and checked at 15:00–15:01. I rechecked the reflection factors, derivative and determinant errors, the occupation bound under conditioning, threshold and variance estimates, the conversion $E/L=c^3 M_N$ and the quantile argument. As a finite consistency check for (O4), I solved (2) by Newton iteration for $N=20,101$, $c=1/4,1,4$, using the first $m-1$ positive indices and the remaining positive index at $u$ near $U$ versus $3U$. The largest absolute deviation from one after division by the $D$-ratio was about $0.4333,0.0340,0.00333$ at $U=100,1000,10000$ respectively. The determinant logs were checked by sums of eigenvalue logs of the two compressions. The asymptotic proof does not use numerical estimates.
