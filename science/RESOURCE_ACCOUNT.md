# Resource account and finite implementation

All bounds here apply to the [oracle model](MODEL.md); oracle costs and known operations are separate. A resource count that only charges calls is not a claim of end-to-end advantage. In particular, the fine branch pays for a large, clean exterior register.

Write $`n=\lceil\log_2 d\rceil`$, $`M=2^{\lceil\log_2(L+2)\rceil}`$ and $`r=\log_2M`$. The fine-branch known gates are counted first in an ideal elementary model with arbitrary known single-qubit rotations, known controls, and reversible two- and three-qubit gates (each controlled swap of two qubits has a constant elementary decomposition). Multi-controlled operations on $`s`$ bits are decomposed using $`O(s)`$ gates and reusable clean scratch. A finite-gate implementation is given below.

## 1. Known state preparation

The [insertion circuit](DIAGONAL_REDUCTION.md) at step $`k`$ requires an equal superposition over a known set of $`k`$ indices in a binary register. It can be constructed by a binary prefix tree: conditional on a prefix with nonzero probability, rotate the next qubit with amplitudes equal to the square roots of the probabilities of the two children divided by the probability of the parent. Initially all bits are zero; each tree level produces the desired prefix probabilities, so at the leaves the amplitudes are the target nonnegative values. A zero-weight subtree is left unused. Using one controlled rotation per internal node and a direct decomposition of the prefix equality controls costs $`O(k\log k)`$ gates, a conservative bound.

After the uniform index is prepared, a scan over the $`k`$ slots tests whether the index equals the slot number; controlled qubit SWAPs realize the specified slot exchange and uncompute that test. Each scan element costs $`O(n+\log k)=O(n)`$ gates. A known phase is applied to the index unless it selects the last slot. Erase the index by a second scan over the slots, using the predicate that the slot label equals the new label; XOR the slot number into the index and uncompute that predicate. Each such scan element again uses $`O(n)`$ gates. Since exactly one slot holds the new label on every branch, the index returns to zero deterministically.

The initialization and sum over insertion steps give

```math
G_{\rm exterior}=O(d^2 n)
```

known elementary gates, including the known input labels, controlled rotations, label scans and phase signs. The data consists of $`dn`$ qubits and the scans use $`O(n)`$ reusable scratch. The count is deliberately not an optimal antisymmetric-preparation claim.

The sine clock is likewise prepared by the binary prefix tree for its specified nonnegative probabilities. Its support has $`L+1`$ leaves, so a straightforward implementation costs $`O((L+1)r)`$ known gates and $`O(r)`$ scratch. It is prepared separately for each nonreference slot. This does not require a special continuous phase POVM: measurement uses an ordinary inverse QFT on $`r`$ qubits, with $`O(r^2)`$ known gates, followed by a computational-basis measurement.

## 2. Routing and total fine-branch cost

On the $`k`$-th query of the clock procedure, compute the predicate $`t\ge k`$ reversibly with a binary comparator against the known integer $`k`$. A carry/borrow chain costs $`O(r)`$ gates and scratch. Its one-bit result controls a slot SWAP of $`n`$ qubit pairs. Apply the ordinary supplied $`U`$, undo the SWAP and then uncompute the predicate. Known gates per routed call cost $`O(n+r)`$. No controlled-$`U`$ or inverse call is hidden in this operation. For the general diagonal reduction only, a scan over all slots instead costs $`O(dn)`$ known gates per routed call, with $`O(n)`$ scratch.

For each of the $`d-1`$ nonreference clocks, charge state preparation, $`L`$ routed calls, inverse QFT and measurement. The fine-branch resources are:

| Resource | Bound |
|---|---|
| Forward calls to unknown $`U`$ | exactly $`(d-1)L`$ |
| Controlled or inverse unknown calls | zero |
| Data qubits | $`dn`$ |
| Peak additional qubits (including clock and clean routing scratch) | $`O(n+r)`$ |
| Ideal known elementary gates | $`O(d^2 n+d[L(n+r)+r^2])`$ |
| Classical measurement output | $`d-1`$ integers of $`r`$ bits each |

The known-gate expression includes the clock preparations $`O(d(L+1)r)`$ because $`L\ge1`$. It excludes the unknown oracle's internal implementation, which is not given as a known gate list. The workspace assumes that each measured clock may be discarded and its qubits reset before the next clock is prepared, and uses classical feed-forward only for known arithmetic; there is no postselection. A fully coherent multi-clock implementation with an end-of-run measurement is possible but consumes extra clock workspace.

## 3. Coarse-branch cost

Prepare the known uniform state over labels $`0,\ldots,d-1`$ by the same prefix-tree algorithm and copy its basis label into a second clean register with bitwise CNOTs. This produces $`|\Phi_d\rangle`$ with $`O(dn)`$ known elementary gates and $`O(n)`$ scratch. Return testing applies the known inverse of this preparation, then checks the all-zero measurement. For $`d=2^n`$, uniform preparation can use $`n`$ Hadamards and $`n`$ CNOTs, reducing the known gate bound in that case.

With independent measurement and reset between trials the charged resources are $`m`$ forward calls, $`2n+O(n)`$ live qubits, $`O(mdn)`$ known gates (or $`O(mn)`$ for power-of-two dimension), and $`m`$ binary outcomes. The outcomes can be counted online to use $`O(\log m)`$ classical bits of storage for the empirical return probability. Every measured trial contributes to the estimate; no state-preparation or return-test failure is discarded.

## 4. Finite synthesis and arithmetic

