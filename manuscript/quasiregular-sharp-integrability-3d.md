# Sharp higher integrability of quasiregular mappings in dimension three

Shuo Zhang (independent researcher, ORCID 0009-0001-3612-7703) · Preprint, 22 December 2026

**Abstract.** Let $\Omega\subset\mathbb R^3$ be open, $K>1$, and let $f\in W^{1,3}_{\rm loc}(\Omega,\mathbb R^3)$ satisfy $|Df|^3\le K\det Df$ almost everywhere, with $|\cdot|$ the operator norm. We prove that $f\in W^{1,p}_{\rm loc}$ for every $p<3K/(K-1)$. Injectivity is not assumed, and the exponent is sharp. This is the three-dimensional case of the sharp higher-integrability conjecture for quasiregular mappings with bounded outer dilatation. The proof extends the planar $L^2$-projection method of Agazzi et al. to three simultaneous scalar projections paired with cofactors.

**Theorem.** Let $\Omega\subset\mathbb R^3$ be open, $K>1$ and $f\in W^{1,3}_{\rm loc}(\Omega,\mathbb R^3)$, and suppose that almost everywhere
$$
 |Df|^3\le K\det Df .
$$
Here $|A|$ is the Euclidean operator norm and $K$ is an upper bound for the outer dilatation. Then
$$
 f\in W^{1,p}_{\rm loc}(\Omega,\mathbb R^3)
 \qquad\left(1\le p<P_K:=\frac{3K}{K-1}\right).
$$
Injectivity is not needed. In general one cannot take $p=P_K$.

We follow the planar projection idea of [1, Lemmas 3–4 and the proof of Theorem 1] and project the three components simultaneously. The key point is to pair three-dimensional cofactors with the variational terms of the projections, so that the resulting function has nonnegative integral on periodic gradients and at the same time satisfies a sufficiently strong upper bound on matrices of positive determinant. Only the case of gradients with zero mean is used.

**Relation to the existing conjecture.** Under the natural starting assumption $f\in W^{1,n}_{\rm loc}$ and the outer dilatation condition $|Df|^n\le K\det Df$, [4, Eq. (1.6)] records the sharp exponent $nK/(K-1)$ as a well-known conjecture. The theorem is its case $n=3$. The two-dimensional case was proved by Astala [5]. Two other formulations are outside the scope of this paper. First, the exponent proposed by Gehring [6] for quasiconformal mappings in terms of the traditional maximal dilatation $M$ is $3\sqrt M/(\sqrt M-1)$ in dimension three, which is in general larger than the exponent $3M/(M-1)$ obtained from the outer dilatation. Second, the conjecture in [2, §6] allows the initial exponent to be below $3$.

Write $A_i$ for the rows of a matrix, regarded as vectors. The rows of $Du$ are $\nabla u_i$. We use $\|\cdot\|_F$ and $\langle\cdot,\cdot\rangle$ for the Frobenius norm and inner product. The rows of $\operatorname{cof}Z$ are $z_2\times z_3,z_3\times z_1,z_1\times z_2$.

## 1. Scalar projection

Let $T$ be a three-dimensional flat cubic torus of arbitrary side length, and let $v\in W^{1,2}(T)\cap C(T)$. Let $w$ be the $L^2$ projection of $v$ onto the set
$$
 \mathcal C=\{\eta\in W^{1,\infty}(T):|\nabla\eta|\le1\ \text{a.e.}\}.
$$
This set is nonempty, convex and closed. Indeed, $L^2$ convergence gives bounded means, and together with the common Lipschitz bound for the representatives this yields a uniformly convergent subsequence. Writing $h=v-w$, we have
$$
 \int_T h(\eta-w)\le0\qquad(\eta\in\mathcal C).
$$
We claim that
$$
 \nabla w=\nabla v\ \text{or}\ |\nabla w|=1\quad\text{a.e.},
 \qquad \int_T\nabla w\cdot(\nabla v-\nabla w)\ge0. \tag{1}
$$

