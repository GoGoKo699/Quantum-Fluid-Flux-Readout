# Mark one cell, then use the whole reference

[Model](model.md) · [Finer accuracy](token.md) · [Converse](converse.md)

A measurement that resolves the address first must compare a signal to the weak reference in that cell. Instead, we learn where to look on an earlier copy. On a fresh copy the reference can then occupy a coherent group of cells. The only information carried between shots is classical.

## Two interference measurements

First measure the address $`i`$. In the component register measure in the basis containing the plus and minus superpositions of 1 and 2. Set the mark $`\eta`$ to $`+C/2`$ or $`-C/2`$ on those two outcomes and to zero on either other outcome. A zero is still a visit. The difference of the two port probabilities gives

```math
\mathbb E[\eta\mid i]=\alpha\beta X_iY_i,\qquad
\mathbb E[\eta^2\mid i]=C/2 .
```

Now suppose the new copy has been projected onto a group of $`s`$ cells containing the mark. The group may be a subset of a source block. Write $`|h\rangle`$ for its uniform address state. Compare $`|h,0\rangle`$ to $`|i,3\rangle`$ by measuring the normalized sum and difference. The two amplitudes before mixing are $`r/\sqrt C`$ and $`Z_i/\sqrt{Cs}`$. The plus and minus probabilities are

```math
P_\pm=\frac{(r\pm Z_i/\sqrt s)^2}{2C}.
```

Return $`V=\pm C\sqrt s/(2r)`$ on those ports and zero elsewhere. Subtracting the probabilities gives the first moment, adding gives the second.

```math
\mathbb E[V\mid i]=Z_i,\qquad
\mathbb E[V^2\mid i]=\frac C4(s+r^{-2}).
```

Thus two independent shots addressed to the same group can reveal an average of the triple products. The cost of using a larger group is the term $`s`$. The benefit is that two shots need only agree on a group, even though the desired product lives on a single cell.

## How many groups to keep

For a scale parameter $`m`$ choose

```math
D=B\left\lceil\frac{\min(m,N)}{B}\right\rceil .
```

Split each original block into $`D/B`$ nonempty groups, as equally as possible. This is an extra projective measurement, so no lost coherence is restored. Group $`j`$ has size $`s_j`$, probability $`p_j=s_j/N`$ and $`1/(2D)\le p_j\le2/D`$. This choice avoids a large second moment from directing a measurement at a single cell in an unnecessarily large superposition.

Take a Poisson number of first shots of mean $`m`$. Store just the first pair $`(i,\eta)`$ from each visited group. Independent Poisson thinning gives independent records, with occupancy probabilities $`q_j=1-\exp(-mp_j)`$. Conditional on occupancy the retained cell is uniform in the group.

On each of $`m`$ fresh copies read the group. Return zero for an unvisited group. Otherwise use its stored cell in the second interferometer and return $`\eta V/q_j`$. Average these answers. All first records may be reused. No quantum specimen is reused.

## Variance with a shared classical record

Let $`A_j`$ be the occupancy indicator, and define $`f_i=\alpha\beta X_{i} Y_{i} Z_{i}`$. Given the records the conditional mean of one answer is

```math
M=\sum_j p_j\,\frac{A_j\eta_j Z_{i_j}}{q_j}.
```

The mean of $`M`$ is $`F`$. Independence between groups and the bounded second moment of a mark give, with $`q=\min_j q_j`$,

```math
\mathrm{Var}(M)\le 2\sum_j p_j^2/q_j
\le \frac{4}{Dq}.
```

For the conditional sampling variance, upper bound it by the conditional second moment and average over the records. Using $`\mathbb E A_j=q_j`$ gives the following total bound, with absolute constants hidden by $`\lesssim`$.

```math
\mathrm{Var}(\widehat F)
\lesssim \frac{1}{Dq}+
\frac{N/D+r^{-2}}{mq}.
```

The first term would be missed by treating all final answers as independent. Since $`q^{-1}\lesssim1+D/m`$ and $`D\ge\min(m,N)`$, also $`D\le B+m`$, expansion yields

```math
\mathrm{Var}(\widehat F)\lesssim
\frac1N+\frac1{mr^2}
+\frac{N}{m^2}+\frac{B}{m^2r^2}.
```

For $`\epsilon^2\ge 1/N`$ take $`m`$ to be the ceiling of

