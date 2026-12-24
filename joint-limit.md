# Joint scaling of return and contact amplitudes

The two-body scaling function in [early.md](early.md) also determines the amplitudes in [local-limit.md](local-limit.md) when $c,L=N\to\infty$ together. Set
$$
       \theta=c^2 t,\qquad
       u(\theta)=\frac{2}{\sqrt\pi}\int_0^\infty
         e^{-y^2-\sqrt2\,e^{i\pi/4}\sqrt\theta\, y}\,dy
          \qquad(\theta\ge0).
$$
If $L/c\to\rho\in[0,\infty)$, uniformly on compact nonnegative $\theta$ intervals,
$$
 \begin{split}
 B_L(\theta/c^2)&\longrightarrow
     b_\rho(\theta)=\exp\left[-i\rho\int_0^\theta u(s)\,ds\right],\\
 D_L(\theta/c^2)&\longrightarrow u(\theta)b_\rho(\theta).
 \end{split}                                                       \tag{J1}
$$
If $L/c\to\infty$, both amplitudes tend to zero uniformly on compact subsets of $\theta>0$. Negative times follow by conjugation. Throughout, the equal-time contact converges to $|u(\theta)|^2$ by (E1).

Indeed use the tagged interaction $V$ and decoupled state $v_t$ of [short-base.md](short-base.md), with physical time $t=\theta/c^2$ and $a=(N-1)/L$. By (E1) and (E8),
$$
 \langle\psi_t-u(\theta)v_t,V(\psi_t-u(\theta)v_t)\rangle
  =g_2^{(N,c)}(t)-2\operatorname{Re}
       [\overline{u(\theta)}\langle v_t,V\psi_t\rangle]+a|u(\theta)|^2=o(1).
$$
All errors here are uniform down to zero on bounded $\theta$ intervals, since $\lambda=\sqrt\theta$ in that proof. By permutation symmetry $D_L(t)=\langle\psi_0,V\psi_t\rangle$. Both $\psi_0$ and $v_t$ are constant in $x_1$, so $\langle\psi_0,Vv_t\rangle=a\langle\psi_0,v_t\rangle$, and by (B1) the latter scalar product without $a$ is $B_L(t)+o(1)$. Contact Cauchy–Schwarz gives
$$
                     D_L(t)=a u(\theta) B_L(t)+o(1).
$$
The energy-weighted identity preceding (L2) gives the exact derivative
$$
      \frac d{d\theta}B_L(\theta/c^2)=-i(L/c)D_L(\theta/c^2)
$$
by the finite first moment. For bounded $L/c$ the integrating factor gives (J1).

For the other regime, and to identify the limiting energy distribution, observe that
$$
   u(\theta)=\frac1\pi\int_0^\infty\frac{e^{-2i\theta x^2}}{x^2+1/4}\,dx .
$$
For real $z>0$ first replace $i\theta$ by $z$ on both sides, using $\sqrt z$ in the first formula. The identity follows by inserting $(x^2+1/4)^{-1}=\int_0^\infty e^{-v(x^2+1/4)}dv$, integrating the Gaussian and setting $y=(\sqrt{v+2z}-\sqrt{2z})/2$. Analytic continuation to the right half-plane and dominated convergence give the displayed identity. In particular $\operatorname{Im}u(\theta)<0$ for every $\theta>0$. In the variable $2x^2$ the density is strictly decreasing and integrable, so its sine transform is positive by pairing successive half-periods. On any $[\varepsilon/2,T]$ with $0<\varepsilon<T$, $\operatorname{Im}u\le-d<0$. The integrating factor from $\varepsilon/2$ now bounds $|B_L(\theta/c^2)|$ for $\varepsilon\le\theta\le T$ by
$e^{-ad(L/c)\varepsilon/2}+o(1)/(ad)$, proving the remaining claim.

Finally under (J1) the measured $E/c^2$ converges in law to the nonnegative infinitely divisible distribution with negative-sign characteristic function
$$
 b_\rho(\theta)=\exp\left[
    \frac{\rho}{2\pi}\int_0^\infty
       \frac{e^{-2i\theta x^2}-1}{x^2(x^2+1/4)}\,dx\right].
$$
This follows by integrating the formula for $u$ and applying the continuity theorem for characteristic functions. Equivalently, sum $2x^2$ over a Poisson measure of intensity $\rho\,dx/[2\pi x^2(x^2+1/4)]$. The sum exists by its finite mean $\rho$, and finite truncation gives the displayed transform.
