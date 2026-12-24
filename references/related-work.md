# What changes when the reference fades?

[Model](../science/model.md) · [Bibliography](references.bib)

## The source of the fluid observable

[Ye, Ma and Chen, arXiv:2612.21523v1](https://arxiv.org/html/2612.21523v1) supply the physical construction. Their Eqs. (4)–(6) identify velocity profiles, the amplitude state and a normalized cubic average. Their Theorem 1 establishes the ideal copy bound, including a short-time result. We use the instantaneous target. We do not derive the profiles anew or estimate general turbulent flows.

The reference in their Eq. (5) has relative amplitude one. Their Section IV assumes the nonzero amplitudes stay bounded away from zero. Under those conditions the cell can be measured first. Interference outcomes from two batches with matching addresses suffice. Their discussion also identifies the global-sign ambiguity at zero reference.

Here the supplied state has a **known, potentially vanishing** reference amplitude and can already be dephased between groups. At constant reference, our result recovers their copy order for every grouping. At weaker reference, cellwise processing can be polynomially worse than a measurement that retains some address coherence. This distinction is invisible in either endpoint considered in isolation.

## Repeated visits and mixtures

[Caro, Naik and Slote](https://arxiv.org/abs/2411.12730), Theorems 2 and 9, use three-fold intersection to show how a quantum example can conceal correlations until addresses repeat. Ye, Ma and Chen refine the argument for small bias by purifying the averaged states. We give their parity argument for the repeated-cell contribution in the [converse](../science/converse.md). Its uniformity in the reference amplitude follows because the address marginal is unchanged.

A collision alone does not unlock an arbitrarily weak reference. Our second prior repeats one hidden triple across a whole coherent group. We keep the one-visit cancellation and bound the information from each later visit by pairing triples under simultaneous reversal. For finer accuracy we use the determinant identity in Ye, Ma and Chen's Eq. (35) on the actual block counts. Their proof uses coherent Poissonization, related to [Naik, Section 4.4](https://arxiv.org/abs/2611.33340). Here a classical random batch size simplifies the **receiver**. The lower bounds keep the exact total count.

## What one token adds

[Fanizza and collaborators](https://doi.org/10.1103/PhysRevLett.124.060503) study overlap estimation from copies of two unknown pure states. A sign reversal of one state does not affect those density operators. The [token](../science/token.md) carries a coherent superposition of a known reference and one unknown real direction. That extra input makes a signed amplitude observable. Symmetrization then reduces variance without requiring another successful reference extraction for each strong copy.

The [learning bridge](../learning/BRIDGE.md) identifies the standard measurement, fidelity and permutation facts used in these arguments. The matching rate concerns the specified source and error criterion. It implies neither a speedup over direct classical access to cell values nor a general result on weak references in all amplitude encodings.