On $\{h=0\}$ the first assertion holds by the locality of weak gradients. Suppose that $h(x_0)>0$, that $w$ is differentiable at $x_0$ and that $|\nabla w(x_0)|<\theta<1$. Then there is a small ball $B_\rho(x_0)$ such that $h>0$ in the ball and $w>w(x_0)-\theta\rho$ on the sphere. For $0<\varepsilon<(1-\theta)\rho$, replace $w$ inside the ball by the maximum of $w$ and $w(x_0)+\varepsilon-|x-x_0|$, and leave it unchanged outside. The resulting function is still in $\mathcal C$ and makes the variational integral strictly positive, a contradiction. The same argument applies to $-v$, and with differentiability almost everywhere this gives the first assertion. Now take the two competitors $w(\cdot\pm te_i)$, add the inequalities and translate the variable to get
$$
 \int_T (h(x+te_i)-h(x))(w(x+te_i)-w(x))\,dx\ge0 .
$$
Dividing by $t^2$, using the convergence of difference quotients in $L^2$ and summing over $i$ gives the second assertion.

## 2. An inequality for periodic gradients

Define
$$
 N(Z,A)=\tfrac12\big(\langle \operatorname{cof}Z+Z,A\rangle
             -\|Z\|_F^2-\det Z\big).
$$
For each $F\subseteq\{1,2,3\}$ such that $|A_i|\le1$ for all $i\in F$, put $z_i=A_i$ ($i\in F$) and let the remaining $z_i$ range independently over the unit sphere. The classes are allowed to overlap. All matrices $Z$ obtained in this way are called admissible. Let
$$
 L(A)=\max_{Z\ \text{admissible}} N(Z,A),\qquad P(A)=L(A)-\det A .
$$
The maximum over each class is continuous on its closed domain of definition, because the remaining parameters vary in a fixed compact set. Hence $L$ is upper semicontinuous, and it is continuous at every matrix that has no row of unit length. Note that $N(A,A)=\det A$.

For $p>3$ and $u\in W^{1,p}(T,\mathbb R^3)$ we have
$$
 \int_T P(Du)\ge0. \tag{2}
$$
Indeed, $u$ has a continuous representative. Applying (1) to each component, we obtain $Dw$, which is admissible for $Du$ almost everywhere. The quantity $\langle\operatorname{cof}Dw,Du\rangle$ is the sum of the three determinants obtained by replacing one row of $Dw$ by the corresponding row of $Du$. These three determinants, as well as $\det Dw,\det Du$, have zero integral over the torus. For smooth periodic functions this follows from the divergence formula, and for $W^{1,3}$ functions from periodic smooth approximation and the trilinear Hölder estimate. Therefore
$$
 \int_T P(Du)\ge\int_T[N(Dw,Du)-\det Du]
 =\tfrac12\sum_i\int_T\nabla w_i\cdot(\nabla u_i-\nabla w_i)\ge0 .
$$

## 3. A sharp pointwise upper bound

**Lemma.** If $\det A>0$, then
$$
 L(A)\le
 \begin{cases}
 \det A,& |A|\le1,\\
 2|A|-2+\det A/|A|^2,& |A|\ge1.
 \end{cases} \tag{3}
$$

**Proof.** Right multiplication by a common $R\in SO(3)$ preserves admissibility and $N$. By the polar decomposition $A=SR$ we may assume that $A=S$ is symmetric and positive definite. Let its eigenvalues be $s=\sigma_1\ge r=\sigma_2\ge a=\sigma_3>0$, and write
$$
 J=\det S,\qquad M=S+\operatorname{cof}S,\qquad
 \mu_i=\sigma_i+\sigma_j\sigma_k\quad(\{i,j,k\}=\{1,2,3\}).
$$
The matrices $M$ and $S$ have a common eigenbasis, and the $\mu_i$ are the corresponding eigenvalues. Below, $e_i$ still denotes the original coordinate basis.

We classify by the set of fixed rows and list only one representative of each family of cyclic permutations. With no fixed row,
$$
 2N=\langle S,Z+\operatorname{cof}Z\rangle-3-\det Z .
$$
For the other classes, when feasible,
$$
\begin{array}{c|c}
 F&\max 2N\\ \hline
 \{1\}& |Me_2|+|Me_3|-2\\
 \{1,2\}& |Me_3|+J-1\\
 \{1,2,3\}& 2J .
