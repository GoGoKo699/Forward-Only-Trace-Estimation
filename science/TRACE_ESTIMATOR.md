# Forward-only normalized trace estimator

## 1. Fine branch: clock preparation and routing

Take the exterior data state from the [diagonal reduction](DIAGONAL_REDUCTION.md) and choose slot zero as the phase reference. For every other slot $`j`$, execute the following protocol with a fresh clock register. Let $`L\ge 1`$ be an integer and let $`M`$ be any power of two at least $`L+2`$. Initialize the $`M`$-dimensional clock in the known, real sine state

```math
|\alpha\rangle=\sum_{t=0}^L\alpha_t|t\rangle,\qquad
\alpha_t=\sqrt{\frac2{L+2}}\sin\!\left(\frac{(t+1)\pi}{L+2}\right).
```

The amplitudes for $`t>L`$ are zero. Their squares sum to one by the finite sine orthogonality identity.

For $`k=1,\ldots,L`$, compute the known clock predicate $`t\ge k`$, exchange slot zero with slot $`j`$ if that predicate is true, apply an ordinary forward call on slot zero, then undo the exchange and predicate. Every branch includes exactly $`L`$ calls: on clock label $`t`$, a total of $`t`$ calls are routed to slot $`j`$ and $`L-t`$ to slot zero.

In a fixed product eigenvector assignment $`\pi`$ the data slots are unchanged. Up to the scalar factor $`e^{iL\theta_{\pi(0)}}`$, the resulting clock state is

```math
\sum_{t=0}^L\alpha_t e^{it\phi_j}|t\rangle,
\qquad \phi_j=\theta_{\pi(j)}-\theta_{\pi(0)}.
```

Measure the clock after the inverse discrete Fourier transform, whose matrix element from $`t`$ to $`y`$ is $`M^{-1/2}e^{-2\pi iyt/M}`$. If the measured integer is $`y`$, set $`\widehat\phi_j=2\pi y/M`$. Discard the clock and reuse the clock workspace for the next slot.

## 2. Exact debiasing

Write $`Z_j=e^{i\widehat\phi_j}`$. Conditioned on the eigenvector assignment, the outcome law and its first moment are

```math
\begin{aligned}
P_j(y\mid\pi)&=\frac1M
  \left|\sum_{t=0}^L\alpha_t e^{it\phi_j-2\pi iyt/M}\right|^2,\\
\mathbb E[Z_j\mid\pi]
 &=\sum_{t,u=0}^L\alpha_t\alpha_u e^{i(t-u)\phi_j}
    \frac1M\sum_{y=0}^{M-1}e^{2\pi iy(1-t+u)/M}.
\end{aligned}
```

The inner finite sum vanishes unless $`t-u\equiv1\pmod M`$. Since $`M\ge L+2`$, only $`t-u=1`$ survives. In particular there is no wrap-around term. Thus

```math
\mathbb E[Z_j\mid\pi]=c_L e^{i\phi_j},\qquad
c_L=\sum_{t=0}^{L-1}\alpha_t\alpha_{t+1}
    =\cos\!\left(\frac{\pi}{L+2}\right).
```

To check the last equality, put $`\alpha_{-1}=\alpha_{L+1}=0`$. The sine recurrence is

```math
\frac{\alpha_{t-1}+\alpha_{t+1}}2
      =\cos\!\left(\frac\pi{L+2}\right)\alpha_t.
```

Multiply by $`\alpha_t`$ and sum over $`t`$.

There is a precise optimality property **within this clock-moment construction**, not a general phase-estimation lower bound. For any normalized complex amplitudes $`a_0,\ldots,a_L`$,

```math
\left|\sum_{t=0}^{L-1}a_{t+1}\overline{a_t}\right|
\le\sum_{t=0}^{L-1}|a_t|\,|a_{t+1}|
\le\cos\!\left(\frac\pi{L+2}\right).
```

The second inequality is the largest eigenvalue of the path matrix with off-diagonal entries one half, obtained from its sine eigenvectors. The real positive sine state attains the bound. This explains the selected clock shape.

Define the complex random variable

```math
X_j=Z_j/c_L.
```

Because $`|Z_j|=1`$ on every outcome and $`c_L>0`$, it has exactly

```math
\begin{aligned}
\mathbb E[X_j\mid\pi]&= e^{i\phi_j},\\
\mathbb E\bigl[|X_j-e^{i\phi_j}|^2\mid\pi\bigr]
   &=c_L^{-2}-1=\tan^2\!\left(\frac\pi{L+2}\right).
\end{aligned}
```

The debiasing is important: simply averaging the measured phases or uncorrected moments need not have this centered-error property.

## 3. Average all eigenvalues, counting each exactly once

The same data slots participate in every clock measurement; this does not make the errors independent unconditionally. However, **conditional on each mathematical eigenvector assignment**, the output law of all clock measurements factors. To see this, imagine preparing all clocks separately without intermediate measurement: for each assignment the routed calls only supply scalar phases to the respective independent clock, leave the data assignment intact, and produce a tensor product of the individual clock states. Tracing the orthogonal data assignments makes the joint distribution the uniform permutation mixture of those product laws. Sequential measurement and reuse of disposable clock workspace give the same joint statistics by the instrument version of the [reduction](DIAGONAL_REDUCTION.md). No unknown eigenvector is copied or measured.

