# Common learning milestones

The 30 project-intrinsic milestones progress from local ideas to the integrated result. The first 12 establish foundations and preliminaries; the remaining 18 develop the project's narrative and construction. The sole educational anchor is [Childs, *Lecture Notes on Quantum Algorithms*, 17 April 2025](CHILDS_BRIDGE.md), referred to below by section, alongside the canonical local scientific files. The source-to-project attribution boundary is explained in the bridge.

## Phase I — background and preliminaries

### M01 — Finite-dimensional quantum states

**Central question.** What does a d-dimensional quantum system represent?

**Understanding target.** Distinguish a normalized vector, its amplitudes in an orthonormal basis, and the corresponding measurement probabilities; understand that multiplying a state vector by one overall phase has no physical effect.

**Prerequisites.** None.

**Conceptual connection.** Establish the Hilbert-space vocabulary for data slots and the clock.

**Canonical sources.** Childs §§1.2–1.6; [model](../science/MODEL.md).

### M02 — Tensor-product registers

**Central question.** Why can distinguishable slots hold an orthogonal product of eigenvectors?

**Understanding target.** Read tensor-product basis kets; evaluate inner products as products; distinguish independent register factors from an entangled superposition spanning them.

**Prerequisites.** M01.

**Conceptual connection.** Orthogonal product slot kets underlie the permutation-mixture reduction.

**Canonical sources.** Childs §§1.2–1.6; [diagonal reduction](../science/DIAGONAL_REDUCTION.md).

### M03 — The unitary spectrum and trace

**Central question.** How is the normalized trace determined by eigenvalues?

**Understanding target.** Use the spectral theorem for finite-dimensional unitaries; retain eigenvalues with multiplicities; express Tr U as the sum of unit-circle eigenvalues and show the normalized magnitude lies in [0,1].

**Prerequisites.** M01, M02.

**Conceptual connection.** Turns the target into a symmetric property of a finite phase list.

**Canonical sources.** Childs §§4.2–4.3; [model](../science/MODEL.md).

### M04 — Overall phase and the oracle gauge

**Central question.** Which property of an unknown unitary is observable without a coherent comparison to an identity branch?

**Understanding target.** Show that U and exp(iγ)U induce the same ordinary channel, and that their trace magnitudes coincide while their complex normalized traces can differ.

**Prerequisites.** M01, M03.

**Conceptual connection.** Explains the choice of relative phases and the magnitude target.

**Canonical sources.** [model](../science/MODEL.md); [limitations](../science/LIMITATIONS.md).

### M05 — Permutations and parity

**Central question.** How does exchanging labels alter an alternating superposition?

**Understanding target.** Compute the parity/sign of a permutation, including a nontrivial transposition; enumerate all d! assignments of distinct labels to d distinguishable slots.

**Prerequisites.** M02.

**Conceptual connection.** Provides the coefficients of the antisymmetric state.

**Canonical sources.** Childs §15.1; [diagonal reduction](../science/DIAGONAL_REDUCTION.md).

### M06 — Antisymmetry and basis changes

**Central question.** What does it mean for a tensor to be alternating under a swap of two slots?

**Understanding target.** Identify the completely antisymmetric subspace and understand why applying a common basis change commutes with slot permutations. Connect the top exterior line with a determinant phase.

**Prerequisites.** M02, M05.

**Conceptual connection.** Removes the need to know U's eigenbasis when preparing the data state.

**Canonical sources.** Childs §15.1; [diagonal reduction](../science/DIAGONAL_REDUCTION.md).

### M07 — Known controls versus unknown oracle access

**Central question.** Why is a controlled swap allowed here but a controlled unknown U not automatically available?

**Understanding target.** Separate a specified known reversible gate from an arbitrary black-box U, and identify moving a data slot through the physical oracle as an ordinary invocation rather than turning the oracle on or off.

**Prerequisites.** M02, M04.

**Conceptual connection.** Establishes the operational resource restriction behind the routed construction.

**Canonical sources.** Childs §§1.2–1.6; [model](../science/MODEL.md).

### M08 — A finite Fourier basis

**Central question.** How does the inverse quantum Fourier transform reveal information about an amplitude's phase progression?

