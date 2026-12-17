# Scientific account

The problem is to estimate the normalized trace **magnitude** of a fixed, arbitrary unknown unitary while having only ordinary forward access to the unitary. The contribution is an input-to-output algorithm, not a claim about generic amplitude estimation.

The key mechanism is a basis-independent exterior state of $`d`$ slots: in the unknown eigenbasis each term contains every eigenvector exactly once. Coherent routing to these slots emulates a diagonal oracle. Independent finite-precision phase-clock measurements, debiased by their known first Fourier moment, then estimate the complex trace relative to one randomly selected eigenphase. Taking its magnitude removes that reference.

## Read the proofs

1. [Oracle model and statement of results](MODEL.md).
2. [Antisymmetric initialization and exact diagonal reduction](DIAGONAL_REDUCTION.md).
3. [Fine-precision estimator, exact mean-square error and coarse fallback](TRACE_ESTIMATOR.md).
4. [Circuit, workspace, known gates and numerical precision](RESOURCE_ACCOUNT.md).
5. [Adaptive coarse-to-fine correction for very fine precision](COARSE_TO_FINE.md).
6. [What is inherited, what is improved, and which lower bounds remain open](LIMITATIONS.md).

The proof includes degeneracies, unknown eigenvectors, adaptive measurement instruments and all oracle calls. In particular, an arbitrary eigenphase-set learner that ignores multiplicities would not suffice for this task; the exterior state is full-dimensional and preserves every multiplicity.

A complementary adaptive branch uses coarse per-phase estimates followed by scalar block corrections. It provides an additional soft query bound (logarithmic factors are explicit in its proof); the simple sine-clock estimator remains the core clean bound.
