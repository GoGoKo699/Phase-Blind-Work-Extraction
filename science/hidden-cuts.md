# Discharging a train with hidden resets

A circuit that divides a spin chain at its reset positions would have extra information. We give one reversible circuit that covers every possible cut and every pair of phases.

## The separation

Use the [unit-gap Hamiltonian and open-line gates](phase.md). Conditioned on a path, the spins are pure equatorial states with a uniform first phase. Each successive phase either has an independent Gaussian increment of variance κ (B), or stays put except for independent resets to a fresh uniform angle with probability p = 1 − exp(−κ/2) per bond (R). The law is known. No path, auxiliary spins, measurements, discarded systems or bath are available.

Write e(d) for the long-chain minimum mean output energy per spin at depth at most d. At fixed κ and d the minimum total energy is subadditive in chain length. Run two open-chain circuits in parallel and use stationarity of their marginals. Thus the limit exists even though the blocks can be correlated. The same argument works for unrestricted unitaries. The initial energy per spin is 1/2.

**Theorem.** Let $b=\lceil\kappa^{-2/3}\rceil$ and $d=\lfloor cb\rfloor$ for any fixed $c>0$. As κ decreases to zero,

```math
\begin{aligned}
 e_{\rm R}(d)&=\Theta(\kappa^{2/3}),\\
 e_{\rm B}(d)&\ge
 \left(\frac{\pi}{2}-o(1)\right)
 \frac{\sqrt{\kappa}}{\ln(1/\kappa)}.
\end{aligned}
```

The Brownian bound allows arbitrary global unitaries. Even relative to the unrestricted Brownian minimum, the reset energy ratio is $O(\kappa^{1/6}\ln(1/\kappa))$, which vanishes. The Brownian coefficient is sharp without a depth restriction. Attainability at the displayed depth remains open.

