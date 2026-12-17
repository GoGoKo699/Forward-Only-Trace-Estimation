# Model and results

## Oracle and target

Let $`U`$ be a fixed unknown unitary on a known $`d`$-dimensional Hilbert space $`\mathcal H`$. The task is to return a real number approximating the observable quantity

```math
\tau(U)=\frac{|\operatorname{Tr}U|}{d}\in[0,1].
```

Only ordinary, noiseless, coherent forward calls to $`U`$ on one $`\mathcal H`$ register are supplied. The same channel is called throughout the run. Known operations, clean registers, measurements, classical processing and feed-forward are allowed and charged separately. A call can act on a register entangled with other registers. The algorithm may use known controlled SWAP operations to choose which data to send through the supplied oracle, but every branch incurs an ordinary oracle call. There is no supplied inverse, controlled unknown unitary, eigenbasis, eigenphase gap, quantum RAM, or unknown-state preparation oracle.

Global phase cannot be observed from this channel interface. The trace magnitude is invariant under multiplying the oracle by a scalar phase, whereas the complex trace itself generally is not. The promise is a fixed unitary, not an arbitrary quantum channel.

All logarithms in resource bounds can be understood as $`\log_2`$ with a constant-size floor. If $`d`$ is not a power of two, encode its known basis in $`\lceil\log_2 d\rceil`$ qubits; the supplied unitary acts on this logical subspace. All ideal operations preserve this subspace at the oracle boundaries. The case $`d=1`$ is trivial: the trace magnitude is one. It suffices to consider $`d\ge 2`$ and $`0<\varepsilon<1`$.

## Theorems

**Exact diagonal reduction.** For any permutation-invariant spectral task admitting an algorithm with $`q`$ ordinary forward calls to a diagonal unitary on a known basis, there is an algorithm of the same success probability for arbitrary $`U`$ using $`q`$ ordinary forward calls. It uses an additional exterior data register of $`d`$ logical qudits and known routing operations. More precisely, its output distribution is exactly the uniform mixture of the original diagonal algorithm's distributions over all permutations of the eigenvalues counted with multiplicity. This includes arbitrary adaptive instruments on the original algorithm's workspace.

Consequently, the optimal **query** complexity in this forward-only model is equal on the diagonal and arbitrary-unitary families for a permutation-invariant spectral task with a worst-case performance guarantee. This statement is not an equality of gate costs, initial purity or workspace.

**Trace estimation theorem.** For every $`U`$ in the oracle model above, an estimator with additive error $`\varepsilon`$ and success probability at least $`2/3`$ uses

```math
O\!\left(\min\left\{\frac{1}{\varepsilon^2},
                     \frac{\sqrt d}{\varepsilon}\right\}\right)
```

forward calls. The fine-precision branch, used when $`\varepsilon\sqrt d\le 1`$, performs $`(d-1)L`$ calls, where

```math
L=\left\lceil\frac{8\pi}{\varepsilon\sqrt d}\right\rceil.
```

The coarse branch performs $`m=\lceil16/\varepsilon^2\rceil`$ calls. These conservative constants leave room for an explicit finite synthesis and arithmetic budget. Both branches use standard known gates or finitely synthesized approximations, not controlled or inverse calls to the unknown oracle.

The fine estimator uses the antisymmetric data register with $`d\lceil\log_2 d\rceil`$ data qubits and $`O(\log d+\log(L+2))`$ reusable clock and scratch qubits in a measurement-and-reset model. The coarse estimator uses two $`d`$-dimensional registers and known preparation/readout, with $`O(\log d)`$ reusable scratch. The [resource account](RESOURCE_ACCOUNT.md) details the finite implementation and synthesis overhead separately from query complexity.

**Additional very-fine-precision theorem.** The [coarse-to-fine correction](COARSE_TO_FINE.md) is an adaptive companion to the clean bound above, under the same oracle assumptions. For $`0<\varepsilon\le1/16`$, it gives the query bound

```math
O\!\left(\left(\frac d{\sqrt{\varepsilon}}+\frac1{\varepsilon}\right)
                   \log^2(2d/\varepsilon)\right).
```

Taking the least expensive of the three algorithms gives, for small precision,

```math
O\!\left(\min\left\{\frac1{\varepsilon^2},
 \frac{\sqrt d}{\varepsilon},
 \left(\frac d{\sqrt{\varepsilon}}+\frac1{\varepsilon}\right)
   \log^2(2d/\varepsilon)\right\}\right).
```

The third term is a soft bound, not a strict removal of the dimension factor in every fine-precision regime. It measures a rounded linear correction to a coarsely known mean rather than requiring highly accurate individual eigenphase estimates. The same exterior state is retained throughout the adaptive measurements and its width is still dimension-dependent.

## Relation between the results

The exact reduction is a general statement about forward-only spectral properties. The trace algorithm uses a particularly cheap two-slot routing specialization and a first-moment estimator rather than running an arbitrary diagonal algorithm. Its proof does not require learning every phase to accuracy $`\varepsilon`$: the errors in the individual phase moments are conditionally independent and centered, so their average has variance of order $`1/(dL^2)`$.

These are the precise hypotheses and outputs of the contribution. See the [reduction](DIAGONAL_REDUCTION.md), [estimator](TRACE_ESTIMATOR.md) and [limitations](LIMITATIONS.md).