**Understanding target.** Translate between Fourier and computational bases, with the outcome y corresponding to an angular phase 2πy/M under the chosen sign convention.

**Prerequisites.** M01.

**Conceptual connection.** Supplies the measurement used on the finite clock.

**Canonical sources.** Childs §4.1; [trace estimator](../science/TRACE_ESTIMATOR.md).

### M09 — Conventional eigenphase estimation

**Central question.** What access assumption does conventional quantum phase estimation rely on?

**Understanding target.** Explain ordinary phase kickback on an eigenvector under a controlled operation and recognize the use of controlled powers in a conventional circuit. Do not identify those powers with available forward-only black-box calls.

**Prerequisites.** M03, M07, M08.

**Conceptual connection.** Identifies which conventional subroutine needs an operational replacement.

**Canonical sources.** Childs §§4.2–4.3; [model](../science/MODEL.md); [bridge](CHILDS_BRIDGE.md).

### M10 — Complex means and squared error

**Central question.** How should uncertainty be measured for a random complex unit-circle sample?

**Understanding target.** Compute its expectation and variance E|X − EX|²; show that independent centered complex variables have vanishing cross terms in the squared error of their sum.

**Prerequisites.** M03.

**Conceptual connection.** Sets up the use of many low-precision phase samples instead of treating every phase as an exact angle.

**Canonical sources.** [trace estimator](../science/TRACE_ESTIMATOR.md).

### M11 — Query counts and other resources

**Central question.** What exactly is counted as a query, and what still costs resources?

**Understanding target.** Count the physical U invocations independently of known state preparation, routing, clock transformations, measurements, classical processing and data width; understand why reversing a known circuit does not grant U†.

**Prerequisites.** M07, M09.

**Conceptual connection.** Gives the correct accounting rules for a forward-only upper bound.

**Canonical sources.** Childs §§21.1–21.2; [model](../science/MODEL.md); [resource account](../science/RESOURCE_ACCOUNT.md).

### M12 — The global estimation question

**Central question.** What must a valid algorithm accomplish for every fixed unknown d-dimensional U?

**Understanding target.** State the normalized trace-magnitude target, additive ε error, constant success probability, and ordinary-forward oracle model; handle d = 1 as an immediate special case.

**Prerequisites.** M03, M04, M07, M10, M11.

**Conceptual connection.** Assembles the local foundations into the precise problem the construction solves.

**Canonical sources.** [model](../science/MODEL.md); [scientific exposition](../science/README.md).

## Phase II — narrative, construction and result

### M13 — Exact spectral coverage from the alternating tensor

**Central question.** Why does the same antisymmetric state cover every eigenvector label once in any eigenbasis?

**Understanding target.** Expand the normalized alternating tensor in an arbitrary orthonormal basis, accounting for the determinant phase. Every product ket contains exactly one of each basis vector, even when different vectors have equal eigenvalues.

**Prerequisites.** M03, M05, M06.

**Conceptual connection.** Replaces random eigenvector sampling with an exact full-spectrum multiset in the slots.

**Canonical sources.** Childs §15.1; [diagonal reduction](../science/DIAGONAL_REDUCTION.md); [worked examples](WORKED_EXAMPLES.md).

### M14 — Constructive preparation of the alternating tensor

**Central question.** Can the data state be built using only known operations?

**Understanding target.** Follow the recursive insertion of each new distinct label in a uniform position superposition, the parity sign from a nontrivial swap, and the erasure of the insertion register using the location of the new label.

**Prerequisites.** M05, M07, M13.

**Conceptual connection.** Converts an existential basis-independent vector into a preparable resource without querying U.

**Canonical sources.** [diagonal reduction](../science/DIAGONAL_REDUCTION.md); [resource account](../science/RESOURCE_ACCOUNT.md).

### M15 — Indexed routing and the exact diagonal reduction

**Central question.** How can one unconditional oracle call implement a diagonal phase oracle, despite the superposition of unknown slot permutations?

**Understanding target.** Trace the known controlled swap, ordinary physical-port U and undoing swap; in each product-eigenbasis branch, the data returns intact and the index receives the selected eigenvalue. After discarding data, coherently controlled or adaptive work-register dynamics yield a mixture over one fixed hidden permutation rather than independently sampled spectral draws. Explain why an all-orderings guarantee for a permutation-invariant target transfers without query overhead.

