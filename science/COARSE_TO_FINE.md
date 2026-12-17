# Coarse-to-fine spectral correction

The without-replacement estimator gives the explicit bound
`O(min{epsilon^(-2), sqrt(d)/epsilon})`. In the very-fine-precision regime,
a complementary adaptive construction uses fewer queries: estimate the
eigenphases only coarsely, then measure rounded scalar corrections to the
mean rather than estimating every eigenphase to final precision.

## Theorem (very-fine-precision branch)

For the same fixed, arbitrary unknown dimension-`d` unitary and ordinary
forward-call interface, with `d >= 2` and `0 < epsilon <= 1/16`, the trace
modulus can be estimated to additive error `epsilon` with success at least
`2/3` using

```math
Q=\widetilde O\!\left(\frac{d}{\sqrt{\varepsilon}}
                         +\frac{1}{\varepsilon}\right)
```

forward calls. The tilde suppresses logarithms of `d` and `1/epsilon`.
Neither controlled unknown `U` nor its inverse is required. Combining
independent available algorithms gives

```math
Q=O\!\left(\min\!\left\{\varepsilon^{-2},
      \frac{\sqrt d}{\varepsilon},
      \left(\frac{d}{\sqrt\varepsilon}
                       +\frac{1}{\varepsilon}\right)\log^2(2d/\varepsilon)
                    \right\}\right).
```

The new branch improves the displayed polynomial dependence in the regime
where `epsilon` is much smaller than `1/d` (subject to the logarithmic
overhead). It has soft-linear inverse-error scaling when
`epsilon <= d^(-2)`. This is a query bound, not a dimension-independent
gate or workspace bound, and the fine-precision query optimum is not proved.

## 1. Relative phase estimates with confidence

Use the same full exterior state and designate slot zero as the reference.
Conditional on a permutation of the eigenvectors in the data slots, write
their phases as $`\theta_j`$ and define
$`\varphi_j=\theta_j-\theta_0 \pmod{2\pi}`$. Thus $`\varphi_0=0`$ and
the desired modulus is that of the complex mean

```math
s=\frac{1}{d}\sum_{j=0}^{d-1} e^{i\varphi_j}.
```

A known controlled swap before and after an ordinary application to the
reference slot routes the call to slot `j` in one branch and to slot zero
in the other. The two branches acquire relative phase $`\varphi_j`$.

We use the finite sine-clock method: on values `t=0,...,L` prepare amplitudes

```math
\alpha_t=\sqrt{\frac{2}{L+2}}\sin\frac{(t+1)\pi}{L+2}.
```

Repeated relative routing with the active branch conditioned on `t >= k`
for `k=1,...,L` produces the phase $`e^{it\varphi_j}`$ on clock label `t`,
up to a scalar on that permutation. A Fourier readout on a grid of size
at least `L+2` gives an angle `v`. The first-moment identity is

```math
\mathbb E e^{iv}=\cos\!\left(\frac{\pi}{L+2}\right)e^{i\varphi_j}.
```

In particular,

```math
\mathbb E\left|e^{iv}-e^{i\varphi_j}\right|^2
  =2\left(1-\cos\frac{\pi}{L+2}\right)
  \le \frac{\pi^2}{(L+2)^2}.
```

A circular error larger than `eta/3`, where `0 < eta <= 1`, implies a
chord error at least $`2\eta/(3\pi)`$.
Taking `L=ceil(16 pi^2/eta)` makes the failure probability smaller
than `1/8` by Markov's inequality. Repeat independently with the smallest odd
`R >= 8 log(1/p)` (natural logarithm) to make the probability that at
least half fail at most `p`, by Hoeffding's inequality. A circular robust estimate is
obtained by choosing any sample whose circular ball of radius `2 eta/3`
contains strictly more than half the samples. If a strict majority were
within `eta/3` of the true phase, such a sample exists and its ball
intersects the good majority, so its error is at most `eta`.
If no such sample exists, choose any grid outcome. We therefore obtain
circular error at most `eta` with failure at most `p` at cost
`O(eta^(-1) log(1/p))` relative routing steps.

Coarse estimates use
$`\delta=\sqrt{\varepsilon/8}`$. For each non-reference slot estimate
$`\widehat\varphi_j`$ to circular error `delta`, with failure probability
at most `1/(24d)`. Take $`\widehat\varphi_0=0`$ exactly.
The joint coarse step fails with probability at most `1/24`.
On its good event choose the mathematical residual

```math
r_j\in[-\delta,\delta],\qquad
e^{i\varphi_j}=e^{i(\widehat\varphi_j+r_j)},\qquad r_0=0.
```

