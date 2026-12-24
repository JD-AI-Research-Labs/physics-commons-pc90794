# Local energy statistics and two real-time amplitudes

Fix $c>0$ and use the notation of [the main proof](proof.md) and [the stable approximation](stable.md). Here $L=N$, $A=cL$ and the time evolution is that of [PC-90794](https://github.com/OpenRSI-Foundation/physics-commons/issues/5817). Write $p_c$ for the bounded continuous density with characteristic function $\phi_c$ in (S1). It exists by Fourier inversion. Consider both the energy law $\mathbb P_N$ and the finite positive measure
$$
                     d\mathbb Q_N=\frac{E}{cL}\,d\mathbb P_N .
$$
For either measure $\Pi$ and any $0\le\gamma<2/3$, put $h=L^{-\gamma}$. We prove
$$
 \sup_{x\in\mathbb R}
 \left|\frac{L^{2/3}}h\,\Pi(E\in[x,x+h])-
         p_c\left(\frac{x-cL}{L^{2/3}}\right)\right|\longrightarrow0.   \tag{L1}
$$
This is a local limit for atomic energies of the finite gas. For two independent measurements from $\mathbb P_N$ the same assertion holds for the difference $E-E'$ with center zero and density $p_c*p_c(-\,\cdot\,)$.

For the contact form $C_N=L^{-1}\partial_c H_{N,c}$ consider the amplitudes
$$
 B_L(t)=\langle\psi_0,\psi_t\rangle,\qquad
 D_L(t)= C_N(\psi_0,\psi_t).
$$
They equal $\int e^{-itE}d\Pi$ for the two measures respectively. Indeed the kinetic form vanishes against the constant state, so testing against an eigenvector gives the additional factor $E/(cL)$. The equality passes by form approximation and the exact first moment $c(L-1)$.

For $V_L=B_L$ or $D_L$ we prove
$$
 \begin{aligned}
 e^{icLt} V_L(t)&=\phi_c(-s)+o(1),\qquad t=sL^{-2/3},
                       &&s\text{ in compact sets},\\
 V_L(t)&=o(1),           &&L^{2/3}|t|\longrightarrow\infty,\
                                    |t|\le C L^\gamma,\\
 L^{2/3}\int_0^{T_L}|V_L(t)|^2\,dt
   &\longrightarrow
       \Gamma(5/3)\left(\frac{3\sqrt\pi}{4c^2}\right)^{2/3},
                       && L^{2/3}T_L\longrightarrow\infty,\
                                    0<T_L\le C L^\gamma .
 \end{aligned}                                                       \tag{L2}
$$
The second conclusion includes every fixed nonzero real time. For $D_L$ this quantifies loss of the initial component of the contact trace. We describe its relation to the remaining equal-time problem in §5.

## 1. Two marked high indices

For either $\Pi$ put $\Phi_L(\xi)=\int\exp(i\xi W_L)d\Pi$ with $W_L=(E-cL)/L^{2/3}$. Its limit on compact sets is $\phi_c$, uniformly, by (S1) and $\mathbb E_{\mathbb P_N}|E/(cL)-1|=O(L^{-1/3})$. To extend the frequency range choose $0<\eta<1/4$ so small that
$$
                   (2/3+\gamma)(1+4\eta)<4/3.
$$
For $1\le|\xi|\le C L^{2/3+\gamma}$ define
$$
           U=A^{1/3}|\xi|^{-\eta},\qquad t=\xi/L^{2/3}.
$$
In this range $U$ tends uniformly to infinity, $A/U^3=|\xi|^{3\eta}$ and $|t|U/A=o(1)$. We will prove
$$
 |\Phi_L(\xi)|\le C_1\left[
      e^{-c_1|\xi|^{3\eta}}+U^{-4}+|\xi|^{-2+4\eta}\right].          \tag{L3}
$$
Constants may depend on $c,\gamma,\eta$ and the fixed frequency-range factor.

First use $\mathbb P_N$. Except on an event of probability at most $C_2 e^{-c_2 A/U^3}$ there are at least two occupied positive sites in $[U,2U]$ and at most $C_3 A/U^3$ above $U/4$. The upper count follows from (O5) of [the outlier proof](outliers.md) by the exponential moment at one. For the lower count choose a fixed compact interval $J\subset(0,\infty)$ where the limit occupation mass is positive. Fewer than $c_3 A$ occupations in $J$ has probability exponentially small in $A$ for sufficiently small $c_3>0$ by the large-deviation upper bound of the main proof, using an interior continuous test. With $l$ occupations in $[U,2U]$ and the required count in $J$, move one occupied site of $J$ to a vacancy in $[U,2U]$. There are at least $c_4 A^2 U$ choices for $l\le c_5 A/U^3$, with at most $C_4 A(l+1)$ preimages for each result. The probability ratio of result to input is at least $c_6 U^{-4}$ by (O3). Thus for the shell probabilities $p_l$,
$$
               p_l\le C_5(l+1)U^3 A^{-1} p_{l+1}+C_5 e^{-c_7 A}.
$$
Choose $c_5$ small, then iterate with factor at most $1/2$ for $A/U^3$ sufficiently large. For bounded $A/U^3$ enlarge the constant. This proves the asserted lower-count estimate. Both count estimates transfer to $\mathbb Q_N$ with changed constants, since for any event $B$,
$$
                \mathbb Q_N(B)\le C\mathbb P_N(B)^{1/4}.
$$
Indeed $E/(cL)=c^2 M_N$ and the bad-event summation after (S6) applies to any $B$.

Restrict to the good counts. Mark two distinct occupied positive sites in $[U,2U]$ uniformly in order, and condition on all the remaining occupied sites. Call these the core. The two counts, including the number of ordered markings, are determined by the core. Hence the conditional weight of an admissible pair is proportional to the original weight evaluated with those sites added. The admissible grid consists of the ordered pairs of sites in $[U,2U]$, omitting coincidences and occupations already in the core. The omitted fraction is
$$
                   O\big((1+A/U^3)/(A U)\big)=O(U^{-4}).             \tag{L4}
$$
We now give smooth continuations of weights and phases over the full square to use cancellation in the two marked variables.

## 2. Uniform derivative estimates

Use continuous marked index coordinates $y_1,y_2$ in $[U-1,2U+1]$, adding their negatives too. Keep distinct labels even where coordinates coincide. Solve (2) of the main proof by strict convexity, without imposing order. Reflection is automatic and the solution is smooth by the positive Jacobian. Put $x=(x_k)$ for the resulting dimensionless roots. Let $w$ be the positive expression (3) of the main proof, multiplied by $E/(cL)$ when using $\mathbb Q_N$. It is a smooth function even across coincidences of positive labels. No assertion about Bethe vectors at such a coincidence is required. Write $\partial_i=\partial/\partial y_i$, $i=1,2$. We need
$$
 \begin{split}
   c_8 U\le \partial_i E\le C U,\qquad
   |\partial_{ij}E|\le C,\qquad
   |\partial_{112} E|+|\partial_{122}E|\le C/A,\\
   |\partial_i\log w|\le C/U,\qquad
   |\partial_{12}\log w|\le C/U^2 .
 \end{split}                                                       \tag{L5}
$$

Write $P_i$ for the two labels of the $i$th reflected pair, $e_i$ for the vector equal to $+1,-1$ there in positive, negative order and zero elsewhere. Define
$$
  (\mathcal L v)_k=A^{-1}\sum_\ell K(x_k-x_\ell)(v_k-v_\ell),
       \qquad R=I+\mathcal L .
$$
The inverse of $R$ is nonnegative by comparison at a negative minimum. It is symmetric and fixes constants, so is contractive in both $\ell^1$ and $\ell^\infty$. The derivative $v^i=\partial_i x=R^{-1}e_i$ therefore has these norms at most 2 and 1 respectively. Off $P_i$ its entries are $O(A^{-1})$ by the equation. In addition
$$
                    \|v^i-e_i\|_1\le\|\mathcal L e_i\|_1\le C/U^2 .
$$
Indeed the marked roots have modulus at least $U-O(1)$ and the core roots of modulus above $U/4$ number $O(A/U^3)$ by the count bound and $|x_k|\le |q(x_k)|$. For the other roots $K$ against either marked root is $O(U^{-2})$.

The mixed derivative $v^{12}=\partial_{12}x$ satisfies
$$
 (R v^{12})_k=
 -A^{-1}\sum_\ell K'(x_k-x_\ell)
                 (v^1_k-v^1_\ell)(v^2_k-v^2_\ell).
$$
The source is $O(A^{-1})$ on the four marked labels and $O(A^{-2})$ elsewhere. To check this, each first derivative is bounded by $C(\mathbf1_{k\in P_i}+A^{-1})$ at site $k$, and the two supports $P_1,P_2$ are disjoint. Thus $\|v^{12}\|_1=O(A^{-1})$ and the same entrywise bounds hold for $v^{12}$ by the equation.

**Energy.** With $z=R^{-1}\mathcal L x$, one has $\|z\|_\infty\le\tau$ by $|sK(s)|\le1$. Symmetry gives
$$
          \partial_i E=2c^2 e_i^{\mathsf T}R^{-1}x
                       =2c^2 e_i^{\mathsf T}(x-z).
$$
This avoids any assumption on the largest unmarked root. The first derivatives of $z$ are bounded, are $O(1/A)$ off their own marked pair, and $\|\partial_{12}z\|_\infty\le C/A$. To verify this, differentiate $Rz=\mathcal L x$. The first derivative source for $R\partial_i z$ is
$$
 A^{-1}\sum_\ell\big[(sK(s))'-K'(s)(z_k-z_\ell)\big]
                 (v^i_k-v^i_\ell),\qquad s=x_k-x_\ell.
$$
It is bounded on $P_i$ and $O(A^{-1})$ elsewhere. Contractivity and the equation give the same bounds on $\partial_i z$. Differentiating once in the other variable also brings down $(\partial_j R)\partial_i z$ on the left. Every source term then has either a difference of $v^{12}$ or a product of differences belonging to the two distinct pairs, with bounded coefficients. The same disjoint-support estimate gives $O(A^{-1})$ uniformly. This proves the energy estimates in (L5).

**Product weights.** The singular log derivatives at small roots require relative bounds. For $|s|\le1$, differentiate $q'(s)=1+A^{-1}\sum_\ell K(s-x_\ell)$ in the marked coordinates, obtaining
$$
       |\partial_i q'(s)|\le C/(A U^2),\qquad
       |\partial_{12}q'(s)|\le C/A^2 .
$$
Use the $\ell^1$ estimate on $v^i-e_i$, the decay of $K'$ at the marked roots, $\|v^{12}\|_1=O(A^{-1})$ and $\sum_\ell |v^1_\ell v^2_\ell|=O(A^{-1})$. As $q(0)=0$ throughout, differentiation of $q(x_k)$ at fixed unmarked index gives
$$
      |v^i_k|\le C |x_k|/(A U^2),\qquad
      |v^{12}_k|\le C |x_k|/A^2 \qquad (|x_k|\le1).
$$
Here $q''$ is bounded and $q'\ge1$. Thus for the sum of $\log D(x_k)$ over positive roots up to one the first and mixed derivative contributions are $O(U^{-2})$ and $O(A^{-1})$ by $|(\log D)^{(j)}(s)|\le C_j/s^j$, $j=1,2$. This partition of the derivative sums is pointwise. Larger roots cost $O(1/U)$ and $O(1/A)$ by the preceding $\ell^1$ estimates and the marked roots' sizes.

**Determinants.** Use the normalization in (4) of the main proof. The noncancelling diagonal factor, if present, is $Aq'(0)$ and has the required log derivative bounds. Set $r_k=q'(x_k)$ and $B_{k\ell}=K(x_k-x_\ell)/(A\sqrt{r_k r_\ell})$. Differentiating the sums defining $r_k$ as above gives
$$
 |\partial_i r_k|\le C(\mathbf1_{k\in P_i}+A^{-1}),\qquad
 |\partial_{12}r_k|\le C A^{-1}(\mathbf1_{k\in P_1\cup P_2}+A^{-1}).
$$
Consequently $\partial_i B$ has entries $O(A^{-1})$ in the marked rows or columns and $O(A^{-2})$ elsewhere. Its trace norm is $O(A^{-1/2})$ by bounded rank on the exceptional part and the Frobenius bound times $\sqrt N$ on the rest. The mixed derivative has entries $O(A^{-1})$ on the fixed four-by-four marked block, $O(A^{-2})$ where just one index is marked, and $O(A^{-3})$ elsewhere. Its trace norm is $O(A^{-1})$. The same bounds hold after compression to even and odd labels. Since $I-B\ge(1+2\tau)^{-1}I$, the log determinants have first and mixed derivatives $O(A^{-1/2})$ and $O(A^{-1})$ respectively by the trace formula, including the product of first derivatives.

Finally $E\ge c_9 A$ uniformly, since the core has order $A$ distinct sites with spacing $2\pi/A$ and $|x_k|\ge |q(x_k)|/(1+2\tau)$. Thus the extra factor for $\mathbb Q_N$ also satisfies (L5) by the energy bounds and $U^2\le A$. This finishes the derivative estimates.

## 3. Oscillatory sums on the two-dimensional grid

Write $d=2\pi/A$ for the index mesh. By (L5) the ratio of the maximum to minimum of $w$ on the square is bounded. Divide by the maximum, so its value is bounded above and below by positive constants, its first derivatives are $O(1/U)$ and the mixed derivative is $O(1/U^2)$. By (L4) restoring all forbidden sites in the normalized conditional sum changes it by $O(U^{-4})$.

For a coordinate direction $\mathbf e_i$ in the square introduce
$$
     \Delta_i=t[E(y+d\mathbf e_i)-E(y)],\qquad
     b_i(y)=\frac{1}{e^{i\Delta_i}-1},\qquad B_0=(|t|d U)^{-1}.
$$
By (L5) and $|t|U/A=o(1)$ we have $|\Delta_i|\asymp |t|d U=o(1)$, $|\partial_j\Delta_i|\le C |t|d$ and $|\partial_{12}\Delta_i|\le C |t|d/A$. Therefore
$$
 |b_i|\le C B_0,\qquad |\partial_j b_i|\le C B_0/U,\qquad
                 |\partial_{12} b_i|\le C B_0/U^2 .                 \tag{L6}
$$
This uses only the slightly enlarged square of §2.

Write $P(y)=e^{it E(y)}$. In the first coordinate use
$P(y)=b_1(y)[P(y+d\mathbf e_1)-P(y)]$ and sum by parts. The new coefficients are the two endpoint values of $\pm w b_1$ and first differences of $w b_1$ in the interior. Summed over the first coordinate their sup norms in the second coordinate total $O(B_0)$ and the sup norms of their second-coordinate first derivatives total $O(B_0/U)$. Indeed for differences use the first or mixed derivative times $d$ and count $O(U/d)$ terms. Apply the same summation in the second coordinate using $b_2$. The total absolute coefficient sum is then $O(B_0^2)$, by (L6). Since the normalizer is of order $(U/d)^2$, the normalized oscillatory sum is bounded by
$$
                  C B_0^2(d/U)^2=C/(|t|U^2)^2.
$$
This estimate is uniform over the core, so averaging over the core and adding back the bad-count and forbidden-site errors proves (L3). The centering in $W_L$ gives only a constant phase.

## 4. Fourier inversion

By (L3) we have for any fixed $C>0$
$$
       \int_{|\xi|\le C L^{2/3+\gamma}}
                    |\Phi_L(\xi)-\phi_c(\xi)|\,d\xi\longrightarrow0.  \tag{L7}
$$
Indeed the first and third terms of (L3) are integrable, the middle term costs $O(A^{-4/3}L^{(2/3+\gamma)(1+4\eta)})=o(1)$, and convergence on compact sets was proved in §1. The same estimate holds for squared moduli, since both transforms have modulus at most one. This proves (L2) by changing variables, using (L3) also for pointwise decay and evaluating the integral of $|\phi_c|^2$ on the positive half-line.

For (L1) write $a=h/L^{2/3}$. For any integrable continuous $g$ of compactly supported Fourier transform,
$$
  \frac1a\int g\left(\frac{W_L-z}{a}\right)d\Pi
             = p_c(z)\int g+o(1)
$$
uniformly in $z$. In Fourier inversion the error from replacing the characteristic function by $\phi_c$ is bounded by a constant times (L7). Replacing $\widehat g(a\xi)$ by $\widehat g(0)$ costs $o(1)$ by dominated convergence. The same applies to the difference of two independent energy measurements by the squared-modulus version of (L7).

For completeness one can bound $\mathbf1_{[0,1]}$ from above and below by such tests whose integrals approach one. Convolve the indicator with a nonnegative Schwartz function of integral one and compact Fourier support, scaled to width $\varepsilon$. Such a function is obtained by squaring a real Schwartz function of compact Fourier support and normalizing. The error is at most $C(1+\operatorname{dist}(x,\{0,1\})/\varepsilon)^{-2}$ including the endpoints. Add or subtract a sufficiently large fixed multiple of
$$
        g_0(x/\varepsilon)+g_0((x-1)/\varepsilon),\qquad
 g_0(x)=(\sin x/x)^2+
         \left(\frac{\sin(x-\pi/2)}{x-\pi/2}\right)^2 .
$$
The continuous extensions have compact Fourier support, and $g_0(x)\ge c_{10}/(1+x^2)$ by the two squared numerators. The integral cost is $O(\varepsilon)$. Use the two bounds and then let $\varepsilon$ decrease to zero, proving (L1).

## 5. Scope for the pair contact

Let $\Gamma$ be the trace map onto the direct sum of the ordered-pair hyperplane spaces with factor $1/\sqrt L$, so $\langle\Gamma\psi,\Gamma\varphi\rangle=C_N(\psi,\varphi)$. Denote by $P_0$ the orthogonal projection onto $\Gamma\psi_0$. Then exactly
$$
 g_2^{(N,c)}(t)=\frac{|D_L(t)|^2}{1-1/N}
                     +\|(1-P_0)\Gamma\psi_t\|^2 .
$$
Thus the initial component contributes zero to both thermodynamic limits at every fixed $t\ne0$, before time averaging. At the shrinking scale $t=sL^{-2/3}$ its contribution instead tends to $\exp(-4c^2|s|^{3/2}/(3\sqrt\pi))$. By [the elementary short-time bound (B1)](short-base.md), the **full** contact tends to one along every sequence $t\to0$ at fixed $c$ as $L\to\infty$. Thus at $t=sL^{-2/3}$ the orthogonal component has squared norm tending to $1-\exp(-4c^2|s|^{3/2}/(3\sqrt\pi))$. If $t\to0$ while $|t|L^{2/3}\to\infty$, asymptotically all the contact is in that complement.

More generally for $s,t\to0$ the difference between $\langle\Gamma\psi_s,\Gamma\psi_t\rangle$ and $D_L(t-s)$ is bounded by $\sqrt{K(s)K(t)}/c$ with $K(t)=\|\partial_1\psi_t\|^2$. Indeed subtract the kinetic form divided by $cL$ from the full energy pairing and apply Cauchy–Schwarz and symmetry. Thus the same crossover kernel describes the scalar products of the trace vectors at two vanishing times, up to an error tending to zero by (B1).

The estimate extends in integrated form to **any** time-independent orthogonal projection $P_L$ of finite rank on the trace space. For $0<T\le C L^\gamma$,
$$
  \int_0^T\|P_L\Gamma\psi_t\|^2\,dt\le
   (2\pi\|p_c\|_\infty+o(1))L^{-2/3}\operatorname{rank}P_L .         \tag{L8}
$$
Indeed $C_N\le H_{N,c}/(cL)$ gives a contraction sending $w_t=(H_{N,c}/(cL))^{1/2}\psi_t$ to $\Gamma\psi_t$. Define it first on the range of the square root using the form inequality, then extend by continuity and by zero on the orthogonal complement. The squared norm of $f\mapsto\int_0^T f(t)w_t\,dt$ on $L^2[0,T]$ is the operator norm of the integral kernel $\langle w_s,w_t\rangle=D_L(t-s)$. By (L7) this kernel can be replaced in operator norm up to $o(L^{-2/3})$ by
$e^{-icL(t-s)}\phi_c(-L^{2/3}(t-s))$, using the $L^1$ error on $[-T,T]$ and Young's inequality. Fourier transformation on the line bounds the latter norm by $2\pi L^{-2/3}\|p_c\|_\infty$, first extending inputs by zero. Apply the adjoint of $f\mapsto\int_0^T f(t)\Gamma\psi_t\,dt$ to an orthonormal basis of the projected subspace and sum the squared norms. This proves (L8).

These are results on the actual evolution. The equal-time contact also contains the orthogonal component. The product law for two independent energy measurements in (L1) does not give the off-diagonal form-factor weights of that component. Controlling it in the required limit remains open.
