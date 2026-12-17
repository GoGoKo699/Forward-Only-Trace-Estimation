# From Childs's lecture notes to forward-only trace-magnitude estimation

## Verified educational anchor

- **Author:** Andrew M. Childs.
- **Title:** *Lecture Notes on Quantum Algorithms*.
- **Edition/version:** lecture notes dated **17 April 2025**, as shown on the title page.
- **Primary source:** [author-hosted PDF](https://www.cs.umd.edu/~amchilds/qa/qa.pdf).
- **Companion navigation:** [author's table of contents](https://www.cs.umd.edu/~amchilds/qa/).

The version and relevant sections below were checked against the author-hosted PDF. Section numbering is pinned to the stated date; the URL is not a content-addressed archive and the author can update it. This is a pedagogical reference, not independent peer review, verification of the project's theorem, or credit for the project's specific construction.

## Reading map

| Anchor sections | What to take from the anchor | What is supplied locally by the project |
|---|---|---|
| §§1.2–1.6, quantum circuits and computation | Tensor-product registers, unitary gates, measurement, circuit implementation and reversing a *known* computation | The oracle contract permits an ordinary use of an unknown fixed unitary, but does not grant its adjoint or its controlled extension; the distinction between known routing and forbidden controlled access must be maintained. See [model](../science/MODEL.md). |
| §4.1, quantum Fourier transform; §§4.2–4.3, phase estimation and analysis (printed pp. 17–20) | Fourier basis over a finite register, eigenstate phase kickback, and how conventional phase estimation turns phases into samples with controlled powers | Instead of requiring a control of the unknown unitary, a known route selects one of two eigenvector slots during each unconditional call. The sine amplitudes, first circular moment, debiasing, variance derivation and confidence-amplified residual block measurements are local. See [trace estimator](../science/TRACE_ESTIMATOR.md) and [coarse-to-fine correction](../science/COARSE_TO_FINE.md). |
| §15.1, Schur–Weyl duality (printed pp. 63–64) | Two commuting actions on a tensor power: permuting factors and applying the same unitary to every factor; representation dimensions | The completely antisymmetric line in exactly d slots of local dimension d gives a state with each eigenvector label occurring once in every basis. Its explicit preparation, routed oracle and permutation-mixture argument are local. See [diagonal reduction](../science/DIAGONAL_REDUCTION.md). |
| §§21.1–21.2, elementary quantum query model (printed pp. 97–98) | Separating black-box query uses from other computation | Define the cost of the unknown unitary precisely, count all unconditional calls, and separately disclose state preparation, known gates, width and measurements. See [resource accounting](../science/RESOURCE_ACCOUNT.md). |

## Notation translation

| Anchor idea or notation | Project convention |
|---|---|
| A d-dimensional Hilbert space and its tensor powers | Single system of dimension d; d data slots, each carrying that Hilbert space. For a qubit implementation a slot may be embedded into a register of ceil(log2 d) qubits, with its valid d-level subspace respected. |
| Unitary U and its eigenphase in phase estimation | Unknown oracle U with eigenvalues exp(i θ_j), θ_j in radians modulo 2π, repeated with algebraic multiplicity. If phase is expressed as a fraction φ in the notes, multiply by 2π to recover radians. |
| Control and work registers in standard phase estimation | The project uses an index or clock register with known controlled routing. Every black-box invocation of U is ordinary and unconditional. |
| Tensor-permutation and collective-unitary actions | The top exterior vector A_d is alternating under a permutation and is an eigenvector of the collective action, with eigenvalue det(V) for a basis change V. |
| Finite Fourier basis | The inverse Fourier transform on M clock labels gives an outcome y, interpreted as phase 2πy/M, with the Fourier sign chosen consistently for this convention. |
| Oracle query count | One physical, forward invocation of the unknown U is one query. No controlled-U, inverse-U or entry-oracle is assumed. Counts for known gates, width and measurement are distinct. |
| Estimated phase | The project estimates a relative phase θ_j − θ_ref rather than an absolute phase. Only the magnitude of the normalized trace is ultimately required. |

## The key missing steps

The anchor's standard eigenstate phase-estimation circuit assumes phase access via controlled powers. This is precisely what may not be imported as a granted operation in this project. Nor does learning Schur–Weyl duality alone prepare the needed antisymmetric state or prove that it simulates an indexed diagonal oracle.

The project's bridge provides the following additional reasoning in order:

1. Prove that the normalized alternating tensor of the computational basis differs from that in any orthonormal eigenbasis by only a determinant phase. Thus measuring its slot labels in an eigenbasis would reveal a permutation of the full spectrum with multiplicities, although no such measurement is required.
2. Implement the known, index-controlled swap R around one unconditional U call. On a fixed eigenbasis product of the slots, the data ket returns intact and the phase imparted to the index is the selected eigenvalue. The full alternating state is a superposition over permutations, so the reduced computation is a mixture over fixed permutations, not independent spectral draws.
3. Explain the observable's phase gauge: multiplying U by an overall phase cannot change the ordinary unitary channel, yet leaves the normalized trace magnitude invariant. Genuine absolute eigenphase is not the task.
4. Use known clock-controlled routing between a reference slot and a chosen slot; exactly L calls produce a relative-phase signal across clock labels 0 through L, without a controlled oracle.
5. Normalize the sine clock; calculate the first circular moment of its Fourier outcomes by summing adjacent amplitudes, rather than assuming an estimate is an unconditionally accurate angle. Debias its unit-circle sample and calculate its exact complex variance.
6. Conditional on a fixed hidden slot permutation, fresh phase experiments give independent outcomes. Average the debiased samples across all non-reference slots together with the exact reference contribution, then take a magnitude and clip if needed.
7. Combine the fine-precision variance analysis and the coarse one-query-per-trial return experiment to obtain the explicit baseline upper bound.
8. At very fine precision, obtain coarse relative phases with circular confidence; Taylor-expand the residual and convert its two weighted linear corrections to bounded signed-digit blocks. Swap the roles of the active and reference routes for a negative digit, and use known coarse-phase compensation so the measured block phase is a small residual instead of an aliased full phase. Reconstruct the mean and combine the optional correction branch with the baseline.
9. Account separately for state, routing and arithmetic resources, and do not infer a general black-box impossibility or optimality claim from the upper bounds.

These steps and their assumptions are developed in the [scientific exposition](../science/README.md). The [milestones](MILESTONES.md) interleave the above reading and local arguments; the [worked examples](WORKED_EXAMPLES.md) provide finite-dimensional checks.