\end{array} \tag{4}
$$
For example, when $z_1=S_1$, the first term in the cofactor pairing cancels $\det Z$, and the other two terms sum to $z_2\cdot(\operatorname{cof}S)_2+z_3\cdot(\operatorname{cof}S)_3$. If in addition $z_2=S_2$ is fixed, then $z_2\cdot(\operatorname{cof}S)_2=J$. Maximizing over the free unit rows gives (4).

### 3a. Estimates on the sphere

Only in the case $F=\varnothing$, we express both $S$ and $Z$ in an orthonormal eigenbasis of $S$, and denote the transformed $Z$ by $W$. Its rows need not be unit vectors, but $\|W\|_F^2=3$. Write $D=\det W$ and $m_i=(W+\operatorname{cof}W)_{ii}$, so that $2N=\sum_i\sigma_i m_i-3-D$. We prove that
$$
 |D|\le1,\qquad m_i\le2,\qquad m_i+m_j\le3+D\ (i\ne j),\qquad
 \sum_i m_i\le5+D. \tag{5}
$$
The first bound follows from the arithmetic–geometric mean inequality for the squares of the singular values. A second-order minor is at most half the squared Frobenius norm of the corresponding block, so $m_i\le W_{ii}+(3-W_{ii}^2)/2\le2$. Let $U=I-W$. Then $\|U\|_F^2=2\operatorname{tr}U$, and expanding the determinant gives
$$
 \sum_i m_i-D=5-\|U\|_F^2+\det U.
$$
Since $\|U\|_F\le2\sqrt3$, we have $\det U\le\|U\|_F^3/(3\sqrt3)\le 2\|U\|_F^2/3$, which gives the last bound.

To prove the two-term bound, take a signed singular value decomposition $W=U_1\operatorname{diag}(\zeta)V_1^t$ with $U_1,V_1\in SO(3)$. Then $W+\operatorname{cof}W$ has the same left and right factors, and the entries of the diagonal matrix in the middle are $n_i=\zeta_i+\zeta_j\zeta_k$. By the von Neumann trace inequality applied with a rank-two coordinate projection, $m_i+m_j$ is at most the sum of the two largest values of $|n_\ell|$. Renumber so that these two come first. Multiplying the components of $\zeta$ by $\epsilon_1,\epsilon_2,\epsilon_1\epsilon_2$ ($\epsilon_i=\pm1$) changes the signs of $n$ accordingly and leaves $D$ unchanged. We may therefore take $n_1,n_2\ge0$. It suffices to prove, under $\sum\zeta_i^2=3$ and with $t=\zeta_3,\ v=\zeta_1+\zeta_2$, that
$$
 Q:=3+\zeta_1\zeta_2t-v(1+t)\ge0.
$$
If $|t|\le1$, put $u_i=1-\zeta_i$. Then $Q=\tfrac12\sum_i u_i^2+t u_1u_2\ge0$. If $t<-1$, then $|v|\le\sqrt{2(3-t^2)}\le2$ and $|1+t|\le\sqrt3-1<1$ give $v(1+t)\le2\le3+D$. If $t>1$, substitute $2\zeta_1\zeta_2=v^2-3+t^2$ and complete the square to get
$$
 2tQ=(tv-1-t)^2+(t-1)^2(t^2+2t-1)\ge0.
$$
This proves (5).

### 3b. $s\le1$

If $F=\varnothing$, then
$$
 2(J-N)=2\sigma_1\sigma_2\sigma_3+3+D-\sum_i\sigma_i m_i .
$$
For fixed $W$ the right-hand side is affine in each $\sigma_i$ separately. At the eight vertices of $[0,1]^3$ we need, according to the number of nonzero coordinates, $3+D\ge0$, $3+D\ge m_i$, $3+D\ge m_i+m_j$ and $5+D\ge\sum_i m_i$, all of which hold by (5). Hence the expression is nonnegative on the whole cube.

If there are fixed rows, then $1+J-\mu_i=(1-\sigma_i)(1-\sigma_j\sigma_k)\ge0$ gives $|Me_i|\le1+J$, and substituting in (4) gives $N\le J$.

### 3c. $s\ge1$

Write $B=2s-2+ra/s$. The goal is $N\le B$.

**No fixed row.** Put $x=r/s,\ y=a/s$. Then
$$
 2(B-N)=s(4+2xy-m_1-xm_2-ym_3)-1+D .
