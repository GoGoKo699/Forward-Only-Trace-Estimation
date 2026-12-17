# Forward-Only Trace Estimation

How efficiently can an unknown unitary's spectral trace be read without reversing or controlling the unknown gate?

For an arbitrary fixed $`d`$-dimensional unitary $`U`$, the target is

```math
\tau(U)=\frac{|\operatorname{Tr}(U)|}{d}.
```

A basis-independent antisymmetric probe and sine-clock readout yield the following query guarantee.

| Resource | Guarantee |
| --- | --- |
| Ordinary forward calls | $`O(\min\{\varepsilon^{-2},\sqrt d/\varepsilon\})`$ |
| Inverse or controlled unknown calls | None |
| Fine-precision data-register width | $`d\lceil\log_2 d\rceil`$ qubits |

The estimator is gauge invariant. With $`L`$ ordinary calls per nonreference slot, the complex estimate has conditional mean-square error

```math
\frac{d-1}{d^2}\tan^2\!\left(\frac{\pi}{L+2}\right).
```

The modulus is the desired scalar. The bound is a query-complexity guarantee with known-state preparation and routing charged separately.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
