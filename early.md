# The short-time contact, uniformly in the size of the gas

For the actual [PC-90794](https://github.com/OpenRSI-Foundation/physics-commons/issues/5817) evolution put $L=N$, $a=(N-1)/L$, $r=\sqrt{|t|}$ and $\lambda=cr$. Define
$$
 b=e^{i\pi/4}\lambda/\sqrt2,\qquad
 U(s)=\frac{2}{\sqrt\pi}\int_0^\infty e^{-y^2-2b\sqrt s\,y}\,dy .
$$
Here $U$ depends on $\lambda$. For all sufficiently small $r>0$, all $N\ge2$ and $0<\lambda\le r^{-1/4096}$, we prove
$$
 \boxed{
  g_2^{(N,c)}(t)=a\,|U(1)|^2+
      O\!\left(\lambda(1+\lambda)^{3/2} r^{1/640}\right).}          \tag{E1}
$$
The constants are absolute. The small powers are convenient choices. For either thermodynamic envelope the result holds with $a$ replaced by one.

* At fixed coupling the leading loss is $2ac\sqrt{|t|/\pi}$, with remainder $o_c(\sqrt{|t|})$ uniform in $N$.
* For $c\to\infty$ at fixed $c^2|t|$, the full crossover function is $|U(1)|^2$ after dividing by $a$.
* Even if $\lambda\to\infty$ within the displayed range as $r\to0$, $g_2^{(N,c)}(t)\sim 2a/(\pi c^2|t|)$. Indeed $U(1)\sim1/(\sqrt\pi b)$ by rescaling $y$ by $1/\lambda$, and $\lambda^{9/2}r^{1/640}=o(1)$ in this range.

The formula is that of an isolated pair on a line. We derive it directly from the evolution with all other particles present. The proof does not use Bethe overlaps or equilibration. These times shrink, so this is not the long-time conclusion of the problem. For context on calculations of the evolving correlations see [Muth, Schmidt and Fleischhauer](https://arxiv.org/pdf/0910.1749), [Zill et al.](https://arxiv.org/pdf/1601.00434) and [Granet and Essler](https://arxiv.org/pdf/2102.09987).

## 1. A moving test for a tagged particle

Use the [base estimates](short-base.md). We take $t>0$ by complex conjugation. In this file use subscripts $s$ for **rescaled** time, $0\le s\le1$. Thus $\psi_s$ is the actual wave at physical time $r^2s$, $v_s$ is the wave at the same time with the first particle decoupled, and $D_s=\psi_s-v_s$. The interaction added to the decoupled Hamiltonian $H_0$ is $2cV$, where $V=\sum_{j=2}^N\delta(x_1-x_j)$ denotes a quadratic form. Write $\langle u,Vw\rangle$ for its pairing, conjugate linear on the left. Set
$$
 A(s)=\langle v_s,V\psi_s\rangle,\qquad
 g(s)=\langle\psi_s,V\psi_s\rangle=g_2^{(N,c)}(r^2s),\qquad
 K_s=\|\partial_1\psi_s\|_2^2=c(a-g(s)).
$$
The last two identities follow by symmetry and energy conservation. We have $\langle v_s,Vv_s\rangle=a$, $|A(s)|\le a$ and $g(s)\ge |A(s)|^2/a$. The estimates we need are
$$
 \|D_s\|\le C\lambda\sqrt r,\qquad
 K_s\le C\lambda^2/r,\qquad \sum_{j\ge2}\|\partial_j v_s\|^2\le c L. \tag{E2}
$$
For $\lambda\ge1$ the first also follows by integrating $|d\|D\|^2/dt|\le4c$ in physical time, and the second from $K_s\le c$.

For a Schwartz function $f$ on the line put $f_\sigma=e^{-2i\sigma\partial^2}f$ for $0\le\sigma\le1$ and define
$$
 R_f=\sup_{\sigma,y}(1+|y|)^4\big(|f_\sigma(y)|+|f_\sigma'(y)|\big).
$$
We write $f_\sigma((x_1-x_j)/r)$ for the periodization, summing over all translates of the numerator by integer multiples of $L$. Put $B_f^0=\sum_{j\ge2} f((x_1-x_j)/r)$. Our moving-test identity, uniform over $0\le u\le1$, is
$$
 \frac1r\langle B_f^0 v_u,D_u\rangle
 =-2i\lambda\int_0^u \overline{f_{u-s}(0)}A(s)\,ds
       +O\!\left(R_f\lambda\sqrt M\, r^{1/4}\right),
 \qquad M=1+\lambda .                                              \tag{E3}
$$
The kernel in this integral uses the line without periodization.

We give details to control configurations with many nearby spectators. Set $h=r^{3/4}$, let $\omega_l(x)$ be the periodization of $(1+(x/l)^2)^{-2}$ and set
$$
 d_j=\sum_{k\ge2}\omega_h(x_j-x_k),\qquad
 B_s=\sum_{j\ge2} d_j^{-1}f_{u-s}((x_1-x_j)/r).
$$
In this section $B_s$ depends on the chosen terminal time $u$. Each $d_j\ge1$. Uniformly for $l\le h$ we have
$$
 \begin{split}
 \sup_x \sum_{j\ge2}\frac{\omega_l(x-x_j)}{d_j}&\le C,\qquad
 \sum_k|\partial_k d_j^{-1}|\le C/(h d_j),\qquad
 \sum_k|\partial_k^2 d_j^{-1}|\le C/(h^2 d_j),\\
 \frac1L\mathbb E_v\sum_{j\ge2}(d_j-1)&\le C(h+ch^2)\le CM r^{1/2}=:P .
 \end{split}                                                       \tag{E4}
$$
Here $\mathbb E_v$ integrates in the spectator positions with their probability law at any of the indicated times. For the first estimate take the periodic lifts on the line and partition into intervals of length $h$ starting at $x$. The denominator for each point includes a fixed multiple of the population of its interval. The remaining distance weights are summable. The derivative estimates follow by differentiating each summand, whose derivatives of orders one and two are bounded by its value times $C/h$ and $C/h^2$. For the last estimate, count pairs at distance at most $h$ using the base estimates. For distances at most $2^n h$, $n\ge1$, the count including the diagonal is bounded by $C2^n$ times the count including the diagonal at distance $h$. Indeed partition into cells of lengths between $h/2$ and $h$ and bound products of populations by the average of their squares. This argument also counts periodic copies. To avoid a diagonal loss for distinct pairs, instead use the base pair estimate at each radius $2^n h\le1/10$ and sum against $C2^{-4n}$. Beyond that radius the cell bound at fixed width gives a total cost $O((1+c)h^4)$ after division by $L$. Self-images cost $O((h/L)^4)$.

The estimates imply
$$
 \begin{aligned}
 \|(B_f^0-B_u)v_u\|&\le C R_f\sqrt{rP},\\
 \|B_f^0 v_u\|^2&=a r\|f\|_{L^2(\mathbb R)}^2+O(R_f^2 rP),\\
 \langle (B_s-f_{u-s}(0))v_s,V(B_s-f_{u-s}(0))v_s\rangle
       &\le C R_f^2 P .                                           \tag{E5}
 \end{aligned}
$$
Indeed $x_1$ is uniform and independent under $v$. The integral in $dx_1$ of the absolute product for two different centers is bounded by $C R_f^2 r\omega_r(x_j-x_k)$ by splitting at half their separation on the line and periodizing. For a single center its squared integral is $r\|f\|_2^2+O(R_f^2r(r/L)^4)$ at the terminal time. For the difference use also $(1-d_j^{-1})^2\le d_j-1$. At $x_1=x_k$ the error in the value of $B_s$ is bounded both by $C R_f$ and by $C R_f(d_k-1)$ by separating the term at $k$, including self-images in the error. This gives the last bound.

## 2. Propagation of the test

The multiplier $B_s$ cancels the free evolution in the relative coordinate because $i\partial_s f_{u-s}((x_1-x_j)/r)=-r^2(\partial_1^2+\partial_j^2) f_{u-s}((x_1-x_j)/r)$. Thus
$$
  (i\partial_s-r^2H_0)(B_s v_s)
    =r^2\left[Z_s v_s+2\sum_{k\ge2}(\partial_k B_s)\partial_k v_s\right],
$$
where $Z_s$ contains the Laplacian terms with at least one derivative on $d_j^{-1}$. These identities hold in the form dual on the full labeled space. Smooth multiplication commutes with the interaction forms. The evolutions are continuous in $H^1$ and continuously differentiable into its dual, so the scalar product rule follows by differences or time smoothing.

By (E4), $|Z_s|\le C R_f[(rh)^{-1}+h^{-2}]\sum_j\omega_r(x_1-x_j)/d_j$. The sum is bounded and its integral in $dx_1/L$ is $O(r)$. Hence
$$
 \|Z_s v_s\|\le C R_f\sqrt r/(rh),\qquad
 \left\|\sum_{k\ge2}(\partial_k B_s)\partial_k v_s\right\|
             \le C R_f\sqrt{c/r}.                                 \tag{E6}
$$
For the second inequality $\sum_{k\ge2}|\partial_k B_s|\le C R_f/r$ by (E4). At each fixed $k$ one also has $\int|\partial_k B_s|\,dx_1\le C R_f$ uniformly in spectator positions. The direct derivative and the term differentiating $d_k^{-1}$ satisfy this by integration. For $j\ne k$ use $|\partial_k d_j^{-1}|\le C\omega_h(x_j-x_k)/(h d_j^2)$ and sum by (E4). Weighted Cauchy–Schwarz and (E2) now give (E6).

Test $(i\partial_s-r^2 H_0)D_s=2c r^2 V\psi_s$ against $B_s v_s$, starting with $D_0=0$. After division by $r$ the errors from (E6) are at most $C R_f\lambda(r/h+\sqrt{r\lambda})$ by (E2). The terminal replacement of $B_u$ by $B_f^0$ and the source replacement of $B_s$ at contact by $f_{u-s}(0)$ cost at most $C R_f\lambda\sqrt P$ by (E5), (E2) and $g(s)\le1$. This proves (E3).

## 3. Closing the equation at the contact

Choose a nonnegative smooth unit-mass function supported in $[-1,1]$ and let $f$ be its rescaling to width $\varepsilon=r^{1/32}$. Then $R_f\le C\varepsilon^{-6}$. In fact use the Fourier transform $\widehat f(k)=\int e^{-iky} f(y)\,dy$. The $L^1$ norms of its product with $e^{2i\sigma k^2}$ and optionally $ik$, differentiated zero through four times in $k$, are $O(\varepsilon^{-6})$ by rapid decay in $\varepsilon k$.

The left side of (E3) differs from $A(u)-a$ by at most $C\lambda\sqrt\varepsilon$. As in (B7), the primitive of each difference of test measures is bounded by one on the interval within $\varepsilon r$ of its center. Use (B4) and (E2) to bound the error by $C\sqrt{\varepsilon r K_u}$, since $\varepsilon r(1+c\varepsilon r)\le C$. On the right side replace $\overline{f_\sigma(0)}$ by $(8\pi i\sigma)^{-1/2}$ with the principal square root. The integrated absolute error over $0<\sigma<1$ is $O(\varepsilon)$ by the line Schrödinger kernel, using
$$
 |e^{iy^2/(8\sigma)}-1|\le C\min(1,\varepsilon^2/\sigma)
        \quad(|y|\le\varepsilon).
$$
The kernel formula follows by Fourier inversion with an arbitrarily small positive heat regularization and passage to the limit. Consequently with $J(s)=1/\sqrt{\pi s}$ on $s>0$ and convolution from zero,
$$
          A+b J*A=a+e,\qquad
          \|e\|_\infty\le C\lambda\sqrt M\,r^{1/64}.               \tag{E7}
$$
In particular the coupling in the equation is complex, with positive real part.

The function in (E1) satisfies $U+b J*U=1$, $U(0)=1$. Indeed the integral gives $U'=b^2 U-bJ$ by differentiation and integration by parts. Applying $1-bJ*$ to the claimed equation gives precisely its integrated differential equation since $J*J=1$. The convolution operator $1-bJ*$ is injective on continuous functions by applying $1+bJ*$ and solving a homogeneous integrated equation. Moreover
$$
           \int_0^\infty |U'(s)|\,ds\le |b|/\operatorname{Re} b=\sqrt2
$$
by integrating the absolute derivative of the original integral. Differentiating $U+bJ*U=1$ gives $U'+bJ+bJ*U'=0$. Thus the inverse on $[0,1]$ is $1+U'*$ and
$$
                 \|A-aU\|_\infty\le C\lambda\sqrt M\,r^{1/64}.      \tag{E8}
$$
By the positive contact form this already gives the required lower bound on $g(1)$.

## 4. Recovering the matching kinetic energy

It remains to prove that the contact component perpendicular to the trace of $v_1$ is negligible. We use the total energy and test the kinetic term instead. On the line put
$$
 \widehat W_s(k)=-2i\lambda\int_0^s
                  e^{-2ik^2(s-u)}U(u)\,du .
$$
By the bound on $U'$ and integration by parts this is at most $C\lambda/(1+k^2)$ in modulus for $0\le s\le1$. In particular $W_s\in H^1(\mathbb R)$ and $W_s(0)=U(s)-1$ by the same kernel and integral equation as in §3. To justify inversion at zero one can insert the heat regularization first and dominate the time kernel by $C(s-u)^{-1/2}$.

The line computation has an exact energy identity
$$
           \|\partial_y W_1\|_2^2=\lambda(1-|U(1)|^2).              \tag{E9}
$$
Indeed truncate the transform to $|k|\le H$ and denote the inverse by $W_{s,H}$. Using $i\partial_s\widehat W_s=2k^2\widehat W_s+2\lambda U(s)$, the derivative of its squared gradient norm is $-2\lambda\operatorname{Re}(\overline{U(s)}\,\partial_s W_{s,H}(0))$. Integrate by parts in $s$. The values at zero converge uniformly to $U(s)-1$, and $U'$ is integrable. This yields (E9) by Parseval.

Let $F$ be any Schwartz function. Integration by parts in $x_1$ and (E3) with $f=F'$ give
$$
 \langle B_F^0 v_1,\partial_1\psi_1\rangle
   =a\langle F,\partial_y W_1\rangle_{L^2(\mathbb R)}
     +O\!\left(R_{F'}\lambda M^{3/2}r^{1/64}\right).               \tag{E10}
$$
Here $\partial_1\psi_1=\partial_1 D_1$. The minus sign from integration by parts turns the limit pairing $-\langle F',W_1\rangle$ into the one displayed. Replacing $A$ by $aU$ costs at most $2\lambda R_{F'}\|A-aU\|_\infty$ by (E8).

Take a smooth real cutoff $0\le\eta\le1$ equal to one on $[-1,1]$ and zero outside $[-2,2]$, and put
$$
 H=r^{-1/640},\qquad \widehat F(k)=\eta(k/H)ik\widehat W_1(k).
$$
By the decay just proved,
$\|F-\partial_y W_1\|_2^2\le C\lambda^2/H$.
Also $R_F\le C\lambda H^7$ and $R_{F'}\le C\lambda H^8$ by the same four Fourier derivatives as before. In the integral defining $\widehat W_1$ each derivative of the combined free phase adds at most one power of $1+|k|$, and $|U|\le1$.

Finally use the nonnegativity of $\|\sqrt r\,\partial_1\psi_1-r^{-1/2}B_F^0 v_1\|^2$. By (E5), (E9) and (E10),
$$
 \begin{split}
 r K_1
 &\ge a\big(2\operatorname{Re}\langle F,\partial_y W_1\rangle-\|F\|_2^2\big)
        -C\lambda^2(M^{3/2}H^8 r^{1/64}+H^{14}P)\\
 &\ge a\lambda(1-|U(1)|^2)-C\lambda^2 M^{3/2}r^{1/640}.
 \end{split}
$$
Since $g(1)=a-rK_1/\lambda$, this is the matching upper bound, proving (E1). The small-$\lambda$ coefficient follows by expanding the integral for $U(1)$ to first order.
