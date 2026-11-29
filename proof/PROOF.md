# The sharp ABBB stability constant on arbitrary alphabets

For every finite rectangular torus of positive side lengths, let c be the number of directed occurrences of ABBB per cell, f the fraction of cells carrying any other letter, and h the empirical letter distribution. Let h* put masses 1/5 and 4/5 on A and B. Then

    TV(h,h*) ≤ (14/5)(1 − 5c/8).

The coefficient is optimal, even for grids which actually use a third letter and for arbitrarily small positive deficits.

## Reduction to one new inequality

Write a and b for the fractions of A and B. The positive and negative parts of a difference of probability distributions have equal mass. Taking the possible subsets of the two reference letters on which mass is deficient therefore gives

    TV(h,h*) = max(1/5 − a, 4/5 − b, f).

Put δ=1−5c/8. Each A starts at most eight occurrences, giving 1/5−a ≤ δ/5. Change every foreign cell to A. This preserves all existing occurrences, and the new A fraction is 1−b. Ferudun’s binary density bound c_binary + (4/7)(1−b) ≤ 12/7 (Theorem 1.4(a)) gives 4/5−b ≤ (14/5)δ. Its original integer certificate by Ferudun is included and rechecked below. It remains to prove

    c + (4/7) f ≤ 8/5.                                        (1)

## A direct proof by random recoloring

The only previously known inequality needed is the binary density bound 7c′+4a′≤12 cited above. Let M=8a−c, the number of directed rays starting at A which fail to read ABBB, divided by the area. If a side is short, first repeat the torus periodically four times along each axis. This preserves every normalized quantity and makes the four cells of any directed word distinct.

Independently recolor each foreign cell A with probability 3/5 and B with probability 2/5. Call a directed ray starting at a foreign cell *free* if none of its next three cells is originally A. Its probability of now spelling ABBB is at least (3/5)(2/5)³=24/625 > 1/28. Assign each remaining foreign-start ray to the first A ahead of it, using the reverse direction at that A. This assigns it to a missed A-start ray, because that ray contains the foreign starting cell among its next three positions.

A missed A-start ray receives at most three assignments, one per following cell. If it receives three, all three following cells are foreign, so that A-start ray itself is repaired with probability (2/5)³=8/125 > 1/28. Let U be the number of free rays per cell and T the number of missed A-start rays per cell receiving three assignments. The count of assigned rays per cell is at most 2M+T. Hence U+T ≥ 8f−2M. The successes just counted have disjoint *starting pairs* (foreign-start and A-start, respectively); independence between different rays is unnecessary. Original occurrences all survive. By linearity of expectation,

    E c′ ≥ c + (8f−2M)/28,       E a′ = a+(3/5)f.

Inserting these inequalities into 7 E c′+4 E a′≤12 and using M=8a−c gives

    (15/2)c + (22/5)f ≤ 12,       hence f ≤ (30/11)δ.

Since 30/11 < 14/5, this proves the required f bound, including δ=0. Combined with the two single-letter deficits it proves the asserted upper bound. The argument assumed no special arrangement or relative frequencies of foreign letters.

## Independent proof by a finite certificate

The next two paragraphs and the machine-readable certificate give a separate proof of (1), which is enough for the same sharp TV coefficient.

### A foreign corner pays for itself

Lift the periodic grid to the plane and slide a 4-by-4 window over every origin of the torus. In a window, weight each directed length-four row or column by 1/4 and each directed long diagonal by 1. Each fixed starting cell and direction contributes total weight one over window origins: there are four placements for an axial direction and one for a diagonal, counted with multiplicity. Thus the average window word score equals c, even if a side length is below four.

