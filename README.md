# Sharp letter-distribution stability for ABBB word searches over arbitrary alphabets

[![Repository verification](https://github.com/DannyExperiments/abbb-word-search-stability/actions/workflows/verify.yml/badge.svg)](https://github.com/DannyExperiments/abbb-word-search-stability/actions/workflows/verify.yml)
[![Exact window and density replay](https://github.com/DannyExperiments/abbb-word-search-stability/actions/workflows/diagnostics.yml/badge.svg)](https://github.com/DannyExperiments/abbb-word-search-stability/actions/workflows/diagnostics.yml)
[![Partial Lean verification](https://github.com/DannyExperiments/abbb-word-search-stability/actions/workflows/lean.yml/badge.svg)](https://github.com/DannyExperiments/abbb-word-search-stability/actions/workflows/lean.yml)
[![PDF build](https://github.com/DannyExperiments/abbb-word-search-stability/actions/workflows/pdf.yml/badge.svg)](https://github.com/DannyExperiments/abbb-word-search-stability/actions/workflows/pdf.yml)
[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24641551-blue)](https://doi.org/10.5281/zenodo.24641551)

A word search on a rectangular grid wraps around both edges. Count ABBB from each cell in each of eight directed compass directions. When the number of occurrences per cell approaches its maximum of $8/5$, how close must the letter frequencies be to one fifth A and four fifths B if any number of other letters are allowed?

**The sharp total variation coefficient is $14/5$ over every alphabet.** For concentration $c$ and deficit $\delta=1-5c/8$, the distance to the target histogram is at most $(14/5)\delta$. The same coefficient is approached on three-letter grids with positive deficits tending to zero. Ferudun established the binary coefficient and the optimal concentration in prior work. [Paper (PDF)](paper/main.pdf) · [LaTeX source](paper/main.tex) · [Both proofs](proof/PROOF.md) · [Ferudun’s question and binary result](https://doi.org/10.5281/zenodo.23282536)

## Explore the proof in 3D

![Periodic word-search tiles and the loss from introducing a third letter.](figures/guide.gif)

Ferudun’s four-by-four tile has 24 directed occurrences on 16 cells and exactly attains the sharp binary ratio. The five-queens tile of Halberstam and Schildkraut has 40 occurrences on 25 cells and the optimal histogram. The animated guide shows what happens when one B is changed to a third letter. [Illustrated guide](figures/README.md) · [Offline interactive viewer](figures/explore.html)

## Why other letters matter

Existing density estimates control missing A mass and missing B mass separately. The new step bounds their sum, the mass on other letters. Randomly turn each foreign cell into A with probability 3/5 and B otherwise. Each ray from a foreign cell either has a definite chance of becoming a word or finds an A among its next three letters. Tracing back from that A identifies a failed A-start ray. A failure charged three times has three foreign cells ahead and therefore has its own chance of becoming a word. Counting this gain and applying Ferudun’s binary density inequality bounds the foreign fraction by $(30/11)\delta$.

An independent argument gives each silent foreign corner credit in a four-by-four window. The remaining bound on binary windows has an explicit table of 49 potential differences that cancel after averaging over torus origins. Two exhaustively checked local inequalities suffice for the sharp result. [Window proof and sharpness construction](proof/PROOF.md) · [Certificate data](object/certificate.json)

## Verification and credit

An independent checker evaluates all 65,536 binary windows and directly tests multiplicities on 2,262 small three-letter tori. Other replays check recoloring estimates and finite motifs. Lean verifies three algebraic implications supporting the paper. The prior literature supplies the weighted-window method, the binary optimum, the five-queens motif and the binary mixing construction. The all-alphabet upper bound and its two proofs are the focus of this release. Internally reviewed, not peer reviewed. [Evidence](CLAIMS_EVIDENCE_MATRIX.md) · [Reproducibility](REPRODUCIBILITY.md) · [Prior art](audits/PRIORITY.md) · [AI disclosure](AI_DISCLOSURE.md)
