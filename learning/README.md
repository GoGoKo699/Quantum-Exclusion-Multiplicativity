# Reading When does joint exclusion help?

Start with [John Watrous, *The Theory of Quantum Information* (Cambridge, 2018)](https://cs.uwaterloo.ca/~watrous/TQI/). Read sections 1.2.3 and 3.1.2 for semidefinite duality and weighted ensembles. Reversing the decision objective changes the upper witness into a lower witness. For a fair classical coin with identical quantum states every report matches with probability one half, so the lower witness is half the state. In the [binary proof](../science/results.md) the same role can require an indefinite operator. Follow the [channel extension](../science/analysis.md) after learning the tensor argument.

Each row builds on the previous one. The first 10 steps connect the source to the experiment. The remaining 20 follow the proof from its key observation to the scope of the result.

## Background and preliminaries

| ID | Question | Understanding target |
| --- | --- | --- |
| M01 | What is a label? | Separate prior probability from its emitted state. |
| M02 | What does a report mean? | Connect the announced label to its POVM effect. |
| M03 | Which event loses? | Weight exact matches by their priors. |
| M04 | Where does normalization enter? | Derive the multiplier for completeness. |
| M05 | Which order bounds error? | Trace a lower matrix against positive effects. |
| M06 | Why trust the optimum? | Find strictly feasible primal and dual points. |
| M07 | How is zero slack used? | Convert trace equality to an operator identity. |
| M08 | What does independence buy? | Form every ordered cost tensor. |
| M09 | What can feedback know? | Factor the posterior after fixing all outcomes. |
| M10 | What is the baseline? | Combine conditional risks into the product error. |

## Narrative and innovation

| ID | Question | Understanding target |
| --- | --- | --- |
| M11 | Who fixes the witness? | Sum complementary products over outcomes. |
| M12 | Why is it unique? | Hold one optimal measurement fixed. |
| M13 | Which second sign matters? | Test the slack for the negated witness. |
| M14 | How do signs multiply? | Expand the two positive tensor sums. |
| M15 | What propagates to strings? | Carry both inequalities through induction. |
| M16 | Where does equality come from? | Match dual trace with product cost. |
| M17 | What if equality holds at two? | Force the tensor witness by uniqueness. |
| M18 | How can a vector refute it? | Square its excessive negative expectation. |
| M19 | What happens at zero? | Recognize the zero witness as optimal. |
| M20 | Why is one gain enough? | Tile a string by independent pairs. |
| M21 | Which qubit axis works? | Check the reversed Hadamard decision. |
| M22 | When is the witness indefinite? | Compare c to the smaller population. |
| M23 | What fixes onset? | Evaluate the missing determinant. |
| M24 | How is a pair read? | Turn phase flips into a basis measurement. |
| M25 | Does full rank forbid gain? | Compare the example with perfect exclusion. |
| M26 | What changes for channels? | Identify the Choi constraint. |
| M27 | Who fixes the channel optimizer? | Take a partial trace of complementarity. |
| M28 | Which powers matter? | Transfer the doubled vector test. |
| M29 | Which coefficient is measured? | Normalize the classical preparation blocks. |
| M30 | What has been decided? | Separate existence of gain from optimal circuit synthesis. |

[Theorem](../science/results.md) · [A channel test and a concrete readout](../science/analysis.md) · [Reproduction](../README.md)

## One phase for an entire image

Use [John Watrous, *The Theory of Quantum Information* (2018)](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf), §§2.3 and 3.1.2 alongside the existing milestones. Compute the largest of the 25 character amplitudes and the sum of the rest. Explain why equality imposes a constraint on the all-success subspace.

[Work through the argument](../science/phase-boundary.md).