Form

```math
\widehat s=\frac{1+\sum_{j=1}^{d-1}X_j}{d}.
```

The noiseless contribution one is the reference slot itself. For every fixed assignment,

```math
s_\pi=\mathbb E[\widehat s\mid\pi]
 =e^{-i\theta_{\pi(0)}}\frac{\operatorname{Tr}U}{d}.
```

Every eigenvector, including those with repeated eigenvalues, occurs once in this sum. There is no random omission or oversampling of an eigenvalue multiplicity. Conditional independence and centering imply the exact mean-square identity

```math
\mathbb E\bigl[|\widehat s-s_\pi|^2\mid\pi\bigr]
 =\frac{d-1}{d^2}\tan^2\!\left(\frac\pi{L+2}\right).
```

All cross terms vanish. Return the ideal real estimator

```math
T=\min\{1,|\widehat s|\}.
```

The modulus is 1-Lipschitz in the complex-plane distance, and clipping to $`[0,1]`$ can only improve its error to $`\tau(U)`$. Since $`|s_\pi|=\tau(U)`$ for every assignment, averaging the conditional bound proves a uniform (not ensemble-average over input unitaries) risk guarantee,

```math
\mathbb E[(T-\tau(U))^2]
\le \frac{d-1}{d^2}\tan^2\!\left(\frac\pi{L+2}\right).
```

The right hand side is $`O(1/(d L^2))`$. The missing phase reference is harmless precisely because the target is a magnitude.

## 4. Fine precision and success probability

For $`L\ge1`$, set $`x=\pi/(L+2)\le\pi/3`$. Using $`\sin x\le x`$ and $`\cos x\ge1/2`$ gives $`\tan x\le2x`$. Hence the squared error bound is at most

```math
\frac{4\pi^2}{d(L+2)^2}.
```

In the regime $`\varepsilon\sqrt d\le1`$, take $`L=\lceil8\pi/(\varepsilon\sqrt d)\rceil`$. The mean-square error is then at most $`\varepsilon^2/16`$. Markov's inequality on the squared error gives probability at least $`3/4`$ that the ideal estimator is within $`\varepsilon/2`$. The exact number of forward calls in this branch is

```math
(d-1)L\le 8\pi\sqrt d/\varepsilon+d-1
             =O(\sqrt d/\varepsilon),
```

where the last inequality uses the regime boundary. No oracle is called by the exterior initialization or the clock preparations. The [finite resource account](RESOURCE_ACCOUNT.md) allocates the remaining error and sampling probability to synthesis and arithmetic.

## 5. Coarse branch: one forward call per Bernoulli trial

Let

```math
|\Phi_d\rangle=d^{-1/2}\sum_{x=0}^{d-1}|x\rangle|x\rangle.
```

Prepare this known state, call $`U`$ on one register, and test whether the pair has returned to $`|\Phi_d\rangle`$ by undoing the **known** preparation and measuring. The all-zero event in that basis has probability

```math
p=|\langle\Phi_d|(U\otimes I)|\Phi_d\rangle|^2
  =\tau(U)^2.
```

Every independent trial uses one ordinary forward call. For $`m`$ trials let $`\widehat p`$ be the observed fraction of return events and return the ideal estimator $`\sqrt{\widehat p}`$. If $`p=0`$, it is exact. For $`p>0`$,

```math
(\sqrt{\widehat p}-\sqrt p)^2
=\frac{(\widehat p-p)^2}{(\sqrt{\widehat p}+\sqrt p)^2}
\le\frac{(\widehat p-p)^2}{p},
```

so the risk is at most $`(1-p)/m\le1/m`$. This bound holds even near zero, without needing to assume the trace is bounded away from zero. Taking $`m=\lceil16/\varepsilon^2\rceil`$ gives ideal error at most $`\varepsilon/2`$ with probability at least $`3/4`$ by the same Markov argument.

Use the coarse branch when $`\varepsilon\sqrt d>1`$, and the fine branch otherwise. Accounting for finite implementation as described in the [resource account](RESOURCE_ACCOUNT.md) yields uniform probability at least $`2/3`$ of additive error at most $`\varepsilon`$, with the claimed minimum query bound.

## 6. Confidence and special cases

The choice of branch depends only on the desired precision and dimension, not on an unknown property of $`U`$. An odd number of independent complete runs followed by a median amplifies the success probability to $`1-\delta`$ using $`O(\log(1/\delta))`$ repetitions (for example, by a binomial tail bound). Each repetition reinitializes its workspace; the known preparation cost is repeated too.

If all eigenvalues coincide, the true magnitude is one and the conditional moment analysis still applies; the fine branch does not require distinct phases. If the trace vanishes, its phase is undefined, but the modulus Lipschitz inequality remains valid. For $`d=1`$ the answer is identically one and no query is required.

For a different very-fine-precision regime, see [adaptive coarse-to-fine spectral correction](COARSE_TO_FINE.md). It uses the same relative phase-clock primitive but measures aggregate Taylor corrections in short blocks. The exact mean-square identity and the clean bound here are independent of that additional algorithm.
