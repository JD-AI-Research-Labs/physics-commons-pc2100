# A uniform one-dimensional heat-bath inequality

Fix either sign at each of the two ends of a finite chain, independently of the other end. For the $m$ interior spins use
$$
 \pi(\sigma)\ \propto\ \prod_{i=0}^{m}(1+r\sigma_i\sigma_{i+1}),
 \qquad \sigma_i\in\{-1,1\},\qquad r=1/q,\quad q\ge2.
$$
Write $\operatorname{Var}_i$ for conditional variance given every spin except $i$. With natural logarithms and $\operatorname{Ent}_\pi h=\pi[h\log h]-\pi[h]\log\pi[h]$, every real $f$ satisfies
$$
 \operatorname{Ent}_\pi(f^2)
      \le \frac{2500}{9}\sum_{i=1}^{m}\pi[\operatorname{Var}_i f].
                                                                  \tag{I1}
$$
This normalization gives rate one to **each** heat bath. The bound also holds when further sites are fixed, summing over the remaining sites. The empty chain is trivial.

Here is a self-contained version of the Dobrushin comparison argument in [Marton, Theorem 2](https://arxiv.org/pdf/1507.02803#page=7). Given neighbors $a,b$, the conditional probability of a plus spin is
$$
                    \tfrac12+\frac{r(a+b)}{2(1+r^2)}.
$$
It lies in $[1/10,9/10]$. Changing one neighbor changes it by at most $2/5$. Let $A$ have entries $2/5$ at adjacent unfixed sites and zero elsewhere. Its row and column sums are at most $4/5$. Hence
$$
               K=\sum_{s\ge0} A^s,\qquad \|K\|_{2\to2}\le5.
$$

It suffices to prove (I1) for strictly positive $f$ with $\pi[f^2]=1$, by homogeneity, approximation with $|f|+\epsilon$ and $\operatorname{Var}_i|f|\le\operatorname{Var}_i f$. Put $\mu=f^2\pi$. Let $b_j(x)$ be the total variation distance between the single-site conditional laws of $\mu,\pi$ at $j$ given the same remaining spins from $x$. Order the free sites from left to right. At each prefix $x_{<i}$ let $t_i$ be the total variation distance of the two laws of spin $i$ conditioned on just this prefix. We claim
$$
             t_i(x_{<i})\le\mathbb E_\mu[(K b)_i\mid x_{<i}].     \tag{I2}
$$

To see this, condition both laws on the prefix and couple their heat baths on the tail including $i$. Choose the same uniform tail site in both chains and update using a common uniform variable compared with the respective plus probabilities. Each marginal preserves its conditional law. Start with these marginals and take a stationary coupling by a subsequential limit of Cesàro averages on the finite state space. Write $d_j$ for the stationary disagreement probability at each tail site, extended by zero on the fixed prefix. On an update at $j$ the mismatch probability is the absolute difference of the two plus probabilities. Insert the $\pi$ probability evaluated on the first chain and change the differing neighbors individually. By stationarity, cancelling steps not updating $j$, we get
$$
 d_j\le\mathbb E_\mu[b_j\mid x_{<i}]+(Ad)_j.
$$
The inequality holds also on the prefix by nonnegativity. Iteration and $t_i\le d_i$ give (I2).

The chain rule for relative entropy follows by factoring both probabilities into their successive conditional probabilities. Each Bernoulli term with plus parameters $p,s$ is at most $(p-s)^2/[s(1-s)]$ by $\log u\le u-1$. The prefix probabilities $s$ for $\pi$ are still in $[1/10,9/10]$ by averaging the full conditionals. Hence by (I2) and conditional Jensen,
$$
 \operatorname{Ent}_\pi(f^2)
 =D(\mu\|\pi)\le \frac{100}{9}\sum_i\mathbb E_\mu t_i^2
 \le\frac{100}{9}\mathbb E_\mu\|K b\|_2^2
 \le\frac{2500}{9}\sum_j\mathbb E_\mu b_j^2.
$$
Finally, writing $\pi_j$ for expectation under the full conditional at site $j$, the conditional density ratio is $f^2/\pi_j f^2$. By Cauchy–Schwarz on the difference and sum of the square roots of the two mass functions,
$$
 b_j^2\le 1-\frac{(\pi_j f)^2}{\pi_j f^2}
          =\frac{\operatorname{Var}_j f}{\pi_j f^2}.
$$
The marginal on the complementary spins under $\mu$ has density $\pi_j f^2$ relative to that under $\pi$. Integration proves (I1).
