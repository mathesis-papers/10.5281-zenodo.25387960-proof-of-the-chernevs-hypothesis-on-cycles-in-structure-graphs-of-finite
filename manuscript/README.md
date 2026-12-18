# Proof of the Chernevs’ hypothesis on cycles in structure graphs of finite extension fields

Haobo Ma and Wenlin Zhang, 17 December 2026. CC BY 4.0.

## Rebuild

Run `tectonic note.tex` with Tectonic 0.17.0, or run `pdflatex note.tex` twice. The bibliography is in the TeX file. The posing source is Chernev and Chernev, arXiv:2611.07521v1, Hypothesis 6.1, p. 8.

## Finite checks

Run `python3 check.py` with a standard Python 3 installation. Arithmetic is exact and uses no external packages. A successful run exits with status zero and prints the component count checks and cycle-length distributions.

- Every pair over the fields of sizes 2, 3, 7 and 4 reaches a loop by steps 2, 4, 8 and 4 respectively.
- In the field of order 16, the polynomial representation uses the modulus X^4+X+1 and bit i represents the coefficient of X^i. The eight distinct vertices starting at (2,12) have the specified successors.
- For n = 2 through 12, trial division certifies the chosen irreducible binary modulus. For all x, the two-step identity on (1,x) is checked, then the functional graph of x+x² is enumerated. A nonzero cycle of length k corresponds to one structure-graph cycle of length 2k meeting a=1. The histogram is compared with the polynomial gcd formula in Corollary 4 for every possible positive period up to 2^n−1. The maximum lengths and periodic-point counts also agree with Proposition 3.

The same enumeration at n=17 verifies the two distinct cycle lengths, 170 and 510, with multiplicities 3 and 256. These transfer the Ducci periods in Calkin, Stevens and Thomas (2005), §3, p. 57.

## Mathematical scope

The theorem [Trureturing.StructureGraphCycles.result](https://github.com/the-omega-institute/trureturing/blob/3b3823c2baa0c0fc0d80640e5192ee2b8214fddf/D5/S3/FiniteGroups/StructureGraphs/ChernevExtensionFieldCycles.lean#L229) proves cycle existence for prime p, n > 1 and p^n different from 4. The written arguments establish the converse, the relative-degree preservation identity, the ring reduction and the binary line period and cycle-count formulas. The equal-length criterion in Corollary 4 follows from the irreducible factor orders. The n=17 example corrects the prime-degree assertion in Wadsanthat and Panraksa, Theorem 1.2.
