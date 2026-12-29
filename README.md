# Verifying reversals in RNA measurements without rebuilding the expression table

Robin Gounder (Vaionex Corporation) and Samuel Schmidt (Vaionex Corporation and Cornell University)

**[Read the paper (PDF)](Verifying%20reversals%20in%20RNA%20measurements%20without%20rebuilding%20the%20expression%20table.pdf)** · [Zenodo](https://doi.org/10.5281/zenodo.25732213) · [Editable manuscript](manuscript/article.tex) · [Build instructions](manuscript/README.md) · [Immutable release](https://github.com/Kohze/selective-rna-verification/releases/tag/preprint-2026-12-29-disclosure)

## Abstract

Revising a gene annotation can reverse the order of two expression changes, yet establishing which comparisons reverse may require only a fraction of the measurements needed to reconstruct the expression table. Here we use coverage sums over short genomic intervals to bound the effect of changes in exon structure and obtain exact measurements wherever the bounds leave a decision unresolved. Across five panels of paired samples and 24 annotation updates, we recovered all 13,222 directed reversals found by full integration using 516 of 246,135 changed gene measurements and no exact sample totals. An independent calculation with integers confirmed the identity of every reversal, and a second coverage pipeline yielded all 2,769 reversals in a further test. With an existing sparse index, the 24 updates took 2.94 to 6.48 seconds per panel after interval preparation. Including construction made every single batch slower than direct processing, and even one uncertain sample total could require a genome-wide calculation. The benefit of selective verification therefore depends on how often the index is reused and how exact measurements are retrieved.

## Files

This preprint includes the methods, references, figure files and associated figure tables. The full computational analysis and the original biological datasets are separate from this release.

The release includes SHA-256 checksums for the PDFs and editable archive. Download all release assets into one folder before checking them against SHA256SUMS.txt.

## AI disclosure

OpenAI Codex assisted with study design, literature review, programming, data analysis, figure preparation, interpretation and manuscript drafting and revision.

## Supporting materials

The ZIP includes a Python check of selected results from the figure tables. The full data-processing workflow is outside this package.

From the manuscript directory, run python check.py with Python 3 to verify selected results. The script reads only the supplied files.
