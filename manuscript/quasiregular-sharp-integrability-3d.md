# 三维拟正则映射的锐高阶可积指数

Shuo Zhang（独立研究者，ORCID 0009-0001-3612-7703）· 2026 年 12 月 22 日预印本

**Abstract.** Let $\Omega\subset\mathbb R^3$ be open, $K>1$, and let $f\in W^{1,3}_{\rm loc}(\Omega,\mathbb R^3)$ satisfy $|Df|^3\le K\det Df$ almost everywhere, with $|\cdot|$ the operator norm. We prove that $f\in W^{1,p}_{\rm loc}$ for every $p<3K/(K-1)$. Injectivity is not assumed, and the exponent is sharp. This is the three-dimensional case of the sharp higher-integrability conjecture for quasiregular mappings with bounded outer dilatation. The proof extends the planar $L^2$-projection method of Agazzi et al. to three simultaneous scalar projections paired with cofactors.

**定理.** 设 $\Omega\subset\mathbb R^3$ 为开集，$K>1$，$f\in W^{1,3}_{\rm loc}(\Omega,\mathbb R^3)$，且几乎处处
$$
 |Df|^3\le K\det Df .
$$
这里 $|A|$ 是欧氏算子范数，$K$ 是外伸缩上界。则
$$
 f\in W^{1,p}_{\rm loc}(\Omega,\mathbb R^3)
 \qquad\left(1\le p<P_K:=\frac{3K}{K-1}\right).
$$
无需单射性。一般不能取 $p=P_K$。

我们用 [1, Lemmas 3–4 及 Theorem 1 的证明] 的平面投影思路，对三个分量同时作投影。关键是将三维余子式与投影变分项配对，使所得函数在周期梯度上积分非负，同时在正行列式矩阵上有足够强的上界。只用零平均梯度情形。

**与已有猜想的关系。** 在自然起点 $f\in W^{1,n}_{\rm loc}$ 和外伸缩条件 $|Df|^n\le K\det Df$ 下，[4, 式 (1.6)] 把锐指数 $nK/(K-1)$ 列为著名猜想，定理即其 $n=3$ 情形。二维情形由 Astala [5] 证明。有两种提法不在本文范围内。其一，Gehring [6] 对拟共形映射用传统最大伸缩 $M$ 提出的指数在三维为 $3\sqrt M/(\sqrt M-1)$，一般大于由外伸缩得到的 $3M/(M-1)$。其二，[2, §6] 的猜想允许初始指数低于 $3$。

记 $A_i$ 为矩阵的行，视为向量，$Du$ 的行为 $\nabla u_i$。用 $\|\cdot\|_F$ 和 $\langle\cdot,\cdot\rangle$ 表示 Frobenius 范数和内积。$\operatorname{cof}Z$ 的行为 $z_2\times z_3,z_3\times z_1,z_1\times z_2$。

## 1. 标量投影

在任意边长的三维平坦立方环面 $T$ 上，设 $v\in W^{1,2}(T)\cap C(T)$。令 $w$ 为 $v$ 到下列集合的 $L^2$ 投影，
$$
 \mathcal C=\{\eta\in W^{1,\infty}(T):|\nabla\eta|\le1\ \text{a.e.}\}.
$$
此集非空、凸且闭。事实上，$L^2$ 收敛给出均值有界，结合代表元的共同 Lipschitz 界，可取一致收敛子列。写 $h=v-w$，有
$$
 \int_T h(\eta-w)\le0\qquad(\eta\in\mathcal C).
$$
我们断言
$$
 \nabla w=\nabla v\ \text{或}\ |\nabla w|=1\quad\text{a.e.},
 \qquad \int_T\nabla w\cdot(\nabla v-\nabla w)\ge0. \tag{1}
$$