This happens despite [identical marginals on any three sites](https://github.com/GoGoKo699/Quantum-Phase-Drift-Capacity/blob/befea60861540dff3ee5fecb29f1dab347e70d02/science/indistinguishability.md). Both laws also obey the [causal lower bound](proof.md). Pair each entire path with its global shift by π. This preserves its distribution and makes the two spins at every site orthogonal. The same disjoint cones give $e(d)\ge 1/(12d)$ for $d\ge1$.

## What a single cut may cost

A block of length M has at least one reset with probability at most Mp and at least two with probability at most $M^2p^2/2$, by counting bonds and pairs. At $M=\Theta(b)$ the first probability is $O(M^{-1/2})$. The following support bounds suffice.

| Internal cuts | Maximum output weight | Reason |
|---|---|---|
| None | 20 | Two compressed halves and 18 header spins |
| One | 18 + 18q | At most one smaller interval can straddle a cut |
| Two or more | M | The entire block is charged |

Take $M=18+2m$, $m=81q^2$ for a positive integer q. Arrange two nine-spin headers and two data halves of m spins along the line. Split each half into 9q leaves of length 9q. The headers belong to the physical input and their entire energy is included.

## Try the whole half before the leaves

Let $C_s$ be the [inverse Dicke transform followed by adjacent differences](blocks.md) on s spins, stopping before the peak exchange. It maps the entire symmetric subspace onto the span of words of weight at most one. Both dimensions equal s+1. In particular $C_3$ takes Dicke labels 0, 1, 2, 3 to 000, 001, 010, 100.

Use one initially zero flag per half, constructed below. Perform the following operations coherently.

1. Apply $C_m$. XOR the predicate “weight exceeds one” into the flag and reverse the temporary computation of the predicate.
2. Controlled on that flag, apply $C_m^\dagger$ and then apply $C_{9q}$ on all leaves in parallel. Keep the flag.

Let P project onto the fully symmetric subspace of the half, and let D be the product of the leaf compressors. The output on a vector ψ is exactly

```math
 |0\rangle\otimes C_m P|\psi\rangle
 + |1\rangle\otimes D(I-P)|\psi\rangle.
```

For a constant half only the first component occurs. For a cut inside one leaf, ψ is symmetric on each other leaf. So is Pψ, which is symmetric on all spins. Subtraction preserves every intact leaf's symmetry even when it entangles leaves. In the second component each intact leaf therefore costs at most one and the exceptional leaf costs at most 9q. A cut along a leaf boundary leaves every leaf intact. The other half is constant and costs at most one. Cuts in the headers or between major pieces disturb neither data half.

The common low-weight output space contains the image of the span over **all** cuts by linearity. The flag records failure of a symmetry test. It neither locates the cut nor needs to detect every reset.

## Where the zeros come from

Use the three-bit permutation T exchanging 100 and 011. It makes the first bit zero on the whole weight-at-most-one subspace. Thus $T C_3$ supplies one zero from a symmetric triple.

**Raw spins.** Group nine consecutive spins into three triples. Apply $T C_3$ on each and T to the three candidate bits. With at most one cut, at least two candidates are certainly zero. The third may be arbitrary. Their joint support has weight at most one, so the last T supplies one guaranteed zero. The same wire is zero for every cut, hence throughout their span. Use this construction in each header for its permanent flag.

**First half.** Borrow m/9 zeros by applying the raw nine-spin transform throughout the untouched second half. Use them as temporary workspace for the first half, return them to zero and reverse the borrowing transform. This restores the second half exactly on the promised span.

**Second half.** The processed first half has at most one exceptional leaf. Group its leaves by threes. Within each leaf take consecutive triples and group the triples at the same offset across three leaves. In each such group of nine, apply T to each triple, then T to the three candidate bits. At least two triples lie in intact leaves and have weight at most one. Again this yields one clean bit per nine spins. Use these m/9 zeros for the second half, clean them and reverse the borrowing. This works even with the first flag entangled with the data because extraction gives a fixed pure zero factor.

The gates are unitary on every input. On multiple cuts the designated bits might be dirty. The bound M covers that case without assuming correct flags, scratch restoration or successful compression.

## Depth on an open line

Fixed permutations, including gathering the second set of triples and interleaving scratch, cost O(M) layers each by odd-even transposition on **wire labels**. The required swaps are known in advance. Only a constant number of these permutations is used.

- Group a half into $m/81$ consecutive chunks of 81 data wires, each with nine nearby scratch wires. Sweep a two-bit running count capped at two. XOR each updated value into a fresh pair in the current chunk, keeping earlier counts. The first chunk starts the count from its own data. Copy the final predicate to the header flag, then undo the sweep. Choose a fixed extension for unused count codes. Each update touches a bounded number of neighboring wires and decomposes into a constant number of allowed gates.
- Route the flag to one end. A CNOT sweep distributes its computational-basis value to one clean wire per chunk. Simulate each disjoint logical layer of the inverse and leaf circuits by local controlled gates. Chunks have bounded size, so serializing gates within a chunk and alternating even and odd boundaries costs a constant factor. Undo the CNOT sweep with the controls unchanged, then restore the layout.

The two passes together cost at most KM layers for a fixed K and $O(M^2)$ gates. All work wires fit inside the counted spins.

## From one block to the chain

Choose the largest q with $KM\le d$. For small enough κ this gives $M=\Theta(b)$. Run the same circuit on disjoint blocks. The untouched tail costs at most M and disappears per site as chain length grows. The table bounds the expected block energy by

```math
 20+(18+18q)Mp+M^3p^2/2=O(1),
```

since $p\le\kappa/2$ and $q=O(\sqrt M)$. This proves the reset upper bound. Charging an entire block for just one cut would give a term of order $M^2p$, which diverges at this scale.

## Why Brownian drift resists discharge

For the path-averaged state every allowed circuit preserves entropy. Subadditivity, single-spin dephasing and concavity of binary entropy h in nats give $S(\rho_n)\le n h(e)$ for output energy per spin e. The [pure-train entropy proof](https://github.com/GoGoKo699/Quantum-Phase-Drift-Capacity/blob/d241ff775add3c29538617bf86ab8375fd0f71a9/science/pure-train.md) gives entropy density $(\pi/4+o(1))\sqrt\kappa$. Substitution of $e=C\sqrt\kappa/\ln(1/\kappa)$ gives $h(e)\sim(C/2)\sqrt\kappa$, proving the stated lower bound.

Even the [finite bridge estimate (B47)–(B53)](https://github.com/GoGoKo699/Quantum-Phase-Drift-Capacity/blob/befea60861540dff3ee5fecb29f1dab347e70d02/science/brownian-capacity.md) suffices for the separation. Conditioning on unwrapped endpoints gives independent bridges of length $L=\lceil\sqrt{1+1/\kappa}\rceil$. The pure input yields the normalized bridge Gram matrix, of purity at most 89/96. Averaging back the endpoint rotations cannot decrease entropy. Thus each complete bridge supplies at least $\ln(96/89)$ nats. Endpoint information never enters the work circuit.

[Overview](../README.md) · [Learning route](../learning/README.md) · [Finite checks](../verification/README.md)