$$
Since $m_i\le2$, the bracket is at least $2(1-x)(1-y)\ge0$. For fixed $x,y,W$ it is therefore enough to consider $s=1$, which is the case treated in 3b.

**All rows fixed.** In this case $J\le1$ by Hadamard's inequality. Hence $J(1-s^{-2})\le2(s-1)$, that is, $J\le B$.

From now on one or two rows are fixed, and hence $a\le1$. We have
$$
 \mu_1-\mu_2=(s-r)(1-a),\qquad
 \mu_1-\mu_3=(s-a)(1-r).
$$

**If $r\le1$,** then $|M|=\mu_1=s+ra$. For the first two classes in (4) we use, respectively,
$$
 B+1-\mu_1=(s-1)(1-ra/s)\ge0,\qquad
 2B+1-J-\mu_1=(s-1)[3-ra(1+2/s)]\ge0.
$$

**If $r>1$ and only the first row is fixed,** let $n$ be the coordinates of $e_1$ in the eigenbasis and $q=n_1^2+n_2^2$. From $|Se_1|\le1$ we get
$$
 q(r^2-a^2)\le1-a^2 .
$$
Here $\mu_3\ge\mu_1\ge\mu_2$ and $\mu_3^2-\mu_2^2=(s^2-1)(r^2-a^2)$. Hence
$$
\begin{aligned}
 |Me_2|^2+|Me_3|^2
 &=\sum_i\mu_i^2(1-n_i^2)\\
 &\le\mu_1^2+\mu_2^2+q(\mu_3^2-\mu_2^2)\\
 &\le(s+ra)^2+(r+sa)^2+(s^2-1)(1-a^2)\\
 &=2s^2+4sra+r^2a^2+r^2+a^2-1=:T(r).
\end{aligned}
$$
This includes the case $a=1$, where $q=0$. By Cauchy's inequality it suffices to show that $G(r)=2(2s-1+ra/s)^2-T(r)\ge0$. For fixed $s,a$ the coefficient of the quadratic term is $2a^2/s^2-a^2-1\le a^2-1\le0$, so only the two endpoints of $[1,s]$ need to be checked. A direct computation gives
$$
\begin{aligned}
 G(1)&=2[(2s-1+a/s)^2-(s+a)^2]\ge0,\\
 G(s)&=(1-a)(s-1)[(5+a)s-3+a]\ge0.
\end{aligned}
$$
The first line uses $2s-1+a/s-(s+a)=(s-1)(1-a/s)$.

**If $r>1$ and the first two rows are fixed,** then $|M|=\mu_3=a+sr$. From $|Se_3|\le s$ we get $r^2+a^2\le |Se_1|^2+|Se_2|^2\le2$, and hence $r+a\le2$. Let
$$
 H=3-a-(1+a)r\ge 3-a-(1+a)(2-a)=(1-a)^2 .
$$
Substituting in (4), the margin satisfies
$$
 2B+1-J-\mu_3
 =(r-1)H+(s-r)(H+1+a-2a/s)\ge0,
$$
because $1+a-2a/s\ge1-a$. This completes the proof of (3). $\square$

## 4. Integration over scales

For $p>3$ define
$$
 E_p(A)=\int_0^\infty t^{p-1} P(A/t)\,dt .
$$
We first check convergence for all matrices. At $A=0$, if one, two or three rows are free unit rows, the maximum of $N$ over the corresponding class is $-1/2,-1,-1$, respectively. When all rows are fixed, $N=\det A$. By continuity of the finitely many branches there is $\delta>0$ such that $P(A)=0$ whenever $|A|\le\delta$. The rows of an admissible matrix have length at most $1$, so $|P(A)|\le C(1+|A|^3)$. For a compact interval $I=[p_0,p_1]\subset(3,\infty)$ and $p\in I$ we have
$$
 \int_0^\infty t^{p-1}|P(A/t)|\,dt
 \le C\int_0^{|A|/\delta}(t^{p-1}+|A|^3t^{p-4})\,dt
 \le C_I |A|^p. \tag{6}
$$
Hence for $u\in W^{1,p}(T,\mathbb R^3)$, applying (2) to $u/t$ and using Fubini's theorem gives
$$
 \int_T E_p(Du)\ge0. \tag{7}
