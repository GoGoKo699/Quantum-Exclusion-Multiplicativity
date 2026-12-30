# A channel test and a concrete readout

The same dichotomy holds for the ordinary Hermitian quantum Doeblin coefficient in [the channel comparison](../references/README.md). For a channel with unnormalized Choi matrix J on input A and output B, define

```math
\alpha=\max_{X=X^\dagger}\{\mathrm{Tr}X:I_A\otimes X\le J\}
=\min_{Y\ge0,\ \mathrm{Tr}_A Y=I_B}\mathrm{Tr}(JY).
```

Strict feasibility follows from negative identity and a rescaled identity. Complementarity gives $`X=\mathrm{Tr}_A(JY)`$ because the product of the slack and Y vanishes. This fixes X uniquely. Product Y gives the upper bound on every tensor power. If $`J+I_A\otimes X\ge0`$, the two-sign tensor identity gives the matching lower bound. Otherwise a negative-direction vector doubled violates feasibility of the forced tensor witness if equality is assumed at two. Here products are reordered to group input registers. For a preparation channel with d classical inputs the blocks are unweighted states, hence α equals d times the equiprobable exclusion error. This extension concerns this particular coefficient.

## How to see the strict improvement

In the binary example use a vector with coordinates

```math
z=(1,-e^{iu},-e^{iu},e^{iv})/2.
```

Apply all four independent computational sign flips to z. The resulting vectors are orthonormal by the flat coordinate magnitudes. Use them as the measurement basis, reporting the label string of the flips. Equivalently undo the diagonal phases then measure both qubits in the Hadamard basis. By covariance the cost is the expectation in z of two plus states. The finite example uses u = 0.192208 and v = 1.061864 radians. These angles witness strict improvement without an optimality claim. A general ensemble may require solving the pair program to find the improving measurement. The one-letter test decides existence and leaves numerical precision at the boundary to be certified separately.

[Main theorem](results.md) · [Sources](../references/README.md) · [Overview](../README.md)
