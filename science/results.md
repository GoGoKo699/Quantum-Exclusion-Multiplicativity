# A two-letter criterion

Let $`A_i=p_i\rho_i`$ be the weighted states of a finite ensemble in finite dimension. For a POVM with outcomes indexed by labels define

```math
e=\min_M\sum_i\mathrm{Tr}(A_iM_i)
=\max_{X=X^\dagger}\{\mathrm{Tr}X:X\le A_i\ \forall i\}.
```

The second program follows by enforcing completeness with multiplier X. Both programs have strictly feasible points (uniform effects and a negative identity), so their optima agree and are attained. For n letters the cost matrices are all ordered tensor products of the A's. Write the optimum as $`e_n`$.

Any optimal measurement and optimal X obey

```math
(A_i-X)M_i=0,\qquad X=\sum_i A_i M_i .
```

Indeed the trace gaps are nonnegative and sum to zero. For two positive matrices a zero trace product makes the product vanish, by taking square roots. Summation proves the second equation and **uniqueness of X**, including for singular states.

## Theorem

Solve the single-letter maximization and check whether every $`A_i+X`$ is positive semidefinite.

* If so, $`e_n=e^n`$ for every n.
* Otherwise $`e_2\lt e^2`$ and $`e_n\le e_2^{\lfloor n/2\rfloor}e^{n\bmod 2}`$.

For the first assertion, if $`-A\le X\le A`$ and $`-B\le Y\le B`$, expand

```math
2(A\otimes B\pm X\otimes Y)
=(A+X)\otimes(B\pm Y)+(A-X)\otimes(B\mp Y).
```

Both summands are positive. Induction gives a feasible tensor power of X with trace matching the product measurement.

Conversely, equality for two would make an optimal one-letter POVM repeated twice optimal. The uniqueness identity would force the dual witness to be $`X\otimes X`$. Choose a unit vector v with $`v^\dagger Xv\lt-v^\dagger A_i v`$. Squaring the expectations on $`v\otimes v`$ contradicts dual feasibility at label ii. Measuring consecutive pairs now proves the bound. If e is zero, X is zero by uniqueness, so only the first case applies.

Even a sequential choice of fresh single-letter measurements with classical feedback gives minimum $`e^n`$. Given a full transcript the posterior factors into letter posteriors, since each choice after conditioning is fixed. The least likely string uses the least likely label at each site. Conditional on the past, the expected minimum posterior for the next site is at least e. Iterate backwards. This comparison concerns one destructive visit to each letter.

## Binary boundary

For equal priors let the diagonal be $`a,b=1-a`$, with real off-diagonals $`\pm c`$ and $`0\le c\le\sqrt{ab}`$. Reporting plus on the minus X-basis vector and minus on the plus vector gives the witness $`X=\mathrm{diag}(a-c,b-c)/2`$ by the identity above. The slacks are positive, hence this is optimal with error $`1/2-c`$. The determinant of $`2(A_i+X)`$ is $`4ab-2c`$ and its trace is nonnegative. Thus a pair helps exactly for $`c\gt 2ab`$. At a = 0.8 and c = 0.25 the witness already has a negative eigenvalue but separate readout is optimal at every length. Its sign alone cannot decide the question.

[A channel test and a concrete readout](analysis.md) · [Sources](../references/README.md) · [Overview](../README.md)
