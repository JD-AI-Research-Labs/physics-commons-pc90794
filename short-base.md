# Uniform short-time bounds with one particle removed

Use the Hamiltonian and form of [PC-90794](https://github.com/OpenRSI-Foundation/physics-commons/issues/5817). Keep $L=N\ge2$ fixed even when removing particles. Let $f_t^{(m)}$ denote the $m$-particle evolution starting from $L^{-m/2}$, $1\le m\le N$. For $m=N$ write
$$
 \psi_t=f_t^{(N)},\qquad v_t=L^{-1/2}f_t^{(N-1)}(x_2,\ldots,x_N),
 \qquad D_t=\psi_t-v_t,\quad d(t)=\|D_t\|,\quad
 V=\sum_{j>1}\delta_{1j},\quad a=(N-1)/L .
$$
Here $\delta_{ij}$ denotes the coincidence form, and brackets with $V$ denote form pairings. Put $K(t)=\|\partial_1\psi_t\|^2$. By symmetry and conservation,
$$
 \langle v_t,Vv_t\rangle=a,\qquad
 \langle\psi_t,V\psi_t\rangle=g_2^{(N,c)}(t),\qquad
 K(t)=c(a-g_2^{(N,c)}(t)).
$$
The following estimates are uniform in $N,c>0$ for $|t|\le1/100$ and $c\sqrt{|t|}\le M$ for any fixed $M>0$:
$$
 \begin{split}
 d(t)&\le C_M c |t|^{3/4},\qquad K(t)\le C_M c^2\sqrt{|t|},\\
 |\langle v_t,V D_t\rangle|+
      \langle D_t,V D_t\rangle &\le C_M c\sqrt{|t|}.
 \end{split}                                                     \tag{B1}
$$
The analogous estimates hold with $m$ in place of $N$ for the particle count, $2\le m\le N$, and $a=(m-1)/L$. In particular the spectator kinetic energy per particle is $O_M(c^2\sqrt{|t|})$, including the trivial one-particle case.

## 1. Counting neighboring particles

Write $d_L$ for periodic distance. For all times and all $1\le m\le N$,
$$
  \mathbb E_{f_t^{(m)}}\sum_{i\ne j}\mathbf1_{\{d_L(x_i,x_j)\le h\}}
               \le C m h(1+ch) \qquad (h>0),                    \tag{B2}
$$
where expectations use the squared modulus and $C$ is absolute.

Here is an elementary cell estimate. Partition the circle into equal intervals of length $\ell$ and let $n_I$ count particles in cell $I$. For any $H^1$ function $F$,
$$
 \int |F|^2\sum_I n_I(n_I-1)
   \le C\ell\sum_{i\ne j}\langle F,\delta_{ij}F\rangle
                       + C\ell^2\sum_i\|\partial_i F\|^2.         \tag{B3}
$$
To prove it work on each product of assigned cells. If $n\ge2$ coordinates lie in one cell, subdivide it into $q=\lfloor n/2\rfloor$ intervals of length $b=\ell/q$. At every configuration at least $n^2/q-n\ge n$ ordered pairs lie in the same subinterval, by Cauchy–Schwarz. For each pair $(i,j)$ integrate in $x_i$ over the subinterval containing $x_j$. The resulting integral of $|F|^2$ is at most
$$
            2b |F|^2_{x_i=x_j} + 2b^2\int_I |\partial_i F|^2 dx_i
$$
by the fundamental theorem of calculus. Thus $n$ times the squared norm on this product is bounded by the summed right sides, with each derivative counted $n-1$ times. Multiply by $n-1$ and use $(n-1)b\le2\ell$. Sum over cells and assignments. Boundaries are null also for the coincidence integrals, giving (B3) first for smooth functions and then by density.

For $h<L/2$ choose $\ell\in[2h,4h]$ by an integer subdivision and average over a uniform translation of the grid. A pair within $h$ is counted with probability at least $1/2$. For $F=f_t^{(m)}$ the conserved energy $cm(m-1)/L$ bounds the contact sum by $m$ and the kinetic sum by $cm$, proving (B2). For $h\ge L/2$ just use $m\le L$.

Let $n_h=\sum_{j>1}\mathbf1_{\{d_L(x_1,x_j)\le h\}}$. The following consequences hold with absolute constants:
$$
 \mathbb E_{\psi_t} n_h\le C h(1+ch),\qquad
 \mathbb E_{v_t} n_h\le 2h,\qquad
 \mathbb E_{v_t}[n_h^2\mathbf1_{\{n_h\ge2\}}]\le C h^2(1+ch).        \tag{B4}
$$
Indeed use symmetry for the first bound. For the other two integrate first in the independent uniform coordinate $x_1$. Each ordered pair of distinct spectators contributes to $n_h(n_h-1)$ a conditional expectation at most $(2h/L)\mathbf1_{\{d_L(x_j,x_k)\le 2h\}}$. Apply (B2) at $2h$ and use $n^2\mathbf1_{n\ge2}\le2n(n-1)$. In particular the mass of an additional neighbor in the contact trace of $v_t$ satisfies
$$
 \sum_{j>1}\int \delta_{1j}|v_t|^2
       \mathbf1_{\{\exists k\ne1,j:\ d_L(x_1,x_k)\le h\}}
           \le C h(1+ch) .                                         \tag{B5}
$$
Insert $x_1=x_j$ and use (B2) on the spectators divided by $L$.

## 2. A closed estimate for the difference

All the following identities use form pairings, with no operator-domain assumption on the initial wave. The full evolution and the one with interactions involving particle 1 omitted act on the unsymmetrized space, retaining their respective permutation symmetries. Their form domains agree with $H^1$ and both form norms are equivalent to its norm for fixed $m,L,c$ by the trace inequality. Their trajectories are continuous in that domain and differentiable into its dual by the spectral theorem. Thus the product rule for their inner product follows by difference quotients. The common terms cancel, leaving only $2cV$. With $B(t)=\langle v_t,V D_t\rangle$ this gives
$$
  |(d(t)^2)'|\le 4c |B(t)|,\qquad
 \frac{K(t)}c+\langle D_t,V D_t\rangle=-2\operatorname{Re} B(t).   \tag{B6}
$$
The second equality just expands the contact. For all times $|(d(t)^2)'|\le4c$ as well, since $|\operatorname{Im}B(t)|\le|\langle v_t,V\psi_t\rangle|\le1$ and only the imaginary part enters the derivative.

For $0<r\le1/10$ with $cr\le M$, average each coincidence test in $x_1$ over the forward interval of length $r$ starting at $x_j$. Its integral against $\overline v_t D_t$, summed over $j$, has modulus at most $r^{-1}\|n_r v_t\|d(t)$. The error is at most $\|n_r v_t\|\|\partial_1 D_t\|$, since $v_t$ is constant in $x_1$ and the primitive of each point mass minus the interval average is bounded by one on that interval and zero elsewhere. By (B4),
$$
               |B(t)|\le C_M(d(t)/\sqrt r +\sqrt{r K(t)}).         \tag{B7}
$$
Fix $0<T\le1/100$ with $c\sqrt T\le M$ and let $P=\sup_{|s|\le T}|B(s)|$. By (B6), $d(s)^2\le4cTP$ and $K(s)\le2cP$. Put $r=\sqrt T$ in (B7). Then $P\le C_M\sqrt{cP} T^{1/4}$, so $P\le C_M c\sqrt T$. Substitution in (B6) proves (B1). The argument used only $m\le L$ and the common value $(m-1)/L$ of the initial tagged contact and the tagged contact of the decoupled state, so applies to the asserted smaller systems as well.