The residual need not be known to the algorithm; the choice exists
because the estimates are circular. The coarse query cost is
`O(d delta^(-1) log(24d))`.

## 2. Local Taylor expansion

Let

```math
s_0=\frac1d\sum_j e^{i\widehat\varphi_j},
\qquad
s_1=\frac1d\sum_j i e^{i\widehat\varphi_j}r_j.
```

Because $`|e^{ir}-1-ir|\le r^2/2`$ for real `r`, on the coarse good event

```math
|s-s_0-s_1|\le \frac{1}{2d}\sum_j r_j^2
               \le\frac{\delta^2}{2}=\frac{\varepsilon}{16}.
```

It remains to estimate the real and imaginary parts of `s_1`.
For each of the two parts we must estimate a real scalar

```math
T(w)=\frac1d\sum_j w_j r_j,\qquad
w_j\in[-1,1],
```

where the weights are now classically known:
`w_j = -sin(phi_hat_j)` or `w_j = cos(phi_hat_j)`.

## 3. Signed digits and short blocks

Take

```math
B=\max\left\{1,
       \left\lceil\log_2(32\delta/\varepsilon)\right\rceil\right\}.
```

Approximate each `w_j` to within `2^(-B)` by a clipped rational
in `[-1,1]` and truncate its signed binary representation after digit
`B`. (Digit zero is included to represent exactly positive or negative
one.) This produces digits $`q_{j,\ell}\in\{-1,0,1\}`$ such that

```math
\widetilde w_j=\sum_{\ell=0}^{B}2^{-\ell}q_{j,\ell},
\qquad |w_j-\widetilde w_j|\le 2^{1-B}.
```

Consequently the error in the weighted residual average is at most
$`2^{1-B}\delta\le \varepsilon/16`$. This also accounts for finite
weight arithmetic; no exact transcendental comparisons at digit boundaries
are necessary.

Partition the `d-1` non-reference slots into blocks of size at most

```math
G=\left\lfloor\frac{1}{4\delta}\right\rfloor\ge1.
```

There are `P=ceil((d-1)/G)=O(1+d delta)` blocks.
For a block `H` of actual size `h` and digit `ell`, define

```math
\Phi_{H,\ell}=\sum_{j\in H}q_{j,\ell}r_j,
\qquad
|\Phi_{H,\ell}|\le h\delta\le\tfrac14.
```

The last inequality is why short blocks are needed: a sum of individually
small residual phases need not be small across the entire dimension.
Here a single principal representative of the measured angle determines
the actual real sum, with no aliasing on the good event.

## 4. Measuring the signed block phase with forward calls

For each nonzero digit `q_{j,ell}`, perform one ordinary application to
the reference slot preceded and followed by the same controlled swap with
slot `j`.

- If the digit is `+1`, route to slot `j` in the active branch and to
  the reference slot in the inactive branch.
- If the digit is `-1`, route to the reference slot in the active branch
  and to slot `j` in the inactive branch.
- If the digit is zero, omit the call.

Both branches make exactly the same number of ordinary queries. In a
fixed eigenvector permutation, the ratio of their phases is
$`\exp(i\sum_{j\in H}q_{j,\ell}\varphi_j)`$. A *known* active-branch
phase compensation by
$`-\sum_{j\in H}q_{j,\ell}\widehat\varphi_j`$
changes this ratio into $`e^{i\Phi_{H,\ell}}`$.
Thus one relative-routing step for this block phase uses at most `h`
forward calls, with all unknown gates applied unconditionally.
The compensated phase is known from the coarse Fourier-grid outputs.

Apply the confidence-amplified sine-clock method of Section 1 to this
block step, setting requested circular error to
`eta = h epsilon/32`. At clock value `t`, each of the `L` steps uses
the active route iff `t >= k` in step `k`.
The accumulated compensation can equivalently be made by multiplying
the clock by the known phase
$`\exp(-it\sum_j q_{j,\ell}\widehat\varphi_j)`$.
Since `eta < 1/4` and the true residual phase lies in `[-1/4,1/4]`,
a successful estimate has no principal-argument ambiguity. Divide it
by `h` to estimate $`\Phi_{H,\ell}/h`$ to error `epsilon/32`.

For a zero block of digits there is no measurement to make; its phase
is known to be zero. Otherwise, the query cost per block/digit is

```math
O\!\left(h\frac{1}{h\varepsilon}\log(1/p)\right)
       =O\!\left(\varepsilon^{-1}\log(1/p)\right).
```

## 5. Reconstruction and success probability

For both real and imaginary components perform at most
`K=2 P (B+1)` block estimates, each with conditional failure probability
at most `1/(24K)`. Conditional on the coarse good event, the joint
failure probability is at most `1/24` by the union bound. Denote the
estimate of the normalized block phase by `t_hat_(H,ell)`. Compute

