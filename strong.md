# A convergent expansion at strong coupling

Continue with [the dephased contact](proof.md) and its order of limits. We show that $g_2^{\rm QA}(1/\tau)$ is analytic at $\tau=0$ from the positive side and that
$$
 g_2^{\rm QA}(c)=\frac8{3c}-\frac{32}{3c^2}+O(c^{-3}).              \tag{C1}
$$
This concerns the dephased value only. In particular it does not assert that a time-dependent strong-coupling series can be averaged term by term.

## Analyticity

Fix $0<\delta<1/4$. On the closed strip $|\operatorname{Im} z|\le\delta$ put
$$
 G_\tau(z)=F(2-2\mathrm i z)F(2+2\mathrm i z),\qquad
 f_\tau(z)=\frac{\tau^2 G_\tau(z)}{D(z)+\tau^2 G_\tau(z)} ,
$$
using $y=4\tau$ as in the main proof. The first function is $1+O(\tau)$ uniformly by the series. For small complex $\tau\ne0$ the denominator of the second has exactly two zeros in the strip, both near zero. Indeed $D$ is bounded away from zero outside a fixed small disk in the strip and Rouché's theorem on its boundary counts two zeros. Scaling $z=\tau v$ and using the implicit function theorem at $v=\pm2\mathrm i$ gives holomorphic branches $z_\pm=\pm2\mathrm i\tau+O(\tau^2)$. The poles are simple and $b_\tau=\operatorname{Res}_{z_+} f_\tau$ extends holomorphically with $b_\tau=O(\tau)$ by the derivative formula.

For positive small $\tau$ shift the line in $\mathcal K(f_\tau\phi)$ to height $\delta$, obtaining
$$
 T_\tau\phi(x)=
 \frac1{2\pi}\int_{\mathbb R+\mathrm i\delta} K(x-z)f_\tau(z)\phi(z)\,dz
 +\mathrm i b_\tau K(x-z_+)\phi(z_+).
$$
Here $x$ may range over the same closed strip. No kernel pole is crossed since $2\delta<1$. This defines a holomorphic operator family of norm $O(|\tau|)$ on bounded continuous functions on the closed strip holomorphic in its interior, with the supremum norm. Indeed on the shifted line $|f_\tau(z)|\le C|\tau|^2/(1+|z|^4)$, and evaluation at $z_+$ is holomorphic in operator norm by Cauchy's estimates on a fixed disk. The same formula applied to $\phi(z)=z$ gives a holomorphic vector in that space. Contour shifting for continuous boundary values follows by approaching the shifted line from below.

Thus $r=(I-T_\tau)^{-1}1$ and $h_1-x=(I-T_\tau)^{-1}T_\tau x$ have convergent power series. On the real line at positive small $\tau$ these are the solutions in the main proof by uniqueness. In the contact integral shift the contour in precisely the same way, adding the residue of $f_\tau(z)(r(z)z^2-h_1(z)z)$ multiplied by $2\pi\mathrm i$. The shifted integral is holomorphic and $O(\tau^2)$, and the residue term is $O(\tau^3)$ since $h_1(z_+)=O(\tau)$. Division by $\tau^2$ leaves a removable singularity. This proves analyticity.

## Second coefficient

Write $\rho=\rho_*$ and $\mathcal L=\mathcal L_\rho$. From (16) and $\|\mathcal L\|\le2\tau$,
$$
 g_2^{\rm QA}=2\tau^{-2}
   \big(\langle x,\mathcal L x\rangle-\|\mathcal L x\|^2
             +O(\tau^2)\langle x,\mathcal L x\rangle\big).
$$
For $\Phi(x)=x^2/(1+x^2)$, set $M=\int\Phi\,d\rho$. Since $r(0)=1+2(\tau-M)$, the series $r(0)=1+y\partial_y\log F(2)$ gives
$$
 M=\tfrac23\tau^2-\tfrac23\tau^3+O(\tau^4).
$$
For example $y\partial_y\log F(2)=y/2-y^2/12+y^3/48+O(y^4)$.

Put $B(t)=\int(1-\cos(tx))\rho(dx)$. Evenness and the representation $\Phi(x)=\int_0^\infty e^{-t}(1-\cos(tx))\,dt$ yield
$$
 \langle x,\mathcal L x\rangle
 =\iint \Phi(x-z)\rho(dx)\rho(dz)
 =2\tau M-\int_0^\infty e^{-t}B(t)^2\,dt .
$$
For each $x\ne0$, $\tau^{-2}d\rho/dx$ converges to $m(x)=2/(\pi x^2(1+4x^2))$ and is bounded by a constant times $m(x)$ by §5 of the main proof. Thus $B(t)/\tau^2\to 2(t-2+2e^{-t/2})$ for $t\ge0$, by integration against $m$ (differentiate twice in $t$). Also $B(t)/\tau^2\le t^2/2$ by (8). Integrating the squared limit against $e^{-t}$ gives $16/9$, so
$$
 \langle x,\mathcal L x\rangle
   =\tfrac43\tau^3-\tfrac{28}9\tau^4+o(\tau^4).
$$
Finally $\mathcal L x=k*\rho$ for $k(x)=2x/(1+x^2)$. Evenness, (8) and the bounded second derivatives of $k$ and $k'$ imply
$$
 |k*\rho(x)-\tau k(x)|\le C\tau^2\min(1,|x|).
$$
Indeed use Taylor's formula also on the derivative and use oddness at zero. The error is $O(\tau^3)$ in $L^2(\rho)$. By dominated convergence
$$
 \tau^{-4}\|\mathcal L x\|^2\longrightarrow
 \int k^2 m\,dx=\frac8\pi\int_{\mathbb R}
 \frac{dx}{(1+x^2)^2(1+4x^2)}=\frac{20}9 .
$$
Combining the coefficients and using analyticity for the remainder proves (C1).