在 $\{h=0\}$ 上第一式由弱梯度局部性成立。若 $h(x_0)>0$，$w$ 在 $x_0$ 可微且 $|\nabla w(x_0)|<\theta<1$，则可取小球 $B_\rho(x_0)$ 使球内 $h>0$，球面上 $w>w(x_0)-\theta\rho$。对 $0<\varepsilon<(1-\theta)\rho$，球内用 $w$ 与 $w(x_0)+\varepsilon-|x-x_0|$ 的最大值替代 $w$，球外不变。所得函数仍在 $\mathcal C$，且使变分积分严格为正，矛盾。对 $-v$ 同理，结合几乎处处可微性即得第一式。取两个竞争者 $w(\cdot\pm te_i)$ 并将不等式相加，平移变量得
$$
 \int_T (h(x+te_i)-h(x))(w(x+te_i)-w(x))\,dx\ge0 .
$$
除以 $t^2$，用差商在 $L^2$ 中收敛，再对 $i$ 求和即得第二式。

## 2. 周期梯度不等式

定义
$$
 N(Z,A)=\tfrac12\big(\langle \operatorname{cof}Z+Z,A\rangle
             -\|Z\|_F^2-\det Z\big).
$$
对每个 $F\subseteq\{1,2,3\}$，若 $i\in F$ 均满足 $|A_i|\le1$，令 $z_i=A_i$（$i\in F$），其余 $z_i$ 独立遍历单位球面。各类允许重叠。所有这样得到的 $Z$ 称为可容许的，令
$$
 L(A)=\max_{Z\ \text{可容许}} N(Z,A),\qquad P(A)=L(A)-\det A .
$$
每类的最大值在其闭定义域上连续，因为剩余参数在固定紧集内变化。因此 $L$ 上半连续，且在没有单位长度行的矩阵处连续。注意 $N(A,A)=\det A$。

对 $p>3$ 和 $u\in W^{1,p}(T,\mathbb R^3)$ 有
$$
 \int_T P(Du)\ge0. \tag{2}
$$
事实上，$u$ 有连续代表。逐分量使用 (1)，所得 $Dw$ 对 $Du$ 几乎处处可容许。$\langle\operatorname{cof}Dw,Du\rangle$ 是三个将 $Dw$ 的一行换成 $Du$ 相应行的行列式之和。这三个行列式以及 $\det Dw,\det Du$ 在环面上积分均为零。对光滑周期函数，这是散度公式的结果，对 $W^{1,3}$ 函数由周期光滑逼近和三线性 Hölder 估计得到。故
$$
 \int_T P(Du)\ge\int_T[N(Dw,Du)-\det Du]
 =\tfrac12\sum_i\int_T\nabla w_i\cdot(\nabla u_i-\nabla w_i)\ge0 .
$$

## 3. 锐逐点上界

**引理.** 若 $\det A>0$，则
$$
 L(A)\le
 \begin{cases}
 \det A,& |A|\le1,\\
 2|A|-2+\det A/|A|^2,& |A|\ge1.
 \end{cases} \tag{3}
$$

**证明.** 右乘同一 $R\in SO(3)$ 保持可容许性与 $N$ 不变。由极分解 $A=SR$，可设 $A=S$ 对称正定。设其特征值为 $s=\sigma_1\ge r=\sigma_2\ge a=\sigma_3>0$，记
$$
 J=\det S,\qquad M=S+\operatorname{cof}S,\qquad
 \mu_i=\sigma_i+\sigma_j\sigma_k\quad(\{i,j,k\}=\{1,2,3\}).
$$
$M$ 与 $S$ 有共同特征基，$\mu_i$ 是对应的特征值。以下 $e_i$ 仍指原坐标基。

按固定行分类，只列出每组循环置换的一个代表。无固定行时
$$
 2N=\langle S,Z+\operatorname{cof}Z\rangle-3-\det Z .
$$
其余各类若可行，则
$$
\begin{array}{c|c}
 F&\max 2N\\ \hline
 \{1\}& |Me_2|+|Me_3|-2\\
 \{1,2\}& |Me_3|+J-1\\
 \{1,2,3\}& 2J .
\end{array} \tag{4}
$$
例如 $z_1=S_1$ 时，余子式配对中的第一项抵消 $\det Z$，其余两项之和为 $z_2\cdot(\operatorname{cof}S)_2+z_3\cdot(\operatorname{cof}S)_3$。若再固定 $z_2=S_2$，$z_2\cdot(\operatorname{cof}S)_2=J$。对自由单位行取最大值得 (4)。

