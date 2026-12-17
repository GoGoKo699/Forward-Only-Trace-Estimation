# Forward-Only Trace Estimation

How accurately can we estimate a global spectral statistic of an arbitrary unknown unitary without its inverse or a controlled version?

For a fixed unknown unitary $`U`$ of known dimension $`d`$, the target is its normalized trace magnitude,

```math
\tau(U)=\frac{|\operatorname{Tr}U|}{d}.
```

The only unknown-operation access is an ordinary coherent forward call to $`U`$. Known gates, clean workspace, measurements and feed-forward are accounted for separately. The target is invariant under global phase, which the oracle cannot reveal.

## Results

For additive error $`\varepsilon`$ and success probability at least $`2/3`$, the main theorem proves the forward-query upper bound

```math
O\!\left(\min\left\{\frac{1}{\varepsilon^2},
                          \frac{\sqrt d}{\varepsilon}\right\}\right).
```

The fine branch uses a full antisymmetric state of $`d`$ registers. In any unknown eigenbasis, this state contains every eigenvector exactly once in each permutation component, including eigenvalue multiplicities. Known SWAP routing turns forward calls into relative-phase clocks. Debiasing the exact first Fourier moment gives conditionally independent, centered errors whose average has variance of order $`1/(dL^2)`$ for a clock making $`L`$ calls. A separate coarse branch estimates a Choi-state return probability.

A complementary adaptive coarse-to-fine algorithm proves

```math
O\!\left(\left(\frac{d}{\sqrt{\varepsilon}}+
                    \frac{1}{\varepsilon}\right)
          \log^2(2d/\varepsilon)\right)
```

for $`0<\varepsilon\le 1/16`$. The algorithm first estimates phases coarsely and then estimates bounded linear corrections by compensated scalar phase measurements. Taking the best of the three branches sharpens the bound at very fine precision.

A reusable result is the **exact diagonal reduction**: every ordinary-forward-query algorithm for a permutation-invariant spectral task, with a uniform guarantee on diagonal inputs and the same oracle interface, lifts to arbitrary unknown eigenbases with no additional oracle calls. The reduction adds known routing and a clean exterior register; it does not preserve gate complexity or width.

## Why it matters

Tang and Wright's [trace-specific discussion](https://arxiv.org/abs/2507.23787v2) records a previous upper bound of order $`\min\{d^2/\varepsilon,\varepsilon^{-2}\}`$. The main theorem improves that stated bound to a square-root dimension factor in the fine branch. Related works already establish relative-eigenphase routing, antisymmetric-state covariance, sine clocks and control removal; the project-specific contribution is how full multiplicity coverage and centered or compensated moment estimation compose. See the [targeted comparison](references/RELATED_WORK.md), including subsequent inverse-free amplitude estimation.

These are **query bounds**, not a generic amplitude-estimation result or an end-to-end speedup claim. The exterior register costs $`O(d\log d)`$ clean qubits, and its explicit known preparation costs $`O(d^2\log d)`$ ideal elementary gates. The intermediate-precision dimension dependence and sharper width tradeoffs remain open.

## Repository guide

- [Scientific account](science/README.md): model, diagonal reduction, exact estimator, explicit resource counts, coarse-to-fine proof and limits.
- [Learning route](learning/README.md): 30 linked milestones anchored in Andrew M. Childs's *Lecture Notes on Quantum Algorithms*, with a source bridge and worked examples.
- [Verification](verification/README.md): reproducible small-dimensional checks of the algebra, routing, finite-clock laws, confidence constants and adaptive arithmetic.
- [Related work](references/RELATED_WORK.md) and [bibliography](references/references.bib).
- [Machine-readable reading guide](llms.txt).

## Purpose

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
