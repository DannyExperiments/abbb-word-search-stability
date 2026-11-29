# Reading ABBB on the torus

The gold outline marks an actual directed ABBB occurrence in each board. The board repeats in both directions. The numerical scores include all eight directed steps and every starting cell, including words crossing the displayed edges. The generator verifies the highlighted four-letter sequence and the two motif counts before rendering.

The first board is Ferudun’s 4×4 example. Its six A cells and 24 occurrences give total variation 7/40 and relative deficit 1/16. Their ratio is 14/5. The second board is the five-queens arrangement of Halberstam and Schildkraut. It has five A cells and 40 directed occurrences, zero total variation and zero deficit. The last board edits one B in the five-queens arrangement to a third letter. It illustrates a genuine foreign-letter grid. The proof approaches the sharp ratio at positive foreign mass by mixing the two periodic boards in wide slabs and then editing one cell.

[Halberstam and Schildkraut](https://arxiv.org/abs/2511.19678) · [Ferudun, Figure 3 and §5](https://eulersolve.org/papers/owr-14299905-036/paper.pdf)

The GIF plays directly on GitHub. Save and open `explore.html` for an offline rotatable view of all three boards. To regenerate both artifacts, use `python3 make_guide.py --font PATH_TO_FONT.ttf` with Pillow installed.