### 3a. 球面估计

只在 $F=\varnothing$ 的情形，把 $S$ 与 $Z$ 同时换到 $S$ 的正交特征基，记变换后的 $Z$ 为 $W$。虽未必仍是单位行，但 $\|W\|_F^2=3$。记 $D=\det W$，$m_i=(W+\operatorname{cof}W)_{ii}$，则 $2N=\sum_i\sigma_i m_i-3-D$。我们证明
$$
 |D|\le1,\qquad m_i\le2,\qquad m_i+m_j\le3+D\ (i\ne j),\qquad
 \sum_i m_i\le5+D. \tag{5}
$$
对奇异值平方取算术几何平均得第一式。二阶子式至多为相应子块的 Frobenius 范数平方的一半，故 $m_i\le W_{ii}+(3-W_{ii}^2)/2\le2$。令 $U=I-W$，则 $\|U\|_F^2=2\operatorname{tr}U$，行列式展开给出
$$
 \sum_i m_i-D=5-\|U\|_F^2+\det U.
$$
因 $\|U\|_F\le2\sqrt3$，有 $\det U\le\|U\|_F^3/(3\sqrt3)\le 2\|U\|_F^2/3$，得最后一式。

为证双项界，取带符号的奇异值分解 $W=U_1\operatorname{diag}(\zeta)V_1^t$，其中 $U_1,V_1\in SO(3)$。则 $W+\operatorname{cof}W$ 有相同的左右因子，中间对角矩阵的元素为 $n_i=\zeta_i+\zeta_j\zeta_k$。对秩二坐标投影用 von Neumann 迹不等式，$m_i+m_j$ 至多是最大的两个 $|n_\ell|$ 之和。重编号使这两项在前。将 $\zeta$ 各分量乘以 $\epsilon_1,\epsilon_2,\epsilon_1\epsilon_2$（$\epsilon_i=\pm1$），$n$ 会相应变号，$D$ 不变。故可取 $n_1,n_2\ge0$。只须在 $\sum\zeta_i^2=3$ 下证明，写 $t=\zeta_3,\ v=\zeta_1+\zeta_2$，
$$
 Q:=3+\zeta_1\zeta_2t-v(1+t)\ge0.
$$
若 $|t|\le1$，设 $u_i=1-\zeta_i$，则 $Q=\tfrac12\sum_i u_i^2+t u_1u_2\ge0$。若 $t<-1$，由 $|v|\le\sqrt{2(3-t^2)}\le2$ 与 $|1+t|\le\sqrt3-1<1$ 得 $v(1+t)\le2\le3+D$。若 $t>1$，代入 $2\zeta_1\zeta_2=v^2-3+t^2$，配方得
$$
 2tQ=(tv-1-t)^2+(t-1)^2(t^2+2t-1)\ge0.
$$
这就证明了 (5)。

### 3b. $s\le1$

若 $F=\varnothing$，则
$$
 2(J-N)=2\sigma_1\sigma_2\sigma_3+3+D-\sum_i\sigma_i m_i .
$$
固定 $W$ 后右端对每个 $\sigma_i$ 分别仿射。在 $[0,1]^3$ 的八个顶点，按非零坐标个数分别需 $3+D\ge0$、$3+D\ge m_i$、$3+D\ge m_i+m_j$、$5+D\ge\sum_i m_i$，均由 (5) 成立。故整个立方体上非负。

若有固定行，由 $1+J-\mu_i=(1-\sigma_i)(1-\sigma_j\sigma_k)\ge0$ 得 $|Me_i|\le1+J$，代入 (4) 即得 $N\le J$。

### 3c. $s\ge1$

写 $B=2s-2+ra/s$，目标为 $N\le B$。

**无固定行。** 置 $x=r/s,\ y=a/s$。有
$$
 2(B-N)=s(4+2xy-m_1-xm_2-ym_3)-1+D .
$$
由 $m_i\le2$，括号至少为 $2(1-x)(1-y)\ge0$。固定 $x,y,W$，只需看 $s=1$，这正是 3b 的情形。

