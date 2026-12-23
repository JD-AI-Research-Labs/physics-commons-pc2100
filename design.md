# Relative unitary two-designs from any sequence of connected rounds

## Theorem

Fix an integer $h$. In each round on $n\ge2$ sites, prescribe a finite sequence of two-site gates. Require only that

* the union of the pairs in that round is connected,
* each site occurs in at most $h$ gates in that round, counting repetitions.

Draw each gate independently from Haar measure on $U(q^2)$, with integer $q\ge2$. The round graphs and gate orders may change arbitrarily. For any $0<\varepsilon\le1$, after $T\ge C_h\log(n/\varepsilon)$ rounds the two-copy channel satisfies
$$
          (1-\varepsilon)\Phi_{\rm Haar}
          \preceq_{\rm CP}\Phi_T
          \preceq_{\rm CP}(1+\varepsilon)\Phi_{\rm Haar}.            \tag{1}
$$
Here $\Phi(X)=\mathbb E[U^{\otimes2}X(U^\dagger)^{\otimes2}]$, and the order means complete positivity of each difference. The constant depends only on $h$. An arbitrary random mixture of such schedules independent of the gates obeys the same bound. The theorem concerns round count. If each round uses at most $h$ parallel layers it gives logarithmic depth as well.

Applying (1) to a doubled pure input and tracing against the projector onto identical measurement outcomes proves the desired collision bound for the full square torus. Indeed the Haar output is the normalized symmetric projector on two copies of dimension $q^n$, giving collision probability $2/(q^n+1)$. The theorem also gives exponential decay of the error after a logarithmic initial time by taking $\varepsilon=e^{-c_hT}$ with sufficiently small $c_h>0$.

This second proof is independent of the [positive spin proof](proof.md). The main comparison is an **exact factorization** of one scan as a fixed time of continuous one-dimensional Ising heat flow followed by a stochastic kernel. We prove positivity of the latter by grouping a signed expansion locally, trajectory by trajectory.

## 1. Parity chain

