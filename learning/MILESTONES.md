# Reading signed flux from quantum states

Start with the [Watrous bridge](BRIDGE.md). The first ten milestones connect a single cell to the statistical experiment. The remaining twenty follow two measurement strategies and the lower bounds that explain when each cost appears. The extra space lets us separate coherence across cells within a copy from joint measurements across copies.

The first column gives the milestone and its prerequisites by number. Section numbers refer to John Watrous, *The Theory of Quantum Information* (2018). The linked project pages give the precise assumptions and proofs.

## Background and preliminaries

### From a cell to a quantum state

| Milestone | Question and understanding target |
| --- | --- |
| **M01** Start | **Which physical quantity is being estimated?** Explain how a product of three signs in each cell enters the average for normalized energy flux. Use [the physical model](../science/model.md#what-the-sign-means) to explain why changing the encoded reference leaves the target fixed. |
| **M02** After 01 | **Why does every cell have equal probability?** Add the squared amplitudes of its four components. Track how the common unknown parameter moves weight between two components while leaving their combined probability fixed. See [the encoding](../science/model.md#what-the-sign-means). |
| **M03** After 02 | **How can probabilities reveal a sign?** Combine two amplitudes by addition and subtraction. Relate the difference in outcome probabilities to their product using [the bridge](BRIDGE.md) and §2.3.1. |
| **M04** After 02, 03 | **What survives an address measurement?** Compare reading a group label with reading the full cell address. Identify which pairs of amplitudes can still interfere, including the four components inside a single cell. See [the experiment](../science/model.md#the-readout-experiment). |
| **M05** After 01, 04 | **What fixes the overall sign?** Set the reference amplitude to zero and reverse all three signs in every cell. Explain why two opposite fluxes then produce the same [density operator](../science/model.md#the-readout-experiment), however many copies arrive. |

### From one copy to an inference problem

| Milestone | Question and understanding target |
| --- | --- |
| **M06** After 04 | **What changes between shots?** Separate the fixed unknown field from the independently drawn group labels. Explain how a Poisson number of copies yields independent group counts and why groups can go unvisited. See [the first batch](../science/marks.md#how-many-groups-to-keep). |
| **M07** After 03, 06 | **Which subspace contains repeated copies of a pure state?** Use §7.1, Proposition 7.1, to identify the symmetric subspace. Explain why a vector inserted beside identical copies must be averaged over positions to return to that space. See [the token measurement](../science/token.md#a-finite-measurement). |
| **M08** After 05, 06 | **How can an estimation procedure become a test?** Choose separated ranges of flux and classify by the estimated value. Use §3.1, Theorem 3.4, to relate the best joint decision to the distance between [the two hypotheses](../science/converse.md). |
| **M09** After 08 | **Why compare overlaps across groups?** Relate root fidelity to trace distance using §3.2, Theorem 3.33. Explain why conditioning on the whole list of observed labels makes [product comparisons](../science/converse.md#a-single-visit-is-blind) possible. |
| **M10** After 05–09 | **What must an optimal procedure guarantee?** State the [copy budget](../science/model.md#the-readout-experiment), the required success probability for every field and the permitted joint measurements. Explain why a procedure with a random number of trials also needs a hard stopping rule. |

## Narrative and innovation

### One address, a whole group of reference amplitudes

| Milestone | Question and understanding target |
| --- | --- |
| **M11** After 02, 03, 10 | **What can one marked cell tell us?** Follow [the first measurement](../science/marks.md#two-interference-measurements) from an address and two interfering components to a score. Its mean carries both the first two signs and the unknown amplitude factor in the target. |
| **M12** After 04, 11 | **Why keep the rest of the group coherent?** Compare the third component at the marked cell with the uniform reference over its group. Explain how their [interference](../science/marks.md#two-interference-measurements) recovers the third sign in expectation and how the group size affects the second moment. |
| **M13** After 06, 12 | **What if a group has no mark?** Distinguish a missing record from a recorded zero. Recover the correct average by weighting an occupied group by the reciprocal of its [occupancy probability](../science/marks.md#how-many-groups-to-keep). |
| **M14** After 13 | **Which fluctuations persist when the record is reused?** Separate the variation of the first record from noise in fresh shots. Explain how subdividing a large coherent group balances those two contributions. See [the variance calculation](../science/marks.md#variance-with-a-shared-classical-record) and [finite checks](../verification/README.md). |
| **M15** After 12, 14 | **How can a circuit compare one cell with many?** Trace how address Hadamards and a classically chosen XOR bring the two amplitudes together. Identify which register can be discarded between shots and which classical data the [binary circuit](../science/marks.md#a-binary-circuit-without-quantum-lookup) retains. |

### Using several copies for finer accuracy

| Milestone | Question and understanding target |
| --- | --- |
| **M16** After 11, 14 | **How can the receiver use the full record?** Accumulate signed weights by address. Explain how the weighted sum of the third signs estimates the target and why an all-zero weight vector needs no readout. See [the weighted estimator](../science/token.md#select-the-direction-from-marks). |
| **M17** After 05, 16 | **What does a successful filter supply?** Explain why the filter must balance the reference with the three signal components without revealing the branch. Account for [filter failures](../science/token.md#a-finite-measurement) and for copies used to isolate the signal alone. |
| **M18** After 07, 17 | **Which two alternatives can interfere?** Combine the balanced state, called a token, with a fixed count of signal copies. Explain how the two branches occupy [adjacent symmetric sectors](../science/token.md#a-finite-measurement) and retain the relative sign. |
| **M19** After 16, 18 | **How does the measurement gain precision?** Relate the direction of the marks to the real amplitude being measured. Explain how averaging an inserted vector over slots reduces variance while preserving the signed mean. Compare [the proof](../science/token.md#a-finite-measurement) with [the tensor check](../verification/README.md). |
| **M20** After 13, 19 | **How often must a token be available?** Separate noise on successful measurements from uncertainty due to missing tokens. Explain when to use [inverse probability weighting](../science/token.md#pay-for-the-successes) and why the most accurate procedure drops that correction once it requires a token in every block. |

### What no joint measurement can avoid

| Milestone | Question and understanding target |
| --- | --- |
| **M21** After 02, 08, 10 | **Which costs are already present at full reference strength?** Follow the [two full-reference bounds](../science/converse.md#continuous-amplitude-and-repeated-cells). Explain why changing a continuous parameter gives one cost and why a parity pattern that needs a second visit to the same cell gives another. Check which steps stay uniform as the reference weakens. |
| **M22** After 03, 08, 21 | **How can opposite average fluxes hide from a single visit?** Give each block a random triple and bias its product. Check why all single and pair moments agree between the two [distributions](../science/converse.md#a-single-visit-is-blind) and why the same hidden triple must persist across visits. |
| **M23** After 09, 22 | **How much can a repeat visit reveal?** Group the eight triples into four pairs related by reversal. Explain why [disclosing the pair](../science/converse.md#a-single-visit-is-blind) bounds the information per repeat, and why disclosing it on a first visit could create a signal. |
| **M24** After 06, 23 | **When do collisions limit precision?** Count the visits in blocks seen at least twice. Combine the sparse and frequent visit estimates with [the fidelity bound](../science/converse.md#a-single-visit-is-blind) to locate the separate costs of finding repeats and resolving the sign. |
| **M25** After 08, 09, 24 | **What if each block hides just one independent sign?** Explain why accuracy for their sum constrains the average of a complex exponential of the estimation error. Use the [trace norm calculation](../science/converse.md#why-the-logarithm-stops) to see how the unresolved signs compound across blocks. |

### The whole copy budget

| Milestone | Question and understanding target |
| --- | --- |
| **M26** After 20, 25 | **Why does the logarithm stop growing?** Relate the spacing of possible sign sums to the cost of obtaining a token in every block. Explain why uncertainty in the common amplitude remains even after [the reference cost saturates](../science/model.md#theorem). |
| **M27** After 10, 14, 20 | **How do random batch sizes fit a fixed budget?** Bound the probability of aborting before any state is requested. Combine it with measurement error to justify the [worst-case guarantee](../science/marks.md#variance-with-a-shared-classical-record) for both constructions. |
| **M28** After 21, 24, 26, 27 | **Why do the accuracy regimes agree at their boundary?** Match each term of [the theorem](../science/model.md#theorem) to a lower bound and a measurement cost. Explain how the number of blocks sets the crossover between the two estimates. |
| **M29** After 15, 19, 28 | **What does attaining the copy bound tell us about a device?** Compare the [binary circuit](../science/marks.md#a-binary-circuit-without-quantum-lookup) with the [collective readout](../science/token.md#implementation-boundary). Separate input copies, live qubits, classical records and gate counts. Identify the question still open for separate measurements. |
| **M30** After 05, 28, 29 | **How much address coherence is worth preserving?** Compare 64 groups with full address resolution in [the 4,096-cell example](../science/model.md#theorem). Explain how the reference strength sets the group size needed to retain the square-root scaling at fixed accuracy. |
