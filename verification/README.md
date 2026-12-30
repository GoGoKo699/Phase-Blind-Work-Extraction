# Reproduce the finite checks

Use Python 3.11 or later from the repository root. The script uses the standard library.

~~~sh
python3 verification/check.py
~~~

The [executable checks](check.py) test finite cases. The [proof](../science/proof.md) supplies the general argument. See the [overview](../README.md) for the physical scope.

## Single cuts and workspace

~~~sh
python3 -B verification/check_cuts.py
~~~

On nine spins the script takes all ten cut positions, including both
endpoints, and every pair of Dicke labels on the two sides. It subtracts
the full symmetric projection coherently and checks that the squared
norm outside the symmetric sectors of the intact triples is below
$10^{-12}$. The rejected vector is unnormalized. On the original vector,
it checks that at most one of the three header candidates is set,
using the same squared-norm tolerance.

A separate exhaustive check tests one clean bit per nine spins when at
most one triple can have weight above one. It uses the reversible
exchange of 011 and 100. For $q=1,\ldots,8$ it also checks that grouping
corresponding triples from three distinct leaves partitions a half of
$81q^2$ spins. These tests do not simulate the full controlled circuit,
certify its depth or establish the asymptotic energy bounds.
