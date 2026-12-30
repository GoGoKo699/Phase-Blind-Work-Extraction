# How fast can a spin chain discharge without knowing its phase?

Each spin alone looks maximally mixed. Yet a chain of n unit-gap spins prepared along one uniformly random equatorial direction can yield almost all of its initial mean energy n/2. The decisive resource is how far a reversible operation can propagate along the chain.

| Available operation | Minimum residual mean energy |
|---|---|
| Independent single-spin unitaries | n/2 |
| Depth d on an open line, 1 ≤ d ≤ n | Θ(n/d) |
| Unrestricted joint unitary | 1 − binom(n, ⌊n/2⌋)/2ⁿ |

At n = 2 the optimum leaves one half excitation.

A circuit can split the chain into blocks of length proportional to d, undo a Dicke preparation on each block and convert the resulting run lengths into single occupied positions. A final reversible swap puts the most likely label at zero energy. This uses O(nd) elementary gates, linear depth in the block size and no auxiliary spin. The lower bound includes circuits that cross every proposed block boundary.

The score is mean energy removed by an externally driven unitary. There is no heat bath, measurement, phase label, feedback or guarantee of a deterministic work payment.

## What if the phase changes along the chain?

Brownian phase drift and occasional resets can agree on every set of three spins. They still leave very different amounts of energy. Take a uniform first phase, Brownian variance κ per step and reset probability $1-e^{-\kappa/2}$. Keep the trajectory hidden and take chain length to infinity before sending κ to zero.

At depth proportional to $\kappa^{-2/3}$, [one reversible circuit for all cut positions](science/hidden-cuts.md) gives the optimal reset order $\Theta(\kappa^{2/3})$ per spin. It tries to compress a whole interval and switches to shorter intervals coherently if the symmetry test fails. Every temporary bit comes from the train.

[Quantum Phase Drift Capacity](https://github.com/GoGoKo699/Quantum-Phase-Drift-Capacity/blob/8f6c209e8e6608a2f788737e0bb893edcaaf7826/science/pure-train.md) derives the Brownian entropy rate for these pure conditional inputs. Even with unrestricted depth, optimal Brownian residual energy per spin is asymptotic to $(\pi/2)\sqrt{\kappa}/\ln(1/\kappa)$. The ratio of the local reset cost to this benchmark tends to zero.

## Read the argument

1. [The common phase and the global benchmark](science/phase.md)
2. [A local record of an unknown phase](science/proof.md)
3. [Exact discharge on each block](science/blocks.md)
4. [Discharging a train with hidden resets](science/hidden-cuts.md)

[Learning route and 30 milestones](learning/README.md) · [Sources and scope](references/RELATED_WORK.md) · [Reading guide](llms.txt)

## Reproduce the checks

Run [the test program](verification/check.py) from the repository root with Python 3.10 or later and the standard library.

~~~sh
python3 -B verification/check.py
python3 -B verification/check_cuts.py
~~~

The [single-cut checks](verification/README.md) test projection on every cut in nine spins and verify how the circuit borrows workspace. The original program checks reversible differencing and the peak exchange on all binary words up to ten bits. At two sites it reports the corrected energy 1/2 and the raw energy 3/4. It does not simulate Dicke preparation or prove the locality bound.

## Discharging spins with an unknown axis

For fixed positive finite temperature, depth d on a line incurs worst-axis mean energy regret of order n ln(d)/(βd) when d grows sublinearly. The circuit uses physical inputs for all its workspace.

[Derivation](science/local-discharge.md) · [Unknown-Axis-Ergotropy](https://github.com/GoGoKo699/Unknown-Axis-Ergotropy)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
