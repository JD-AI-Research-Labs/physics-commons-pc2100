# Anticoncentration by localizing surviving disagreements

## 1. Statement

Let $G=(V,E)$ be connected, $|V|=n\ge2$, and assume a uniform ball bound
$|B(v,r)|\le A(1+r)^d$ in graph distance. One round consists of at most $h$ matchings of edges of $G$, together covering every edge at least once. Allow different deterministic rounds. Every scheduled gate is an independent Haar unitary on the two sites of local dimension $q\ge2$. Use a pure product input and a product measurement in orthonormal bases. For $T$ complete rounds let $Z$ be the expected collision probability and $Z_H=2/(q^n+1)$.

There are constants $C,c>0$ depending only on $A,d,h$ such that

$$
             0\le Z/Z_H-1\le e^{-cT}
             \qquad(T\ge C\log(2n)).                              \tag{1}
$$

In particular this includes the even square torus in PC-2100, with the two horizontal matchings followed by the two vertical matchings, every gate present. The depth for relative excess at most $\varepsilon\in(0,1]$ is $O(\log(n/\varepsilon))$. All logarithms are natural. Constants need not be sharp.

The main step is to charge only for the locations of a separated set of *surviving* disagreements. Their backward cones have volume polynomial in time per location. A cut through these cones can then be specified far more cheaply than an arbitrary configuration on the original graph.

## 2. Positive spin expansion

Use the normalized Hilbert–Schmidt product $q^{-2}\operatorname{Tr}(X^\dagger Y)$ on the two copies of one site, tensorized across sites. The spin vectors are identity $I$ and copy swap $F$, of norm one with overlap $1/q$. Call them 0 and 1. For a one-site pure input $\rho$ and a measurement basis $(b_j)$ take
$X=q^2\rho^{\otimes2}$ and $Y=q\sum_j(|b_j\rangle\langle b_j|)^{\otimes2}$.
The product input evolved by the averaged two-copy gates and paired with the product output gives $q^n Z$. Both local vectors have overlap one with each spin. They may both be replaced by
$$
                 W=\frac{q}{q+1}(I+F).
$$
Indeed, a one-site Haar twirl is the orthogonal projection onto their spin span, and on each site it can be absorbed at the first or last incident Haar gate by invariance. Every site is touched.

