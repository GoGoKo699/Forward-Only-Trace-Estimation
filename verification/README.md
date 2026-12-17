# Reproduce the finite checks

From the repository root:

```sh
python3 -m pip install -r verification/requirements.txt
python3 -B verification/check_results.py
```

Tested with Python 3 and NumPy 2.3.5. The deterministic script uses a fixed random seed. It allocates only small dense arrays and needs no oracle provider, network access, quantum simulator package, or GPU.

## What is checked

| Group | Finite check |
|---|---|
| Exterior state | Insertion preparation, unique erasure of the insertion index, normalization, and determinant covariance for dimensions two through five. |
| Diagonal reduction | Four actual routed forward calls interleaved with arbitrary work gates, compared with the exact mixture of diagonal-oracle circuits for dimensions two through four. Distinct, repeated, and scalar spectra are tested. |
| Adaptive reduction | A measured classical branch chooses the next gate; each subnormalized branch state is compared with its exact permutation mixture. |
| Sine clock | Fourier-grid normalization, first moment, and debiased variance for seven clock lengths and 20 phases each. A too-short grid is an explicit negative control for wraparound. |
| Joint law | Full routed-clock output law versus the permutation mixture; exact complex-estimator MSE and the clipped modulus MSE bound, including a repeated spectrum and a scalar unitary. |
| Gauge and coarse estimator | Global eigenphase shift leaves the joint law invariant; direct Choi return probabilities match the squared normalized trace modulus; 40 exact binomial square-root risk sums check the coarse bound, including zero probability. |
| Resource constants | 26 fine and 16 coarse dimension/accuracy cases check the chosen budgets and the raw error allowance; the final success accounting includes the finite gate-approximation allowance. |

The main circuit checks use tolerance $`10^{-12}`$; exact-arithmetic identities are justified in the scientific proof, not inferred from these tests. Typical discrepancies are on the order of $`10^{-15}`$. The run ends with `ALL FINITE CHECKS PASSED` if all assertions hold.

The simulator obtains each oracle matrix from a generated hidden eigenbasis for verification. It uses that basis only for the *independent expected distribution*, not for the routed circuit. The circuit calls the same ordinary forward matrix in each routed branch; it does not supply a controlled instance or its inverse. The dense arrays are a verification tool, not the proposed algorithm's implementation.

## Scientific scope

The [model](../science/MODEL.md), [diagonal reduction](../science/DIAGONAL_REDUCTION.md), [trace estimator](../science/TRACE_ESTIMATOR.md), and [resource account](../science/RESOURCE_ACCOUNT.md) establish the general statements. Finite simulation does not replace those proofs, establish lower bounds in the high-precision regime, independently certify priority, or constitute a hardware benchmark.

## Supplemental adaptive branch

The [coarse-to-fine correction](../science/COARSE_TO_FINE.md) has a separate verifier:

```sh
python3 -B verification/check_coarse_to_fine.py
```

It checks 192 circular majority-selection cases (including cuts near both ends of the principal interval), three signed-routing distributions including repeated eigenvalues and zero digits, and two full adaptive coarse-then-correction joint records against their exact permutation mixtures. The conditional states after the coarse measurement are intentionally **not** renormalized to a uniform distribution. The arithmetic checks use 96 sets of bounded residuals, finite dyadic coefficient approximations, signed digit blocks with phase errors within the required tolerance, and a residual crossing the principal cut. Finally, 24 dimension/accuracy pairs test deterministic worst-case query-budget arithmetic. The tested mathematical tolerances are synthetic successful-estimation branches, not evidence of measured hardware success rates.

The run ends with `ALL COARSE-TO-FINE FINITE CHECKS PASSED`. The analytical circular-error probability, uniform conditional success guarantee, block phase correction, and query-scaling bounds are proved in the science account.
