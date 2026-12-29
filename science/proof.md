# A local record of an unknown phase

**Theorem.** For integers 1 ≤ d ≤ n there exist absolute positive constants c,C with c n/d ≤ E(n,d) ≤ C n/d.

Consider a fixed circuit U and pair each angle φ with φ+π. For site i take the one-spin operator A that has eigenvectors u(φ), u(φ+π) and respective eigenvalues +1 and −1. Its forward conjugate U Aᵢ U† is supported inside the radius-d interval I around i, truncated at the boundaries. This follows by growing the support by at most one site at each end per layer.

The two conditional outputs lie in opposite eigenspaces of this operator. The reduced states on I therefore have orthogonal supports. To see this even for entangled outputs, take the expectation of the wrong spectral projector on I. It is zero, and positivity forces the reduced density matrix to vanish on that subspace. The equally weighted mixture is block diagonal with largest eigenvalue at most 1/2.

The vacuum on I is rank one. The number operator on I dominates identity minus its vacuum projector, so the mixture costs at least half an excitation **on that interval**. The inequality holds for each opposite-phase pair, hence also after averaging. A hypothetical φ-dependent observable is used only in the proof. The actual circuit receives no phase information.

Use the centers of disjoint length-(2d+1) intervals. When none fits, use the whole chain once. The number of disjoint tests is at least max{1, floor(n/(2d+1))}, which is at least n/(6d). Add their energies to get E(n,d) ≥ n/(12d). The argument uses no restriction on how gates overlap across successive layers.

For the other direction the [block construction](blocks.md) gives a fixed K with depth at most Kb and energy at most one on every block of length b. For d ≥ 2K choose b = floor(d/K) and operate on all blocks, including the shorter end block, in parallel. Their total mean energy is at most ceil(n/b) ≤ (2K+1)n/d. For smaller d the identity gives n/2 ≤ Kn/d. This proves the theorem.

Thus a bounded residual energy requires linear depth. A vanishing residual *fraction* requires only diverging depth. Neither statement fixes an optimal constant for the circuit depth.

---

[The common phase and the global benchmark](phase.md) · [Exact discharge on each block](blocks.md) · [References](../references/RELATED_WORK.md)
