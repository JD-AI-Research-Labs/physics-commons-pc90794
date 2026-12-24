# Temporal fluctuations of the actual contact

Here is a result for the time-dependent observable itself. The mean over time is still taken at finite $N$. With the conventions of [the main proof](proof.md), let $\bar g_N$ be the time mean in (17). Outside a single countable exceptional set of $c>0$, there is $\kappa_c>0$ such that, for all sufficiently large $N$,
$$
  \lim_{T\to\infty}\frac1T\int_0^T
   |g_2^{(N,c)}(t)-\bar g_N|^2\,dt\le e^{-\kappa_c N}.             \tag{F1}
$$
In particular for these couplings the contact converges to $g_2^{\rm QA}(c)$ in time mean square with the time limit first. The upper time density of departures from that number by more than any fixed positive amount is exponentially small for large $N$.

The usual equilibration argument groups the Fourier coefficients by energy gap, as in [Short and Farrelly](https://arxiv.org/pdf/1110.5759). Two difficulties here are gap multiplicities in an interacting integrable gas and the unbounded contact form. We use a polynomial weight to address both at once. No rational independence of all energies is assumed.

## A rigidity statement for energy differences

Fix $N=L$. Work only on reflection-symmetric Bethe index sets. Write $s_i=2\pi I_i/N$, $X_j=N^{-1}\sum_i s_i^{2j}$, $X_0=1$, and $Q_I=\sum_i(2 I_i)^2$, a nonnegative integer proportional to $X_1$. We will prove that outside a countable set, at any fixed $N$,

* different sets in this class have different energies,
* for each nonzero signed gap $E_I-E_J$ and each given $Q_I$, there is at most one ordered pair $(I,J)$.

It suffices to prove both facts for equalities of analytic functions of $c$. Indeed each equality between two different functions holds on a discrete subset of the positive axis by §1 of the main proof. The union over all such comparisons and sizes is countable.

Use the large-coupling coordinate $z_i=(1+2/c)\lambda_i$, $r=1/(c+2)$. For positive odd $a$ let
$$
      F_a(z)_i=\frac1N\sum_j(z_i-z_j)^a,\qquad
      b_a=2(-1)^{(a+1)/2}/a.
$$
Since the sums of roots vanish, (2) becomes
$$
 z=s+\sum_{a=3,5,\ldots} r^a b_a F_a(z).                         \tag{F2}
$$
This series defines the physical solution near $r=0$ by the analytic implicit function theorem and uniqueness. All expansions here are at fixed index set. Use the inner product normalized by $1/N$ and let
$$
 H(r)=\langle z,z\rangle=(1+2/c)^2 E_I/N .
$$
Each coefficient is a polynomial in the $X_j$ with weight $j$ assigned to $X_j$. In a term of order $r^d$ using $l$ applications of (F2), the total degree in the free $s_i$ is $2+d-l$, since an application of index $a$ replaces one factor by $a$ factors. The parity of $l$ is that of $d$. To see that the moments suffice, iterate (F2) formally. Each vector coefficient is a polynomial in $s_i$ and averages of powers of $s_j$ by binomial expansion. In the energy even the distinguished index is averaged, and odd moments are zero. Thus such a term has weight $1+(d-l)/2$.

For $m\ge2$ the coefficient at order $2m-1$ is, up to a nonzero constant and lower weights,
$$
 D_m=\frac1{N^2}\sum_{i,j}(s_i-s_j)^{2m}
     =\sum_{k=0}^m {2m\choose 2k}X_k X_{m-k}.                    \tag{F3}
$$
Indeed $2\langle s,F_{2m-1}(s)\rangle=D_m$. Together with $H(0)=X_1$, this recovers all moments successively, hence the finite even measure and the index set.

For $m\ge3$ the coefficient at order $2m$ is, again up to a nonzero constant and lower weights,
$$
 T_m=\sum_{\substack{a+b=2m\\a,b\ {\rm odd}\ge3}}
          \frac1{ab}\langle F_a(s),F_b(s)\rangle .                \tag{F4}
$$
In fact the two applications give the sum of
$b_a b_b(\langle F_a,F_b\rangle+2\langle s,F_a' F_b\rangle)$.
The Jacobian is symmetric and $F_a'(s)s=aF_a(s)$. Averaging over the two orders gives the factor $1+a+b$ and the signs of $b_a b_b$ are common.

For $k+j=m$ with $k,j\ge1$, write $\partial_k$ for a formal derivative in $X_k$. Then
$$
 \partial_m D_m=2,\qquad
 \partial_k\partial_jD_m=2{2m\choose 2k},\qquad
 \partial_k\partial_j T_m < {2m\choose 2k}\partial_m T_m.        \tag{F5}
$$
For each inner product in (F4) the coefficient of $X_m$ is one. The second derivative counts
$$
 {a\choose 2k}+{b\choose 2k}+{a\choose 2j}+{b\choose 2j}.
$$
Indeed expand each vector into $\sum_i {a\choose 2i}s^{a-2i}X_i$ or its $b$ analogue. The averaged remaining power has positive even degree because $a,b$ are odd. Thus a quadratic monomial must use exactly one nonconstant moment from these expansions. The formula includes the repeated derivative when $k=j$. Among subsets of size $2k$ of two blocks of sizes $a,b$, the displayed count covers subsets or complements contained in one block. The four events are disjoint by odd block sizes. Some subsets and their complements both meet both blocks since $2\le2k\le a+b-2$ and both sizes are at least three. This proves strictness.

Now compare two ordered pairs giving the same nonzero gap as a function. Write $\Delta$ for first minus second within each pair, and $\delta$ for the difference between pairs. Suppose $X_1$ agrees at the two first endpoints. The constant term implies agreement at the second endpoints too. Let $k$ be the first moment at which the endpoints within the first pair differ. By (F3) and the constant term, this is also the first such moment in the other pair, and $\Delta X_k$ is the same nonzero value.

Suppose $j$ is the first moment differing between pairs at either endpoint. Then $j\ge2$. For all $l<k+j$, we have $\delta\Delta X_l=0$. Indeed induct on $l$ using the constant term and (F3). In any product of lower moments of weight at most $l$, a nonzero mixed difference requires a mixed difference on one factor, excluded by induction, or two changed factors of weights at least $k$ and $j$. This also shows that $\delta X_j$ has the same nonzero value at both endpoints.

At $m=k+j\ge3$ both coefficients are available. For either polynomial $P=D_m,T_m$ the lower weights drop out and the gap equality gives
$$
 0=\delta\Delta P=(\partial_m P)\,\delta\Delta X_m
        +(\partial_k\partial_j P)\,(\Delta X_k)(\delta X_j).
$$
Here only a linear term or the two factors exactly exhausting weight $m$ can contribute. In the square case the factor of two is included in the derivative. The two equations contradict (F5). This proves the claimed rigidity.

## Weighted fluctuation bound

Write $p_I=\mathbb P_N(I)$. For fixed $c>0$ the product comparison (9) gives
$$
   \sup_I p_I(1+E_I)^2\le C_c e^{-b_c N}                           \tag{F6}
$$
for some $b_c>0$. Indeed on the index interval $1\le u\le2$ there are order $N$ independent factors in the comparison. Their probabilities of either outcome are uniformly bounded away from one because $u/(1+2\tau)\le T_q(u)\le u$. Reserve one occupied factor, at the largest positive index $u_{\max}$, whose probability is at most $C_c(1+u_{\max})^{-4}$. Since $E_I\le c^2 N u_{\max}^2$, the polynomial losses including (9) can be absorbed in the exponential. Also
$$
            Q_I\le C_c N^2 E_I
$$
by $|q_{\rho_N}(x)|\le (1+2\tau)|x|$ and (2).

Let $H=H_{N,c}$ and $C_N$ denote the contact form as before. On its original domain,
$$
      0\le C_N\le C N (1+H)^{3/4}.                                \tag{F7}
$$
For each pair, in the first of its two coordinates the squared evaluation norm is bounded by the squared Fourier norm with weights $(1+(2\pi l/L)^2)^{3/4}$ times
$L^{-1}\sum_{l\in\mathbb Z}(1+(2\pi l/L)^2)^{-3/4}\le C$.
The bound is independent of the value at which the coordinate is evaluated. Integrate in the remaining variables and dominate the single-coordinate Fourier weight by the full kinetic weight. After summing with $1/L$, restrict the full kinetic operator to the symmetric subspace and use monotonicity of the power $3/4$ under positive form ordering. For clarity, this monotonicity follows by integrating $B(B+t)^{-1}=1-t(B+t)^{-1}$ against a positive constant times $t^{-1/4}dt$, using inverse order for the resolvents by the quadratic variational formula.

Thus in the Bethe basis $C_N(I,J)=(1+E_I)^{3/8} B_{IJ}(1+E_J)^{3/8}$ with $\|B\|\le CN$, by (F7) on finite sums. First take a finite spectral truncation of the state, without normalization. Subtract its own time mean. In the time mean square the terms with distinct signed gaps are orthogonal. Within each nonzero gap the sum of $(1+Q_I)^{-5/4}$ over its pairs is at most $\sum_{n\ge0}(1+n)^{-5/4}$ by rigidity. Cauchy–Schwarz first within each gap and then summation bound the mean square by
$$
 C\sum_{I,J}(1+Q_I)^{5/4}p_I p_J
                  (1+E_I)^{3/4}|B_{IJ}|^2(1+E_J)^{3/4}
 \le C_c N^{5/2} e^{-b_c N}\|B\|^2
                  \sum_J p_J(1+E_J)^{3/4}.
$$
We used (F6) and the squared column norm bound. The last sum is at most $(1+c(N-1))^{3/4}$ by the initial form energy and concavity. Passing to the full state is valid by uniform-in-time convergence of the contacts at fixed $N$ as in §5 of the main proof. The means and mean squares exist since the corresponding finite sums have means and converge uniformly. Absorbing the polynomial in $N$ proves (F1). The density statement follows by (17) and Chebyshev's inequality.

The argument also gives exponentially small temporal variance for bounded observables of norm at most polynomial in $N$, using their matrix elements in the same bound. It gives no uniform rate of approach in $T$. In particular exact gap rigidity leaves the problem of very close gaps in the order of limits of [PC-90794](https://github.com/OpenRSI-Foundation/physics-commons/issues/5817) open.
