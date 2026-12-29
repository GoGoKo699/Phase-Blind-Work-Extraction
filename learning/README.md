# Learning route · How fast can a spin chain discharge without knowing its phase?

## From the source to the problem

Michael A. Nielsen and Isaac L. Chuang, [*Quantum Computation and Quantum Information*](https://assets.cambridge.org/97811070/02173/toc/9781107002173_toc.pdf), 10th anniversary edition.

Use §§2.4.1 and 2.4.3 to replace the random preparation by an ensemble density operator and take its block reduction. The reduced state is ρ_b because conditioning precedes the partial trace. In §4.3 a controlled bit flip supplies the local difference gate. The missing work is to count its light cone and to identify which spectral label deserves the vacuum. Try b=2 first. The raw difference code keeps weight zero at vacuum and costs 3/4. Trading it with the weight-one label recovers the missing 1/4.

## Thirty milestones

The preparation and passive limit must be clear before a locality bound has meaning. The first 11 build the background. The remaining 19 develop the argument. Read each step after the one above it. The links give the derivations and any additional dependencies.

### Background and preliminaries

**M01 · What is a unit of energy?** Count a single occupied spin with a unit gap. [The common phase and the global benchmark](../science/phase.md)

**M02 · What does the phase encode?** Identify the relative phase of a pure equatorial spin. [The common phase and the global benchmark](../science/phase.md)

**M03 · Why does a single spin look thermal?** Average its off-diagonal entry over the circle. [The common phase and the global benchmark](../science/phase.md)

**M04 · What survives on two sites?** Trace the equal-weight coherences through the same average. [The common phase and the global benchmark](../science/phase.md)

**M05 · Why are independent phases different?** Relate their full twirl to invariance under every unitary. [The common phase and the global benchmark](../science/phase.md)

**M06 · How does a weight enter?** Collect basis words with the same accumulated phase. [The common phase and the global benchmark](../science/phase.md)

**M07 · Which states span the mixture?** Normalize each Dicke component and count its degeneracy. [The common phase and the global benchmark](../science/phase.md)

**M08 · How does one evaluate work?** Convert the mean energy drop into a residual-energy minimum. [The common phase and the global benchmark](../science/phase.md)

**M09 · Why does vacuum matter?** Use its rank to limit its attainable probability. [The common phase and the global benchmark](../science/phase.md)

**M10 · When is this bound attained?** Fit every other occupied vector into the first excited space. [The common phase and the global benchmark](../science/phase.md)

**M11 · Which resource remains to be counted?** Reconcile the global passive energy with the locally mixed inputs. [The common phase and the global benchmark](../science/phase.md)

### Narrative and innovation

**M12 · Why choose opposite angles?** Pair orthogonal one-spin eigenvectors at equal probability. [A local record of an unknown phase](../science/proof.md)

**M13 · What survives a unitary?** Transport the eigenvalue label through the full circuit. [A local record of an unknown phase](../science/proof.md)

**M14 · How far can a label propagate?** Track the support of a conjugated local operator. [A local record of an unknown phase](../science/proof.md)

**M15 · Can an entangled output hide the label?** Use the vanishing wrong-projector probability on an interval. [A local record of an unknown phase](../science/proof.md)

**M16 · Which mixture has norm at most half?** Combine orthogonal reduced supports before averaging angles. [A local record of an unknown phase](../science/proof.md)

**M17 · What does a label cost?** Bound the expected occupation from the nonvacuum probability. [A local record of an unknown phase](../science/proof.md)

**M18 · Why can local costs add?** Pack disjoint cones without assuming independent states. [A local record of an unknown phase](../science/proof.md)

**M19 · What happens near system size?** Replace an empty packing by one full-chain test. [A local record of an unknown phase](../science/proof.md)

**M20 · How can all weights be processed together?** Use the inverse of one simultaneous Dicke transform. [Exact discharge on each block](../science/blocks.md)

**M21 · Which direction should the sweep run?** Keep each CNOT control unchanged until read. [Exact discharge on each block](../science/blocks.md)

**M22 · What mistake wastes energy?** Compare the empty label and the mode of the binomial distribution. [Exact discharge on each block](../science/blocks.md)

**M23 · How is a label swap made reversible?** Exclude the target bit from its own parity control. [Exact discharge on each block](../science/blocks.md)

**M24 · Can the parity run on a line?** Move the logical target and restore its neighbors. [Exact discharge on each block](../science/blocks.md)

**M25 · What is the full block cost?** Add the transform depth, difference sweep and exchange. [Exact discharge on each block](../science/blocks.md)

**M26 · Does sharing one phase spoil tiling?** Compute the additive observable using only block marginals. [Exact discharge on each block](../science/blocks.md)

**M27 · How large can a block be?** Convert the linear depth guarantee to a feasible integer length. [A local record of an unknown phase](../science/proof.md)

**M28 · What if the depth is tiny?** Bound the cost of doing nothing in the same scaling. [A local record of an unknown phase](../science/proof.md)

**M29 · When is the mean residual bounded?** Combine the two inequalities at linear depth. [A local record of an unknown phase](../science/proof.md)

**M30 · What does the result say about work?** Distinguish mean extraction, fluctuations and a fraction tending to one. [A local record of an unknown phase](../science/proof.md)

[Overview](../README.md) · [Research sources](../references/RELATED_WORK.md) · [Finite checks](../verification/check.py)