**全部固定。** 此时 $J\le1$ 由 Hadamard 不等式得到。因此 $J(1-s^{-2})\le2(s-1)$，即 $J\le B$。

以下有一行或两行固定，因而 $a\le1$。有
$$
 \mu_1-\mu_2=(s-r)(1-a),\qquad
 \mu_1-\mu_3=(s-a)(1-r).
$$

**若 $r\le1$，** 则 $|M|=\mu_1=s+ra$。对 (4) 前两类分别用
$$
 B+1-\mu_1=(s-1)(1-ra/s)\ge0,\qquad
 2B+1-J-\mu_1=(s-1)[3-ra(1+2/s)]\ge0.
$$

**若 $r>1$ 且只固定第一行，** 记 $n$ 为 $e_1$ 在特征基中的坐标，$q=n_1^2+n_2^2$。由 $|Se_1|\le1$ 得
$$
 q(r^2-a^2)\le1-a^2 .
$$
此时 $\mu_3\ge\mu_1\ge\mu_2$，且 $\mu_3^2-\mu_2^2=(s^2-1)(r^2-a^2)$。故
$$
\begin{aligned}
 |Me_2|^2+|Me_3|^2
 &=\sum_i\mu_i^2(1-n_i^2)\\
 &\le\mu_1^2+\mu_2^2+q(\mu_3^2-\mu_2^2)\\
 &\le(s+ra)^2+(r+sa)^2+(s^2-1)(1-a^2)\\
 &=2s^2+4sra+r^2a^2+r^2+a^2-1=:T(r).
\end{aligned}
$$
这也包括 $a=1$，此时 $q=0$。由 Cauchy 不等式，只须 $G(r)=2(2s-1+ra/s)^2-T(r)\ge0$。固定 $s,a$，二次项系数为 $2a^2/s^2-a^2-1\le a^2-1\le0$，只看 $[1,s]$ 两端即可。直接计算得
$$
\begin{aligned}
 G(1)&=2[(2s-1+a/s)^2-(s+a)^2]\ge0,\\
 G(s)&=(1-a)(s-1)[(5+a)s-3+a]\ge0.
\end{aligned}
$$
第一式用了 $2s-1+a/s-(s+a)=(s-1)(1-a/s)$。

**若 $r>1$ 且固定前两行，** 则 $|M|=\mu_3=a+sr$。由 $|Se_3|\le s$ 得 $r^2+a^2\le |Se_1|^2+|Se_2|^2\le2$，故 $r+a\le2$。令
$$
 H=3-a-(1+a)r\ge 3-a-(1+a)(2-a)=(1-a)^2 .
$$
代入 (4)，余量满足
$$
 2B+1-J-\mu_3
 =(r-1)H+(s-r)(H+1+a-2a/s)\ge0,
$$
因为 $1+a-2a/s\ge1-a$。这就完成了 (3) 的证明。$\square$

## 4. 尺度积分

对 $p>3$ 定义
$$
 E_p(A)=\int_0^\infty t^{p-1} P(A/t)\,dt .
$$
先对所有矩阵验证收敛性。在 $A=0$ 处，若有一、二、三行作为自由单位行，则各类 $N$ 的最大值依次为 $-1/2,-1,-1$。全固定时 $N=\det A$。由有限个分支的连续性，存在 $\delta>0$ 使 $|A|\le\delta$ 时 $P(A)=0$。可容许矩阵各行长度至多为 $1$，故 $|P(A)|\le C(1+|A|^3)$。对紧区间 $I=[p_0,p_1]\subset(3,\infty)$ 和 $p\in I$ 有
$$
 \int_0^\infty t^{p-1}|P(A/t)|\,dt
 \le C\int_0^{|A|/\delta}(t^{p-1}+|A|^3t^{p-4})\,dt
 \le C_I |A|^p. \tag{6}
$$
于是对 $u\in W^{1,p}(T,\mathbb R^3)$，将 (2) 用于 $u/t$ 后由 Fubini 定理得到
$$
 \int_T E_p(Du)\ge0. \tag{7}
$$

