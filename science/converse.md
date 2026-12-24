# Four reasons to need more copies

[Theorem](model.md) · [Marked receiver](marks.md) · [Filtered reference](token.md)

Each bound permits an arbitrary joint measurement. It suffices to prove the terms separately since their sum and maximum differ by at most a factor of four.

Use half trace distance $`D(\rho,\sigma)=\|\rho-\sigma\|_1/2`$ and root fidelity $`f(\rho,\sigma)=\|\sqrt\rho\sqrt\sigma\|_1`$. Equal-prior testing succeeds with probability at most $`(1+D)/2`$, and $`D^2\le 1-f^2`$. The [bridge](../learning/BRIDGE.md) gives conventions and sources.

## Continuous amplitude and repeated cells

Fix positive signs. Changing $`t`$ near an interior point by a sufficiently large constant times $`\epsilon`$ changes $`\sqrt{1-t^2}`$ by more than $`2\epsilon`$. The derivative of the normalized input vector is uniformly bounded on the specified interval. Its pure versions have overlap at least $`1-O(\epsilon^2)`$. Even before dephasing, their tensor powers have distance at most $`O(\sqrt m\,\epsilon)`$. Hence $`m=\Omega(\epsilon^{-2})`$.

For $`m=\Omega(\sqrt N/\epsilon)`$ we adapt the single-cell argument of [Ye, Ma and Chen, Sections IV.3–4](https://arxiv.org/html/2612.21523v1). Fix $`t=3/8`$, write $`a=\sqrt{1-t^2}`$ and set $`d=8\epsilon`$, with $`\epsilon\le1/32`$. Under hypotheses indexed by $`\tau=\pm1`$, draw each triple independently with law

```math
\Pr_\tau(x,y,z)=\frac{1+\tau d xyz}{8}.
```

Keep the same table for all copies. The target has mean $`\tau ad`$ and variance at most $`1/N`$. If $`N\epsilon^2\ge4`$, Chebyshev's inequality places the target on the correct side of zero with margin greater than $`\epsilon`$ except with probability below $`1/20`$. Estimating then thresholding gives success above $`3/5`$ on the averaged states. This requires constant trace distance.

In the computational basis of the pure tensor power, each string $`v`$ has nonnegative unsigned amplitude $`c_v`$ and a three-bit parity per site recording which signs occur oddly. Pair each parity with its bitwise complement. Record the representative of weight zero or one at every site in $`s(v)`$ and let $`E(v)`$ be the sites that used the other parity. Averaging a matrix element over the prior gives zero unless the representatives agree. Otherwise it equals

```math
c_v c_{v'}(\tau d)^{|E(v)\triangle E(v')|}.
```

Purify by attaching the representative string to each basis term and a qubit per site. The latter is $`|0\rangle`$ off $`E(v)`$ and $`\tau d|0\rangle+\sqrt{1-d^2}|1\rangle`$ on it. Their inner products reproduce these entries. The two purifications have overlap

```math
\sum_v c_v^2(1-2d^2)^{|E(v)|}
\ge 1-2d^2\,\mathbb E|E(v)|.
```

Every site in $`E(v)`$ needs two visits. Under $`c_v^2`$ addresses are uniform and independent, so the expected number of such sites is at most $`\binom m2/N`$. The squared distance after discarding the purifying systems and dephasing is at most $`4d^2\binom m2/N`$. This gives the required scaling uniformly even with a weak reference. At $`N\epsilon^2\lt4`$ the continuous bound already covers it up to constants.

## A single visit is blind

Instead draw **one** triple per block with the same law and repeat it at every cell in that block. The target is now $`a`$ times an average of $`B`$ independent parities. The same test works when $`B\epsilon^2\ge4`$.

The input is block diagonal, so one may read the full list of block labels first without disturbing any conditional state. The list has identical probabilities under either prior. Given it, the two averaged states factor over blocks. A block with no visit gives no information. With one visit each density matrix entry has sign degree at most two, so the averages coincide exactly.

For a block with $`k\ge2`$ visits give the receiver an extra label identifying the triple up to simultaneous reversal. This label has the same uniform law under either prior. In each pair label the member with positive parity first. The conditional distributions of that member have weights $`(1\pm d)/2`$. The two pure tensor powers in the pair have absolute overlap $`s=\rho_0^k`$, where

```math
\rho_0=\frac{3-r^2}{3+r^2}.
```

For the two mixtures with opposite biases the root fidelity is

```math
f_k=\sqrt{1-d^2(1-s^2)}.
```

Indeed on the two-dimensional span the squared fidelity is the trace of the product plus twice the square root of the product of determinants. Each determinant equals $`(1-d^2)(1-s^2)/4`$ and the trace of the product is $`(1-d^2+(1+d^2)s^2)/2`$. Forgetting the extra label can only increase fidelity. Thus the infidelity for this block is at most $`d^2(1-\rho_0^{2k})\le 2kd^2(1-\rho_0)\le 2kd^2r^2`$.

The restriction to repeated blocks matters. Revealing this extra label on the **first** visit could create information where the actual mixtures agree.

Fidelity multiplies over independent factors and averages over the common classical record. Write $`K_b`$ for the counts. Using the sum bound on one minus a product gives

```math
\begin{aligned}
1-f &\le 2d^2r^2\,\mathbb E\sum_b K_b{\bf1}_{K_b\ge2}\\
&\le 2d^2r^2\min\{m,m(m-1)/B\}.
\end{aligned}
```

The second estimate counts ordered matching pairs. A constant testing advantage requires

```math
m=\Omega\left(\frac{1}{r^2\epsilon^2}
+\frac{\sqrt B}{r\epsilon}\right).
```

For large $`B`$ apply this also at $`\epsilon=2/\sqrt B`$. Monotonicity gives $`\Omega(B/r^2)`$ for all finer errors. For bounded $`B`$ the two all-positive and all-negative inputs have absolute overlap $`\rho_0`$ in every block, so a binary test requires $`\Omega(1/r^2)`$ copies. This covers the bounded cases and the constant-width transition around $`B\epsilon^2=1`$. When $`B\epsilon^2\lt 1`$ the term $`\sqrt B/(r\epsilon)`$ is covered by the continuous and block bounds together.

## Why the logarithm stops

Use an independent uniform sign $`x_b`$ per block. Set all three signs there equal to $`x_b`$. Then $`F=aS/B`$ for $`S=\sum_b x_b`$. A real estimate $`\widehat S=B\widehat F/a`$ has error at most $`B\epsilon/a`$ with probability at least $`2/3`$. Define

```math
h=\min\{1,a/(2B\epsilon)\}.
```

Success forces the real part of $`\mathbb E\exp(ih(\widehat S-S))`$ to be at least $`(2\cos(1/2)-1)/3\gt0`$. We use the characteristic-function argument of [Ye, Ma and Chen, Eq. (35)](https://arxiv.org/html/2612.21523v1) conditional on the actual visit counts.

For a fixed label list, let $`\sigma_{b,\pm}`$ denote the two possible pure states of the visits to block $`b`$. Their absolute overlap is $`\rho_0^{K_b}`$. Integrating $`e^{ihy}`$ against the output measurement gives a contraction, by a projective dilation. Trace-norm duality and the independent signs bound the conditional modulus by

```math
\begin{aligned}
&\prod_b\left\|\frac{e^{-ih}\sigma_{b,+}+e^{ih}\sigma_{b,-}}2\right\|_1\\
&=\prod_b\sqrt{1-\rho_0^{2K_b}\sin^2 h}\\
&\le\exp\left(-\frac{B\sin^2h}{2}\rho_0^{2m/B}\right).
\end{aligned}
```

For the equality, square the trace norm of each rank-at-most-two matrix. Its squared Hilbert–Schmidt norm is $`(1+\rho_0^{2K_b}\cos(2h))/2`$, and twice the absolute determinant on the span padded to dimension two is $`(1-\rho_0^{2K_b})/2`$. For the inequality use convexity of $`x\mapsto\rho_0^{2x}`$ and $`\sum_b K_b=m`$. The bound is independent of the list and survives averaging.

Since $`-\log\rho_0=\Theta(r^2)`$ and $`B\sin^2 h`$ is comparable to $`\min\{B,1/(B\epsilon^2)\}`$, the positive lower bound on the modulus implies, for absolute constants $`c,c'\gt0`$,

```math
m\ge\frac{cB}{r^2}
\left(\log\min\{B,1/(B\epsilon^2)\}-c'\right).
```

Combine with the baseline $`\Omega(B/r^2)`$ in the fine range. This proves the logarithmic term including its saturation at $`\epsilon=1/B`$. The test requires only a scalar estimate. It never assumes the receiver has to reconstruct every block.
