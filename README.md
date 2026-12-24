# How many cells must stay coherent to read a fluid's energy flux?

A quantum state encodes a velocity field on $`N`$ cells. Reading every cell address might seem harmless when the desired quantity is a sum of local products. **With a weak phase reference, that measurement can raise the optimal copy count from square-root to three-quarter power.** A receiver can avoid the penalty by keeping only part of the address coherent.

For the normalized instantaneous flux of [Ye, Ma and Chen](https://arxiv.org/html/2612.21523v1), attenuate the reference component in the supplied state to amplitude $`r=N^{-1/4}`$. Keep all other relative amplitudes fixed. At fixed small additive error and success probability at least two thirds, the worst-case costs are

| Address information retained on each copy | Optimal copies |
| --- | --- |
| Coherence across all cells | $`\Theta(\sqrt N)`$ |
| Coherence within groups of $`\sqrt N`$ cells | $`\Theta(\sqrt N)`$ |
| Cell address fully measured | $`\Theta(N^{3/4})`$ |

In the last row the four components at each cell can still interfere. The lower bounds allow **joint measurements on all copies**. The upper bounds in this table need only **one copy at a time**.

## The measurement

1. On a first batch, record the first cell visited in each chosen group and an interference outcome from its first two signed components.
2. On each later copy, read just the group. Compare the third component of its marked cell with the uniform reference across the entire group.
3. Multiply the outcomes, correct for groups that went unvisited and average. The record stored between shots is classical.

For binary addresses with prefix groups the circuit uses $`O(\log N)`$ elementary gates and live qubits per copy. The input consists of supplied states. There is no coherent lookup table or inverse preparation.

## The general result

If $`B`$ is the number of equal groups and $`0\lt r\le1`$, the fixed-error cost is

```math
\Theta_{\epsilon}\left(\sqrt N+\frac{\sqrt B}{r}+\frac1{r^2}\right).
```

The [full accuracy law](science/model.md#theorem) explains when repeated visits, hidden signs and the unknown continuous amplitude set the cost. At high precision a collective measurement extracts one balanced reference per successful block and uses the other copies to lower its variance. Whether separate measurements suffice throughout that regime is unresolved here.

| Question | Where to read |
| --- | --- |
| What does the source supply and what changes physically? | [Model and theorem](science/model.md) |
| Why use a whole group's reference for one marked cell? | [Interference, variance and circuit](science/marks.md) |
| How can one reference serve many copies? | [Finite token measurement](science/token.md) |
| Why can no joint measurement beat the rate? | [Four lower bounds](science/converse.md) |
| Which results are inherited? | [Related work](references/related-work.md) and [bibliography](references/references.bib) |

For a worked example start with the [learning bridge](learning/BRIDGE.md). The [30 milestones](learning/MILESTONES.md) trace the path from one interference measurement to the full theorem. The [reading guide](llms.txt) maps shorter routes.

## Reproduce the finite checks

With Python 3 and NumPy, run

```sh
OPENBLAS_NUM_THREADS=1 python3 -B verification/check.py
```

The [verification guide](verification/README.md) explains the five checks and their limits. The calculations test measurement and testing identities. The copy theorem is analytical.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