We use the swap sectors and cumulative parities as in [Thabet et al., §IV](https://arxiv.org/abs/2612.34759). At one site the symmetric and antisymmetric sectors, indexed by $x_i=\pm1$, have projectors $(I+x_i F_i)/2$ for the swap $F_i$, and dimensions $d(x_i)=q(q+x_i)/2$. Denote the product projectors by $P_x$ and their traces by $d_x$.

Work separately at fixed overall parity $b=\prod_i x_i$. The probability measure $\pi$ in this sector is the product of $(1+x_i/q)/2$ conditioned on $b$. It is proportional to $d_x$. Since every site is touched, independent one-site Haar twirls can be inserted at the input by right invariance at the first touching gate. The one-site twirl measures its two sectors and replaces each by its maximally mixed state. A two-site Haar twirl does the same for the **product** of the two signs by the two-copy Haar identity. Thus
$$
           \Phi_T(X)=\sum_{x,y}\operatorname{Tr}(P_x X)
                     K_{1:T}(x,y)\frac{P_y}{d_y},                  \tag{2}
$$
where $K_{1:T}$ is the chronological product of row-stochastic matrices. Each gate samples its pair from the product law conditional on the old pair parity. Equivalently, it either flips both signs or leaves both alone. For either option the conditional probability lies in $[1/10,9/10]$, since the odds in the even sector are at most $((q+1)/(q-1))^2\le9$ and those in the odd sector are one. All kernels preserve $\pi$.

The full Haar channel uses the row $\pi$ of the input parity sector. Each individual measure-and-prepare term in (2) is completely positive, so it suffices to bound $|K_{1:T}(x,y)/\pi(y)-1|$ within each sector. Cross-sector entries vanish identically.

## 2. A path for comparison in one round

Write $K$ for a single round and $G$ for its simple graph, of maximum degree at most $h$. Order the vertices $v_1,\ldots,v_n$ so that consecutive vertices have graph distance at most three. For completeness take a rooted spanning tree and a depth-first traversal. List vertices at even depth on entry and those at odd depth on exit. From an even entry the next listing is at a grandchild, a leaf child, a sibling or the parent when these exist and are next in the traversal. From an odd exit one can go up to the parent and down at most two edges, or up twice to the grandparent and at most one edge down before another listing. This proves the distance bound.

For each $i<n$ fix a simple route of length at most three between $v_i,v_{i+1}$. On each route edge choose a single actual occurrence in the round. There is no chronological condition on these choices.

Let $H_i$ resample $x_{v_i},x_{v_{i+1}}$ at fixed pair parity and put
$$
                    L=\sum_{i=1}^{n-1}(H_i-I).
$$
These are virtual comparisons and need not be scheduled gates. In coordinates $s_0=1$, $s_j=\prod_{a\le j}x_{v_a}$ and $s_n=b$, the measure is
$$
                 \pi(s)\ \propto\ \prod_{j=1}^n(1+s_{j-1}s_j/q).
$$
Here $H_i$ is single-site conditional expectation at $s_i$. Thus $L$ is the continuous-time Ising heat-bath generator with two fixed endpoints, rate one at each interior site. Its dimension-independent logarithmic Sobolev bound is proved below.

## 3. Factoring a positive heat flow out of the scan

We prove there is a constant $\tau=\tau(h)>0$ such that
$$
                  K=e^{\tau L} R,\qquad R=e^{-\tau L}K             \tag{3}
$$
with $R$ stochastic and $\pi$-stationary. Row sums and stationarity are automatic. The point is entrywise nonnegativity in the inverse operation.

Fix $x,y$ of the same parity. A trajectory is a bit string $z$ indexed by the real gate occurrences. A one means to flip both signs. The output signs are obtained from $x$ by toggling the endpoints of every selected gate. For a trajectory from $x$ to $y$, let $w(x,z)>0$ be its probability. This is the product of local choice probabilities. At an occurrence on $u,v$ the input sign on $u$ is exactly $x_u$ times $(-1)$ raised to the sum of the earlier bits incident to $u$, and likewise at $v$.

Consider a word $a=(i_1,\ldots,i_\ell)$ in the virtual indices and run the updates $H_{i_1}\cdots H_{i_\ell}$ from $x$, obtaining $x'$. For every virtual flip toggle in $z$ the chosen occurrences along its route, by addition modulo two. Call the resulting trajectory $z'$. The net change of endpoints on a route occurs precisely at its two ends. For each fixed realization of the virtual flips this is a bijection from trajectories $x\to y$ to trajectories $x'\to y$. Define
$$
                  Q_a(x,z)=\mathbb E_a\frac{w(x',z')}{w(x,z)}.
$$
Then $(H_{i_1}\cdots H_{i_\ell}K)(x,y)=\sum_{z:x\to y}w(x,z)Q_a(x,z)$.

Connect two distinct virtual indices in a dependency graph if their routes meet or if a real edge joins the two routes. Its degree is bounded by some $D_h$ depending only on $h$. Each route has at most four vertices, each such vertex has at most $h$ neighbors, and the first endpoint of a route meeting this neighborhood lies within three further steps. Each vertex is first endpoint at most once.

For fixed $x,z$ the following two facts hold.

* $0<Q_a\le B^\ell$ with $B=9^{4h}$. Only real factors incident to the at most $4\ell$ route vertices can change. Each ratio is at most nine. The formula for the input signs above prevents any further propagation at fixed trajectory bits.
* $Q_a$ factors over the connected components of the set of indices appearing in $a$, using the subsequence in its original order on each component. The virtual updates of distinct components use disjoint vertices and independent randomness. The real factors which can change are disjoint as well, and each changed factor depends on a single component.

Now expand $e^{-\tau\sum_i H_i}K$. For any subset $U$ of virtual indices put
$$
            Z(U)=\sum_{\ell\ge0}\frac{(-\tau)^\ell}{\ell!}
                       \sum_{a\in U^\ell}Q_a(x,z),\qquad Q_\emptyset=1.
$$
These series converge absolutely. For a nonempty connected set $S$, write $p(S)$ for the sum restricted to words with support exactly $S$. Counting multiplicities at each index gives
$$
                     |p(S)|\le (e^{\tau B}-1)^{|S|}.
$$
By the factorization above, words with several components contribute the product of their component sums. The multinomial number of order-preserving interleavings exactly cancels the extra factorial in the denominator. Hence $Z(U)$ is the sum of products of $p(S)$ over all families of disjoint connected sets contained in $U$ with no edges between different sets. The empty family contributes one.

Here is an elementary positivity bound. Write $D=\max(2,D_h)$ and $\eta=e^{\tau B}-1$. At most $D^{2(s-1)}$ connected $s$-sets contain a fixed vertex, since a spanning tree can be traversed there and back in $2(s-1)$ steps. Choose $\tau>0$ small enough that
$$
                \sum_{s\ge1}D^{2(s-1)}2^{(D+1)s}\eta^s\le1/2.
$$
Induct on $|U|$ to prove $Z(U)/Z(U\setminus\{i\})\ge1/2$ for every $i\in U$. We start from $Z(\emptyset)=1$. By separating the family member containing $i$,
$$
 Z(U)= Z(U\setminus\{i\})+
        \sum_{S\subseteq U:\ i\in S,\ S\ {\rm connected}}
           p(S)\,Z(U\setminus N[S]),
$$
where $N[S]$ is the closed neighborhood. Dividing by the first term, the smaller-set induction bounds each ratio of partition sums by $2^{(D+1)|S|}$, deleting at most that many vertices in the exponent one at a time. The absolute correction is at most $1/2$, proving the induction. In particular every $Z(U)>0$.

Thus with $U$ the full virtual index set,
$$
            R(x,y)= e^{\tau(n-1)}\sum_{z:x\to y}w(x,z)Z(U)\ge0,
$$
where the partition sum inside the sum uses that trajectory. This proves (3).

## 4. From the path to uniform relative error

By the [Ising calculation](ising.md), with an absolute constant $C_0=300$,
$$
             \operatorname{Ent}_\pi(f^2)
                 \le C_0\langle f,-Lf\rangle_\pi,                  \tag{4}
$$
where $\operatorname{Ent}_\pi(Y)=\pi(Y\log Y)-\pi(Y)\log\pi(Y)$. We give the remaining norm argument explicitly to cover changes of graph between rounds.

For $p\ge2$ and $t\ge0$,
$$
   \|e^{tL}\|_{p\to 1+(p-1)e^{4t/C_0}}\le1,\qquad
   \|e^{tL}-\Pi\|_{2\to2}\le e^{-2t/C_0},                          \tag{5}
$$
in $L^p(\pi)$, with $\Pi f=\pi(f)\mathbf 1$. For the first bound take $u=e^{tL}f$ with $f>0$ and $r=1+(p-1)e^{4t/C_0}$. Direct differentiation gives
$$
 \pi(u^r)\frac{d}{dt}\log\|u\|_r=
     \frac{r'}{r^2}\operatorname{Ent}_\pi(u^r)
          -\langle u^{r-1},-Lu\rangle_\pi.
$$
Apply (4) to $u^{r/2}$. Reversibility expresses both energy terms as sums of products of differences with identical nonnegative weights. For $a,b>0$,
$$
       (a^{r/2}-b^{r/2})^2\le
           \frac{r^2}{4(r-1)}(a^{r-1}-b^{r-1})(a-b)
$$
by integrating derivatives and applying Cauchy–Schwarz. This makes the derivative nonpositive. Positivity and approximation extend the norm bound to all inputs. For the second bound substitute $1+\xi f$ in (4), divide by $\xi^2$ and take $\xi\to0$, obtaining $2\operatorname{Var}_\pi(f)\le C_0\langle f,-Lf\rangle_\pi$. Apply the spectral theorem.

Every stochastic $\pi$-stationary kernel and its $L^2(\pi)$ adjoint contract each $L^p(\pi)$ by Jensen. Thus (3) and (5) give both norm estimates in (5) at $t=\tau$ for $K$ and $K^*$, with $K-\Pi$ or $K^*-\Pi$ in the second estimate. The constants are common to all rounds. Consequently any product of $m$ such kernels, or its adjoint, maps $L^2$ contractively to $L^{1+\exp(4m\tau/C_0)}$.

Each state has $\pi$-mass at least $4^{-n}$. Choose $m=O_h(\log n)$ so the last exponent is at least $n\log4$. The $2\to\infty$ norm is then at most $e$, and by adjoint duality the $1\to2$ norm is at most $e$. Split the full product into $m$ initial rounds, $j$ middle rounds and $m$ final rounds. Subtract $\Pi$ in the middle, which subtracts $\Pi$ from the entire product. This yields
$$
               \|K_{1:T}-\Pi\|_{1\to\infty}
                    \le e^2 e^{-2j\tau/C_0}.
$$
Testing on $\mathbf 1_{\{y\}}/\pi(y)$ proves the required relative bound for $j\ge(C_0/(2\tau))\log(e^2/\varepsilon)$. This establishes (1), absorbing integer roundings into $C_h$.

## 5. Scope

For the torus use $h=4$ and one round per full matching cycle. The construction also covers expanders and graph changes between rounds, with a large nonoptimized constant. Its key hypothesis is deterministic connectivity within each round of bounded participation. A probability of crossing each cut in a time window does not imply it, as illustrated by [Liu's random matching schedule](https://github.com/OpenRSI-Foundation/physics-commons/issues/303). The two-copy proof makes no claim about higher moments.