**Prerequisites.** M07, M12, M13, M14.

**Conceptual connection.** Allows later estimators to be analyzed on a fixed ordered phase list, without knowing the eigenbasis or claiming access to externally labelled eigenvectors.

**Canonical sources.** [diagonal reduction](../science/DIAGONAL_REDUCTION.md); [worked examples](WORKED_EXAMPLES.md); [limitations](../science/LIMITATIONS.md).

### M16 — The two-slot clock experiment

**Central question.** How can ordinary forward queries produce a relative-phase signal for a selected slot and reference slot?

**Understanding target.** Follow the clock t = 0,…,L: on call k, route to the selected slot if t ≥ k, otherwise route to the reference, and reverse the routing. Every clock component incurs exactly L forward calls and accumulates a t-dependent relative phase plus a common reference phase. The arbitrary gauge does not change the trace magnitude.

**Prerequisites.** M04, M08, M09, M15.

**Conceptual connection.** Replaces a controlled-power assumption by a permitted routing schedule.

**Canonical sources.** [trace estimator](../science/TRACE_ESTIMATOR.md); [worked examples](WORKED_EXAMPLES.md).

### M17 — The sine clock and adjacency overlap

**Central question.** Why choose the sine profile rather than a uniform clock?

**Understanding target.** For t = 0,…,L, normalize amplitudes α_t proportional to sin((t+1)π/(L+2)). Use the sine recurrence and extended endpoint zeros to obtain the adjacent-amplitude overlap c = cos(π/(L+2)); relate this to the largest eigenvalue of the path matrix within this clock-moment construction.

**Prerequisites.** M08, M16.

**Conceptual connection.** Prepares a finite clock whose adjacent overlap approaches one quadratically with L.

**Canonical sources.** [trace estimator](../science/TRACE_ESTIMATOR.md).

### M18 — Fourier outcomes and the first circular moment

**Central question.** What can be learned from the unit complex number associated with a phase-measurement outcome?

**Understanding target.** Fourier-transform the clock amplitudes after the relative-phase signal, derive the outcome probabilities, and use finite Fourier orthogonality to establish E exp(iφhat) = c exp(iφ). Explain why M ≥ L+2 prevents wraparound terms.

**Prerequisites.** M08, M10, M16, M17.

**Conceptual connection.** Evaluates a moment rather than demanding a particular angular-error event.

**Canonical sources.** Childs §§4.1–4.3 (Fourier background); [trace estimator](../science/TRACE_ESTIMATOR.md); [worked examples](WORKED_EXAMPLES.md).

### M19 — Debiasing the complex phase sample

**Central question.** How can the noisy circular outcome be made an unbiased estimate?

**Understanding target.** Divide exp(iφhat) by c, which is positive for L ≥ 1. Derive expectation exp(iφ) and complex variance c^(-2) − 1 = tan²(π/(L+2)) without approximating the outcome angle.

**Prerequisites.** M10, M17, M18.

**Conceptual connection.** Produces the variance-controlled quantity used in the trace average.

**Canonical sources.** [trace estimator](../science/TRACE_ESTIMATOR.md); [worked examples](WORKED_EXAMPLES.md).

### M20 — Conditional independence and the full-spectrum average

**Central question.** Why does averaging the noisy relative-phase samples estimate the whole trace?

**Understanding target.** Conditional on one fixed hidden permutation, each experiment with a fresh clock preserves the product-eigenbasis data ket. Explain why the sample errors are conditionally independent but need not be unconditionally independent. Add the exact reference contribution 1 to the d−1 debiased samples and divide by d, giving mean exp(−iθ_ref) Tr(U)/d and exact conditional complex mean-square error (d−1)/d² times tan²(π/(L+2)).

**Prerequisites.** M03, M10, M15, M16, M19.

**Conceptual connection.** Converts local experiments into a global trace functional without spectral sampling error.

**Canonical sources.** [diagonal reduction](../science/DIAGONAL_REDUCTION.md); [trace estimator](../science/TRACE_ESTIMATOR.md); [worked examples](WORKED_EXAMPLES.md).