The preceding known-gate counts allow ideal arbitrary rotations, but the query theorem does not require exactly implementing them. Let $`G`$ be an explicit upper bound on the total known elementary gates of the whole selected branch, as furnished by the above direct circuits. Fix a total synthesis distance budget $`\Delta=1/12`$ and synthesize every nonexact elementary known gate to operator-norm error at most $`\Delta/G`$ (including any errors in computing its rotation angles). Exact basis gates and reversible controls need no approximation.

One may use a fixed approximately universal finite gate set and its standard polylogarithmic-precision compilation theorem, including the corresponding inverse **known** gates. For example the Clifford+T set can approximate each known single-qubit rotation, and a controlled rotation is decomposed into one-qubit rotations and exact entangling operations before compilation. Controlled gates and their phases are synthesized as known unitaries, not by controlling the unknown oracle. The gate bound after synthesis is conservatively $`O(G\,\operatorname{polylog}(G/\Delta))`$. This is a gate-count upper bound, not an exact T-count or native-depth optimum.

Only the state preparation, comparator-controlled routing, known phases and Fourier transform need these known gates. For a non-power-of-two encoding, at oracle boundaries the data can be kept exactly in the required $`d`$-dimensional logical subspace. The exterior preparation and routing use exact reversible basis operations on data labels, with approximate rotations confined to disposable indices and clocks. In the coarse preparation, handle a prefix with only one nonzero child using an exact identity or bit flip, and approximate rotations only where both children are nonzero. An exactly conditioned approximation can be realized without approximating the control predicate: synthesize a one-qubit half-angle rotation by a circuit $`V`$, use it and its exact known circuit inverse $`V^\dagger`$ with two CNOTs in the standard controlled-rotation decomposition, and compute/uncompute the prefix predicate exactly. When the control is false the two synthesized rotations cancel exactly; when true they produce the intended rotation up to the chosen norm tolerance. Thus approximation mixes only the two permitted next-bit branches on the valid support and cannot populate a forbidden prefix. Inductively the known uniform label state, even with approximation, has support only on valid labels. Bitwise copying of its label then preserves this support. No physical oracle action on unused encodings is needed. This is a mathematical logical-register implementation, not a faulty hardware theorem.

For robustness in the stated model, two known unitaries differing by at most $`\eta`$ in operator norm have half-diamond distance at most $`\eta`$. This follows from expanding the difference of their channel actions and applying the operator norm bound to each term, including an arbitrary reference. A telescoping sum through the circuit (or the measurement-and-reset instrument) yields half-diamond distance at most $`G(\Delta/G)=\Delta`$ between the ideal and synthesized final instruments. Every exact oracle use is a channel contraction and incurs no extra error. Classical outcome distributions therefore differ in total variation by at most $`1/12`$. This is a budget for finite *known-gate synthesis* only, not a constant-error oracle robustness guarantee.

The required preparation rotations are computable from known subtree probabilities, and all Fourier phases and sine amplitudes are explicit. One can calculate them with certified numerical precision before synthesis. For example, every nonzero sine-clock leaf has probability bounded below by a constant times $`(L+2)^{-3}`$ (use the smallest endpoint sine), so the nonzero subtree probabilities also have this lower bound. Uniform-index preparation similarly has nonzero probabilities at least $`1/d`$. Straightforward high-precision summation, trigonometric calculation and interval bounds for the resulting rotation angle give finite classical compilation work polynomial in $`d,L,\log(G/\Delta)`$; exact zero-weight subtrees are recognized from known support. This is not a claim of an optimized classical compiler.

In the fine estimator, the measured clock phase is an integer multiple of $`2\pi/M`$. Since $`c_L\ge1/2`$, the term $`e^{2\pi i y/M}/c_L`$ is stably computable. Approximate each such complex number to Euclidean accuracy $`\varepsilon/8`$ and compute the average with fixed-point precision; the arithmetic errors of the terms are divided by $`d`$, so they do not grow linearly with the number of terms in the average. Use enough guard bits for accumulation and approximate the final magnitude and clipping to total additional error no more than $`\varepsilon/2`$. For instance accumulate integer fixed-point coordinates exactly then round only after division, and approximate the square root of their squared sum to absolute precision $`\varepsilon/8`$. In the coarse branch approximate the square root of the exact rational empirical frequency to accuracy $`\varepsilon/2`$. A straightforward bisection/interval implementation uses polynomial bit operations in $`\log d+\log M+\log(1/\varepsilon)`$ per fine outcome, after the known rotations have been compiled; the classical compilation work above is charged separately.

The [ideal estimator proof](TRACE_ESTIMATOR.md) guarantees error at most $`\varepsilon/2`$ with probability at least $`3/4`$. Synthesis changes the probability of this good record event by at most $`1/12`$, and the arithmetic contributes at most another $`\varepsilon/2`$ of numerical error. Thus the finite implementation returns an estimate within $`\varepsilon`$ with probability at least $`3/4-1/12=2/3`$, without any change to the number of oracle calls.

## 5. Interpretation

The query improvement is meaningful when ordinary coherent forward evolution is the limiting resource and the required known controls and exterior data are feasible. The $`dn`$-qubit pure data register, its $`O(d^2n)`$ initialization, the clock controls, and the precision-dependent compiled gates are genuine added costs. For systems described by a logarithmic number of qubits, these may be exponentially large in that number. The result therefore does not establish an unrestricted practical or end-to-end speedup. It is an exact query-count improvement and a reusable construction with explicit separate implementation bounds.

The [coarse-to-fine correction](COARSE_TO_FINE.md) has its own queried resource and confidence calculation; it reuses the exterior initialization and the same relative-routing circuits, but chooses clock lengths and known phase compensation adaptively. The counts in Sections 1–3 above refer to the simple fine estimator and the coarse Bernoulli branch.
