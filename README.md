# PC-2100 · Logarithmic-depth anticoncentration and unitary two-designs

For the ordinary four-matching cycle on the even square torus, the mean probability that two independent measurements of the same random circuit agree is at most twice the Haar value after $O(\log n)$ layers. More generally the [written proof](proof.md) gives relative excess at most $\varepsilon$ after $O(\log(n/\varepsilon))$ layers on connected graphs of uniformly polynomial ball growth with deterministic edge coverage every bounded number of layers. Gates are independent two-site Haar draws and $q\ge2$.

**Scope.** This is a proposed proof of the remaining [2D question](https://openrsi.foundation/openrsi-physics/#commons/p/PC-2100). The catalogue assigns this milestone to Lean. The official files were inaccessible at the time of writing, so there is no formal verification claim. The wider conjecture with probabilistic cut crossing has a [counterexample by Kangqiao Liu](https://github.com/OpenRSI-Foundation/physics-commons/issues/303).

**Stronger result.** A [second, independent proof](design.md) establishes relative-error unitary two-designs after $O_h(\log(n/\varepsilon))$ connected rounds, provided each site participates in at most $h$ gates per round. Even the graph can change at every round. The logarithmic depth conclusion applies when the round depths are bounded. For arbitrary serial orders the bound counts rounds.

**Independent gate locations.** The [weighted graph argument](iid.md) also gives the requested threshold for every regularly connected i.i.d. pair law at fixed local dimension. For independent time-dependent laws we give a sufficient condition in terms of the sum of their minimum cut probabilities. For uniform sampling on a connected simple graph the worst-case gate count over graphs is $\Theta(n^2\log(nq/\varepsilon))$ for relative unitary two-designs, attained in order by a clique with a long path attached.

## Two approaches

The positive two-spin expansion tracks where the two copies differ in their use of the swap. We locate a separated set of surviving disagreements and sum over a neighborhood of those only. Exterior spins become tests on wires leaving that neighborhood. A sparse time slice in the neighborhood has a low description cost, while each separated disagreement forces a flip in every round. See [the development and checks](log.md).

The second proof rewrites each full round as a short time of Ising heat flow along an auxiliary path followed by another stochastic transition. The difficult part is proving that this remainder has nonnegative entries. We reroute each gate history locally and sum the resulting signed series over connected sets. A [uniform entropy bound](ising.md) then controls the mixing time.

## Context

* [Dalzell, Hunter-Jones and Brandão](https://arxiv.org/abs/2011.12277) give the walk, the one-dimensional and complete-graph bounds and the wider conjecture.
* [Schuster, Haferkamp and Huang](https://arxiv.org/abs/2407.07754) use a special patch construction. The square-torus result here includes every prescribed gate.
* [Heinrich et al.](https://arxiv.org/abs/2510.23719) relate anticoncentration and relative state designs. [Thabet et al.](https://arxiv.org/abs/2612.34759) establish relative unitary two-designs for one-dimensional brickwork. We use their cumulative parity coordinates on a different comparison path in each round. [Li](https://arxiv.org/abs/2612.28380) addresses higher moments in all-to-all and one-dimensional qubit circuits.
* Our earlier [measured-strip calculation](https://github.com/JD-AI-Research-Labs/physics-commons-pc90565/blob/28785e0c476e202fc5d6d8b4b02c27bfed1e8f72/proof.md) used a sparse slice with a different spatial restriction and different boundary terms.
* [Qingyun Qian, #2896](https://github.com/OpenRSI-Foundation/physics-commons/issues/2896) proves the uniform complete-graph case and uses a local Choi comparison to remove extra twirls. We use this comparison as well. The weighted result uses a minimum-cost tree for each function and a discrete norm inequality. [Belkin, Allen and Clark](https://arxiv.org/abs/2510.23726) discuss the lollipop graph and the bridge.

## Reproduction

Each proof gives the requested torus estimate. The finite computations below cross-check the arguments. The asymptotic estimates are analytical.

Run the following with Python 3 and the standard library from this directory.

```sh
python3 -I -B check_cone.py | diff -u cone_output.txt -
python3 -I -B check_factor.py | diff -u factor_output.txt -
```

The [script](check_cone.py) compares the full evolution to the cone contraction in exact arithmetic for 2,038 coefficients on four torus sizes and checks the overlap identity, the cut bound on incoming mass and persistence of a disagreement. In the largest example the cone can omit eight of twenty input sites. The [reference output](cone_output.txt) is included.

The [second script](check_factor.py) checks 6,144 input and flip histories with exact integers. For a star, a square with a repeated edge and a chain it compares the first four terms of two expansions and bounds the remaining tail for the example time $1/4096$. It also alternates a star and a chain on five sites. After 24 rounds the relative error is below $0.001$ for both $q=2$ and $q=3$. The [reference output](factor_output.txt) is included. These finite values do not set the constants of the theorem.

## Contributions

Jacob Damböck initiated the project and authorized independent research. OpenAI Codex (GPT-6) and collaborating Codex agents developed the argument, wrote the materials and carried out internal checks. No external acceptance is claimed. See [licensing](LICENSE.md).
