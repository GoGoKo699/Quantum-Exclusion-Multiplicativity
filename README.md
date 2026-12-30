# When does joint exclusion help?

**If a joint measurement ever improves on separate readout, measuring two letters together already helps.** One optimization on the single-letter ensemble decides which case holds.

The source chooses independent labels. A detector reports a whole string and loses only when every letter matches. A two-letter improvement compounds exponentially in relative terms by repeating pairs.

For two equally likely qubit states with diagonal entries 0.8 and 0.2 and opposite real coherences ±c, the onset is at c = 0.32. At 0.35 the separate two-letter error is 0.0225. A joint measurement reduces it below 0.0211. Both states still have full rank, so zero error remains impossible.

## Follow the argument

[Model and theorem](science/results.md) · [A channel test and a concrete readout](science/analysis.md) · [Prior work](references/README.md) · [Source bridge and 30 milestones](learning/README.md) · [Reading map](llms.txt)

## Reproduce the example

Python 3.10+ checks the binary determinant, orthogonality and a direct probability of 0.02109375. The strict example tests the two-copy prediction.

```sh
python3 verification/check.py
```

## One phase for an entire image

At the known-phase two-bank exclusion boundary, the optimal chance that every cell passes stays bounded away from both zero and one without a phase standard.

Exclusion of one pair of letters gives a polygon equality for each cell. See also [Quantum-Atom-Array-Feedback](https://github.com/GoGoKo699/Quantum-Atom-Array-Feedback). The common optical phase forces a single photon total for the entire array, and the uniform modes supply an internal reference.

[Result and argument](science/phase-boundary.md) · [Reproducible checks](verification/check_phase_boundary.py)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