```math
\widehat T(w)=\sum_H\frac{|H|}{d}
                 \sum_{\ell=0}^B 2^{-\ell}\widehat t_{H,\ell}.
```

Using the fact that the block weights sum to `(d-1)/d <= 1` and the
digit weights sum to less than two, the error from the block estimates
is at most `epsilon/16`. The digit approximation contributes at most
another `epsilon/16`. Thus
$`|\widehat T(w)-T(w)|\le\varepsilon/8`$ for each component and the
complex correction error is at most $`\sqrt2\varepsilon/8`$.
Compute `s_0` to complex error `epsilon/16`, combine it with the two
estimated corrections, and output the modulus clipped to `[0,1]`
(with scalar arithmetic error at most `epsilon/16`).
On the joint good event the error is smaller than `epsilon/2`,
by modulus Lipschitz continuity, leaving spare room in the error
budget. The good event has probability at least `11/12` in the exact
known-gate model, uniformly over all eigenvector permutations.

Although the same exterior register is reused, this argument does not
assume that its measured conditional state is still uniform over
permutations. Each routed unknown call leaves every eigenvector-product
slot ket unchanged, multiplying it by its corresponding clock-dependent
scalar. All other operations act on clocks and classical/known work
registers. The probability law of the complete adaptive classical record
is therefore the uniform mixture of its laws conditional on the
initial orthogonal permutation kets. Measurement histories may change
posterior permutation weights but cannot invalidate a conditional success
bound that holds for every permutation and every good coarse history.
This applies when eigenvalues repeat: orthogonality is of eigenvectors,
not of phases. No unknown eigenbasis or eigenvalue separation is required.

## 6. Costs and model boundaries

The coarse step costs `O((d/delta) log(24d))` forward calls. The
correction costs

```math
O\!\left(\frac{P(B+1)}{\varepsilon}\log(24K)\right)
 =O\!\left(\left(\frac d{\sqrt\varepsilon}+\frac1\varepsilon\right)
             \log^2(2d/\varepsilon)\right).
```

This proves the claimed soft bound, because the same expression bounds
the coarse cost. The query budget is a worst-case budget; it does not
depend on unobserved success events. There is no postselection.

A direct known-gate realization uses the full exterior preparation,
and each individual routed call has a known comparison and a known
controlled swap of registers of size `ceil(log2(d))`. The comparison
acts on clocks of width `O(log(1/epsilon))` and can be uncomputed.
A length-`L+1` sine state has an explicit amplitude-table preparation
with `O(L polylog(L))` known rotations and gates (for example, binary
conditional rotations). A Fourier grid of power-of-two size
`M >= L+2` uses `O(log^2 M)` known gates. The phase compensation is
a product of known phase rotations on the clock bits. A conservative
total known-gate bound is

```math
O\!\left(d^2\,\operatorname{polylog}(d)
     + Q\,\operatorname{polylog}(d/\varepsilon)\right)
```

in the arbitrary known-rotation model, where `Q` is the total forward-call
budget. Skip all-zero blocks so each prepared clock has at least one
forward call per sine-clock step. The classical records include the
coarse grid outputs and at most `K` block estimates (and their
confidence-repetition samples); they are polynomial in `d` and
`log(1/epsilon)`, as is the digit/weight arithmetic. Preparing the known sine-state
rotation tables to synthesis precision uses an additional conservative
`O(Q polylog(d/epsilon))` classical arithmetic budget: each table
has size linear in its clock length, and nonzero blocks use a
forward call at every clock step. Known rotations and
known classical data are not free unknown-state preparations.

Clocks and scratch registers can be reused after measurement, giving
coherent width `O(d log d + log(1/epsilon))` (plus classical records).
For finite-gate synthesis, fix a deterministic upper bound on the total
known elementary gate count `G_tot` across all histories. Approximate
each known gate in operator norm to `O(1/G_tot)` with a sufficiently
small constant. A hybrid bound, valid also for adaptively selected
known gates and intermediate measurements, bounds the change in total
output law by an arbitrarily small fixed constant, for instance
`1/12`. The ideal uniform success guarantee `11/12` therefore remains
above `2/3`. A standard universal finite gate set adds a polylogarithmic
synthesis overhead to known-gate counts. The unknown forward calls remain
exact, as stipulated by the model; no robustness claim for noisy unknown
calls is made.

This adaptive branch does not supersede the low-precision inverse-free
lower bound or prove the best dimension dependence at intermediate
precision. Its mechanism is a local scalar functional correction with
phase wrapping controlled by blocks; it should not be inferred to apply
to arbitrary state-dependent amplitude estimation.