$$

A change of variables gives $E_p(\lambda A)=\lambda^p E_p(A)$ for $\lambda\ge0$. For fixed $A$, except for at most three positive numbers $t=|A_i|$, the function $P(\cdot/t)$ is continuous at $A$. For $|A|\le R$ the integrand is supported in $t\le R/\delta$, is dominated near zero by $C_R t^{p_0-4}$, and is uniformly bounded elsewhere. Hence $(p,A)\mapsto E_p(A)$ is jointly continuous.

Now let $|A|^3\le K\det A$. If $s=|A|>0$, then $d=\det A/s^3\in[1/K,1]$. For $t\ge s$, (3) and the choice with all rows fixed give $P(A/t)=0$. For $0<t<s$, (3) gives
$$
 P(A/t)\le (2+d)s/t-2-ds^3/t^3.
$$
Hence
$$
 E_p(A)\le s^p\left(\frac{2+d}{p-1}-\frac2p-\frac d{p-3}\right)
 =-\frac{2[pd-(p-3)]}{p(p-1)(p-3)}s^p . \tag{8}
$$
Since $pd-(p-3)\ge 3-p(K-1)/K$, for every compact interval $I\subset(3,P_K)$ there is a uniform $c_I>0$ (allowed to depend on $K$) such that
$$
 E_p(A)\le -c_I |A|^p\qquad(p\in I,\ |A|^3\le K\det A). \tag{9}
$$
This also covers $A=0$. For a positive definite matrix with eigenvalues $(s,s,ds)$, the choice $Z=I_3$ attains the pointwise upper bound when $t<s$, so equality holds in (8).

## 5. Localization and improvement of the exponent

Fix $I\subset(3,P_K)$ as above. By joint continuity and positive homogeneity, for all matrices $A,Y$,
$$
 E_p(A+Y)\le E_p(A)+\tfrac12 c_I|A|^p+C_I|Y|^p\qquad(p\in I).
$$
Indeed, when $A\ne0$ and $|Y|\le\rho |A|$, normalize by dividing by $|A|$ and choose a small $\rho>0$ by uniform continuity on a compact set. The remaining cases follow from (6).

Take a ball $B\Subset\Omega$, $0\le\eta\in C_c^\infty(B)$ and $b\in\mathbb R^3$. For $p\in I$, if $f\in W^{1,p}_{\rm loc}$ is already known, extend $u=\eta(f-b)$ by zero to a sufficiently large torus. Let
$$
 A=\eta Df,\qquad Y=(f-b)\otimes\nabla\eta,\qquad Du=A+Y.
$$
Using the perturbation bound above in (7), and then (9) for $A$, we obtain
$$
 \int_B\eta^p|Df|^p\le C_I\int_B|f-b|^p|\nabla\eta|^p. \tag{10}
$$
Here $Du$ need not be orientation preserving. The outer dilatation condition is used only for $A$.

For $p=3$ we prove (10) directly from $\int_B\det Du=0$. Since $Y$ has rank at most one,
$$
 \det Du=\eta^3\det Df+\eta^2\langle\operatorname{cof}Df,Y\rangle .
$$
Write $X=\|\eta |Df|\|_{L^3(B)}$. By $|\operatorname{cof}Df|\le|Df|^2$, the outer dilatation condition and Hölder's inequality,
$$
 X^3\le K\int_B\eta^3\det Df
 \le KX^2\|\,|f-b|\,|\nabla\eta|\,\|_{L^3(B)} .
$$
Hence (10) holds for $p=3$ with constant $K^3$.

Let
$$
 m=\sup\{p\in[3,P_K):f\in W^{1,p}_{\rm loc}(\Omega,\mathbb R^3)\}.
$$
If $m<P_K$, then $f\in W^{1,m}_{\rm loc}$ and (10) holds at $m$. Indeed, the case $m=3$ has been proved. If $m>3$, take $3<p_0<m<p_1<P_K$ and let $I=[p_0,p_1]$. Since the measure is locally finite, (10) is available for every $p\in[p_0,m)$. Moreover, $f\in W^{1,3}_{\rm loc}$ implies that $f$ is locally in $L^v$ for every finite exponent, as one sees by first lowering the exponent to slightly below $3$ and then using the Sobolev embedding. Hence, for a fixed cutoff, the right-hand side of (10) stays uniformly bounded as $p\uparrow m$. Let $\eta$ equal $1$ on the concentric ball $B/2$ of half the radius. Fatou's lemma gives $Df\in L^m(B/2)$. Letting the ball range over all balls, and then applying (10) at $p=m$, proves the claim.

