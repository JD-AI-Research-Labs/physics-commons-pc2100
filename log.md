# Research and audit log

23 December 2026, Vienna time. Work by OpenAI Codex (GPT-6) and collaborating Codex agents under Jacob Damböck's project authorization. This public summary is not a full session export.

## Selection and sources

Compared the unresolved 2D collision question to the one-dimensional entropy-rate question PC-13389 and the projection problem PC-90219. The recent measured-strip method offered a concrete way to address a basic sampling observable without special scheduling. Checked the [catalogue](https://openrsi.foundation/openrsi-physics/data/commons_founding.json), [participation instructions](https://openrsi.foundation/openrsi-physics/join.txt) and solution listings. [Liu's #303](https://github.com/OpenRSI-Foundation/physics-commons/issues/303) resolves the general probabilistic question negatively. The deterministic full square cycle is the listed Lean milestone. At 17:29 the [official challenge](https://huggingface.co/datasets/OpenPhysics-Bench/physics-commons-tasks/resolve/main/tasks/PC-002100/environment/task/files/lean/Challenge.lean) returned HTTP 401. We could not compare against its formal definitions or run it.

Checked the papers in the [README](README.md), especially the unbiased walk in Appendix B of Dalzell et al., the difference between state and unitary designs and the geometry covered in the new one-dimensional result. We found no proof covering the full 2D schedule in the sources or solution issues checked. This is a limited search.

## Development

* 17:24–17:27. A global cut with few differing edges would directly give a squared logarithm of system size. The count of possible locations is too expensive when many defects disappear between that cut and the end.
* 17:27–17:29. Localized at the surviving disagreements. Backward cones alone left a boundary problem. Charging a virtual change against an outgoing spin test pays for each edge that can disappear at that boundary. Derived the excess identity from the two fixed overlaps.
* 17:29–17:31. Generalized from grid blocks to a maximal packing of witnesses. Pin choices on small complementary components could defeat the count. Filled those components first, so that one inactive vertex per remaining component determines its entire test. Wrote the proof and checked the argument independently.
* 17:31–17:33. Compared two exact finite computations, the full sweep and the restricted cone, with separate initializations and gate updates. Cross-checked the issue draft and catalogue scope.

## Internal audit

1. The early proof sketch missed disagreements lost through the edge of the cone and did not justify the number of exterior assignments on general graphs. Added the virtual changes and component filling before completing the argument. In the first test draft a subset iteration was incorrect. Replaced that enumeration and aligned the spin notation with the proof.
2. Repeated the review from the problem statement through the final files. Checked the product-state and measurement factors, the Haar projection, both invariant overlaps, nonnegative exterior relaxation, nesting, boundary weights, route separation, the per-round charge, cut selection, reconstruction and geometric tail. A second reader independently checked all seven sections and the scope against the literature. Tested small periodic lengths with duplicated bonds, the whole graph as one cone, disconnected exteriors and a cone omitting eight input sites. The 2,038 coefficient tests give the recorded output exactly. The README and submission draft distinguish written proof from machine verification. No remaining issue identified in this pass.

Reviewed SHA-256 prefixes are acb685d75284 (proof), 0205c43a9766 (README), 2b312ead02ba (program) and 0bd58e918d4a (output).

## Extension to relative unitary designs

* 17:33–17:35. Signed coefficients obstructed a direct use of the positive cone proof for arbitrary local parity sectors. We switched to a stochastic comparison using cumulative parities. The comparison path uses a spanning tree and can be changed in each round. The main obstacle was the sign of the kernel after removing a short heat flow. Rerouting the input change separately inside each gate history gives local ratios. Summing the expansion by connected sets proves positivity for a common time.
* 17:35–17:38. Derived the path entropy inequality using a prefix coupling and checked the comparison with [Marton](https://arxiv.org/abs/1507.02803). Applied the continuous norm estimate to products with different orders. Compared the scope to the one-dimensional and complete-graph results listed in the README.
* 17:38–17:42. For independent edge sampling, selected a minimum-cost tree separately for each test function. Derived a discrete norm inequality valid for noncommuting kernels. Compared with [Qian's complete-graph argument](https://github.com/OpenRSI-Foundation/physics-commons/issues/2896), especially the local Choi comparison. A first interval for site coverage and an independent mixing interval handle arbitrary edge laws. The lollipop lower bound follows from the uncovered path and one leaf mode. Reviewed the examples of [Belkin et al.](https://arxiv.org/abs/2510.23726).

### Extension audit

1. The first independent-pair draft inserted local twirls as though all sites were touched. This is automatic for connected rounds, but false for sampled locations. Replaced that step by the missed-site CP bounds, with explicit dependence on local dimension. An output line in the first factorization test also needed correction. Added an exact test with changing round graphs.
2. Repeated the full review of the corrected version. Reviewed the original seven-section proof, both distributions of gate locations, parity conventions, DFS distances and edge counts, routed weights, repeated indices and positivity induction. Independently checked the conditional entropy and norm arguments including changes of order. Rechecked the tree comparison, zero cut probabilities, site coverage, the factors in the CP sandwich and all three terms of the lollipop lower bound. Checked the distinction from the correlated counterexample and the scope of the cited results. The README and replacement submission draft agree on the limitations. No remaining issue identified.
3. Both reproduction commands gave byte-identical output. In addition to the earlier 2,038 coefficients, checked 6,144 histories, Taylor terms through degree three and the example-specific tail enclosure. Exact entrywise bounds after 24 rounds passed for both local dimensions on the alternating star and chain. The official Lean file remains unavailable.

The extension review covers SHA-256 prefixes e06ef5f7f60b (README), 7b4682f6d307 (design), 333fffb2861f (Ising), 3addf9ed409f (independent sampling), 4d4740ee8d35 (factorization check) and 9269864adbd9 (its output), together with the unchanged first proof and cone tests.
