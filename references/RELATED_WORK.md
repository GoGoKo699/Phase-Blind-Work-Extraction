# Sources and scope

## Imported ingredients

- A. E. Allahverdyan, R. Balian and Th. M. Nieuwenhuizen, [Maximal work extraction from quantum systems](https://arxiv.org/abs/cond-mat/0401574). The spectral rearrangement is the unrestricted benchmark.
- A. Bärtschi and S. Eidenbenz, [Deterministic Preparation of Dicke States](https://arxiv.org/abs/1904.07358), Theorems 1–2 and Section 4. We use the simultaneous nearest-neighbor preparation in reverse and the run-length representation. A preparation valid for just one known j would not suffice.

## Comparison

[Local work on a subsystem](https://arxiv.org/abs/2206.14842) constrains the accessible subsystem. Here every spin is accessible and information propagation is limited by layer count. The [noisy local extraction problem](https://github.com/GoGoKo699/Noise-Limited-Work-Extraction/tree/2730e70c3374680a0fc7c649fb12e7995c4f73b6) starts with a localized polarization and interleaves noise. The causal lower bound here uses orthogonality of antipodal conditioned outputs and applies without any gate noise. The comparison is scoped to these models.

## Changing phases

The [phase-train analysis](https://github.com/GoGoKo699/Quantum-Phase-Drift-Capacity/blob/8f6c209e8e6608a2f788737e0bb893edcaaf7826/science/pure-train.md) supplies the matched laws and the fixed-input entropy benchmark. The entropy bound constrains every unitary. A bound on the entropy of the reset pattern alone would give no implementation on a line. The [hidden-cut construction](../science/hidden-cuts.md) handles the rejected projection, including reversible use of the train as workspace. The antipodal argument above extends to every globally rotation-invariant path law.

## Educational sources

John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf), 2018, Proposition 7.1 and Theorem 5.24. The bridge links permutation symmetry to a test on unknown cuts, and subadditivity to the cost of residual excitations.

Michael A. Nielsen and Isaac L. Chuang, [*Quantum Computation and Quantum Information*](https://assets.cambridge.org/97811070/02173/toc/9781107002173_toc.pdf), 10th anniversary edition. See the [bridge](../learning/README.md) for the sections and notation.

[Overview](../README.md) · [The common phase and the global benchmark](../science/phase.md)