Now take $b=f_B$ to be the average over the ball, and choose the above cutoff with $|\nabla\eta|\le C/\operatorname{rad}(B)$. Put $q=3m/(3+m)\in[3/2,3)$, so that $3q/(3-q)=m$. By (10) and the Sobolev–Poincaré inequality,
$$
 \left(\langle |Df|^m\rangle_{B/2}\right)^{1/m}
 \le \frac C{\operatorname{rad}(B)}\left(\langle |f-f_B|^m\rangle_B\right)^{1/m}
 \le C'\left(\langle |Df|^q\rangle_B\right)^{1/q}.
$$
Here $\langle g\rangle_B=|B|^{-1}\int_B g$, and the constants do not depend on the ball. For $h=|Df|^q$ and $\gamma=m/q>1$ we have $h\in L^\gamma_{\rm loc}$ and
$$
 \left(\langle h^\gamma\rangle_{B/2}\right)^{1/\gamma}\le (C')^q\langle h\rangle_B .
$$
The local Gehring lemma with enlarged balls [3, Theorem 5.16] applies on all sub-balls of each fixed ball $B_0\Subset\Omega$, and the resulting gain depends only on the dimension, $\gamma$ and $(C')^q$. Hence there is a uniform $\varepsilon>0$ such that $Df\in L^{m+\varepsilon}_{\rm loc}$. Decreasing $\varepsilon$ so that $m+\varepsilon<P_K$ contradicts the definition of $m$. Therefore $m=P_K$, and the local inclusions give all exponents in the theorem.

## 6. The endpoint

On the unit ball take $\alpha=1/K$, $f(x)=|x|^{\alpha-1}x$ and $f(0)=0$. Let $r=|x|>0$. The tangential singular values are both $r^{\alpha-1}$ and the radial one is $\alpha r^{\alpha-1}$, so $\det Df=\alpha r^{3(\alpha-1)}$ and equality holds in the outer dilatation condition. Remove a small ball and integrate by parts. The inner boundary term is $O(r^{2+\alpha})$, so the classical derivative is the weak derivative. Near the origin the integral of its $p$-th power is proportional to
$$
 \int_0^{1/2} r^{2-p(1-\alpha)}\,dr .
$$
This is finite at $p=3$ and diverges logarithmically at $p=P_K$. Even if one requires a homeomorphism, strong integrability at the endpoint fails. $\square$

## References

1. A. Agazzi et al., [Sharp Higher Integrability Theory, Part I. The $L^p$-norm of the Beurling–Ahlfors transform](https://arxiv.org/pdf/2609.28311v2), arXiv:2609.28311v2, pp. 1–4.
2. G. J. Martin, [The Theory of Quasiconformal Mappings in Higher Dimensions, I](https://arxiv.org/pdf/1311.0899#page=26), §§4, 6, in particular Eq. (6.1) and the conjecture after Theorem 6.2. That conjecture allows the initial exponent to be only some $q>3K/(K+1)$. This paper does not treat all initial exponents below $3$.
3. B. Yan, [Existence and Regularity Theory for Nonlinear Elliptic Systems and Multiple Integrals in the Calculus of Variations](https://users.math.msu.edu/users/yanb/full-notes.pdf#page=82), §5.5, Theorem 5.16, p. 78. We use the Giaquinta–Modica version with enlarged balls.
4. A. Doležalová, I. Kangasniemi, J. Onninen, [Mappings of generalized finite distortion and continuity](https://arxiv.org/pdf/2210.14141#page=4), arXiv:2210.14141, Eq. (1.6).
5. K. Astala, [Area distortion of quasiconformal mappings](https://doi.org/10.1007/BF02392568), Acta Math. 173 (1994), 37–60.
6. F. W. Gehring, [The $L^p$-integrability of the partial derivatives of a quasiconformal mapping](https://doi.org/10.1007/BF02392268), Acta Math. 130 (1973), 265–277.
