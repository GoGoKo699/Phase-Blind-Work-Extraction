# Exact discharge on each block

Use the common Dicke transform of Bärtschi and Eidenbenz, Theorems 1–2 and Section 4 in the [source list](../references/RELATED_WORK.md). With maximum weight b its inverse maps every D_j coherently to a thermometer word 0^(b−j)1^j. This is one unitary for all weights. Its nearest-neighbor implementation uses O(b²) gates, O(b) layers and no work qubits. Constant-size local gates decompose into a bounded number of elementary gates. A reflected ordering can be handled by reversing the wire convention.

1. For i from b down to 2, apply CNOT from site i−1 to i. This computes adjacent differences with the controls still intact. Each nonzero run now has one marked site and j=0 gives vacuum.
2. Choose j₀ = ceil(b/2) and target position a = b−j₀+1. Change bit a by XOR with **one plus the parity of all other bits**, in binary arithmetic. Leave the others fixed.
3. On vacuum and the one-hot word at a this exchanges the two labels. On every other occupied word the added bit is zero. On arbitrary inputs the gate is its own inverse because its controls exclude a.

For step 2, apply X on the target and sweep the logical target to the left endpoint by adjacent swaps. Before crossing each neighbor add its value into the target by CNOT. Return by swaps alone. Repeat to the right and back. This restores every control to its original position in at most 3(b−1)+1 gates. The sweep and differencing add O(b) depth. Including the target in its own control parity would erase a bit and invalidate the construction.

The exact block cost is 1 − p_{j₀}. Even though all blocks share the same hidden φ, summing their mean energies uses only their reduced states. For lengths b_i the resulting energy is the sum of the block costs, with total gate count O(Σ b_i²). Every conditional phase gives the same score because the transformed Dicke components occupy distinct energy basis vectors.

---

[A local record of an unknown phase](proof.md) · [Learning route](../learning/README.md) · [References](../references/RELATED_WORK.md)
