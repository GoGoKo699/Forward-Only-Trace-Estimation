# Worked examples

The examples below specialize the [diagonal reduction](../science/DIAGONAL_REDUCTION.md) and [trace estimator](../science/TRACE_ESTIMATOR.md). Here d is the dimension, phases are measured in radians, and r = |Tr U|/d. In all examples the unknown oracle is ordinary forward U. A chosen eigenbasis is an analytic device, not additional experimental access.

## 1. Two slots: exact coverage and routing (M13–M15)

For d = 2 the data state is

```math
|A_2\rangle = \frac{|0\rangle|1\rangle-|1\rangle|0\rangle}{\sqrt{2}}.
```

It can be prepared without involving U: put the two labels into a uniform superposition of the two orderings and give the exchanged branch a minus sign. For arbitrary orthonormal eigenvectors v₀, v₁ of U, the same state, up to one common phase, is

```math
\frac{|v_0\rangle|v_1\rangle-|v_1\rangle|v_0\rangle}{\sqrt{2}}.
```

To see the basis change explicitly, let the columns of V be v₀ and v₁. The action of V tensor V on A₂ gives det(V) A₂: expanding the two terms cancels the coefficients of |0,0⟩ and |1,1⟩, and leaves the determinant as the coefficient of |0,1⟩ minus |1,0⟩. Thus preparation in the computational basis already suffices for an unknown V.

Suppose the two eigenvalues are λ₀ and λ₁ and an index qubit is in a|0⟩ + b|1⟩. On the product branch |v₀⟩|v₁⟩:

1. Swap data slots if the index is 1.
2. Apply U once, unconditionally, to physical slot 0.
3. Repeat the same conditional swap.

The index and data become

```math
(a\lambda_0|0\rangle+b\lambda_1|1\rangle)|v_0\rangle|v_1\rangle;
```

on the reversed branch they become

```math
(a\lambda_1|0\rangle+b\lambda_0|1\rangle)|v_1\rangle|v_0\rangle.
```

These branches are orthogonal. After discarding data, the index sees an equal mixture of the two diagonal phase oracles with their respective fixed slot orderings. The state covers the whole spectrum even if λ₀ = λ₁. There is no controlled unknown U in the circuit: the conditional operations are only the known swaps.

## 2. A finite sine clock: two queries and four outcomes (M16–M19)

Choose a reference slot with eigenvalue exp(iθ_ref) and a second slot with phase difference φ = π/2. We can analyze a fixed hidden slot permutation in this way without knowing it experimentally.

Take L = 2 calls and a Fourier dimension M = 4. The populated clock labels are 0, 1, 2 with amplitudes

```math
(\alpha_0,\alpha_1,\alpha_2)
= \left(\tfrac12,\tfrac1{\sqrt2},\tfrac12\right),
\qquad
\sum_{t=0}^{2}\alpha_t^2=1.
```

During call k, route to the second slot exactly when the clock t ≥ k, with the reference slot as the alternative. Undo the known routing after each call. The three clock components consequently receive, respectively, zero, one and two calls on the second slot. All three components receive exactly two calls in total. Removing the irrelevant common phase exp(2iθ_ref), the clock state is

```math
\tfrac12|0\rangle + \tfrac{i}{\sqrt2}|1\rangle
-\tfrac12|2\rangle + 0|3\rangle.
```

Use the inverse Fourier transform convention whose y amplitude is one half times the sum of the clock amplitudes multiplied by exp(−2πity/4). The outcome probabilities are:

| y | Phase outcome | Probability |
|---|---|---|
| 0 | 0 | 1/8 |
| 1 | π/2 | (1 + 1/√2)²/4 |
| 2 | π | 1/8 |
| 3 | 3π/2 | (1 − 1/√2)²/4 |

The probabilities sum to 1. For the unit-circle random variable Z = exp(2πiy/4), its first moment is

```math
\mathbb E Z = p_0 + ip_1-p_2-ip_3
= \frac{i}{\sqrt 2}.
```

Independently, the adjacent-amplitude overlap is

```math
c=\alpha_0\alpha_1+\alpha_1\alpha_2
=\frac1{\sqrt 2}=\cos(\pi/4).
```

Hence E Z = c exp(iφ). Debiasing gives X = Z/c. Its expectation is i, while |X|² = 2 for each outcome, so its complex variance is

```math
\mathbb E|X-i|^2 = 2-1=1.
```

The estimator need not give an accurate phase angle on every shot. It is the calibrated complex mean and its variance that matter.

### Why there is no wraparound term

In this example the discrete Fourier sum retaining indices separated by one modulo 4 retains pairs of adjacent populated labels (0,1) and (1,2). The potential pair involving label 3 contributes zero. In the general clock, M ≥ L+2 leaves at least one unpopulated label, yielding the same adjacent-pair identity instead of adding a spurious cyclic boundary term.

## 3. Three-dimensional trace: exact conditional mean and variance (M20–M21)

Consider eigenvalues (1,i,−1), for which the normalized trace is i/3, so r = 1/3. Analyze one permutation branch with reference value 1. The two non-reference phases are π/2 and π.

Run the L = 2, M = 4 experiment from Example 2 independently for each non-reference slot. For the first phase the debiased sample X₁ has expectation i; for the second, X₂ has expectation −1. Each has complex variance 1. Conditional on the fixed permutation they are independent, because every experiment preserves its product-eigenbasis data branch and uses a fresh clock.

With

```math
A=\frac{1+X_1+X_2}{3},
```

the exact conditional mean is i/3 and the exact conditional mean squared complex error equals

