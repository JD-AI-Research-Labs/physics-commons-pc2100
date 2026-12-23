# PC-2100 · Logarithmic-depth anticoncentration in two dimensions

For the ordinary four-matching cycle on the even square torus, the mean probability that two independent measurements of the same random circuit agree is at most twice the Haar value after $O(\log n)$ layers. More generally the [written proof](proof.md) gives relative excess at most $\varepsilon$ after $O(\log(n/\varepsilon))$ layers on connected graphs of uniformly polynomial ball growth with deterministic edge coverage every bounded number of layers. Gates are independent two-site Haar draws and $q\ge2$.

**Scope.** This is a proposed proof of the remaining [2D question](https://openrsi.foundation/openrsi-physics/#commons/p/PC-2100). The catalogue assigns this milestone to Lean. The official files were inaccessible at the time of writing, so there is no formal verification claim. The wider conjecture with probabilistic cut crossing has a [counterexample by Kangqiao Liu](https://github.com/OpenRSI-Foundation/physics-commons/issues/303).

## Method

The positive two-spin expansion tracks where the two copies differ in their use of the swap. We locate a separated set of surviving disagreements and sum over a neighborhood of those only. Exterior spins become tests on wires leaving that neighborhood. A sparse time slice in the neighborhood has a low description cost, while each separated disagreement forces a flip in every round. See [the development and checks](log.md).

## Context

* [Dalzell, Hunter-Jones and Brandão](https://arxiv.org/abs/2011.12277) give the walk, the one-dimensional and complete-graph bounds and the wider conjecture.
* [Schuster, Haferkamp and Huang](https://arxiv.org/abs/2407.07754) use a special patch construction. Here every specified edge is present in every round.
* [Heinrich et al.](https://arxiv.org/abs/2510.23719) relate anticoncentration and relative state designs. [Thabet et al.](https://arxiv.org/abs/2612.34759) establish relative unitary designs for one-dimensional brickwork. Our claim concerns the collision probability.
* Our earlier [measured-strip calculation](https://github.com/JD-AI-Research-Labs/physics-commons-pc90565/blob/28785e0c476e202fc5d6d8b4b02c27bfed1e8f72/proof.md) used a sparse slice with a different spatial restriction and different boundary terms.

## Reproduction

Read the seven sections of the proof in order. The finite computations described below are cross-checks of the argument. They do not prove the asymptotic estimate.

Run the following with Python 3 and the standard library from this directory.

```sh
python3 -I -B check_cone.py | diff -u cone_output.txt -
```

The [script](check_cone.py) compares the full evolution to the cone contraction in exact arithmetic for 2,038 coefficients on four torus sizes and checks the overlap identity, the cut bound on incoming mass and persistence of a disagreement. In the largest example the cone can omit eight of twenty input sites. The [reference output](cone_output.txt) is included.

## Contributions

Jacob Damböck initiated the project and authorized independent research. OpenAI Codex (GPT-6) and collaborating Codex agents developed the argument, wrote the materials and carried out internal checks. No external acceptance is claimed. See [licensing](LICENSE.md).
