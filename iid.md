# Independent edge sampling, including time-dependent distributions

Consider independent gate locations with an arbitrary prescribed law $p_{t,e}$ on unordered pairs at step $t$ and independent two-site Haar gates. Define
$$
 \kappa_t=\min_{\emptyset\ne S\subsetneq V}
                     \sum_{e:\,|e\cap S|=1}p_{t,e}.
$$
We prove that the relative unitary two-design error in complete positivity order is at most $\varepsilon\in(0,1]$ if
$$
             \sum_{t=1}^s\kappa_t\ge C\log(nq/\varepsilon)           \tag{1}
$$
for an absolute constant $C$. Here no degree, growth, or bounded participation hypothesis is needed. The bound counts individual gates. We use the [parity representation](design.md) and [one-dimensional entropy inequality](ising.md).

When the laws are identical, the regular-connectivity question of PC-2100 requires each cut to be crossed with probability at least $1/2$ in the next $\lceil rn\rceil$ gates. A union bound at the minimum cut gives $\kappa\ge1/(2\lceil rn\rceil)$. Therefore (1) gives a collision threshold $s_*=O_r(n\log(nq))$ and relative excess at most $\exp[-2a(s-s_*)/n]$ for $s\ge s_*$ with some $a>0$ depending only on $r$. Indeed take $B$ such that $B n\log(nq/\varepsilon)$ suffices, $s_*=\lceil B n\log(nq)\rceil$ and $2a=1/B$. For fixed $q$ this answers the threshold question positively in the i.i.d. case. Drawing a whole layer by one random bit, as in [#303](https://github.com/OpenRSI-Foundation/physics-commons/issues/303), does not give independent draws of individual pairs.

First insert independent local two-copy Haar twirls on every site at the circuit input. These will be removed in the final step. With these twirls the parity kernel description applies even to sites missed by the gates.

## Comparing the energies

Work in either fixed parity sector with stationary measure $\pi$. Write $H_e$ for pair heat bath and $K=\sum_e p_e H_e$ for one averaged gate, suppressing the time subscript. Independence gives the product of these kernels in chronological order. Suppose for the moment that $\kappa>0$. For any real $f$ put
$$
  a_e=\langle f,(I-H_e)f\rangle_\pi
     =\tfrac12\sum_x\pi(x)c_e(x)(f(x^e)-f(x))^2,
$$
where $x^e$ flips both endpoints and $1/10\le c_e(x)\le9/10$.

For **any** spanning tree of the support graph, follow the traversal in §2 of [the design proof](design.md). Use the unique tree paths between consecutive listed vertices. Each has length at most three. Each tree edge lies on at most two of these paths, because the paths are contained in the corresponding disjoint time segments of the depth-first walk and it traverses each edge twice.

For a virtual pair $uv$ in this order, write its double flip as successive double flips along its path. Every intermediate word differs from $x$ at most at the start and current vertex, so the change of variables to that word is a bijection and the ratio of stationary masses is at most nine. By Cauchy–Schwarz over at most three changes,
$$
   a_{uv}\le \tfrac32\cdot9
        \sum_{e\ {\rm on\ path}}\mathbb E_\pi(f(x^e)-f(x))^2
       \le270 \sum_{e\ {\rm on\ path}} a_e .
$$
Use (I1) for the path variables and the two-use bound on tree edges. This gives
$$
           \operatorname{Ent}_\pi(f^2)\le300\cdot540
                          \sum_{e\ {\rm in\ tree}} a_e .            \tag{2}
$$

For this $f$, choose a minimum-cost tree for the costs $a_e$ on the support. For each $t\ge0$ let $c_t$ count components using support edges of cost at most $t$. If $c_t>1$, summing the cut bound on those components gives
$\sum_{a_e>t}p_e\ge \kappa c_t/2$. In all cases this sum is at least $\kappa(c_t-1)/2$. The greedy tree obtained by taking edges in increasing cost order whenever they join different components has exactly $c_t-1$ edges above $t$, simultaneously for all $t$. This count is minimal for every tree as at least that many connections are needed. Integrating gives
$$
       \sum_e p_e a_e\ge\frac{\kappa}{2}
                    \int_0^\infty(c_t-1)\,dt
                  =\frac{\kappa}{2}\sum_{e\ {\rm in\ tree}} a_e .
$$
Thus the generator $K-I$ obeys the entropy inequality (4) of the design proof with $C_0=324000/\kappa$.

## Discrete norm improvement for one step

Write $A_0=324000$ and $c=1/(64A_0)$. For every $p\ge2$,
$$
       \|K\|_{p\to p(1+c\kappa)}\le1,\qquad
       \|K-\Pi\|_{2\to2}\le e^{-2\kappa/A_0}.                      \tag{3}
$$
The second claim follows from the variance inequality obtained by linearizing the entropy bound, as in §4 of the design proof. Indeed $K$ is a convex combination of orthogonal projections on $L^2(\pi)$, so its spectrum is nonnegative. Both claims are trivial when $\kappa=0$.

Assume $\kappa>0$, $f\ge0$, $\pi(f^p)=1$. Set
$u=(Kf)^p$, $v=K(f^p)$ and $d=1-\pi(u)$. We have $0\le u\le v\le4^n$ since every state has mass at least $4^{-n}$. With $g=f^{p/2}$, Jensen and $K^2\le K$ give
$$
 \pi(u)\le\|K g\|_2^2\le\langle g,K g\rangle_\pi,\qquad
 \operatorname{Ent}_\pi(f^p)\le A_0d/\kappa.
$$
Write $\phi(z)=z\log z-z+1$ with its continuous value at zero. Pointwise $\phi(u)\le4\phi(v)+2(v-u)$. For $u\ge1$ this follows by monotonicity. For $u\le1$ use $\phi(u)\le(1-u)^2$ and $1-u\le(1-v)_++\min(1,v-u)$, with $(1-v)_+^2\le2\phi(v)$. Hence by Jensen,
$$
             \pi\phi(u)\le (4A_0/\kappa+2)d .
$$
Let $\delta=c\kappa$. Since $\kappa\le2/n$ by averaging singleton cuts, $\delta\le1/(2n)$. On $[0,4^n]$ we have
$$
 z^{1+\delta}-1-(1+\delta)(z-1)\le4\delta\,\phi(z)
$$
by comparing second derivatives and matching at one, since $(1+\delta)z^\delta\le4$. It follows that
$$
       \pi(u^{1+\delta})\le1-(1+\delta)d+
                              4\delta(4A_0/\kappa+2)d\le1.
$$
This proves (3), by positivity also for arbitrary $f$.

Each kernel is self-adjoint. In any consecutive interval with sum of minimum cut probabilities $M$, products and their adjoints map $L^2$ contractively to at least $L^{2\exp(cM/2)}$ since $\log(1+c\kappa_t)\ge c\kappa_t/2$. Exactly as in §4 of the design proof, two outer intervals with sums at least $(2/c)\log(n\log4)$ suffice for $2\to\infty$ and $1\to2$ norms at most $e$. A middle interval of sum at least $(A_0/2)\log(4e^2/\varepsilon)$ gives relative entrywise error at most $\varepsilon/4$ for the product of the three intervals. Each interval can overshoot its threshold by at most one if taken minimally. This reasoning will be used on a suffix of the circuit.

## Removing the extra input twirls

For a fixed schedule $z$ let $\Phi_z$ be the true channel averaged over its Haar gates and $\widetilde\Phi_z$ the channel with extra input twirls. On every touched site that twirl is absorbed at the first touching gate. On a missed site the identity channel is bounded above in CP order by $q^4$ times its two-copy Haar twirl $\mathcal T$. To see this, the Choi matrix of $\mathcal T$ is $\sum_\pm P_\pm^{\mathsf T}\otimes P_\pm/d_\pm$ in terms of the two one-site sectors. The identity channel has Choi vector $\operatorname{vec}(I)=\sum_\pm\operatorname{vec}(P_\pm)$ giving its rank-one Choi matrix. The squared norm after applying the inverse square root on the support of the twirl Choi matrix is $\sum_\pm d_\pm^2\le q^4$. Cauchy–Schwarz gives the claimed order.

Let $U$ be the set missed in an initial interval with sum of minimum cut probabilities $M$. The set missed in the full circuit is contained in $U$. Tensoring the preceding inequalities and using positivity gives
$$
      \mathbf1_{\{U=\emptyset\}}\widetilde\Phi_z
          \preceq_{\rm CP}\Phi_z
          \preceq_{\rm CP} q^{4|U|}\widetilde\Phi_z .
$$
For any fixed subset $S$, the probability at step $t$ that at least one endpoint belongs to it is at least $|S|\kappa_t/2$ by counting incident edges. Independence yields
$$
 \Pr(S\subseteq U)\le e^{-|S|M/2},\qquad
 \mathbb E q^{4|U|}\le(1+(q^4-1)e^{-M/2})^n
$$
by expanding the product over sites. For $M\ge2\log(16nq^4/\varepsilon)$ we have $\Pr(U=\emptyset)\ge1-\varepsilon/4$ by a union bound and $\mathbb E q^{4|U|}\le e^{\varepsilon/16}\le1+\varepsilon/4$.

Condition on this initial schedule and use the independent suffix with the three intervals above. After averaging the suffix the twirled kernel has relative entrywise error at most $\varepsilon/4$, because its initial rows are arbitrary probability distributions within the corresponding sector. Equation (2) of the design proof gives the same CP error for the conditional twirled channel. Averaging the sandwich over the initial schedule gives factors between $(1-\varepsilon/4)^2$ and $(1+\varepsilon/4)^2$, as required. All four interval thresholds and the overshoots fit in (1) for an absolute $C$.

## A sharp example and a worst-case consequence

For a fixed connected simple graph with $m$ edges sampled uniformly and edge connectivity $\ell$, (1) gives $O((m/\ell)\log(nq/\varepsilon))$ gates. The worst-case order over connected graphs is
$$
                   \Theta(n^2\log(nq/\varepsilon)).
$$
The upper bound follows from $m\le n(n-1)/2$ and $\ell\ge1$. For a matching example take the lollipop of [Belkin, Allen and Clark, §3.4](https://arxiv.org/abs/2510.23726), a clique with a path attached and both portions of linear size. Here $m=\Theta(n^2)$.

With computational basis product input, if $U$ is the set of sites missed by all gates, the number of possible outcomes is at most $q^{n-|U|}$. Hence the collision bound implied by a relative design requires $\mathbb E q^{|U|}\le 2(1+\varepsilon)\le4$. Jensen gives $\mathbb E|U|\le2$, but the linearly many degree-two sites contribute $\Omega(n)(1-2/m)^s$ to that expectation. This forces $s=\Omega(m\log n)$. The leaf alone gives $q(1-1/m)^s\le4$, forcing $\Omega(m\log q)$ for $q\ge16$.

For the accuracy dependence, precompose a claimed design with the product twirl. This preserves CP inequalities and leaves the full Haar channel unchanged. Testing sector inputs and outputs in (2) of the design proof shows that the relative entrywise error of $K^s$ must be at most $\varepsilon$. Thus $\|K^s-\Pi\|_{2\to2}\le\varepsilon$ by integrating that kernel bound against absolute values of unit vectors. The centered sign of the leaf is a nonzero mean-zero function. Its Rayleigh quotient under $K$ is at least $1-1/m$, since all updates away from the leaf preserve it and the remaining projection is positive semidefinite. Therefore $(1-1/m)^s\le\varepsilon$. Combining these lower bounds proves the stated order for all sufficiently large $n$. This concerns the order of the worst case and does not identify a unique extremal graph.