### M21 — Magnitude, confidence and fine-branch scaling

**Central question.** How does a bound on the complex average imply a real additive-error estimate, and what clock length suffices?

**Understanding target.** Apply the reverse triangle inequality, clipping to [0,1] and Markov's inequality on squared error. Since tan(π/(L+2)) = O(1/L), select L = O(max(1,1/(ε√d))) with a suitable constant; count (d−1)L calls, O(√d/ε) in the fine regime ε ≲ 1/√d. Independent complete repetitions and a median can amplify confidence.

**Prerequisites.** M10, M11, M12, M19, M20.

**Conceptual connection.** Turns centered variance into the operational fine-precision upper bound.

**Canonical sources.** [trace estimator](../science/TRACE_ESTIMATOR.md); [resource account](../science/RESOURCE_ACCOUNT.md).

### M22 — The coarse return experiment

**Central question.** What simpler forward-only estimator is useful at coarser precision?

**Understanding target.** Prepare a known maximally entangled pair, apply U once to one half, and project onto the original state to obtain Bernoulli probability |Tr U/d|². Derive the mean-square error bound for the square root of the empirical probability, including the p = 0 case.

**Prerequisites.** M02, M03, M04, M10, M12.

**Conceptual connection.** Gives the alternative O(ε⁻²) query branch without the d-slot state.

**Canonical sources.** [trace estimator](../science/TRACE_ESTIMATOR.md); [worked examples](WORKED_EXAMPLES.md).

### M23 — The explicit two-branch upper bound

**Central question.** What does combining the fine and coarse estimators establish, and what resource costs remain separate?

**Understanding target.** Compare the two regimes around ε ≍ d^(-1/2), including integer clock lengths. Report the baseline O(min(ε⁻²,√d/ε)) forward-query bound at constant success for d ≥ 2. Separate data width, preparation, routing, clocks, known-gate synthesis and classical arithmetic from forward queries.

**Prerequisites.** M11, M12, M14, M21, M22.

**Conceptual connection.** Establishes the unconditional baseline before attempting a very-fine-precision improvement.

**Canonical sources.** [model](../science/MODEL.md); [resource account](../science/RESOURCE_ACCOUNT.md); [trace estimator](../science/TRACE_ESTIMATOR.md).

### M24 — High-confidence coarse relative phases

**Central question.** Can the sine clock also approximate each individual relative phase to a prescribed circular accuracy?

**Understanding target.** Use the first moment to bound squared chord error by O(1/L²), convert it to a circular-error event and amplify confidence with a majority of nearby samples. With δ = √(ε/8), obtain simultaneous δ-accurate relative phases (including the exact reference phase zero) at cost O((d/δ) log d).

**Prerequisites.** M15, M16, M18, M21.

**Conceptual connection.** Makes a classical coarse spectral approximation without needing the much costlier ε-accurate learning of every phase.

**Canonical sources.** [coarse-to-fine correction, §1](../science/COARSE_TO_FINE.md).

### M25 — Taylor residuals and scalar corrections

**Central question.** Why can a δ-accurate coarse spectrum leave only a small, estimable linear correction?

**Understanding target.** Write each true relative phase modulo 2π as its coarse estimate plus an unknown real residual r_j in [−δ,δ]. Expand exp(i r_j) to first order; use the remainder bound |exp(ir_j)−1−ir_j| ≤ r_j²/2 to show average Taylor error ≤ δ²/2 = ε/16. Identify the real and imaginary correction weights −sin(φhat_j) and cos(φhat_j).

**Prerequisites.** M03, M20, M24.

**Conceptual connection.** Replaces high-precision learning of every phase by estimation of two real weighted spectral sums.

**Canonical sources.** [coarse-to-fine correction, §2](../science/COARSE_TO_FINE.md); [worked examples](WORKED_EXAMPLES.md).

### M26 — Signed digits and bounded phase blocks

**Central question.** How can a weighted residual sum be decomposed into physically accessible signed sums without phase wrapping?