换元给出 $E_p(\lambda A)=\lambda^p E_p(A)$，$\lambda\ge0$。对固定 $A$，除去至多三个正数 $t=|A_i|$，$P(\cdot/t)$ 在 $A$ 连续。在 $|A|\le R$ 时，积分支撑在 $t\le R/\delta$，零附近由 $C_R t^{p_0-4}$ 控制，其余部分一致有界。故 $(p,A)\mapsto E_p(A)$ 联合连续。

现在设 $|A|^3\le K\det A$。若 $s=|A|>0$，则 $d=\det A/s^3\in[1/K,1]$。在 $t\ge s$ 时，(3) 和全固定选择给出 $P(A/t)=0$。在 $0<t<s$ 时，(3) 给出
$$
 P(A/t)\le (2+d)s/t-2-ds^3/t^3.
$$
故
$$
 E_p(A)\le s^p\left(\frac{2+d}{p-1}-\frac2p-\frac d{p-3}\right)
 =-\frac{2[pd-(p-3)]}{p(p-1)(p-3)}s^p . \tag{8}
$$
因 $pd-(p-3)\ge 3-p(K-1)/K$，对每个紧区间 $I\subset(3,P_K)$ 有一致的 $c_I>0$（允许依赖 $K$）使
$$
 E_p(A)\le -c_I |A|^p\qquad(p\in I,\ |A|^3\le K\det A). \tag{9}
$$
这也涵盖 $A=0$。对特征值为 $(s,s,ds)$ 的正定矩阵，$t<s$ 时取 $Z=I_3$ 即达到逐点上界，因而 (8) 取等。

## 5. 局部化与指数提升

固定 $I\subset(3,P_K)$ 如上。由联合连续性和正齐次性，对任意矩阵 $A,Y$ 有
$$
 E_p(A+Y)\le E_p(A)+\tfrac12 c_I|A|^p+C_I|Y|^p\qquad(p\in I).
$$
事实上，$A\ne0$ 且 $|Y|\le\rho |A|$ 时除以 $|A|$ 归一化，在紧集上用一致连续性选小 $\rho>0$。其余情形用 (6) 即可。

取球 $B\Subset\Omega$，$0\le\eta\in C_c^\infty(B)$，$b\in\mathbb R^3$。对 $p\in I$，若已知 $f\in W^{1,p}_{\rm loc}$，将 $u=\eta(f-b)$ 延零到足够大的环面。令
$$
 A=\eta Df,\qquad Y=(f-b)\otimes\nabla\eta,\qquad Du=A+Y.
$$
在 (7) 中用上述扰动界，再对 $A$ 用 (9)，得到
$$
 \int_B\eta^p|Df|^p\le C_I\int_B|f-b|^p|\nabla\eta|^p. \tag{10}
$$
此处无需 $Du$ 保持定向，外伸缩条件只用于 $A$。

在 $p=3$ 时，直接由 $\int_B\det Du=0$ 证明 (10)。因 $Y$ 秩至多一，
$$
 \det Du=\eta^3\det Df+\eta^2\langle\operatorname{cof}Df,Y\rangle .
$$
记 $X=\|\eta |Df|\|_{L^3(B)}$。由 $|\operatorname{cof}Df|\le|Df|^2$、外伸缩条件和 Hölder 不等式，
$$
 X^3\le K\int_B\eta^3\det Df
 \le KX^2\|\,|f-b|\,|\nabla\eta|\,\|_{L^3(B)} .
$$
故 (10) 在 $p=3$ 以常数 $K^3$ 成立。

令
$$
 m=\sup\{p\in[3,P_K):f\in W^{1,p}_{\rm loc}(\Omega,\mathbb R^3)\}.
$$
若 $m<P_K$，则 $f\in W^{1,m}_{\rm loc}$ 且 (10) 在 $m$ 成立。事实上，$m=3$ 已证。若 $m>3$，取 $3<p_0<m<p_1<P_K$，令 $I=[p_0,p_1]$。由局部有限测度，对每个 $p\in[p_0,m)$ 均可用 (10)。又 $f\in W^{1,3}_{\rm loc}$ 蕴含 $f$ 局部属于每一有限次 $L^v$，这由先降到略低于 $3$ 的指数再用 Sobolev 嵌入得到。故固定截断时 (10) 右侧随 $p\uparrow m$ 一致有界。令 $\eta$ 在同心半径减半的球 $B/2$ 上等于 $1$，用 Fatou 引理得 $Df\in L^m(B/2)$。遍历所有球，再在 $p=m$ 应用 (10) 即可。

