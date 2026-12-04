# Computer checks of recent arXiv conjectures (Nov 2026)

All computations use exact integer or exact rational arithmetic; no floating-point value was used for a final decision. The work was done with the help of an AI coding assistant. (Chinese version: [`REPORT.md`](REPORT.md).)

## Summary

| Item | Result |
|---|---|
| Counterexample search, 4 conjectures | **None found** (Section 1) |
| Errors in a paper | **3 found** in arXiv:2611.27685 (Section 3) |
| Formulas | Closed forms for two extremal values, verified by two independent codes; **low novelty** (Section 2) |
| Audit of arXiv:2611.01282 | **No errors found** (Section 4) |

## 1. Counterexample searches

| Conjecture | Range searched | Result |
|---|---|---|
| Fixed-base Agrawal-type primality test ([arXiv:2611.02280](https://arxiv.org/abs/2611.02280)) | All 14,884 base-2 pseudoprimes below 10^10; also 196 composite Mersenne numbers, 137 Cipolla numbers, 9 composite Fermat numbers, 2,495 Chernick-type Carmichael numbers | No counterexample |
| Remoteness conjecture for trees ([arXiv:2611.27685](https://arxiv.org/abs/2611.27685)) | All trees on 4–19 vertices (522,956 trees); plus 12,882 targeted segment sequences (k = 7, 8) | No counterexample |
| L_min(8) = 20160 ([arXiv:2611.01282](https://arxiv.org/abs/2611.01282)) | The two open values L = 10080 and 15120, about 1 CPU-hour each | No cover found; best leaves 86 and 74 uncovered points |
| L_min(9) = 75600 (same paper) | All 105 candidate LCMs below 75600, 60 s each | No cover found |

**Calibration.** With default parameters (tabu length 10, smoothing probability 0.05) the covering search succeeded on 22 of 22 known-feasible instances: m=6, L=5040 (1/1); m=7, L=10080 (9/9, slowest 2.3 s); m=8, L=20160 (9/9, slowest 36 s); m=9, L=75600 (3/3, slowest 39 s). Two runs with non-default parameters failed (m=7, L=10080: 14 points left; m=8, L=20160: 50 points left), so parameter choice matters.

**Caveat.** A failed local search is only weak evidence; it does not prove that no cover exists.

## 2. Formulas (corollaries of arXiv:2611.27685)

Write n = 1 + Σℓ_i, k ≥ 3, and prefix sums P_i = ℓ_1 + … + ℓ_i.

- π_min(D) = [Σ ℓ_i(ℓ_i+1)/2 − ⌊(m+1)²/4⌋] / (n−1), where m = max(2ℓ_1 − n, −1)
- ρ_max(D) = [Σ ℓ_i(ℓ_i+1)/2 + Σ_{i=2}^{⌈k/2⌉} ℓ_i P_{i−1} + Σ_{i=1}^{⌈k/2⌉−1} ℓ_{k+1−i} P_i + [k even]·ℓ_{k/2+1} P_{k/2−1}] / (n−1)

**Verification.**
- Round 1 (`tree/formulas.py`): all 834 segment sequences with n ≤ 17, plus 400 random long sequences (segment lengths up to 40).
- Round 2 (`tree/verify2.py`, `tree/verify2b.py`): independent code, including exhaustive enumeration for n ≤ 15 and 250 random sequences.
- Round 2 first reported 43 mismatches. The cause was the verifier's random tree sampler missing the star K_{1,7}. After switching to exhaustive Prüfer enumeration there are 0 mismatches.

**Low novelty.** The π_min formula follows directly from Damnjanović's transmission formula for stars ([arXiv:2311.14259](https://arxiv.org/abs/2311.14259)) plus one minimization step. The ρ_max formula is a segment-by-segment summation of the paper's R(D). I did not find either stated explicitly in arXiv or on the web, but I could not read Peng–Zhou 2021 or Cheng–Lin–Zhou 2021 in full, so I cannot rule out prior statements.

## 3. Errors in arXiv:2611.27685

1. **Theorem in Section 4 (source line 651).** The conclusion says "(k,2)-D-tree", but such trees do not exist: with two branching vertices x, y, deg x + deg y = k+1 and deg y ≥ 3, so Δ ≤ k−2. The correct statement should be (⌈(k−1)/2⌉+1, 2), which is also what the proof actually shows ((Δ,2)).
2. **The corollary right after it (source line 747).** At equality the optimal tree is not unique. All 10 boundary cases I checked tie; for example D = (3,1,1,1,1) gives σ = 22 for both trees.
3. **Example (source line 646).**
   - For D = (10,1,1,1,1) the two trees have σ = 92 and 99 (ρ = 46/7 and 99/14). The paper writes 79 and 85, which are the σ values for D = (9,1,1,1,1).
   - In several places ρ (average distance) and σ (total distance) are mixed up.

**What I checked and found correct.**
- The star is the unique tree minimizing proximity.
- R(D) is the unique tree maximizing remoteness.

Both hold for all 611 segment sequences with n ≤ 16. The algebra in the Section 4 theorem is also correct.

## 4. Audit of arXiv:2611.01282 (no errors found)

- All 8 of the authors' covering certificates pass an independent check.
- The count of "53 candidates" reproduces.
- All 46 exclusion bounds were recomputed in exact rational arithmetic and agree.
- The CRT argument excluding 7920 was checked step by step and is sound.

## Reproduction

```bash
# run from the repository root

# fixed-base primality conjecture
(cd agrawal && gcc -O3 -o psp2 psp2.c && python3 check.py && python3 run.py psp2_below_1e10.txt)

# trees: two rounds of formula verification, theorem audit
(cd tree && python3 verify2.py && python3 verify2b.py && python3 audit.py 5 14)

# covering: calibrate on a known-feasible instance, then try the target
(cd covering && gcc -O3 -march=native -o ls2 ls2.c && ./ls2 20160 8 21 90 > c.txt && python3 verify.py c.txt 8 20160)
(cd covering && ./ls2 15120 8 99 600 > t.txt)
```

`covering/verify_paper_certificates.py` re-checks the authors' certificates. Pass it the path of the `supplementary/` directory from the paper's ancillary files (the certificate files are not redistributed in this repository).