**Understanding target.** Approximate each known weight by a finite signed binary expansion with digits in {−1,0,1}; bound the induced weighted residual error. Partition the non-reference slots into blocks of size at most floor(1/(4δ)), so any signed residual sum within a block has magnitude at most 1/4.

**Prerequisites.** M24, M25.

**Conceptual connection.** Ensures the residual phase of each measured block has a unique relevant real lift and that total digit-rounding error is controlled.

**Canonical sources.** [coarse-to-fine correction, §3](../science/COARSE_TO_FINE.md); [worked examples](WORKED_EXAMPLES.md).

### M27 — Compensated signed-block phase routing

**Central question.** How can a negative residual coefficient be implemented without calling an inverse unknown unitary?

**Understanding target.** For each positive digit, route to its slot on the active branch and reference on the alternative; reverse those two routes for a negative digit; omit zero digits. This creates a signed relative phase while the branches incur identical forward-query counts. Remove known coarse phases by a known compensation, then use a confidence-amplified clock on the block with requested circular error proportional to hε, where h is block size. Dividing by h produces the required normalized block precision.

**Prerequisites.** M15, M16, M24, M26.

**Conceptual connection.** Extracts a collective signed residual correction using ordinary forward queries with no inverse or phase-wrapping ambiguity on the good event.

**Canonical sources.** [coarse-to-fine correction, §4](../science/COARSE_TO_FINE.md); [worked examples](WORKED_EXAMPLES.md).

### M28 — Reconstructing the very-fine estimate

**Central question.** How do normalized block estimates combine to improve the high-precision query cost?

**Understanding target.** Weight each measured block by its fraction of the dimension and each digit by its binary place; bound errors by Taylor, digit truncation, block measurements, coarse confidence and known arithmetic. The number of blocks is O(1+dδ), each nonzero block/digit has query cost O(ε⁻¹ log(1/p)), and the soft bound is Õ(d/√ε+1/ε). Compare competing branches and include the logarithmic factors, ε ≤ 1/16 hypothesis and separate finite resource accounting. In the adaptive record, conditional guarantees hold for each hidden permutation and good coarse history; the posterior need not stay uniform.

**Prerequisites.** M15, M23, M24, M25, M26, M27.

**Conceptual connection.** Combines the block correction with the baseline options to give the improved very-fine regime without claiming an optimal overall dimension dependence.

**Canonical sources.** [coarse-to-fine correction, §§5–6](../science/COARSE_TO_FINE.md); [resource account](../science/RESOURCE_ACCOUNT.md).

### M29 — Prior bounds, lower bounds and scope

**Central question.** Which conclusions do not follow from these upper bounds?

**Understanding target.** Distinguish ordinary forward access from stronger controlled/inverse-oracle models; distinguish a trace-specific estimator from general amplitude estimation and arbitrary non-symmetric spectral queries. Compare inherited ingredients and prior bounds without claiming universal priority, and identify what the accuracy hybrid lower bound and cited dimension-dependent lower bound establish versus the remaining dimension-dependent gap.

**Prerequisites.** M04, M07, M15, M23, M28.

**Conceptual connection.** Keeps each result attached to its actual assumptions, resource measures and proved scope.

**Canonical sources.** [model](../science/MODEL.md); [limitations](../science/LIMITATIONS.md); [related work](../references/RELATED_WORK.md).

### M30 — The integrated forward-only trace-magnitude result

**Central question.** Why does the whole construction solve the stated problem without supplying a stronger oracle?

**Understanding target.** Reassemble the proof: basis-independent exterior-state preparation; one-call indexed routing; hidden-permutation analysis; relative sine-clock measurements; mean-centered phase averaging and magnitude stability; the coarse return branch; and the optional very-fine Taylor-correction branch with bounded signed-block phases. State the available query bounds, the associated conditions, other resources and open optimality questions.

**Prerequisites.** M12, M15, M23, M28, M29.

**Conceptual connection.** Relates the global result back to each mathematical and operational step, with the crucial no-inverse/no-controlled-U boundary intact.

**Canonical sources.** [scientific exposition](../science/README.md); [coarse-to-fine correction](../science/COARSE_TO_FINE.md); [bridge](CHILDS_BRIDGE.md); [worked examples](WORKED_EXAMPLES.md).
