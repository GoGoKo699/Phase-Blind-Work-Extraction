# The common phase and the global benchmark

Let H be the sum of the n local projectors onto |1⟩. The conditional input is a tensor power of

    |u(φ)⟩ = (|0⟩ + exp(iφ)|1⟩)/√2.

The same φ is uniform on a full circle in each run. An allowed U is independent of φ and consists of d or fewer layers of disjoint one-site and nearest-neighbor two-site gates on an open chain. Define E(n,d) by minimizing the phase average of the final expectation of H. The maximum mean extraction is n/2 − E(n,d). Randomizing U independently cannot improve a linear score.

On any b spins the averaged input is

    ρ_b = Σ_{j=0}^b p_j |D_j⟩⟨D_j|,    p_j = binom(b,j)/2ᵇ,

where D_j is the normalized uniform sum of all weight-j basis strings on those b sites. Indeed every such string carries phase exp(ijφ). Integration removes only pairs of *different* weights. Thus ρ_b commutes with the block energy but retains coherence within its degenerate eigenspaces.

For any output with this spectrum the probability of the unique vacuum is at most max p_j, and all other energy levels are at least one. Equality follows by assigning the peak eigenvector to the vacuum and the other b occupied eigenvectors to the b one-excitation states. This is passive rearrangement. Its residual energy tends to one as b grows, since the peak is asymptotic to √(2/(πb)).

For two sites the weights are 1/4, 1/2, 1/4. Mapping the symmetric one-excitation vector to vacuum and the two even-weight vectors to the single-excitation space halves the initial mean energy. By contrast independent random phases give the identity divided by 2ⁿ, which no unitary discharges. Knowledge of the common phase would allow parallel local rotations to vacuum in one layer.

---

[Overview](../README.md) · [A local record of an unknown phase](proof.md) · [References](../references/RELATED_WORK.md)