现在取 $b=f_B$ 为球平均，选上述截断使 $|\nabla\eta|\le C/\operatorname{rad}(B)$。置 $q=3m/(3+m)\in[3/2,3)$，则 $3q/(3-q)=m$。由 (10) 和 Sobolev–Poincaré 不等式，
$$
 \left(\langle |Df|^m\rangle_{B/2}\right)^{1/m}
 \le \frac C{\operatorname{rad}(B)}\left(\langle |f-f_B|^m\rangle_B\right)^{1/m}
 \le C'\left(\langle |Df|^q\rangle_B\right)^{1/q}.
$$
这里 $\langle g\rangle_B=|B|^{-1}\int_B g$，常数与球无关。对 $h=|Df|^q$、$\gamma=m/q>1$，有 $h\in L^\gamma_{\rm loc}$ 且
$$
 \left(\langle h^\gamma\rangle_{B/2}\right)^{1/\gamma}\le (C')^q\langle h\rangle_B .
$$
带放大球的局部 Gehring 引理 [3, Theorem 5.16] 在每个固定的球 $B_0\Subset\Omega$ 的所有子球上适用，所得增益只依赖维数、$\gamma$ 和 $(C')^q$。因此某个统一的 $\varepsilon>0$ 使 $Df\in L^{m+\varepsilon}_{\rm loc}$。缩小 $\varepsilon$ 使 $m+\varepsilon<P_K$，得到与 $m$ 定义的矛盾。故 $m=P_K$，由局部包含关系得到定理中的全部指数。

## 6. 端点

在单位球上取 $\alpha=1/K$，$f(x)=|x|^{\alpha-1}x$，$f(0)=0$。令 $r=|x|>0$。切向奇异值均为 $r^{\alpha-1}$，径向为 $\alpha r^{\alpha-1}$，故 $\det Df=\alpha r^{3(\alpha-1)}$，外伸缩取等号。挖去小球分部积分，内边界项为 $O(r^{2+\alpha})$，故经典导数给出弱导数。其 $p$ 次积分在原点附近正比于
$$
 \int_0^{1/2} r^{2-p(1-\alpha)}\,dr .
$$
在 $p=3$ 时有限，在 $p=P_K$ 时对数发散。即使要求同胚，强可积端点仍不成立。$\square$

## 参考文献

1. A. Agazzi 等，[Sharp Higher Integrability Theory, Part I. The $L^p$-norm of the Beurling–Ahlfors transform](https://arxiv.org/pdf/2609.28311v2)，arXiv:2609.28311v2，pp. 1–4。
2. G. J. Martin，[The Theory of Quasiconformal Mappings in Higher Dimensions, I](https://arxiv.org/pdf/1311.0899#page=26)，§§4、6，特别是式 (6.1) 和 Theorem 6.2 后的猜想。该猜想容许初始指数仅为某个 $q>3K/(K+1)$，本文没有处理全部低于 $3$ 的初始指数。
3. B. Yan，[Existence and Regularity Theory for Nonlinear Elliptic Systems and Multiple Integrals in the Calculus of Variations](https://users.math.msu.edu/users/yanb/full-notes.pdf#page=82)，§5.5，Theorem 5.16，p. 78。这里使用的是 Giaquinta–Modica 的放大球版本。
4. A. Doležalová, I. Kangasniemi, J. Onninen，[Mappings of generalized finite distortion and continuity](https://arxiv.org/pdf/2210.14141#page=4)，arXiv:2210.14141，式 (1.6)。
5. K. Astala，[Area distortion of quasiconformal mappings](https://doi.org/10.1007/BF02392568)，Acta Math. 173 (1994)，37–60。
6. F. W. Gehring，[The $L^p$-integrability of the partial derivatives of a quasiconformal mapping](https://doi.org/10.1007/BF02392268)，Acta Math. 130 (1973)，265–277。
