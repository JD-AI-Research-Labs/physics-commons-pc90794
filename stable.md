# A stable law for the energy of the quenched condensate

We use [the main proof](proof.md) and [the outlier estimates](outliers.md), with $L=N$, $A=cL$, $\tau=1/c$ and fixed $c>0$. Let $E$ be the measured energy in the state prepared in [PC-90794](https://github.com/OpenRSI-Foundation/physics-commons/issues/5817). Write
$$
     W_L=\frac{E-cL}{L^{2/3}} .
$$
We prove that $W_L$ converges in law and in first Wasserstein distance to a centered, spectrally positive stable law of index $3/2$. More precisely one can couple $W_L$ and $Z_c$ with
$$
 \mathbb E|W_L-Z_c|=O_c(L^{-1/60}),\qquad
 \mathbb E e^{itZ_c}
    =\phi_c(t)=\exp\left[-\frac{2c^2}{3\sqrt\pi}
                  |t|^{3/2}(1+i\,\operatorname{sgn}t)\right].        \tag{S1}
$$
The mean energy is $c(L-1)$, so centering at that value gives the same conclusion. The exponent in the error bound is only a convenient choice. The [local limit theorem](local-limit.md) below resolves intervals of fixed energy width, much smaller than the $L^{2/3}$ scale.

The coefficient agrees with the nonanalytic term in the thermodynamic work calculation of [Perfetto, Piroli and Gambassi, (59)–(60)](https://arxiv.org/pdf/1904.06259) at density one. A limiting generating function per unit length at fixed Laplace parameter does not in itself establish the law at a parameter shrinking with volume. We use the finite-volume squared overlaps throughout. In particular a growing collection of occupied high sites will be coupled to independent trials while accounting for the fixed particle number.

## 1. Quantitative concentration of the counting function

Use $q=q_{\rho_N}$, $q_*=q_{\rho_*}$, $T_q=q^{-1}$ and $T_*=q_*^{-1}$. On $[0,\infty)$ set
$$
 \sigma_N^+=A^{-1}\sum_{j\ge1}n_j\delta_{u_j},\qquad
 \beta_q(du)=f(T_q(u))\,\frac{du}{2\pi},\qquad
 b_j=f(T_*(u_j)).
$$
The possible half atom at zero in the main proof has been omitted. For a finite signed measure write $\|m\|_D=\sup_x |m((-\infty,x])|$. With $\epsilon=A^{-7/20}$ we claim
$$
 \|\sigma_N^+-\beta_q\|_D+\|\sigma_N^+-\beta_{q_*}\|_D
       +\|q-q_*\|_\infty+\|T_q-T_*\|_\infty\le C\epsilon           \tag{S2}
$$
outside an event of probability at most $\exp(-c_0 A^{3/10})$ for some $c_0>0$.

First let $R=A^{1/5}$. By the domination (O5) the number of occupied sites above $R$ is at most $C A/R^3$ except with probability $\le\exp(-c_1 A/R^3)$. This follows by the exponential moment at one of the dominating sum. We work on the event with this count bound.

Cover the functions $q'$ on $[0,R]$ in uniform norm to accuracy $C/A$ by representatives from their class. A cover with log size $O(A^{1/4}\log A)$ suffices. Indeed all derivatives of $q'$ through order 20 are bounded by constants depending only on $c$ using $K$ and the fixed mass. At grid points spaced $A^{-1/20}$ round the derivatives through order 19, including the value, to multiples of $1/A$. Choose one representative per nonempty record and apply Taylor's formula. Since $q(0)=0$ and $q'\ge1$, the inverses of two functions in one record differ relatively by $O(1/A)$ on $0<u\le R$. By §3 of the main proof their log odds $\log a(T_q(u))$ differ by $O(1/A)$ there. For $u>R$ the log-odds difference is $O(1/u)$ using $T_q(u)=u+O(1)$. Thus for a pattern in our event with counting function $q$ and representative $\tilde q$,
$$
  \log\mathbb P_N(I)\le\log\Pi_{\tilde q}(I)+O(\log A + A/R^4).
$$
Indeed use (9) of the main proof. The occupied terms in the tail cost $O(A/R^4)$ by the count bound. The normalizing terms there cost $O(\sum_{u_j>R}u_j^{-5})$ by the derivative of the log normalizer. The bounded part costs $O(1)$ as in (10).

Under each $\Pi_{\tilde q}$ the partial occupation sums up to $R$ differ from their means by at most $A\epsilon$ except with probability $\le C A R\exp(-c_2 A\epsilon^2)$. For clarity the log moment generating function of each centered partial sum is at most $C A t^2$ for $|t|\le1$ by independence and $\sum_j f(T_{\tilde q}(u_j))\le C A$. Apply the exponential bound at $t=\pm c_3\epsilon$ and sum over endpoints. The means divided by $A$ differ from the cumulative integrals of $\beta_{\tilde q}$ by $O(1/A)$ uniformly, since $f(T_{\tilde q})$ is bounded with uniformly bounded variation by the series in §2 of the main proof. On $[0,R]$ one can replace $\beta_{\tilde q}$ by $\beta_q$ at cost $O(1/A)$ using the log-odds bound and the integrable envelope $C(1+u)^{-4}$. Beyond $R$ both empirical and integral tails cost $O(R^{-3})$. Since $A\epsilon^2=A^{3/10}$ dominates the log size and comparison errors, this proves the first bound of (S2).

For the others, return to rapidities by $u=q(x)$ and use reflection. The signed measure
$$
   e=\rho_N-\frac{f r_{\rho_N}}{2\pi}\,dx
$$
has $\|e\|_D\le C\epsilon$, including an $O(1/A)$ error for the possible zero. For $w=K*(\rho_N-\rho_*)$ equation (7) of the main proof gives
$$
       w=K*e+\mathcal K(fw).
$$
Integration by parts bounds $\|K*e\|_\infty$ by $\|K'\|_1\|e\|_D$. The strict contraction in (7) yields $\|w\|_\infty\le C\epsilon$. Thus $\|\rho_N-\rho_*\|_D\le C\epsilon$ since $f$ is integrable. Convolution with $\theta$ gives the bound on $q-q_*$ by integration by parts and equality of masses. This implies the inverse bound by slope. Pushing forward to the index coordinate using the bounded density of $\rho_*$ proves the remaining estimate.

## 2. Uniform exchange near the saddle

Fix a bounded closed interval $J\subset(0,\infty)$ of positive length. Choose a large constant $U_0>\sup J$ as in (O5). In a pattern satisfying (S2), replace an occupied $u_j\in J$ by any vacant $u_i>U_0$, keeping reflection symmetry. Denote the new pattern by $I'$ and its counting function by $\hat q$. Then with $a_k=a(T_*(u_k))$,
$$
                  \frac{\mathbb P_N(I')}{\mathbb P_N(I)}
                    = \frac{a_i}{a_j}(1+O(\epsilon)).               \tag{S3}
$$
This compares even a remote site to a fixed bounded one. The error is uniform.

To see the cancellation use the **exact integral** in the proof of (9). Put $l_q(u)=\log a(T_q(u))$. Up to a constant depending only on $N,c$, the log probability is
$$
 \sum_{n_k=1} l_q(u_k)
   -\frac{A}{2\pi}\int_0^\infty \log(1+e^{l_q(u)})\,du
   +\log\frac{\det\mathcal G_+}{\det\mathcal G_-}.                   \tag{S4}
$$
This follows by substituting $u=q(x)$ and using (5). The zero-root contribution to the convolution in odd size is independent of the pattern. By the determinant comparison in §1 of [the outlier proof](outliers.md), a single exchange changes the last term by $O(A^{-1/2})$. That determinant estimate used only the uniform $O(1/A)$ displacement of common roots.

For $d=l_{\hat q}-l_q$ we have
$$
                   \|d\|_\infty+\int_0^\infty |d'(u)|\,du\le C/A.   \tag{S5}
$$
Here are details. For the counting functions the sup differences through order two are $O(1/A)$ by summing the common displacements and the contributions of the two removed and two inserted roots, and $\|\hat q'-q'\|_1\le C/A$ by $\|K'\|_1<\infty$. Their inverses differ in sup norm through order two by $O(1/A)$ using the slope and the uniform third derivative. Their first derivatives differ in $L^1$ by $O(1/A)$ as well. Indeed change variables in the difference of the reciprocal slopes and for the change of argument by at most $C/A$ integrate $|q''|$ over intervals of that radius, using $\|q''\|_1\le \tau\|K'\|_1$. Near zero, $\log a(x)+2\log x$ is smooth. The inverse divided by $u$ is the average of its first derivative at $tu$, $0\le t\le1$, and is bounded below. Thus the log of this quotient changes in $C^1[0,1]$ by $O(1/A)$. On $u\ge1$ use $T_q(u)\asymp u$ and $(\log a)^{(j)}(x)=O(x^{-j})$ at infinity for $j=1,2$ from the hypergeometric series. These facts give (S5).

In (S4) the change in the first two terms is
$$
  l_{\hat q}(u_i)-l_{\hat q}(u_j)
              + A\int d\,d(\sigma_N^+-\beta_q)+O(1/A).
$$
The Taylor error uses $A\|d\|_\infty^2\int_0^\infty C(1+u)^{-4}\,du$. By (S2) and (S5) the integral with factor $A$ is $O(\epsilon)$ by integration by parts. The first difference equals $\log(a_i/a_j)+O(\epsilon)$ since both sites stay away from zero. This proves (S3).

## 3. Coupling the high sites

Reveal the sites above $U_0$ in increasing order and let $P_i$ be the conditional probability of occupation given the previous ones. We show
$$
     \frac1A\sum_{u_i>U_0}u_i^2\,\mathbb E|P_i-b_i|\le C\epsilon.   \tag{S6}
$$
Use $\mathbb E_i$ for conditional expectation at the indicated step, and let $B$ be the bad event in (S2). For $u_j\in J$ the exact exchange bijection preserves the conditioning. Therefore
$$
 \mathbb E_i\left[n_i\frac1A\sum_{u_j\in J}(1-n_j)\right]
 =\mathbb E_i\left[(1-n_i)\frac1A
       \sum_{u_j\in J} n_j\frac{\mathbb P_N(I^{j\to i})}{\mathbb P_N(I)}\right]
$$
where unused summands are zero. On $B^c$ both $A^{-1}\sum_J(1-n_j)$ and $A^{-1}\sum_J n_j/a_j$ differ by $O(\epsilon)$ from
$$
             v=\int_J(1-f(T_*(u)))\,\frac{du}{2\pi}>0
$$
by (S2) and bounded variation on $J$. On $B$ use the uniform ratio bound $C u_i^{-4}$ of (O3). Thus (S3) bounds
$$
 |vP_i-v a_i(1-P_i)|
 \le C\big[\epsilon(P_i+u_i^{-4})+
             \mathbb E_i(n_i\mathbf1_B)+u_i^{-4}\mathbb P_N(B\mid\text{past})\big].
$$
Divide by $v(1+a_i)$ and take expectations using (O5). For the bad-event terms, $A^{-1}\sum_{u_i>U_0}u_i^2\mathbb E[n_i\mathbf1_B]\le C\mathbb P_N(B)^{1/4}$, by summing the minimum of $\mathbb P_N(B)$ and $C u_i^{-4}$ on either side of $\mathbb P_N(B)^{-1/4}$. This proves (S6).

Use the same fresh uniform variable for the decision with probability $P_i$ and for an independent Bernoulli trial $\xi_i$ of probability $b_i$. Sample the remaining low sites conditionally. By (S6) the mean weighted absolute difference of the high occupations is $O(\epsilon)$ with weights $u_i^2/A$. Consequently, for $M_N=\int x^2\,d\rho_N$,
$$
 \mathbb E\left|M_N-\tau^2-
             \frac2A\sum_{u_i>U_0}T_*(u_i)^2(\xi_i-b_i)\right|
                    \le C\epsilon.                                 \tag{S7}
$$
Indeed replace $T_q^2$ by $T_*^2$ at occupied sites. On $B^c$ this costs at most $C\epsilon\int(1+u)\,d\sigma_N^+$ with bounded mean by (O5). On $B$ use the same bad-event bound. Below $U_0$ use (S2) with the fixed bounded-variation test $T_*^2$ on the bounded interval. Above $U_0$ the centered deterministic sum uses a Riemann approximation with error $O(1/A)$ since $T_*^2 f(T_*)$ is integrable with bounded variation. The full integral is $2\int T_*^2\,d\beta_{q_*}=\tau^2$ by (8).

## 4. A compensated Poisson integral

Couple the $\xi_i$ to independent Poisson variables of means $b_i$ with mean squared differences at most $C b_i^2$, independently across the sites. For example take the indicator of a positive Poisson count and add a success on a suitable fraction of zero counts to get probability $b_i$. This construction may be used conditionally on the $\xi_i$ already obtained. The differences are centered. After multiplication of (S7) by $A^{1/3}$ the substitution has mean squared cost at most
$$
         C A^{-4/3}\sum_{u_i>U_0}u_i^4 b_i^2\le C A^{-1/3}.
$$

Realize the Poisson counts on consecutive bins $[v_i,v_{i+1})$ in the positive half-line with intensity measure $\Lambda_A(du)=A\tau^2 u^{-4}du/(2\pi)$ by solving
$$
        \frac{A\tau^2}{6\pi v_i^3}=\sum_{j\ge i} b_j .
$$
The endpoints satisfy $v_i=u_i+O(1)$ uniformly, since $b_i=\tau^2 u_i^{-4}(1+O(1/u_i))$ and the mesh is $2\pi/A$. Choose $U_0$ large enough. Write $\widetilde{\mathcal N}_A$ for the Poisson measure minus its intensity. On each bin replace the integrand $2T_*(u_i)^2/A^{2/3}$ by $2u^2/A^{2/3}$ in the centered integral, adding also the omitted interval below the first bin. The mean squared cost is $O(A^{-1/3})$. Indeed the variance of a centered Poisson integral is the intensity integral of the square, first for simple functions by independence and then by completion. On the bins use $|u^2-T_*(u_i)^2|\le C u$, and below the first bin use $u^2$ itself. At infinity the unmodified integrals exist by absolute first moments even though their second moments diverge. One can take finite unions of bins and pass to the limit in the differences by the square bound.

We have thus approximated $A^{1/3}(M_N-\tau^2)$ in mean absolute error $O(A^{-1/60})$ by
$$
                 \int_0^\infty \frac{2u^2}{A^{2/3}}\,d\widetilde{\mathcal N}_A(u).
$$
The error uses $A^{1/3}\epsilon=A^{-1/60}$. Changing variables to $y=2u^2/A^{2/3}$ gives intensity $\tau^2 y^{-5/2}dy/(\sqrt2\pi)$, independent of $A$. Multiplication by $c^{8/3}$ converts the energy statistic to $W_L$ and replaces $\tau^2$ by $c^2$ in this intensity. For the resulting compensated integral the log characteristic function is
$$
       \frac{c^2}{\sqrt2\pi}\int_0^\infty
                    (e^{ity}-1-ity)y^{-5/2}\,dy .
$$
This follows by the Poisson formula on finite intervals and the same convergence at both ends. Two integrations by parts with $it$ first replaced by $-z$, $\operatorname{Re}z>0$, give $(4\sqrt\pi/3)z^{3/2}$ for the integral, with the branch positive on positive reals. Let $z\to-it$ by dominated convergence. This proves (S1).
