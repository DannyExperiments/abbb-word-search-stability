# Reproduce the checks

From the root using standard-library Python 3, run

    python3 -IB verification/windows.py object
    python3 -IB verification/director_check.py
    python3 -IB verification/referee_small_tori.py

The window replay establishes two integer inequalities for every binary four-by-four mask, checks diagram symmetries up to translations and verifies the small-grid accounting. It reads both tables in object/. The other replays check the random recoloring estimates, motifs and short periodic cases using exact arithmetic. [Window output](receipts/windows.txt) · [Recoloring output](receipts/recoloring.txt) · [Small tori](receipts/tiny-tori.txt)

From formalization/ with the pinned Lean installation run

    lean -DwarningAsError=true Stability.lean

See the [axioms report](receipts/lean-axioms.txt), [manuscript build instructions](paper/BUILD.md), and [figure guide](figures/README.md).
