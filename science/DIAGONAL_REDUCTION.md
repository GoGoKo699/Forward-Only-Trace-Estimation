# Exact diagonal reduction

## 1. Full exterior state

Choose the known computational basis of the logical register and prepare

```math
|A_d\rangle=\frac1{\sqrt{d!}}
    \sum_{\pi\in S_d}\operatorname{sgn}(\pi)
        |\pi(0)\rangle\otimes\cdots\otimes|\pi(d-1)\rangle.
```

Here $`S_d`$ is the permutation group. The slots are distinguishable quantum registers; physical indistinguishable fermions are not required. This state spans the one-dimensional full exterior power of $`\mathcal H`$. For any unitary change of basis $`V`$,

```math
V^{\otimes d}|A_d\rangle=(\det V)|A_d\rangle.
```

Indeed, expansion of the tensor product and antisymmetrization cancels every term with a repeated label, while the remaining coefficient for each permutation is its sign times the determinant. This proves the basis invariance directly, without an eigenbasis algorithm.

Fix an arbitrary orthonormal eigenbasis $`|v_i\rangle`$ for $`U`$, with eigenvalues $`\lambda_i=e^{i\theta_i}`$. It follows that, up to a global phase,

```math
|A_d\rangle=\frac1{\sqrt{d!}}
    \sum_{\pi\in S_d}\operatorname{sgn}(\pi)
        |v_{\pi(0)}\rangle\otimes\cdots\otimes|v_{\pi(d-1)}\rangle.
```

Distinct permutations give orthogonal product vectors. This remains true when eigenvalues coincide: within each repeated-eigenvalue subspace we pick an orthonormal basis, and the proof uses orthogonality of eigenvectors, not distinctness of phases.

## 2. Deterministic preparation

An explicit circuit prepares the full exterior state starting from labelled slots $`|0\rangle,\ldots,|d-1\rangle`$; the computational labels are known classical constants.

Suppose the first $`k-1`$ slots are in the exterior state of labels $`0,\ldots,k-2`$, and slot $`k-1`$ contains the new label $`k-1`$. Prepare an index register in an equal superposition over $`j=0,\ldots,k-1`$. Swap slots $`j`$ and $`k-1`$ coherently, and multiply by minus one exactly if $`j\ne k-1`$.

Every permutation of the $`k`$ labels is produced uniquely: locate its new label to recover $`j`$, then undo the swap to recover its predecessor. The introduced sign is exactly the sign of that transposition. Hence the amplitudes before erasing the index are the desired signed, uniform amplitudes, correlated with the location of the new label. To erase the index, scan the first $`k`$ slots, test equality with the new label and XOR the corresponding slot index into the index register. Only one such equality holds on every branch. After uncomputing each equality predicate, the index is exactly zero, not measured.

Starting at $`k=2`$ and repeating through $`d`$ yields the desired pure state. This uses no oracle calls, state-dependent data-loading step or postselection. [The resource account](RESOURCE_ACCOUNT.md) constructs the uniform index and bounds all known operations.

## 3. Coherent routing

For a work register $`J`$ of dimension $`d`$, define the known controlled routing operation on $`J`$ and the exterior slots by

```math
R=\sum_{j=0}^{d-1}|j\rangle\langle j|_J\otimes S_{0j},
```

where $`S_{0j}`$ exchanges data slots zero and $`j`$ (and $`S_{00}=I`$). The operation is unitary and self-inverse. On a fixed product eigenvector assignment $`|v_\pi\rangle=\bigotimes_{l=0}^{d-1}|v_{\pi(l)}\rangle`$,

```math
R(I_J\otimes U_0)R\,
       (|j\rangle_J\otimes|v_\pi\rangle)
     =\lambda_{\pi(j)}|j\rangle_J\otimes|v_\pi\rangle.
```

By linearity, the effect on the logical query register is exactly the diagonal oracle

```math
D_\pi=\operatorname{diag}(\lambda_{\pi(0)},\ldots,
                                   \lambda_{\pi(d-1)}).
```

The data assignment is returned intact after each call. In every branch there is one ordinary call to the same supplied $`U`$ on physical slot zero. It is never switched on or off under quantum control. All controls are on known SWAP operations, before and after that ordinary call. Thus no controlled unknown gate is used.

## 4. Output distribution, including adaptive algorithms

Run a diagonal-oracle algorithm on the logical work registers, replacing each oracle call by the above routed call. Do not otherwise act on the exterior data. In any branch of a measurement record, the remaining work-register dynamics can be represented by a sequence of Kraus operators (or by an instrument with extra environmental registers). Each such operation acts trivially on the data slots, whereas a routed oracle acts diagonally with respect to their product eigenvector assignments.

For example, if there are no intermediate measurements, the joint state of data and work is of the form

```math
\frac1{\sqrt{d!}}\sum_{\pi\in S_d}
     \operatorname{sgn}(\pi)|v_\pi\rangle
             \otimes |\psi_{D_\pi}\rangle.
```

Tracing the data removes all cross terms exactly. The reduced state is the uniform average of the diagonal-algorithm work states. With measurements and adaptive choices, apply the same argument to each complete unnormalized branch: its probability is the average of the corresponding branch probabilities for the diagonal oracles. Summing over all branches with a given final answer gives the stated mixture.

This proof avoids treating the unknown eigenbasis as an available classical label. The permutation is a mathematical conditioning variable induced by orthogonal data states, not side information that the algorithm observes.

If the diagonal algorithm is correct with probability at least $`p`$ for every diagonal oracle and the desired property is invariant under permutations, each term of the mixture has success probability at least $`p`$ on the same target value. The arbitrary-unitary algorithm therefore has the same guarantee and exactly the same count of forward oracle calls, for a fixed query budget. For variable-length algorithms it preserves the distribution of query counts as a mixture; a common worst-case query bound transfers immediately.

Conversely, every arbitrary-unitary algorithm applies to diagonal instances. Hence the worst-case query complexities coincide for such tasks, relative to this oracle model and with unrestricted known gates and additional workspace. Gate costs and coherent memory are not preserved: an implementation of $`R`$ by scanning indices costs $`O(d\log d)`$ known elementary operations with clean scratch.

The [trace estimator](TRACE_ESTIMATOR.md) exploits only pairwise routing to a single reference slot, so its per-call routing cost is lower than that of this general reduction.
