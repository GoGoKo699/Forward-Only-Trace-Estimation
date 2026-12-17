# Related work and scope of comparison

The statement established in this project is specific to **normalized trace magnitude** of an arbitrary unknown finite-dimensional unitary, with ordinary forward queries and clean work registers:

```math
\tau(U)=\frac{|\operatorname{Tr}(U)|}{d},\qquad
Q_{\mathrm{forward}}(\tau,\epsilon)
=O\!\left(\min\left\{\epsilon^{-2},\frac{\sqrt d}{\epsilon}\right\}\right).
```

Here the upper bound is for additive error at constant success probability and counts oracle applications. It is not an improvement in generic amplitude estimation, and it is not a matched lower bound or a claim about minimal gates or workspace. The broad reduction and the estimator are developed in [`science/DIAGONAL_REDUCTION.md`](../science/DIAGONAL_REDUCTION.md) and [`science/TRACE_ESTIMATOR.md`](../science/TRACE_ESTIMATOR.md); the model and its costs are specified in the other science notes.

## Closest direct comparator: trace magnitude without inverses

**E. Tang and J. Wright, [Amplitude amplification and estimation require inverses](https://arxiv.org/abs/2507.23787v2), arXiv:2507.23787v2 (2025, revised 2026).** See the proof overview and discussion in §1 (especially §1.2, pp. 4–5 of [v2](https://arxiv.org/pdf/2507.23787v2)), Proposition 2.8, Theorem 3.1, and Remark 3.5. Their discussion explicitly poses normalized trace magnitude estimation and records the bounds

```math
\underbrace{\Omega\!\left(\min\{d,\epsilon^{-2}\}\right)}_{\text{lower bound}}
\quad\text{and}\quad
\underbrace{O\!\left(\min\{d^2/\epsilon,\epsilon^{-2}\}\right)}_{\text{stated upper bound}}.
```

Their diagonal random-phase construction connects hard trace-magnitude instances to amplitude estimation, with dimension-dependent concentration; the lower-bound argument does not establish an inverse-free lower bound of order epsilon to the power minus two at arbitrarily fine precision for fixed dimension. The lower bound also permits controlled access in the stronger model described in Remark 3.5, so our forward-only implementation does not evade it. The companion paper, **E. Tang and J. Wright, [Are controlled unitaries helpful?](https://arxiv.org/abs/2508.00055v2), arXiv:2508.00055v2 (2025, revised 2026)**, Theorem 1.1, independently establishes a query-preserving simulation of circuits using controlled queries by circuits using ordinary queries, with a consistent random common phase and extra workspace. A common-phase-invariant output is consequently unaffected by removing controls in this way. Our eigenbasis-coverage reduction and direct relative-phase circuit do not claim a new general decontrolling theorem.

The proposed new upper bound is an improvement over the **trace-specific upper bound recorded in that comparison**. For error on the order of, or larger than, the inverse square root of dimension, the sampling branch retains the quadratic error dependence, consistent with the lower bound. For finer precision, the new square-root-dimension branch improves the earlier stated upper bound without contradicting the dimension-dependent lower bound. There remains a gap in the fine-precision regime. No claim is made that this resolves the general inverse-free amplitude-estimation problem.

## Relative eigenphase measurement and spectrum learning

**J. Haah, R. Kothari, R. O'Donnell, and E. Tang, [Query-optimal estimation of unitary channels in diamond distance](https://arxiv.org/abs/2302.14066), arXiv:2302.14066 (2023; revised 2024).** See [Appendix B](https://arxiv.org/pdf/2302.14066), especially Theorem B.2 and Propositions B.3–B.4. This is an important technical predecessor. The relative-phase routing gadget is already present: a known controlled swap, an ordinary use of the unknown unitary, and a second known controlled swap preserve two input eigenstates while transferring their relative eigenphase to a control qubit, up to a global phase. We use the same routing principle. Neither a controlled application of the unknown unitary nor its inverse is necessary for this primitive.

Appendix B obtains eigenphase **set** estimation up to an overall phase and Hausdorff error, with order `(d/epsilon) log^2(d)` forward calls and low workspace (two qudits and a control qubit). The method draws the comparison register from the maximally mixed state; its repeated samples cover eigenphase values with repetitions, and set recovery alone does not determine eigenphase multiplicities. The main unitary-channel tomography theorem addresses a separate, substantially more information-rich task and has query complexity of order `d^2/epsilon`.

This project targets a scalar spectral moment, not Hausdorff approximation of all eigenphases or channel tomography. It uses the top antisymmetric tensor on `d` clean qudits, so that the latent eigenvector labels form a permutation of the full eigenbasis. Thus it accounts for multiplicities and covers all labels without replacement. The finite-clock estimators preserve this coverage while estimating relative phases; debiasing their first Fourier moments and averaging makes the mean-square estimation error shrink with dimension at a fixed clock length. This is a different resource and output tradeoff, **not** domination of Appendix B's entire spectrum-learning task.

## Generic inverse-free amplitude estimation: a distinct comparison

**K. Chen, [Inverse-free quantum state estimation with Heisenberg scaling](https://arxiv.org/abs/2510.25750), arXiv:2510.25750 (2025).** See [v1](https://arxiv.org/pdf/2510.25750v1), Problem 1.4 and Corollary 1.5 in §1.1, and the comparisons and conjecture in §1.4. Chen already gives generic inverse-free amplitude estimation for a `D`-dimensional unknown unitary, with query complexity

```math
O\!\left(\min\{D^{3/2}/\epsilon,\epsilon^{-2}\}\right).
```

This supplies an earlier improvement and explicitly challenges the prior dimension dependence conjectured for the **generic** problem; the present work claims neither priority for that development nor a further generic improvement. In the direct maximally entangled return-amplitude formulation of trace magnitude, the unknown unitary is `U ⊗ I` on dimension `D = d²`. A direct substitution into Chen's dimension-dependent guarantee produces a `d³/epsilon` branch, so it does not itself improve the trace-specific `d²/epsilon` branch recorded by Tang–Wright. This observation is only about that direct application, not a lower bound on what adaptations of Chen's method could accomplish. Similarly, a diagonal known-basis oracle can encode its normalized trace as a uniform-superposition amplitude in dimension `d`; that is not the unknown-basis trace problem without additional work.

For comparison, the original inverse-assisted amplitude-estimation algorithm of **G. Brassard, P. Høyer, M. Mosca, and A. Tapp, [Quantum Amplitude Amplification and Estimation](https://arxiv.org/abs/quant-ph/0005055) (2000)** uses the preparation unitary and its inverse. Its query scaling is not a forward-only algorithm of the kind considered here.

## Standard ingredients and related approaches

- **J. Miyazaki, A. Soeda, and M. Murao, [Complex conjugation supermap of unitary quantum maps and its universal implementation protocol](https://doi.org/10.1103/PhysRevResearch.1.013007), Phys. Rev. Research 1, 013007 (2019), [arXiv:1706.03481](https://arxiv.org/abs/1706.03481).** In particular, equations (3)–(9) exhibit an antisymmetric isometry and the one-dimensional top exterior-power state, applying the representation-theoretic identities to unknown unitary transformations. The invariance of the top antisymmetric state up to a determinant phase is standard; we do not claim to discover antisymmetric states or their basis covariance. Our use is for complete latent eigenbasis coverage and estimating relative spectral moments, not implementing unitary conjugation or inversion. More broadly, **T. Odake, S. Yoshida, and M. Murao, [Analytical lower bound on query complexity for transformations of unknown unitary operations](https://arxiv.org/abs/2405.07625v4), arXiv:2405.07625**, studies query complexity of unitary transformations, a different objective from our scalar estimator.
- **D. W. Berry and H. M. Wiseman, [Optimal States and Almost Optimal Adaptive Measurements for Quantum Interferometry](https://doi.org/10.1103/PhysRevLett.85.5098), Phys. Rev. Lett. 85, 5098–5101 (2000), [arXiv:quant-ph/0009117](https://arxiv.org/abs/quant-ph/0009117).** Their Eq. (10) is the finite-dimensional sine-profile state used in optimal phase estimation. The first Fourier-moment damping factor follows from the adjacent-coefficient sum for such a state. The clock itself is an established ingredient, not an originality claim. See also **V. Bužek, R. Derka, and S. Massar, [Optimal Quantum Clocks](https://doi.org/10.1103/PhysRevLett.82.2207), Phys. Rev. Lett. 82, 2207–2210 (1999), [arXiv:quant-ph/9808042](https://arxiv.org/abs/quant-ph/9808042)**, for the related clock optimization.
- **Y. Izumi and H. Kawahara, [Standard Quantum Phase Estimation Detects All Eigenvalues via Randomized Initial States](https://arxiv.org/abs/2604.00475v1), arXiv:2604.00475 (2026).** Their randomized initial-state procedure addresses eigenvalue detection using standard QPE. Independent randomized preparations equalize eigenvector-mode weights in expectation; they do not impose exact coverage without replacement. Peak detection and its phase-separation issues are not the same as estimating a spectral moment. This is a related idea rather than a complexity comparator in our strict oracle model.

## What is established, and what is not

The analytical contribution claimed here is the **combination** of complete eigenbasis coverage with relative-phase routing and debiased finite-clock moment averaging, and its consequence for normalized trace magnitude. The diagonal-to-arbitrary-unknown-basis reduction is stated separately for permutation-invariant, common-phase-invariant spectral tasks with clean workspace. The novelty claim is relative to the specific literature inspected above; this targeted comparison, checked in December 2026, is not an exhaustive priority search or certification. No matching general fine-precision lower bound, optimal preparation circuit, low-width version, or hardware performance conclusion is asserted.

Machine-readable bibliographic entries are in [`references.bib`](references.bib).
