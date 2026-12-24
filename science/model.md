# A signed observable with a faint reference

[Overview](../README.md) · [One-copy receiver](marks.md) · [Fine precision](token.md) · [Lower bounds](converse.md)

## What the sign means

For the smooth velocity fields of [Ye, Ma and Chen](https://arxiv.org/html/2612.21523v1), each cell has three signed components and one known profile. Their Theorem 1 identifies both normalized instantaneous vortex stretching and normalized filtered energy flux with

```math
F=\frac{\sqrt{1-t^2}}{N}\sum_{i=1}^N X_iY_iZ_i .
```

All signs are arbitrary and fixed, and $`1/4\le t\le 1/2`$ is common and unknown. The physical construction uses a cubic grid. Our statistical experiment makes sense for every positive integer $`N`$. We keep the target fixed and attenuate the reference **in the encoding**. The velocity field in the cited identity has not changed. We make no assertion about a new solution of the fluid equations.

Put $`C=3+r^2`$, $`\alpha=\sqrt{1+t}`$ and $`\beta=\sqrt{1-t}`$. Before loss of address coherence the source state is

```math
|\psi\rangle=\frac{1}{\sqrt{NC}}\sum_i |i\rangle
\big(r|0\rangle+\alpha X_i|1\rangle
+\beta Y_i|2\rangle+Z_i|3\rangle\big).
```

The known amplitude $`0\lt r\le1`$ can shrink with the problem size. This state could arise from the original encoding by a successful diagonal filter with entries $`(r,1,1,1)`$ and success probability $`C/4`$. We charge each supplied copy. No discarded systems, unfiltered inputs, preparation unitaries, inverses or point queries are supplied.

## The readout experiment

Partition the addresses into $`B`$ known groups of size $`L=N/B`$. The channel projects onto these groups and forgets the outcome. With $`P_b`$ projecting onto group $`b`$ in all four components, the state of one copy is

```math
\rho=\sum_b P_b|\psi\rangle\langle\psi|P_b .
```

The data are $`m`$ independent copies of this density operator. Reading the group label preserves the state. It is uniform, and within that group we have the pure formula above with $`N`$ replaced by $`L`$. Resolving the cell also would change which interferences remain possible. Even at $`B=N`$ all four components at the selected cell can interfere.

Let $`m_*`$ be the least **hard** copy budget for absolute error at most $`\epsilon`$ with probability at least $`2/3`$ on every input. Joint measurements and classical adaptation are allowed. At $`r=0`$ simultaneous reversal of every triple leaves the state unchanged and negates the target. Thus even an unlimited budget fails at small error. At positive $`r`$ the price of breaking that symmetry depends on how many addresses can interfere.

## Theorem

Uniformly for $`B`$ dividing $`N`$, $`0\lt r\le1`$ and sufficiently small $`\epsilon\gt0`$, with absolute constants,

```math
m_*=\Theta\left(
\epsilon^{-2}+\frac{\sqrt N}{\epsilon}
+\frac{\sqrt B}{r\epsilon}+\frac{H_B}{r^2}
\right).
```

| Accuracy | Value of $`H_B`$ |
| --- | --- |
| $`B\epsilon^2\ge1`$ | $`\epsilon^{-2}`$ |
| $`B\epsilon^2\lt1`$ | $`B(1+\log\min\{B,1/(B\epsilon^2)\})`$ |

Logs are natural. The two rows meet continuously. The logarithm stops increasing at error $`1/B`$. Only the reference cost saturates. Even perfect knowledge of every sign leaves an unknown continuous amplitude.

At any fixed sufficiently small error this simplifies to

```math
m_*=\Theta_{\epsilon}\left(\sqrt N+\frac{\sqrt B}{r}+\frac{1}{r^2}\right).
```

For $`r=N^{-1/4}`$ the last term equals the ideal square-root cost. The middle term stays within that cost exactly when $`B=O(\sqrt N)`$, or equivalently when the coherent groups contain at least order $`\sqrt N`$ cells. For example, on $`N=2^{12}`$ cells, $`r=1/8`$. The middle term is 64 with 64 groups and 512 after full address measurement. These are terms in a scaling law, not exact finite sample counts.

## How the terms arise

1. The [marked cell measurement](marks.md) uses one copy at a time. It attains the coarse row and the entire fixed-error law. It also gives an explicit binary circuit.
2. The [filtered reference](token.md) uses a collective measurement inside each group. It attains the fine row by spending one balanced reference per successful group. These bounds leave open whether collective processing is necessary there.
3. The [converses](converse.md) separate uncertainty in the amplitude, repeated cells, repeated groups and the cost of resolving many nearly hidden signs. They allow any joint measurement on the full input.

The theorem prices input copies. Only the stated circuit has a gate budget. See [prior results](../references/related-work.md) for the distinction between the ideal sample problem, the attenuated state and a computation that starts with classical fluid data.