```math
\mathbb E|A-i/3|^2=\frac{1+1}{9}=\frac29.
```

As a sample realization, suppose the outcomes are y₁=1 and y₂=2. Then X₁=i√2 and X₂=−√2, and

```math
A=\frac{1-\sqrt{2}+i\sqrt{2}}3,
\qquad
|A|=\frac{\sqrt{5-2\sqrt 2}}3\approx 0.491.
```

A sample magnitude is not generally unbiased. Its absolute error relative to 1/3 is bounded by the corresponding complex error, and clipping a sample estimate to [0,1] cannot worsen the error.

A different hidden reference rotates the conditional target by exp(−iθ_ref), which does not change its magnitude and leaves the conditional variance bound unchanged.

The fine experiment used (3−1) × 2 = 4 forward queries, plus known routing, state-preparation, clock and measurement operations. The relatively large error for these small clock parameters is expected; this is an illustration, not a guarantee that four queries suffice for arbitrary ε.

## 4. The coarse return probability (M22–M23)

Take d = 2 and eigenvalues 1 and exp(iπ/3). The trace magnitude divided by d is √3/2. Prepare the known two-slot maximally entangled ket

```math
|\Phi_2\rangle=\frac{|0,0\rangle+|1,1\rangle}{\sqrt2}.
```

After invoking U once on the first slot, the return amplitude is

```math
\langle \Phi_2|(U\otimes I)|\Phi_2\rangle
=\frac{\operatorname{Tr}U}{2}.
```

The equality holds in the computational basis regardless of U's eigenbasis. Projecting onto the original known state gives a Bernoulli success with probability p = 3/4.

For example, 75 returns in 100 independent trials give empirical p = 0.75 and a square-root estimate √0.75 ≈ 0.866. The actual return count is random; we chose this realization only to show the calculation.

For m independent trials with empirical fraction P, if p > 0,

```math
(\sqrt P-\sqrt p)^2
=\frac{(P-p)^2}{(\sqrt P+\sqrt p)^2}
\leq \frac{(P-p)^2}{p}.
```

Taking expectations gives mean-square error at most (1−p)/m ≤ 1/m. For p=0, every trial returns failure and the estimate is exactly zero. Thus m proportional to ε⁻² gives the required constant success using exactly m ordinary U invocations. No coherent amplitude amplification or controlled-U is needed.

## 5. A signed correction block (M25–M28)

Take d = 4 and target ε = 1/32, so δ = √(ε/8) = 1/16 and the allowed block size floor(1/(4δ)) is 4. Conditional on a good coarse history, suppose the relative-phase estimates and their mathematical residuals are:

| Slot j | Coarse phase | Residual r_j |
|---|---|---|
| 0 (reference) | 0 | 0 |
| 1 | −π/2 | 1/32 |
| 2 | π/2 | −1/32 |
| 3 | 0 | 1/64 |

All residuals are within δ; the algorithm knows the coarse phases but **not** the residual column. We specify it here to check a concrete instance of a block measurement. The three non-reference slots fit in one block of size h = 3.

The coarse complex mean s₀ is (1−i+i+1)/4 = 1/2. Its first-order correction has real weights (0,+1,−1,0) and imaginary weights (+1,0,0,+1). Thus the underlying scalar corrections are

```math
T_{\mathrm{real}}=\frac{r_1-r_2}{4}=\frac1{64},
\qquad T_{\mathrm{imag}}=\frac{r_3}{4}=\frac1{256}.
```

The reference residual is always exactly zero. These weights already have a single signed binary digit, so truncation is exact in this special example.

To measure the real correction, use two unconditional queries per relative block step:

- For the +1 digit, route to slot 1 on the active branch, and reference on the other branch.
- For the −1 digit, route to reference on the active branch, and slot 2 on the other branch.

No query is made for zero digits. The unknown phase ratio is the exponential of i times

```math
\varphi_1-\varphi_2
= -\pi + \frac1{16}.
```

A known active-branch compensation of +π leaves block phase 1/16, exactly the difference r₁−r₂. This small residual has no principal-argument ambiguity. The sine clock measures the compensated block phase to circular precision η = hε/32 = 3/1024 on its confidence event. Divide that estimated angle by h, then weight by h/d, giving a real correction estimate with error at most η/d = 3/4096 relative to 1/64. The imaginary correction can be measured similarly with just the +1 digit for slot 3 (the reference contributes zero), leaving residual phase 1/64.

With exact residual correction for illustration, the first-order complex approximation is

```math
s_0+s_1=\frac12+\frac1{64}+\frac{i}{256}.
```

The Taylor remainder in this instance is bounded by

```math
\frac{r_1^2+r_2^2+r_3^2}{2d}
=\frac9{32768},
```

which is below ε/16. The actual procedure substitutes measured block estimates, adds their errors in the reconstruction, and takes the clipped magnitude. Negative digits therefore require no inverse oracle: only the direction of known routing is changed. This four-slot example illustrates the correction mechanism, not the asymptotic regime in which the correction branch is preferable.

## Connecting the examples

Example 1 demonstrates basis-independent coverage and the legal oracle interface; Example 2 calculates the phase estimator's exact first moment and variance; Example 3 shows how the variance adds across spectral slots; Example 4 gives the complementary coarse branch; and Example 5 shows how a signed residual correction is measured with forward routing alone. The [resource account](../science/RESOURCE_ACCOUNT.md), [coarse-to-fine correction](../science/COARSE_TO_FINE.md) and [limitations](../science/LIMITATIONS.md) explain the combined upper bounds and what they do not claim.
