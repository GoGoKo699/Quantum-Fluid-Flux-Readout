# Finite checks of the flux measurement

Run the [verification script](check.py) from the [repository root](../README.md) with Python and NumPy. The recorded run used Python 3.12.16 and NumPy 2.3.5 on a CPU.

```sh
OPENBLAS_NUM_THREADS=1 python3 -B verification/check.py
```

Each of the six checks prints `PASS` on success. A failed comparison raises an exception. Comparisons use absolute tolerance 1e-12 and relative tolerance 1e-11. The script constructs the conditional amplitudes from the [input model](../science/model.md). It needs no external data or quantum simulator.

## What the checks cover

1. **Two interferometers.** [Cell marking and readout](../science/marks.md) are tested at 1,980 choices of table, parameters and marked address. The script exhausts all tables of one and two cells and uses three seeded tables at each of four, eight and sixteen cells. It applies the Hadamards and address permutation separately, then extracts both output moments directly from port probabilities.
2. **Reuse of one record.** For groups of sizes two and one, the script enumerates all 28 first records. These include a missed group and a recorded mark of value zero as separate events. It compares the mean and second moment of the four-shot average with a calculation that separates first-record variation from fresh measurement noise.
3. **Fixed batch.** At each of 30 combinations of group count and batch size, the script enumerates every first-batch group assignment. Signed group means isolate the occupancy covariance in the [binary circuit](../science/marks.md#a-binary-circuit-without-quantum-lookup).
4. **Hidden triples.** The [lower bound](../science/converse.md) uses two distributions on eight sign triples. The script forms the weighted tensor powers before averaging over triples. The trace distance vanishes on one visit and exceeds 1e-5 on two and three visits in every tested case. It also compares root fidelities with and without a label identifying a triple up to simultaneous sign reversal.
5. **Block signs.** With zero, one and two visits in three respective blocks, the script sums the eight signed product density matrices with complex phase weights. The trace norm of this full matrix agrees with the predicted product of three factors.
6. **Filtered reference.** The [token measurement](../science/token.md) is evaluated for zero through three additional strong copies. The script retains individual tensor slots, inserts the test vector in all possible positions and averages those insertions. It checks the filter success probability, conditional mean, conditional variance and variance after reweighting successful outcomes.

These finite calculations test normalizations, signs and second moments. The proofs establish the asymptotic copy bounds. The checks do not simulate fluid evolution, synthesize the collective measurement into gates or test hardware noise.