The two-site twirl is the orthogonal projection onto the span of $II,FF$ by the two-copy Haar identity. It leaves equal spins unchanged and sends either unequal pair to $q(II+FF)/(q^2+1)$ by solving the two overlap equations. Equivalently, on disagreement choose either common spin fairly, flip exactly one site and pay the factor
$\alpha=2q/(q^2+1)\le4/5$. This is the walk of [Dalzell, Hunter-Jones and Brandão, Appendix B](https://arxiv.org/abs/2011.12277).

Write $a_\sigma$ for the final nonnegative coefficients obtained from $W^{\otimes n}$. Their sum is $q^n Z$. Pairing with either constant spin word always gives one by self-adjointness. Thus, with $|\sigma|$ the number of ones,

$$
 Z/Z_H-1=\frac12\sum_\sigma a_\sigma
         (1-q^{-|\sigma|})(1-q^{-(n-|\sigma|)}).                  \tag{2}
$$

It suffices to bound the total coefficient of nonconstant words. Further independent two-site Haar gates can only decrease the sum of coefficients.

## 3. Witnesses and exterior components

Give each edge a fixed representative endpoint. For a nonconstant final word, consider the edges with different endpoint spins. Greedily choose a maximal set of these edges whose representatives have pairwise distances greater than $2hT+4$. Denote the number chosen by $k\ge1$. There are at most $|E|^k$ choices.

Fix a choice. Let $S_0$ be the union of balls of radius $2hT+5$ around the representatives. By maximality every differing edge has both endpoints in $S_0$. Enlarge $S_0$ to $S$ by adjoining those whole components of $G[V\setminus S_0]$ in which all vertices have distance at most $hT$ from $S_0$. Any component left outside $S$ has a vertex at distance greater than $hT$ from $S$. Indeed paths to an added component must first meet $S_0$. We have
$$
          |B(S,hT)|\le k A(4hT+6)^d .                              \tag{3}
$$
This filling step is useful when the graph has many small branches.

Outside $S$ the word is constant on each remaining component. Denote such an assignment by $\beta$. For each $\beta$ we upper bound the sum of coefficients by requiring only the $k$ witness disagreements inside $S$ and replacing the exterior equality indicator by the product of overlaps with the prescribed spins $\beta$. This replacement costs one on a match and $1/q$ on a mismatch. All terms are nonnegative. Inside $S$ the test is still on the actual **coefficients** in the spin basis. It is the linear functional that takes value one on words realizing every witness and zero on the others. No additional sum over individual final words will be needed.

## 4. Reduction to the cone

Trace active wires backwards starting from $S$. At any gate with at least one active output, keep both inputs active. At a gate with neither output active, omit the gate and keep neither input. Idle wires retain their status. The active sets contain $S$, are nested and lie in $B(S,hT)$. Two inactive outputs at a gate have the same prescribed spin, since the sites are adjacent outside $S$. Their tensor test passes backwards unchanged through the gate. This applies independently of the functional on the active sites.

Consequently the relaxed sum can be computed exactly by the following forward contraction.

1. Initialize each active input with $W$. Every inactive input already pairs to one with its prescribed test.
2. Apply the ordinary positive spin rule at each kept gate. If one output leaves the cone, contract it with its prescribed spin, paying $1/q$ for a mismatch.
3. At the end keep only paths with all chosen witness edges unequal.

For accounting, extend every slice to all vertices by putting $\beta$ on the inactive sites. Charge one change for each real flip at a gate and one **additional** change if a leaving site must be changed to its prescribed spin. Each charge costs at most $e^{-\gamma}$, where $\gamma=\log(5/4)$, apart from the probabilities of the fair choices. An omitted gate sees two equal virtual spins throughout.

At any fixed cut the sum of weights reaching one specified active word is at most one. Pair that cut with the same product of spin vectors. Its own overlap is one and all other overlaps are nonnegative. Move the test back to the inputs. Restore each removed test spin at its wire, use the self-adjoint gate rule and finally pair with the input $W$ at each site. Restoration preserves the sum of coefficients, the gate rule does not increase it, and the final overlaps are one. This proves the prefix bound, including for a cut at time zero.

## 5. Two deterministic bounds on paths

For a successful cone path let $M_s$ be the number of charges still to come after $s$ rounds, and $m_s$ the number of differing edges of the extended word at that time. With $\Delta$ the maximum degree,

$$
        M_s\ge k(T-s),\qquad m_s\le\Delta(M_s-M_{s+1})
                 \quad(0\le s<T).                                \tag{4}
$$

For the first bound, follow a witness backwards, maintaining a pair of adjacent, active, differently colored sites. At an earlier layer, if the two sites have the same colors on their inputs as on their outputs, retain the edge. Otherwise a site changed at a kept gate with unequal inputs. Use that gate's input edge as the new witness, with both inputs active. This procedure never encounters a virtual change on the two outputs being followed. A layer matching permits this update even if both endpoints change. If no update occurred during a whole round, the same edge would have remained unequal across the gate which covers it, impossible since the two outputs there would be equal. Thus each round contains a real flip for that route. Each step stays within one further edge of the previous pair, so distinct routes stay in disjoint balls of radius $hT+1$ about their representatives. This proves the first inequality.

For the second bound, each differing edge at the start of the round must have at least one endpoint change in the round. Otherwise at its scheduled gate the unequal spins would have to survive unchanged. Neither the genuine gate rule nor the equal virtual inputs of an omitted gate allow this. Here one must count changes to the prescribed spin at a removal, even when the real gate did not flip that wire. Each charge covers at most $\Delta$ initial edges.

## 6. A cut with few differing edges

Put $V_T=\max_v |B(v,4hT+5)|$ and $L_T=\log(2+\Delta V_T)$. The number of active input sites is at most $kV_T$, so $M_0\le 2hTkV_T$. For any fixed $\delta>0$ and all sufficiently large $T$, each successful path has a cut $0\le s\le\lfloor T/2\rfloor$ with
$$
                         m_s L_T\le\delta M_s.                     \tag{5}
$$
Otherwise (4) gives
$M_s\ge (1+\delta/(\Delta L_T))M_{s+1}$ throughout that range. Iteration over the first $\lfloor T/2\rfloor$ steps would imply
$$
        2hTkV_T\ge M_0\ge \frac{kT}{2}
        (1+\delta/(\Delta L_T))^{\lfloor T/2\rfloor}.
$$
This fails for large $T$ since $L_T=O(\log(2+T))$ and $\Delta$ is uniformly bounded. More generally the same proof works with a uniform growth envelope having $\log V_T=o(\sqrt T)$ and uniformly bounded degree. Constants then depend on that envelope.

## 7. Summing the paths

For fixed witness set and cut $s$, there are at most
$$
                         2\binom{\Delta k V_T}{m}
$$
pairs of exterior assignment and active word with $m_s=m$. Indeed only edges meeting the cone can differ. The full extended word is determined by the list of differing edges and one reference bit, by connectivity. Each exterior component has a vertex permanently outside the cone by §3. Its bit in the full word determines the prescribed spin throughout that component. Thus the count already includes **all** exterior assignments, even if some of their sites are still active at the cut.

Choose $\delta=\gamma/4$. Overcount a successful path once for each early cut satisfying (5). For a fixed cut, assignment and active word, the prefix bound is one. Among continuations satisfying the witness condition and (5), the sum of fair-choice probabilities is at most one. Under these restrictions the remaining weight factor is bounded by
$$
     e^{-\gamma M_s}\le e^{-\gamma kT/4}\,e^{-2m_s L_T}
$$
by (4) and (5). Those restrictions depend only on the cut word, the assignment and the continuation. Summing over the words and assignments therefore costs at most
$$
 2 e^{-\gamma kT/4}(1+e^{-2L_T})^{\Delta k V_T}
 \le 2 e^{-\gamma kT/4+k}.
$$

Now (2), the cut count and the choice of witnesses imply
$$
        Z/Z_H-1\le (1+T)\sum_{k\ge1}
                     (e|E|e^{-\gamma T/4})^k.                     \tag{6}
$$
Since $|E|\le\Delta n/2$, increasing $C$ in (1) makes the base at most $e^{-\gamma T/8}$ and absorbs the remaining polynomial factor into the exponential. This proves (1).

The regular-connectivity hypothesis in the general question of PC-2100 does not give deterministic coverage in each round. The independent random choice of a whole matching in [Liu's example](https://github.com/OpenRSI-Foundation/physics-commons/issues/303) lies outside the theorem. No conditioning on a rare schedule is used here.