```math
\frac{\sqrt N}{\epsilon}
+\frac{\sqrt B}{r\epsilon}+\frac{1}{r^2\epsilon^2}.
```

Each variance term is at most order $`\epsilon^2`$. Averaging an absolute constant number of independent repetitions makes the Chebyshev failure probability at most $`1/6`$. This proves the coarse row since $`B\le N`$. For fixed small error it also proves the fixed-error law for all sufficiently large $`N`$, including $`B=1`$. For the finitely many smaller sizes one may estimate the mean with cellwise paired interference by independent repetitions, or simply use the [fine construction](token.md). The first method can be implemented by repeating the one-record experiment $`O(1/\epsilon^2)`$ times with $`D=N`$ and $`m\ge N+r^{-2}`$.

Every Poisson budget here and in the [token proof](token.md) has a hard cap. Draw the batch sizes before requesting the copies. Abort if their sum exceeds a sufficiently large constant times its expectation. Markov's inequality bounds the additional failure probability by $`1/12`$, with no change to the analysis on the original coupled experiment.

## A binary circuit without quantum lookup

Suppose the number of addresses and the block size are powers of two, and the blocks are specified by address prefixes. Round the number of groups up to a power of two, at most $`N`$. This changes the preceding bounds by absolute factors. The following implementation uses a fixed number of samples.

* For the first stage take exactly $`m`$ shots. All groups now have probability $`1/D`$. Use $`q_0=1-(1-1/D)^m`$ for occupancy. Apply CNOT from the high component bit to the low one, then a Hadamard on the high bit. The inputs 01 and 10 become 01 and 11 before the Hadamard. Low bit one flags the two ports and high bit zero denotes the plus port.
* For a fresh shot read the prefix and fetch its mark classically. On component 0 apply a Hadamard to every suffix bit. On component 3 XOR the marked suffix into those bits. These controlled operations map the uniform reference and the marked signal to the same zero suffix, with distinct components. A constant-size rotation into the sum and difference basis on components 0 and 3 followed by a computational measurement implements the ports. Only the zero suffix contributes. Multiply the signed result by the stored mark and the prescribed scale.
* An empty prefix gives zero. Use the common factor $`1/q_0`$ **once** in the classical normalization. One can equivalently estimate the unnormalized average and divide by the known occupancy at the end.

To check the fixed-size replacement, conditional on group assignments the retained marks in distinct occupied groups are independent. If $`a_j`$ is the mean of $`f_i`$ in group $`j`$, the off-diagonal contribution to the variance of $`M`$ is

```math
\frac{\gamma}{D^2q_0^2}
\left[\left(\sum_j a_j\right)^2-\sum_j a_j^2\right],
\qquad
\gamma=(1-2/D)^m-(1-1/D)^{2m}.
```

For $`D\ge2`$, $`-q_0\le\gamma\le0`$ by the joint occupancy formula. The contribution is at most $`1/(Dq_0)`$ even for mixed signs. For one group there is no cross term. This proves the same variance control, with a deterministic shot count.

The fixed-size circuit needs no Poisson sampler. If $`D=1`$ the correction is exactly one. For larger $`D`$, repeated squaring computes the displayed power with polynomially many bit operations in $`\log(mN/\epsilon)`$ to the required precision. Each squaring on the unit interval amplifies an absolute error by at most two. The entire calculation needs only logarithmically many extra guard bits since $`q_0\ge1/D`$. For the example $`N=2^{4a}`$, $`r=2^{-a}`$, the remaining scale uses rational operations and at most a square root of two. More generally assume a classical specification of $`r`$ accurate enough to evaluate the output weights. Increase the constant repetition factor at the original scale to reserve half the error tolerance for statistics and round the final weights to absolute error at most $`\epsilon/2`$.

The circuit uses $`O(\log N)`$ one- and two-qubit gates per copy for $`N\ge2`$, including decomposition of controls on the two component bits, and $`O(\log N)`$ live qubits with streamed input. A sorted classical map stores at most $`m`$ marks using $`O(m\log N)`$ bits plus counters and arithmetic workspace. Sorting, lookup, the control choices and summation cost $`O(m\,\mathrm{polylog}(mN/\epsilon))`$ bit operations for the specified example. Classical feedforward is required. Preparing the supplied states, running a fluid solver and routing on a particular chip are outside this estimate.