Color all non-B cells black, tentatively reading them as A. Write W for the binary mask, O(W) for four times its weighted word score, and J(W) for the number of its black corners which start no binary occurrence wholly inside the window. Add a credit of 1/7 per truly foreign corner to the *original* window score. If such a corner starts no binary word, its credit is included in J(W)/7. If it starts any binary word, the original score has lost at least 1/4 at that starting corner, covering the credit. Losses charged at different corners correspond to different local arrows. New binary words can arise only at recolored starts, since B did not change. Consequently the credited original score is at most O(W)/4 + J(W)/7. Its average over origins is c+(4/7)f.

### The finite certificate

Number the 16 cells by 4r+s, starting in the upper left. Write E_M(W)=1 when every bit of the mask M is black in W, and zero otherwise. Let T_M be the sum of E over all eight rotations and reflections of M inside the square, retaining repetitions. If the shapes of M and N agree up to translation and a square symmetry, the averages of T_M and T_N over window origins are equal. Indeed one can pair the eight transformed masks by a group permutation; within each pair, summing over origins cancels the translation. No coordinate permutation of the torus itself is needed.

The file certificate.json has denominator D and triples (M,N,k). Each pair satisfies this congruence. The following is the exact, exhaustively checked integer inequality for every binary window:

    D·(35 O(W) + 20 J(W)) + Σ k [T_M(W) − T_N(W)] ≤ 224 D.    (2)

Averaging cancels the sum and dividing by 140 D gives (1). Checking all binary windows is sufficient because the corner argument already handled every possible placement of every foreign symbol. The included Python checker enumerates all 65,536 masks and uses only integer arithmetic for (2).

For completeness the checker also verifies the prior binary density bound. If X is a binary window with A black, write n(X) for its black cell count. Read the published table of integers G on the upper 3-by-4 mask (missing entries equal zero). Write d(X) for G(top X)−G(bottom X) and let Xᵗ denote transpose. The checker verifies 70 O(X)+10 n(X)+d(X)+d(Xᵗ) ≤ 480 on every window. The table denominator is 280. The d terms average to zero by shifting the origin, and n averages to 16 times the A-density. Division by 280 gives the stated binary bound. Equation (1) also gives δ≥0.

## Why the constant cannot be smaller

Ferudun’s 4-by-4 torus has rows AABA, BBAB, ABBB, ABBB. It has six A cells and 24 directed occurrences. Hence c=3/2, δ=1/16 and TV=7/40. Their quotient equals 14/5 exactly. The Halberstam–Schildkraut five-queens torus of order 5 with A at j=2i modulo 5 has h=h* and c=8/5: each of its five A cells starts all eight words. The checker counts both tori directly.

For sharpness with strictly positive foreign mass and δ tending to zero, use Ferudun’s binary two-slab mixing construction (Lemma 5.2 and Proposition 5.3), then change a single cell. Use height 20, width N=20k² and an initial vertical slab of width L=20k occupied by periodic copies of the 4-by-4 torus. Fill the rest with periodic copies of the 5-by-5 torus, then replace one B by a third letter. With λ=L/N=1/k the unswapped histogram is exactly the weighted mixture. At most 12 columns of start sites lie within three steps of the two interfaces, so their contribution to the normalized concentration error is at most 96/N. Recoloring one cell changes the count by at most 32 (eight directions and four offsets) and TV by at most 1/(20N). Thus δ=λ/16+O(1/N) and TV=7λ/40+O(1/N). Their quotient tends to 14/5. For k≥2 the slab construction has room for all three letters.

## Sources and scope

Alper Ferudun, 10 October 2026, Corollary 1.5(c), §1.4, Theorem 1.4 and Figure 3. The binary density certificate, the binary 4-by-4 tile, and the two-slab sharpness construction (Lemma 5.2 and Proposition 5.3) are from that work. The foreign-corner inequality and its certificate supply the extension to arbitrary alphabets. The claim concerns one word in dimension two. [Paper and source archive](https://eulersolve.org/papers/owr-14299905-036/) · [Zenodo](https://doi.org/10.5281/zenodo.23282536) · [Halberstam and Schildkraut, Question 9.6](https://arxiv.org/abs/2511.19678)
