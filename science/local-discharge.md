# A mixed-state discharge without free workspace

On the same [open chain](phase.md), take independent unit-gap Gibbs spins with fixed inverse temperature $`0\lt\beta\lt\infty`$ rotated to a common unknown axis u. Set $`q=1/(1+e^\beta)`$ and $`r=1-2q`$. An informed rotation attains mean energy nq. Minimize the worst-axis excess above nq using a fixed depth-d nearest-neighbor unitary, without measurements, ancillas or bath.

The [full thermal bound and circuit](https://github.com/GoGoKo699/Unknown-Axis-Ergotropy/blob/8fc70c2109abd0573932150716812d47d39d8c4c/science/local-discharge.md) give order $`n\ln d/(\beta d)`$ when $`1\ll d\ll n`$, with constants allowed to depend on temperature.

## From a local witness to local information

Opposite conditional inputs now have full support. To extend the [local-record proof](proof.md), recover the middle d inputs of each complete interval of length $`3d`$ by running the inverse circuit with all exterior outputs filled arbitrarily. Forward supports of the middle observables stay inside, so recovery is exact on the middle marginal. Relative entropy of each conditional global output against the calibrated Gibbs product equals $`\beta`$ times its excess energy. It dominates the sum of local relative entropies on disjoint intervals. Their Haar averages in turn dominate the corresponding local Holevo informations about u.

Each recovered d-spin input contains $`\ln d+O_\beta(1)`$ nats. Haar averaging spreads a bounded-entropy geometric spin ladder over a typical spin representation of dimension proportional to d, leaving multiplicity unchanged. Conversely an interval depends on at most $`5d`$ inputs and so has the same information order. This charges the thermal excess without counting the extensive equilibrium energy as regret.

## How a block controls its own spins

Unlike the [symmetric pure-state compressor](blocks.md), the thermal circuit cannot extract even one exact zero from a full-rank state. On a block of size M it reserves $`O_\beta(\ln M)`$ actual input wires and charges their full energy. A three-spin unitary maps the symmetric space to first bit zero with probability $`(1-q)^2+q^2>1/2`$. Reversible majority on disjoint triples amplifies this bias. Permuting small logarithmic chunks then supplies logarithmically many working bits jointly zero except with probability $`O(M^{-3})`$. All garbage stays inside the block.

Three coherent counters add the number of minus outcomes in the X, Y and Z bases on disjoint thirds of the remaining spins. Each starts in a sine packet of width of order $`\sqrt M`$. Rotations controlled by the three resulting registers align the estimated direction. The squared estimation error is $`O_\beta(1/M)`$. The same spins can be rotated because adjacent pointer translates overlap by $`1-O(1/M)`$. For a chosen spin the two pointer amplitudes differ in squared norm by $`O(1/M)`$. Their cross term with the direction error costs $`O_\beta(1/M)`$ by Cauchy–Schwarz. This bounds the total excess on data spins by a constant.

Adding counts by Fourier phases and applying rotations bitwise each require only a constant number of sweeps past the data. The compact arithmetic fits inside the header at sublinear depth. Parallel blocks of size proportional to d therefore suffice. The constants may deteriorate near a flat spectrum, and no bound uniform in temperature follows.

[Overview](../README.md)

[Companion analysis in Unknown-Axis-Ergotropy](https://github.com/GoGoKo699/Unknown-Axis-Ergotropy/blob/8fc70c2109abd0573932150716812d47d39d8c4c/science/local-discharge.md). Use subadditivity against the thermal product to charge axis information on disjoint intervals.
