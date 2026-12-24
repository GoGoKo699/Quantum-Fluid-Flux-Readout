# From two interference ports to a flux estimate

[Overview](../README.md) · [30 milestones](MILESTONES.md) · [The experiment](../science/model.md)

The reference for the background is John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/) (Cambridge University Press, 2018). The links below use the author's standard-layout chapters. Start with one cell whose third sign is unknown. Why can a reference from **other** cells help us read it?

## The two ports

In [Section 2.3.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf), each measurement outcome has a positive operator and the operators sum to the identity. Here two outcomes are rank-one projectors onto the normalized sum and difference of two orthogonal modes. Include the complementary projector as a third outcome. The signed average comes from subtracting the two port probabilities, while the second moment comes from adding them.

Take four cells, reference amplitude $`r=1/2`$ and the sign $`Z_i=+1`$. Compare the uniform reference with the third component at cell $`i`$. Their amplitudes are both $`1/\sqrt{13}`$. The plus port has probability $`2/13`$, the minus port zero, and the rest of the time the output is zero. Paying $`13/2`$ on the plus port and $`-13/2`$ on the minus port gives mean one and second moment $`13/2`$. Reversing the sign swaps the ports.

If we condition on a particular resolved cell, the second moment falls to $`65/16`$. Why ever keep four cells coherent? The answer is in how we get **two** useful outcomes on the same group. A random second address matches one marked cell with probability one quarter. It always matches the four-cell group. The [variance proof](../science/marks.md) accounts for this tradeoff and for reusing the first observation.

## A distinction between two kinds of averaging

[Section 3.1, Theorem 3.4](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) relates testing success to distinguishability. With equal priors we write $`D`$ for **half** the trace norm of the difference, so optimal success is $`(1+D)/2`$. Section 3.2, Theorem 3.33 bounds $`D`$ by $`\sqrt{1-f^2}`$ using root fidelity $`f`$. Our uppercase $`F`$ always denotes flux.

A random table is drawn once and reused. For two visits one averages the tensor square of the density matrix. Squaring the one-visit average would redraw the table and erase a correlation. This distinction is crucial because a one-visit density matrix is quadratic in signs and cannot see a change confined to their triple product. A second visit can. The [lower bound](../science/converse.md#a-single-visit-is-blind) quantifies how much a repeated visit is worth when the reference is weak.

## Inserting a direction

[Section 7.1, Proposition 7.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.7.pdf) gives the symmetric projector as an average of permutations. For one extra strong copy, inserting a known vector $`u`$ beside the unknown signal $`v`$ gives

```math
Jv=\frac{u\otimes v+v\otimes u}{2}.
```

The divisor is two, even though the result need not have norm one. This is a projection. If $`u`$ and $`v`$ are orthogonal, its squared norm is one half. The reverse operation contracts the two-copy branch to zero. Since the branches have equal weight, the measured variance is one quarter. Dropping the projection doubles that variance. The [finite measurement](../science/token.md#a-finite-measurement) repeats the argument for any number of strong copies.

The text supplies the measurement rules and the geometry of symmetric tensors. The choice of which cell to mark, the conversion of weak amplitude into a balanced reference and the matching copy bounds are developed in the scientific pages.
