# One balanced reference can serve many signal copies

[Model](model.md) · [Cell marking](marks.md) · [Lower bounds](converse.md)

For $`B\epsilon^2\lt1`$, the target error is smaller than the natural fluctuation of an average of $`B`$ random signs. Paying for an independent weak interference measurement on every shot is wasteful. In each block, extract **one** balanced superposition of the reference and the signal. An operation on this token and the remaining strong copies estimates a signed real amplitude.

## A finite measurement

Fix a block. Write $`|R\rangle`$ for its uniform address state in component 0. The other components live in a space $`\mathcal V`$ of dimension $`3L`$. Define the unit vector

```math
|v\rangle=\frac{1}{\sqrt{3L}}\sum_{i\in b}
|i\rangle(\alpha X_i|1\rangle+\beta Y_i|2\rangle+Z_i|3\rangle).
```

The conditional input is $`(r|R\rangle+\sqrt3|v\rangle)/\sqrt C`$. Attenuate the entire strong subspace by $`r/\sqrt3`$, leaving component 0 untouched. The success operator is a contraction, so its complementary square root gives a valid failure outcome. Success has probability $`2r^2/C`$ and yields

```math
\frac{|R\rangle+|v\rangle}{\sqrt2}.
```

The success flag must not reveal which branch was present. On other copies, projection onto the strong subspace instead gives $`|v\rangle`$ with probability $`3/C`$.

**Signed amplitude lemma.** Given a token, $`k\ge0`$ strong copies and a known real unit vector $`u`$ in $`\mathcal V`$, there is a measurement with mean $`p=\langle u|v\rangle`$ and variance $`(1-p^2)/(2(k+1))`$.

Identify the two orthogonal branches coherently with the symmetric tensor spaces of orders $`k`$ and $`k+1`$. Erase the fixed reference vector on the first branch and include the token's strong slot on the second. This is an isometry on the promised subspace, independent of $`v`$. The resulting vector is

```math
|\xi\rangle=\frac{|v\rangle^{\otimes k}\oplus |v\rangle^{\otimes(k+1)}}{\sqrt2}.
```

Let $`J`$ append $`u`$ to a symmetric tensor of order $`k`$ and project the result onto the symmetric subspace of order $`k+1`$. Measure the spectral decomposition of

```math
T=\begin{pmatrix}0&J^\dagger\\ J&0\end{pmatrix}.
```

This is a contraction. Its spectral measurement can be extended arbitrarily on unused subspaces. The adjoint maps $`v^{\otimes(k+1)}`$ to $`p\,v^{\otimes k}`$. In the forward direction, symmetrization averages over the $`k+1`$ positions of the inserted vector. The diagonal inner products of this average are one and the off-diagonal inner products are $`p^2`$. Consequently

```math
\|Jv^{\otimes k}\|^2=\frac{1+kp^2}{k+1},
\qquad
\langle T^2\rangle=\frac12\left(p^2+\frac{1+kp^2}{k+1}\right).
```

The mean is $`p`$, proving the lemma. At $`k=0`$ the first space is one-dimensional. Ignoring all extra copies would retain the correct mean with variance $`(1-p^2)/2`$. The improvement comes from averaging **amplitudes** over the possible insertions. The real promise matters since a Hermitian interference measurement reads the real part.

## Select the direction from marks

Make $`m`$ independent first-stage [marks](marks.md), recording all outcomes including zeros. Define

```math
w_i=\frac1m\sum_{\ell=1}^m \eta_\ell\,{\bf1}_{i_\ell=i},
\qquad
G_b=\sum_{i\in b}w_i Z_i .
```

Here $`w_b`$ denotes the **vector** of weights in block $`b`$. The inaccessible $`G_b`$ are analysis variables. Their sum has mean $`F`$ and variance at most $`2/m`$ because it averages independent bounded variables. Expanding equal and distinct shot pairs gives

```math
\begin{aligned}
\mathbb E\|w\|^2
&=\frac C{2m}+\frac{(m-1)(1-t^2)}{mN},\\
\sum_b\mathbb E G_b^2
&\le\frac C{2m}+\frac1B .
\end{aligned}
```

For the second inequality the squared mean contribution from each block is at most $`1/B^2`$. For nonzero $`w_b`$ choose

```math
|u_b\rangle=\sum_{i\in b}\frac{w_i}{\|w_b\|}|i,3\rangle .
```

Multiply the lemma's answer by $`\sqrt{3L}\|w_b\|`$. Its conditional mean is exactly $`G_b`$ and its variance is at most $`3L\|w_b\|^2/(2(k+1))`$. For zero weight return zero.

## Pay for the successes

Use two further independent batches, each of Poisson mean $`m`$. In the first, keep the first successful balanced token per block. In the second, retain every successful strong copy. The counts are independent between batches and blocks. If $`q`$ denotes the token success probability per block, the failure probability and strong count satisfy

```math
\delta=1-q=e^{-2mr^2/(BC)},\qquad
K_b\sim\mathrm{Pois}\left(\frac{3m}{BC}\right).
```

For a Poisson variable of mean $`\lambda`$, summing its series gives $`\mathbb E[1/(K+1)]=(1-e^{-\lambda})/\lambda`$. This controls even blocks with no strong copy.

First suppose $`1/B\le\epsilon\lt1/\sqrt B`$. Return zero for a missing token and divide each successful block answer by $`q`$. Sum over blocks. Conditional on the marks the mean is the sum of the $`G_b`$. There are two contributions to the conditional variance in each block. The measurement variance costs a factor $`1/q`$, and the random availability adds $`\delta G_b^2/q`$. The preceding moments and total variance give

```math
\mathrm{Var}(\widehat F)\lesssim
\frac1m+\frac{N/m^2+1/m}{q}
+\frac{\delta}{q}\left(\frac1m+\frac1B\right).
```

Take $`m`$ to be the ceiling of a sufficiently large absolute constant times

```math
\epsilon^{-2}+\frac{\sqrt N}{\epsilon}
+\frac B{r^2}\left[1+\log\min\left\{B,\frac1{B\epsilon^2}\right\}\right].
```

Then $`q\ge1/2`$ and $`\delta`$ is at most an arbitrarily small constant times $`B\epsilon^2`$ in this range. The variance can be made at most $`\epsilon^2/6`$.

For $`\epsilon\lt1/B`$ require all blocks to have a token. A union bound gives failure at most $`B\delta\le1/12`$ with the same budget. Conditional on this event of universal availability the marks and strong counts have their original laws. **Do not divide by $`q`$ here.** The variance bound now has $`q=1`$ and no availability term. This explains the saturation of the logarithm.

Chebyshev's inequality and the [hard cap](marks.md) leave overall failure at most $`1/3`$. In the fine regime the remaining term $`\sqrt B/(r\epsilon)`$ is at most $`(\epsilon^{-2}+B/r^2)/2`$. This proves the full fine upper bound.

## Implementation boundary

Both filters, the classical weights and the symmetric projections depend only on known data. The projective measurement is specified by a finite matrix for every retained count. One may diagonalize it after the classical data arrive. The cap bounds the number of stored copies by order $`m`$, each with order $`\log(2N)`$ qubits. No external phase state, coherent superposition of sample sizes or state preparation oracle is required. The spectral decomposition may be expensive. The near-linear total gate estimate for the binary [one-copy circuit](marks.md) does not extend to this construction.
