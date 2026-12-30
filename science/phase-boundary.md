# Two banks per cell with one unknown optical phase

Every cell has two banks of five traps. Each bank has one independent uniform vacancy. Occupied traps emit coherent states of amplitude √μ times the same unknown phase factor, and vacancies emit vacuum. Pick one trap per bank. A cell fails exactly when both picks are vacancies. Every cell must pass. Allow a joint measurement commuting with total photon number and unrestricted feedback.

**Result.** Put r = exp(−μ). At the known-phase threshold

    √(1+4r) + 4√(1−r) = √(2+8r),       μ ≈ 0.0527800056,

optimal whole-image success stays bounded away from both zero and one. In fact the limiting lower bound below on the probability of at least one failure is approximately 0.00157. The exact limiting optimum is left open.

The [two-letter exclusion objective](https://github.com/GoGoKo699/Quantum-Exclusion-Multiplicativity/blob/5bb53df33583145a27fc515a34b7d1d370db2229/science/results.md) applies **within** a cell. Across cells the receiver needs simultaneous success. The [internal optical reference](https://github.com/GoGoKo699/Quantum-Atom-Array-Feedback/blob/d9651d41c32b50ef5c9d35835faa3c2281d08ee6/science/shared-phase.md) supports a constant probability here. Its sparse-hole simulation guarantee assumes a sublinear second moment of the number of vacancies relative to array size. Here that number is exactly 2N.

## A known phase

Translate the vacancy labels by the cyclic group of order five in each bank. For one bank the overlaps of distinct signals equal r. Thus the Fourier components of a reference signal have squared norms a = (1+4r)/5 for the constant character and b = (1−r)/5 for each other character. In one cell let p denote the product of these two bank laws on the 25 character pairs.

Averaging over translations makes the measurement covariant without changing its average score. On the orbit span each character occurs at most once, with reference amplitude √p(s) in a suitable basis. The effect for reporting zero is a positive matrix with diagonal 1/25, since its translates sum to identity. Equivalently it is a Gram matrix of unit vectors divided by 25. The probability of reporting the true vacancy pair is therefore the squared length of a sum of vectors of lengths √p(s), divided by 25. Its minimum is

    [max(0, 2a − (√a + 4√b)²)]² / 25

by the polygon inequality and planar polygon construction. Absent characters can be dropped. The equality in the question is thus precisely the boundary of perfect exclusion. The ratio b/a increases strictly with μ. The single-bank minimum there is (√a−4√b)²/5 > 0, so even classically adaptive single visits to separate banks cannot match the joint exclusion. Across independent cells **with** a known phase, positive success rewards tensorize by the [array dual argument](https://github.com/GoGoKo699/Quantum-Atom-Array-Feedback/blob/d9651d41c32b50ef5c9d35835faa3c2281d08ee6/science/exclusion.md).

This known-phase calculation is an instance of [Diebra et al., Quantum state exclusion for group-generated ensembles of pure states](https://arxiv.org/abs/2503.02568). The next issue is the effect of conditioning the *entire* orbit on one photon total.

## The conditional diagonal

Use the reference image with all vacancy labels zero. In cell i, translation character Sᵢ and photon number Kᵢ are commuting observables. Their mathematical joint law is independent across cells, with Sᵢ distributed as p and Kᵢ Poisson of mean 8μ. Conditioning on total T = Σ Kᵢ produces a pure orbit in each sector. Only T needs to be resolved by the receiver. Resolving individual photon counts or the characters could destroy useful coherence.

Write d = 25ᴺ and D for the diagonal matrix of square roots of the joint character probabilities conditional on T. In the orbit span, retain one basis vector per supported full character tuple, as before. If E is the covariant seed effect, then R = d D E D is a density matrix with that conditional character law on its diagonal. Embed by zero on missing characters. At true labels zero, the probability of each report is the corresponding Fourier-basis diagonal of R, up to a harmless sign reversal of the label. Hence whole-image success is

    Tr(R Q),      Q = Π^⊗N,      Π = I − |u⟩⟨u|,

where u is the flat unit vector on 25 characters. The expression permits arbitrary correlation of failures between cells. Classical messages and postprocessing are already included in the final report measurement.

## A witness at the threshold

Define a real diagonal matrix L by L(0) = 1/(5√p(0)) and L(s) = −1/(5√p(s)) otherwise. At equality √p(0) = Σ_{s≠0} √p(s). Under p, L has mean zero and second moment one. On the range of Π, L is negative semidefinite by weighted Cauchy–Schwarz applied to z(0) = −Σ_{s≠0} z(s). Its compression has a simple zero eigenvector w with coordinates √p(0) and −√p(s) elsewhere. In particular ⟨w,L²w⟩ = 1.

For fixed t > 0 let Z = Σ L(Sᵢ)/√N, also viewed as a diagonal operator. Then

    ‖Q exp(tZ) Q‖ → exp(t²/2).

Indeed for small h > 0 the top eigenvalue on the range of Π of Π exp(hL) Π is 1 + h²/2 + O(h³). After subtracting identity and dividing by h the leading matrix is the compression of L with a simple top eigenvalue zero. The first-order perturbation of that eigenvalue is ⟨w,L²w⟩/2. Equivalently decompose a unit test vector along w and its orthogonal complement, where the fixed negative spectral gap absorbs the cross term of order h times the complement norm at a cost O(h²). Take the Nth power with h = t/√N.

The standardized total Y = (T−8μN)/√(8μN) and Z converge jointly to standard normals with correlation

    ρ = μ Σ_s L(s) p′(s) / √(8μ) ≈ −0.35116252.

Here the prime differentiates p in μ while keeping the witness fixed. Given Kᵢ the normalized optical state is independent of μ, so differentiating its Poisson weights gives the covariance formula. The sign is strictly negative because the derivative of √p(0)−Σ_{s≠0} √p(s) is negative at the boundary. The correlation has magnitude less than one since L is bounded and Kᵢ has unbounded support.

## A central window forces failure

Let W be −2 ≤ Y ≤ 0. Average the matrices R over T in W **without** renormalizing to get A. Its trace tends to q = Φ(0)−Φ(−2), where Φ is the standard normal distribution function. Its diagonal is fixed by the joint law. With F = exp(Z), Gaussian tilting gives

    Tr(A F) → exp(1/2) [Φ(−ρ)−Φ(−2−ρ)].

Indeed the bivariate central limit theorem applies to the independent cells. The bounded single-cell witness gives E exp(2Z) → exp(2) by Taylor expansion, ensuring uniform integrability. In contrast, Tr(A Q F Q) is at most Tr(A) times the compressed norm, with upper limit q exp(1/2). The limiting gap is at least

    g = exp(1/2) [Φ(−ρ)−Φ(−2−ρ)−q] > 0.

The shift moves the window closer to the Gaussian center. To turn this into an error bound, put η = Tr(A(I−Q)). Expand F−QFQ = (I−Q)F + QF(I−Q). Cauchy–Schwarz in the A-weighted inner product yields

    Tr(A(F−QFQ)) ≤ √η [√Tr(A F²) + √Tr(A Q F² Q)].

The first square root has upper limit e by the unconditioned second moment. The second has upper limit e√q by the compressed norm at t = 2. Thus

    lim inf Pr(any failed cell) ≥ lim inf η ≥ [g / (e(1+√q))]².

This argument bounds the probability of a failed image directly. A marginal cell error of order 1/N on its own would not suffice.

## A positive chance remains

Transform the five modes of each bank into one uniform mode and four orthogonal modes. The uniform amplitude is 4√(μ/5) times the phase factor for every label. Combine all uniform modes into one bright mode of mean 32μN/5. The remaining dark modes have mean 8μ/5 per cell and unchanged signal overlaps. Use the heterodyne phase of the bright mode to orient independent optimal known-phase measurements on the dark cells. Only the final picks are reported. This defines an invariant joint POVM because integrating the heterodyne effects against the rotated dark measurements cancels a simultaneous phase rotation by change of variables. Its total-number blocks can be used directly without a phase standard.

With fixed positive probability the complex heterodyne noise has modulus at most one, so the angular error is at most C/√N for a fixed C. For each cell the squared norm change of its dark state under angle error δ is at most δ² times the second photon moment, a finite constant times δ². The wrong-pair effect annihilates the correctly oriented state, so the conditional error per cell is at most C′/N on that event. Conditional independence then gives whole-image success at least a positive constant times (1−C′/N)ᴺ. No claim of circuit efficiency is needed.

For background on measurements and ensemble decisions, see [Watrous, The Theory of Quantum Information](https://cs.uwaterloo.ca/~watrous/TQI/), §§2.3 and 3.1.2.

Run `python3 verification/check_phase_boundary.py` from the repository root for the [companion checks](../verification/check_phase_boundary.py).

[Overview](../README.md)
