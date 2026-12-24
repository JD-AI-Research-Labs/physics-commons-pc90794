# Weak coupling of the dephased contact

With the order of limits in [equation (1)](proof.md) we prove the second asymptotic prediction, [PC-90794, extension 2(b)](https://github.com/OpenRSI-Foundation/physics-commons/issues/5817),
$$
                 1-g_2^{\rm QA}(c)\sim\frac{\sqrt c}{2}
                 \qquad(c\downarrow0).                            \tag{W1}
$$
This has the same limitation concerning the time average as (1). See [De Nardis et al., Fig. 2 and the small-coupling asymptotics](https://arxiv.org/pdf/1308.4310v4). The leading semicircle alone would miss a term of the same order as the claimed coefficient. We retain the density beyond both ends of that semicircle.

## 1. Two positive terms

Continue with the notation of [the main proof](proof.md). Write $\rho_*(dx)=p(x)\,dx$, $\mathcal L=\mathcal L_{\rho_*}$, and use the real $L^2(\rho_*)$ inner product. Set $y=4\tau$, $R=\sqrt y=2/\sqrt c$ and $D_1=(I-\mathcal L)x$, with $x$ the identity function. From (8), (15)–(16),
$$
 1-g_2^{\rm QA}=
 \frac1{2\tau^2}\left[
    \frac12\int p(x)(r(x)-1)\,dx+
    \langle D_1,(I+\mathcal L)^{-1} D_1\rangle\right].              \tag{W2}
$$
Indeed $1-g_2^{\rm QA}=\tau^{-2}\langle x,(I-\mathcal L)(I+\mathcal L)^{-1}x\rangle$. Split the operator as $\tfrac12(I-\mathcal L)+\tfrac12(I-\mathcal L)^2(I+\mathcal L)^{-1}$. The first quadratic form uses $\langle x,\mathcal L x\rangle=\iint (x-z)^2/(1+(x-z)^2)\,\rho_*(dx)\rho_*(dz)$.

Put $\dot h=y\partial_y h$ at fixed $x$, and $Y(z)=\dot F(z)/F(z)$ for the function of §2 of the main proof. We have
$$
 Y(2-2\mathrm i x)=\int\frac{2p(v)}{1-\mathrm i(x-v)}\,dv
             =r(x)-1+\mathrm i(x-D_1(x)).                         \tag{W3}
$$
Indeed the real parts agree by (5)–(7) and the formula for $a$. Both sides are bounded analytic in the upper half $x$-plane, continuous on the boundary and tend to zero along the positive imaginary axis. The bounded harmonic uniqueness theorem and this normalization give equality. The differential equation $\dot Y=y-(z-1)Y-Y^2$ follows by differentiating the series. In particular
$$
 D_1^2=r^2-r+x^2-y+\dot r,\qquad
 \dot D_1=x-(2r-1)D_1 .                                           \tag{W4}
$$
For $x>0$ this gives $0\le D_1(x)\le x$ by the scalar equation, since $r\ge1$ and $D_1\to x$ as $y\downarrow0$. For instance integrate from a positive initial $y_0$ and let $y_0\downarrow0$ using $2r-1\ge1$. The function is odd.

## 2. Estimates from positive coefficients

Use the scaled coordinate $x=Ru$ and write $p_R(u)=p(Ru)$, $r_R(u)=r(Ru)$, $d_R(u)=D_1(Ru)/R$. All estimates below are for $R$ large and omit the immaterial point $u=0$. From the product in §2 of the main proof,
$$
 a(Ru)=\sum_{n\ge2} b_n,\qquad
 b_n=\frac{\binom{2n-2}{n}}{4^n}
          \prod_{j=0}^{n-1}\left(u^2+\frac{j^2}{4R^2}\right)^{-1}. \tag{W5}
$$
At fixed $x$ each $b_n$ is proportional to $y^n$. Thus $2r_R$ is the mean of $n$ and $2\dot r(Ru)$ its variance under the weights $b_n/\sum b_n$. Also $2\pi p_R=f(Ru)r_R$.

For $0<|u|\le1$ let $h=1-u^2$ and $M=R\sqrt{h+R^{-2/3}}$. Then
$$
        c_0 M\le r_R\le C M,\qquad 0\le\dot r(Ru)\le CM^2.         \tag{W6}
$$
For $1<|u|\le\sqrt2$ put $h=u^2-1$ and $M=(h+R^{-2/3})^{-1}$. In this case the upper bounds in (W6) still hold. For $|u|\ge\sqrt2$ one has $r_R+\dot r(Ru)\le C$ and $p_R\le C |u|^{-4}$.

Here are details. The prefactor of the product in (W5) is comparable to $n^{-1/2}$ by Stirling's formula. For $n\ge C_0M$ with a large constant $C_0$ and $|u|\le1$, comparison to $\lfloor n/2\rfloor$ gives
$$
 b_n/b_{\lfloor n/2\rfloor}\le C\exp[-c_0\min(n^3/R^2,n)] .
$$
Indeed on the additional factors the denominators are at least $1+c_0 n^2/R^2$. Outside the semicircle and up to $\sqrt2$ the same comparison holds with exponent $-c_0\min(nh+n^3/R^2,n)$. In both ranges $n^k$ times the ratio is at most $C_k M^k$ for $k=1,2$ since $M^3/R^2\ge1$ in the first case, and either $Mh$ or $M^3/R^2$ is bounded below in the second. Summing and bounding smaller indices directly proves the upper moment bounds. For $|u|\ge\sqrt2$ just compare the terms with $b_2$ using the geometric tail. For the lower bound inside, for $2\le n\le M/2$ and $M/2< m\le M$ the product part of $b_n$ is at most a constant times that of $b_m$. If $h\ge R^{-2/3}$ the additional denominators are at most one. Otherwise their product is at most $\exp(CM^3/R^2)\le C$. Comparison of the sums of $n^{-1/2}$ on the two ranges gives (W6).

At fixed $0<|u|<1$, the product in (W5) peaks at indices $n/R\to 2\sqrt{1-u^2}$. The normalized weights concentrate there. Indeed for any fixed sufficiently small positive distance in $n/R$ from that point, the product loses an exponential factor in $R$ relative to its maximum, since over half that distance the denominators stay separated from one. The polynomial prefactors do not affect the conclusion on bounded $n/R$ intervals, and the second moment in (W6) controls tails for convergence of the mean. The peak itself grows exponentially. Therefore
$$
   \frac{r_R(u)}R\longrightarrow\sqrt{1-u^2},\qquad
   \frac{p_R(u)}R\longrightarrow\frac{\sqrt{1-u^2}}{2\pi}
                   \quad(0<|u|<1).                                \tag{W7}
$$
Both scaled limits vanish for $|u|>1$. Equations (W6)–(W7) and dominated convergence show that the contribution of the first term of (W2) to $R(1-g_2^{\rm QA})$ tends to
$$
 \frac4{2\pi}\int_{-1}^1(1-u^2)\,du=\frac8{3\pi}.                 \tag{W8}
$$

For fixed $|u|>1$ put $w=\sqrt{1-u^{-2}}$. By geometric domination the series tends to $\sum_{n\ge2}\binom{2n-2}n z^n$ at $z=1/(4u^2)$, also after weighting by $n$ or $n^2$. The sum equals $z/\sqrt{1-4z}-(1-\sqrt{1-4z})/2=(1-w)^2/(4w)$, by the binomial series. Since $p=(4\pi)^{-1}\dot\ell$, applying $z\partial_z$ to the log of one plus this sum, and using (W4), gives
$$
 p_R(u)\longrightarrow p_\infty(u)=\frac{(1-w)^2}{8\pi w^2},
 \qquad d_R(u)\longrightarrow d_\infty(u)=u w \qquad (|u|>1).       \tag{W9}
$$

## 3. Controlling the edge and the inverse operator

We need bounds on $p_R d_R^2$ since $p_R$ itself becomes large. In $1<|u|\le\sqrt2$ equations (W4) and (W6) give $p_R d_R^2\le C M(h+M^2/R^2)\le C$. Farther out, (W4) gives the integrable bound $C/u^2$ by $|d_R|\le|u|$. Inside, if $h\le R^{-2/3}$ use $p_R d_R^2\le C M^3/R^2\le C$. For $h\ge R^{-2/3}$ integrate the second equation in (W4) from $y_0=y(1-h/2)$ to $y$, keeping $x$ fixed. Throughout this interval the interior estimate (W6) gives $r\asymp R\sqrt h$, since $y'-x^2$ lies between $R^2h/2$ and $R^2h$. The first equation bounds $|D_1|$ at the start by $CR\sqrt h$. The length of the interval in log time is at least $h/2$. Consequently
$$
 |d_R|\le C\sqrt h\,e^{-c_0Rh^{3/2}}+\frac{C}{R\sqrt h}.
$$
Multiplying the square by $p_R\le CR\sqrt h$ shows that $p_R d_R^2$ is bounded inside and tends to zero pointwise there. Thus on the full line the squared norms have an integrable majorant and only the exterior contributes in the limit.

On $L^2(p_R du)$ let $L_R$ denote the operator $\mathcal L$ after rescaling, explicitly
$$
 L_R\phi(u)=\int\frac{2R}{1+R^2(u-v)^2}(\phi(u)-\phi(v))p_R(v)\,dv .
$$
For each smooth compactly supported $\phi$ on $\{|u|>1\}$, extended by zero, we have
$$
 \|(I+L_R)\phi-\phi/w\|_{L^2(p_R du)}\longrightarrow0,             \tag{W10}
$$
where $\phi/w$ is also extended by zero. Indeed on a compact exterior neighborhood of the support the contribution from $|u-v|<\delta$ with fixed sufficiently small $\delta$ is $O_\delta(\log R/R)$ by Lipschitz continuity and the bounded exterior density there. The rest converges by (W7) and dominated convergence applied to $p_R/R$. The only surviving part of $L_R$ is multiplication by
$$
 \int_{-1}^1\frac{\sqrt{1-v^2}}{\pi(u-v)^2}\,dv=\frac1w-1.
$$
This integral follows by differentiating $u-\operatorname{sgn}(u)\sqrt{u^2-1}$, the corresponding integral with denominator $u-v$ obtained by $v=\cos\theta$. The bounds on the compact exterior neighborhood also give norm convergence there. Off that neighborhood, at positive distance from the support, $|L_R\phi|\le C_\phi/R$ and $\int p_R=\tau/R=R/4$, proving (W10).

Write $B_R=(I+L_R)^{-1}$, a contraction. By (W10),
$$
 \|B_R d_R-\phi\|_{L^2(p_R du)}
 \le \|d_R-\phi/w\|_{L^2(p_R du)}+o(1).
$$
The norm on the right tends to $\|d_\infty-\phi/w\|_{L^2(p_\infty du,\ |u|>1)}$ by the bounds just proved. Take smooth cutoffs of $\phi=w d_\infty$ with compact exterior support, tending to this function. The limiting error tends to zero because $p_\infty d_\infty^2$ is integrable. Taking scalar products with $d_R$, whose norms are bounded, proves
$$
 \lim_{R\to\infty}\langle d_R,B_R d_R\rangle_{p_R}
  =\int_{|u|>1}p_\infty w d_\infty^2\,du
  =\frac1{4\pi}\int_0^1\frac{w^2(1-w)^2}{(1-w^2)^{5/2}}\,dw
  =\frac1{4\pi}\left(\frac\pi2-\frac43\right).
$$
For the last equality substitute $w=(1-t^2)/(1+t^2)$, leaving $\tfrac12\int_0^1(1-t^2)^2/(1+t^2)\,dt$. Under the rescaling the second term of (W2) contributes eight times this limit to $R(1-g_2^{\rm QA})$. Adding (W8) gives one. Since $1/R=\sqrt c/2$, this proves (W1).
