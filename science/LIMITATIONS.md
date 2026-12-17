# Prior bounds, significance and limits

This result is a trace-specific forward-query algorithm plus an exact diagonal reduction for permutation-invariant spectral tasks. It should not be read as a new general amplitude-estimation algorithm.

## Query comparison

Tang and Wright, [*Amplitude amplification and estimation require inverses*](https://arxiv.org/abs/2507.23787), discuss normalized trace magnitude in their proof overview and discussion (v2, Section 1.2). Their stated previously known trace-specific forward-query upper bound is $`O(\min\{d^2/\varepsilon,1/\varepsilon^2\})`$, and their lower bound is $`\Omega(\min\{d,1/\varepsilon^2\})`$. The trace theorem here improves that stated trace-specific upper bound to $`O(\min\{\sqrt d/\varepsilon,1/\varepsilon^2\})`$.

The later preprint by Chen, [*Inverse-free quantum state estimation with Heisenberg scaling*](https://arxiv.org/abs/2510.25750), already improves generic inverse-free amplitude estimation to a dimension-dependent bound and explicitly discusses the earlier conjecture. Its abstract gives the generic amplitude-estimation bound $`O(\min\{D^{3/2}/\varepsilon,1/\varepsilon^2\})`$ for underlying dimension $`D`$. Applying that generic theorem directly to the trace-return experiment by viewing $`U\otimes I`$ as an unknown operator on a $`d^2`$-dimensional space would yield a fine dependence $`d^3/\varepsilon`$, and is not an improvement on the trace-specific baseline. We therefore do not say that our work is the first counterexample to an inverse-free conjecture, solves generic amplitude estimation, or establishes priority against every possible specialization of prior results.

For spectrum learning, Haah, Kothari, O'Donnell and Tang, [*Query-optimal estimation of unitary channels in diamond distance*](https://arxiv.org/abs/2302.14066), Appendix B, give a control-free relative eigenphase measurement using known SWAP routing. This is a relevant inherited ingredient, as are ordinary Fourier phase estimation, the sine clock and the determinant/exterior-power identity. The Appendix B eigenphase-set guarantee is a Hausdorff approximation up to a common phase; it does not retain all eigenvalue multiplicities as required for computing this trace. Our exterior state instead includes all multiplicities, and debiasing the first moment gives an average with exactly controlled variance. The tasks and workspace models differ, so direct domination of their spectrum-learning algorithm is not claimed.

The new mechanism is the combination of spectrum-complete exterior initialization, an exact arbitrary-to-diagonal oracle simulation, and mean-centered moment estimation. Its consequence is the proved fine-precision dimension exponent for this global spectral statistic. A [coarse-to-fine correction](COARSE_TO_FINE.md) further improves the soft query dependence at very fine precision through compensated block estimates of a scalar functional. See the [reduction](DIAGONAL_REDUCTION.md) and [estimator theorem](TRACE_ESTIMATOR.md) for the details rather than interpreting bibliographic comparison alone as a proof of novelty.

## Elementary accuracy lower bound

In addition to the cited inverse-free lower bound, a direct hybrid argument gives a useful accuracy dependence in the fine regime for every $`d\ge2`$. Let $`a=\lfloor d/2\rfloor`$ and choose diagonal input unitaries with $`a`$ eigenvalues $`e^{i\theta}`$, $`a`$ eigenvalues $`e^{-i\theta}`$, and the remaining $`d-2a`$ eigenvalues equal to one. For $`\theta\in[\pi/4,3\pi/8]`$ their normalized trace magnitude is positive and is

```math
f(\theta)=\frac{2a\cos\theta+d-2a}{d}.
```

It has derivative of magnitude at least $`(2/3)\sin(\pi/4)`$, since $`2a/d\ge2/3`$. For $`0<\varepsilon\le\pi/40`$, compare $`\theta_0=\pi/4`$ and $`\theta_1=\pi/4+5\varepsilon`$, which stay in the interval. The trace magnitudes differ by more than $`2\varepsilon`$, while the two oracle unitaries differ in operator norm by at most $`5\varepsilon`$. Any estimator succeeding with probability $`2/3`$ on both inputs distinguishes them with that probability by thresholding between their two values.

After $`q`$ queries the output total variation distance of any strategy is at most $`q\|U_0-U_1\|\le5q\varepsilon`$, by telescoping their oracle channels in half-diamond distance (adaptive operations and ancillas do not increase this bound). Distinguishing with probability at least $`2/3`$ on both requires total variation at least $`1/3`$. Thus $`q\ge1/(15\varepsilon)`$ in this range. This elementary precision lower bound holds even for the diagonal family and does not settle the additional dimension factor.

Combining the available accuracy and dimensional lower bounds provides, in their applicable regimes, a gap between the upper and lower bounds at fine precision. In the coarse regime covered by the cited Tang–Wright lower bound, independent return testing has the corresponding $`\varepsilon^{-2}`$ scaling. The precise high-precision dependence on $`d`$ remains open; we make neither a matching lower-bound nor a universal optimality claim for the fine procedure. The added adaptive bound is near the elementary inverse-accuracy lower bound up to logarithmic overhead when $`\varepsilon\le d^{-2}`$, but there is no proven optimal dimension dependence at intermediate precision.

## Scope checklist

- The same unknown *unitary* channel is fixed and supplied coherently across the entire run. Arbitrary channels, time-dependent oracle drift, and independently refreshed random unitaries do not support the eigenbasis conditioning argument.
- Ordinary forward queries only: known controlled routing is charged and performed on distinguishable data registers. Neither the unknown controlled operation nor its inverse is invoked.
- The target is the trace **magnitude**. The phase-relative intermediate estimator is not a globally referenced complex trace estimate.
- The exterior initialization is paid and the fine branch requires $`O(d\log d)`$ coherent workspace. This can be substantial; the theorem is not a low-purity or low-width result.
- The stated finite-precision guarantee controls synthesis of known gates and classical arithmetic, assuming exact coherent calls to the unknown oracle. Constant unknown-oracle noise, state drift and a fault-tolerant hardware demonstration are outside the proved scope.
- A matching fine-precision lower bound, tighter workspace/query tradeoff, and sharper implementations of exterior initialization remain natural questions.

These limitations keep the contribution focused on its established constructive mechanism. They do not alter the proof of the stated query improvement.
